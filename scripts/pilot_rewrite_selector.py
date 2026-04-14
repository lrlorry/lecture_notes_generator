#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from mock_model_client import MockModelClient
from pipeline_common import load_yaml, read_text, repo_path, write_json, write_text


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Select pilot rewrite chapters for chosen projects.")
    parser.add_argument(
        "--projects",
        nargs="+",
        required=True,
        help="Project ids to process, e.g. ai-stack research-craft",
    )
    return parser.parse_args()


def read_prompt(name: str) -> str:
    return read_text(repo_path("prompts", f"{name}.txt"))


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def render_project_report(project_id: str, project: dict[str, Any], selection: dict[str, Any]) -> str:
    lines = [
        f"# Pilot Rewrite Selection: {project_id}",
        "",
        f"Project type: {project['project_type']}",
        f"Pilot status: {selection['pilot_status']}",
        "",
        "## Selector Summary",
        selection["selector_summary"],
        "",
        "## Selected Pilot",
    ]
    selected = selection["selected_pilot"]
    if selected:
        lines.extend(
            [
                f"### {selected['file']}",
                f"- Pilot mode: {selected['pilot_mode']}",
                f"- Why this one: {selected['reason']}",
                f"- Rewrite goal: {selected['rewrite_goal']}",
                f"- Focus points: {', '.join(selected['focus_points']) if selected['focus_points'] else 'None'}",
                f"- Success signal: {selected['success_signal']}",
                "",
            ]
        )
    else:
        lines.extend(["- No pilot selected.", ""])

    lines.append("## Prerequisite Tasks")
    if selection["prerequisite_tasks"]:
        for item in selection["prerequisite_tasks"]:
            lines.extend(
                [
                    f"### [{item['priority']}] {item['title']}",
                    f"- Workstream: {item['workstream']}",
                    f"- Objective: {item['objective']}",
                    f"- Success signal: {item['success_signal']}",
                    "",
                ]
            )
    else:
        lines.extend(["- None", ""])

    lines.append("## First Rewrite Tasks")
    if selection["first_rewrite_tasks"]:
        for item in selection["first_rewrite_tasks"]:
            lines.extend(
                [
                    f"### {item['title']}",
                    f"- Objective: {item['objective']}",
                    f"- Scope: {item['scope']}",
                    f"- Success signal: {item['success_signal']}",
                    "",
                ]
            )
    else:
        lines.extend(["- None", ""])

    lines.append("## Backup Pilots")
    if selection["backup_pilots"]:
        for item in selection["backup_pilots"]:
            lines.extend(
                [
                    f"### {item['file']}",
                    f"- Reason: {item['reason']}",
                    "",
                ]
            )
    else:
        lines.extend(["- None", ""])

    lines.append("## Defer For Now")
    if selection["defer_for_now"]:
        for item in selection["defer_for_now"]:
            lines.append(f"- {item}")
    else:
        lines.append("- None")
    lines.append("")
    return "\n".join(lines)


def render_summary(results: dict[str, Any]) -> str:
    lines = ["# Pilot Rewrite Selection Report", ""]
    for project_id, result in results.items():
        selection = result["selection"]
        lines.extend(
            [
                f"## {project_id}",
                f"- Pilot status: {selection['pilot_status']}",
                f"- Selected pilot: {selection['selected_pilot']['file'] if selection['selected_pilot'] else 'None'}",
                f"- Prerequisite tasks: {len(selection['prerequisite_tasks'])}",
                f"- First rewrite tasks: {len(selection['first_rewrite_tasks'])}",
                "",
                selection["selector_summary"],
                "",
            ]
        )
    return "\n".join(lines)


def main() -> int:
    args = parse_args()
    registry = load_yaml(repo_path("configs", "source_registry.yaml"))
    reviewer_config = load_yaml(repo_path("configs", "reviewer_roles.yaml"))
    prompt = read_prompt("pilot_rewrite_selector")
    client = MockModelClient()

    backlog_summary = load_json(repo_path("outputs", "rewrite_backlog", "summary.json"))
    inventory_summary = load_json(repo_path("outputs", "inventory", "summary.json"))

    results: dict[str, Any] = {}
    for project_id in args.projects:
        project = registry["projects"][project_id]
        payload = {
            "review_standard": reviewer_config["review_standard"],
            "project_id": project_id,
            "project_name": project["project_name"],
            "project_type": project["project_type"],
            "advisory_only": backlog_summary[project_id]["advisory_only"],
            "editorial_role": project.get("editorial_role", {}),
            "backlog": backlog_summary[project_id]["backlog"],
            "inventory_analysis": inventory_summary["inventory"][project_id]["analysis"],
            "style_analysis": inventory_summary["style_extraction"][project_id]["analysis"],
        }
        selection = client.analyze("pilot_rewrite_selector", prompt, payload)
        result = {
            "project": {
                "project_name": project["project_name"],
                "project_type": project["project_type"],
                "editorial_role": project.get("editorial_role", {}),
            },
            "selection": selection,
        }
        results[project_id] = result
        write_json(repo_path("outputs", "pilot_rewrite_selection", f"{project_id}.json"), result)
        write_text(
            repo_path("outputs", "pilot_rewrite_selection", f"{project_id}.md"),
            render_project_report(project_id, project, selection),
        )

    write_json(repo_path("outputs", "pilot_rewrite_selection", "summary.json"), results)
    write_text(repo_path("reports", "pilot_rewrite_selection_report.md"), render_summary(results))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
