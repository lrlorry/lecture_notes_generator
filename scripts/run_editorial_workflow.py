#!/usr/bin/env python3
from __future__ import annotations

import argparse
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parent

if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from pipeline_common import load_yaml, write_json, write_text


PIPELINES = {
    "inventory": {
        "script": SCRIPT_DIR / "inventory_pipeline.py",
        "artifacts": [
            "reports/inventory_pipeline_report.md",
            "outputs/inventory/summary.json",
            "outputs/style_extraction",
            "extracted_assets/outlines",
            "extracted_assets/notation",
            "extracted_assets/style_samples",
            "extracted_assets/anti_patterns",
        ],
    },
    "template_diff": {
        "script": SCRIPT_DIR / "template_diff_pipeline.py",
        "artifacts": [
            "reports/template_diff_report.md",
            "outputs/template_diff/template_diff.json",
        ],
    },
    "course_sync": {
        "script": SCRIPT_DIR / "course_sync_pipeline.py",
        "artifacts": [
            "reports/course_sync_report.md",
            "outputs/course_sync/summary.json",
        ],
    },
    "phase3_review": {
        "script": SCRIPT_DIR / "phase3_review_pipeline.py",
        "artifacts": [
            "reports/phase3_review_report.md",
            "outputs/reviews/summary.json",
        ],
    },
    "review_triage": {
        "script": SCRIPT_DIR / "review_triage_pipeline.py",
        "artifacts": [
            "reports/review_triage_report.md",
            "outputs/review_triage/summary.json",
        ],
    },
    "rewrite_backlog": {
        "script": SCRIPT_DIR / "rewrite_backlog_pipeline.py",
        "artifacts": [
            "reports/rewrite_backlog_report.md",
            "outputs/rewrite_backlog/summary.json",
        ],
    },
}

WORKFLOW_ORDER = ["inventory", "template_diff", "course_sync", "phase3_review", "review_triage", "rewrite_backlog"]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run the repo's editorial analysis workflow.")
    parser.add_argument(
        "--stop-after",
        choices=WORKFLOW_ORDER,
        default="rewrite_backlog",
        help="Run pipelines in dependency order and stop after the selected stage.",
    )
    return parser.parse_args()


