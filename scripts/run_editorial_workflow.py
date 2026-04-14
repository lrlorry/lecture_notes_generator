#!/usr/bin/env python3
from __future__ import annotations

import argparse
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path


SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parent

if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from pipeline_common import write_json, write_text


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


def render_status(records: list[dict[str, object]]) -> str:
    lines = ["# Editorial Workflow Status", ""]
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
    started_at = datetime.now(timezone.utc).isoformat()
    records: list[dict[str, object]] = []

    for stage_id in selected:
        records.append(run_pipeline(stage_id))

    manifest = {
        "workflow": "editorial_workflow",
        "started_at_utc": started_at,
        "completed_at_utc": datetime.now(timezone.utc).isoformat(),
        "stages": records,
    }
    write_json(REPO_ROOT / "outputs" / "workflow" / "editorial_workflow_manifest.json", manifest)
    write_text(REPO_ROOT / "reports" / "editorial_workflow_status.md", render_status(records))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
