#!/usr/bin/env python3
from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from mock_model_client import MockModelClient
from pipeline_common import load_yaml, markdown_list, read_text, repo_path, write_json, write_text

ASSESSMENT_MODE = {
    "id": "heuristic_preflight",
    "label": "heuristic rewrite backlog",
    "engine": "MockModelClient",
    "authoritative": False,
    "limitations": [
        "This backlog is derived from heuristic preflight and should be treated as rewrite planning support.",
        "A task appearing here does not by itself authorize content production past the repo's phase gates.",
    ],
}


def read_prompt(name: str) -> str:
    return read_text(repo_path("prompts", f"{name}.txt"))


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def render_task(task: dict[str, Any]) -> list[str]:
    lines = [
        f"### [{task['priority']}] {task['title']}",
        f"- Workstream: {task['workstream']}",
        f"- Objective: {task['objective']}",
        f"- Target files: {', '.join(task['target_files']) if task['target_files'] else 'None'}",
        f"- Source finding: {task['source_file']}:{task['source_line_hint']} [{task['source_reviewer_role_id']}]",
        f"- Depends on: {', '.join(task['depends_on']) if task['depends_on'] else 'None'}",
        f"- Success signal: {task['success_signal']}",
        "",
    ]
    return lines


def render_candidate(candidate: dict[str, Any]) -> list[str]:
    return [
        f"### {candidate['file']}",
        f"- Why this candidate: {candidate['reason']}",
        f"- Pilot mode: {candidate['pilot_mode']}",
        f"- Allowed after: {', '.join(candidate['allowed_after']) if candidate['allowed_after'] else 'None'}",
        "",
    ]


def render_project_report(project_id: str, project: dict[str, Any], backlog: dict[str, Any], advisory_only: bool) -> str:
    lines = [
        f"# Heuristic Rewrite Backlog: {project_id}",
        "",
        f"Assessment mode: {ASSESSMENT_MODE['label']}",
        f"Engine: {ASSESSMENT_MODE['engine']}",
        f"Authoritative: {'yes' if ASSESSMENT_MODE['authoritative'] else 'no'}",
        "",
        "## Limitations",
        markdown_list(ASSESSMENT_MODE["limitations"]),
        "",
        f"Project type: {project['project_type']}",
        f"Advisory only: {'yes' if advisory_only else 'no'}",
        f"Gating status: {backlog['gating_status']}",
        "",
        "## Backlog Summary",
        backlog["backlog_summary"],
        "",
        "## Recommended Rewrite Mode",
        backlog["recommended_rewrite_mode"],
        "",
        "## Sequencing Notes",
    ]
    for note in backlog["sequencing_notes"]:
        lines.append(f"- {note}")
    lines.extend(["", "## Immediate Backlog"])
    if backlog["immediate_backlog"]:
        for item in backlog["immediate_backlog"]:
            lines.extend(render_task(item))
    else:
        lines.append("- None")
        lines.append("")
    lines.append("## Deferred Backlog")
    if backlog["deferred_backlog"]:
        for item in backlog["deferred_backlog"]:
            lines.extend(render_task(item))
    else:
        lines.append("- None")
        lines.append("")
    lines.append("## Pilot Candidates")
    if backlog["pilot_candidates"]:
        for item in backlog["pilot_candidates"]:
            lines.extend(render_candidate(item))
    else:
        lines.append("- None")
        lines.append("")
    return "\n".join(lines)


def render_summary(results: dict[str, Any]) -> str:
    lines = [
        "# Heuristic Rewrite Backlog Report",
        "",
        f"Assessment mode: {ASSESSMENT_MODE['label']}",
        f"Engine: {ASSESSMENT_MODE['engine']}",
        f"Authoritative: {'yes' if ASSESSMENT_MODE['authoritative'] else 'no'}",
        "",
        "## Limitations",
        markdown_list(ASSESSMENT_MODE["limitations"]),
        "",
    ]
    for project_id, result in results.items():
        backlog = result["backlog"]
        lines.extend(
            [
                f"## {project_id}",
                f"- Gating status: {backlog['gating_status']}",
                f"- Advisory only: {'yes' if result['advisory_only'] else 'no'}",
                f"- Immediate backlog: {len(backlog['immediate_backlog'])}",
                f"- Deferred backlog: {len(backlog['deferred_backlog'])}",
                f"- Pilot candidates: {len(backlog['pilot_candidates'])}",
                f"- Rewrite mode: {backlog['recommended_rewrite_mode']}",
                "",
                backlog["backlog_summary"],
                "",
            ]
        )
    return "\n".join(lines)


def main() -> int:
    registry = load_yaml(repo_path("configs", "source_registry.yaml"))
    prompt = read_prompt("rewrite_backlog_analyst")
    client = MockModelClient()

    triage_summary = load_json(repo_path("outputs", "review_triage", "summary.json"))
    inventory_summary = load_json(repo_path("outputs", "inventory", "summary.json"))

    results: dict[str, Any] = {}
    for project_id in registry["project_order"]:
        project = registry["projects"][project_id]
        triage_result = triage_summary[project_id]
        inventory_result = inventory_summary["inventory"][project_id]["analysis"]
        style_result = inventory_summary["style_extraction"][project_id]["analysis"]
        backlog = client.analyze(
            "rewrite_backlog_analyst",
            prompt,
            {
                "review_standard": triage_result.get("reviewer_context", {}).get("review_standard"),
                "project_id": project_id,
                "project_name": project["project_name"],
                "project_type": project["project_type"],
                "advisory_only": triage_result["advisory_only"],
                "editorial_role": project.get("editorial_role", {}),
                "rewrite_readiness": triage_result["triage"]["rewrite_readiness"],
                "triage": triage_result["triage"],
                "inventory_analysis": inventory_result,
                "style_analysis": style_result,
            },
        )
        result = {
            "assessment_mode": ASSESSMENT_MODE,
            "project": {
                "project_name": project["project_name"],
                "project_type": project["project_type"],
                "editorial_role": project.get("editorial_role", {}),
            },
            "advisory_only": triage_result["advisory_only"],
            "backlog": backlog,
        }
        results[project_id] = result
        write_json(repo_path("outputs", "rewrite_backlog", f"{project_id}.json"), result)
        write_text(
            repo_path("outputs", "rewrite_backlog", f"{project_id}.md"),
            render_project_report(project_id, project, backlog, triage_result["advisory_only"]),
        )

    write_json(repo_path("outputs", "rewrite_backlog", "summary.json"), results)
    write_text(repo_path("reports", "rewrite_backlog_report.md"), render_summary(results))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