def run_pipeline(stage_id: str) -> dict[str, object]:
    stage = PIPELINES[stage_id]
    start = time.time()
    command = [sys.executable, str(stage["script"])]
    result = subprocess.run(
        command,
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    duration_seconds = round(time.time() - start, 3)
    record = {
        "stage_id": stage_id,
        "command": command,
        "returncode": result.returncode,
        "duration_seconds": duration_seconds,
        "artifacts": stage["artifacts"],
        "stdout_tail": tail_text(result.stdout),
        "stderr_tail": tail_text(result.stderr),
    }
    if result.returncode != 0:
        raise RuntimeError(f"{stage_id} failed", record)
    return record


def tail_text(text: str, max_lines: int = 20) -> list[str]:
    lines = [line for line in text.splitlines() if line.strip()]
    if len(lines) <= max_lines:
        return lines
    return lines[-max_lines:]


def project_phase0_issues(project_id: str, project: dict[str, Any]) -> list[str]:
    issues: list[str] = []
    root_path = REPO_ROOT / project["root_path"]
    meta_path = REPO_ROOT / project["project_meta_file"]
    current_state = project.get("current_state", {})

    if not root_path.exists():
        issues.append(f"missing root path `{project['root_path']}`")
    if not meta_path.exists():
        issues.append(f"missing project meta `{project['project_meta_file']}`")

    if project["project_type"] == "course_driven":
        raw_sources = REPO_ROOT / project["artifact_roots"]["raw_sources"]
        derived_latex = REPO_ROOT / project["artifact_roots"]["derived_latex"]
        if not current_state.get("raw_sources_imported", False):
            issues.append("registry says raw_sources are not imported yet")
        if not raw_sources.exists():
            issues.append(f"missing raw_sources directory `{project['artifact_roots']['raw_sources']}`")
        if not current_state.get("derived_latex_present", False):
            issues.append("registry says derived_latex is not present yet")
        if not derived_latex.exists():
            issues.append(f"missing derived_latex directory `{project['artifact_roots']['derived_latex']}`")
    else:
        if not current_state.get("manuscript_present", False):
            issues.append("registry says manuscript_present is false")
        if not any((REPO_ROOT / entry).exists() for entry in project.get("canonical_entrypoints", [])):
            issues.append("no canonical entrypoint currently exists on disk")

    return [f"{project_id}: {issue}" for issue in issues]


def build_workflow_preflight(selected_stages: list[str]) -> dict[str, Any]:
    registry = load_yaml(REPO_ROOT / "configs" / "source_registry.yaml")
    style_rules = load_yaml(REPO_ROOT / "configs" / "style_rules.yaml")
    workflow_config = style_rules.get("workflow", {})

    blocking_issues: list[str] = []
    for project_id in registry["project_order"]:
        blocking_issues.extend(project_phase0_issues(project_id, registry["projects"][project_id]))

    phase0_ready = not blocking_issues
    template_unification_status = workflow_config.get("template_unification_status", "unknown")
    house_style_confirmation_status = workflow_config.get("house_style_confirmation_status", "unknown")
    rewrite_production_gate_open = (
        phase0_ready
        and template_unification_status == "confirmed"
        and house_style_confirmation_status == "human_confirmed"
    )

    notes = [
        "Phase 0 readiness is enforced before the editorial workflow runs.",
        "The current workflow produces analysis and planning artifacts only; rewrite-production remains separately gated.",
    ]
    if not rewrite_production_gate_open:
        notes.append(
            "Rewrite production gate is closed until template unification is confirmed and house style is human-confirmed."
        )

    return {
        "selected_stages": selected_stages,
        "analysis_mode": workflow_config.get("analysis_mode", "heuristic_preflight"),
        "phase0_ready": phase0_ready,
        "template_unification_status": template_unification_status,
        "house_style_confirmation_status": house_style_confirmation_status,
        "rewrite_production_gate_open": rewrite_production_gate_open,
        "blocking_issues": blocking_issues,
        "notes": notes,
    }


def enforce_preflight(preflight: dict[str, Any]) -> None:
    if preflight["phase0_ready"]:
        return
    issue_lines = "\n".join(f"- {item}" for item in preflight["blocking_issues"])
    raise RuntimeError("workflow preflight failed:\n" + issue_lines)


def render_status(records: list[dict[str, object]], preflight: dict[str, Any]) -> str:
    lines = ["# Editorial Workflow Status", ""]
    lines.extend(
        [
            "## workflow_preflight",
            f"- Selected stages: {', '.join(preflight['selected_stages'])}",
            f"- Analysis mode: {preflight['analysis_mode']}",
            f"- Phase 0 ready: {'yes' if preflight['phase0_ready'] else 'no'}",
            f"- Template unification status: {preflight['template_unification_status']}",
            f"- House style confirmation status: {preflight['house_style_confirmation_status']}",
            f"- Rewrite production gate open: {'yes' if preflight['rewrite_production_gate_open'] else 'no'}",
            "- Notes:",
        ]
    )
    for note in preflight["notes"]:
        lines.append(f"  - {note}")
    lines.append("- Blocking issues:")
    if preflight["blocking_issues"]:
        for item in preflight["blocking_issues"]:
            lines.append(f"  - {item}")
    else:
        lines.append("  - None")
    lines.append("")
    for record in records:
        lines.extend(
            [
                f"## {record['stage_id']}",
                f"- Return code: {record['returncode']}",
                f"- Duration seconds: {record['duration_seconds']}",
                "- Artifacts:",
            ]
        )
        for artifact in record["artifacts"]:
            lines.append(f"  - {artifact}")
        stdout_tail = record["stdout_tail"]
        stderr_tail = record["stderr_tail"]
        if stdout_tail:
            lines.append("- Stdout tail:")
            for line in stdout_tail:
                lines.append(f"  - {line}")
        if stderr_tail:
            lines.append("- Stderr tail:")
            for line in stderr_tail:
                lines.append(f"  - {line}")
        lines.append("")
    return "\n".join(lines).strip() + "\n"


def main() -> int:
    args = parse_args()
    stop_index = WORKFLOW_ORDER.index(args.stop_after)
    selected = WORKFLOW_ORDER[: stop_index + 1]
    preflight = build_workflow_preflight(selected)
    enforce_preflight(preflight)
    started_at = datetime.now(timezone.utc).isoformat()
    records: list[dict[str, object]] = []

    for stage_id in selected:
        records.append(run_pipeline(stage_id))

    manifest = {
        "workflow": "editorial_workflow",
        "preflight": preflight,
        "started_at_utc": started_at,
        "completed_at_utc": datetime.now(timezone.utc).isoformat(),
        "stages": records,
    }
    write_json(REPO_ROOT / "outputs" / "workflow" / "editorial_workflow_manifest.json", manifest)
    write_text(REPO_ROOT / "reports" / "editorial_workflow_status.md", render_status(records, preflight))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
