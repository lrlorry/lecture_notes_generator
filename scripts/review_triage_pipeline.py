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
    "label": "heuristic triage",
    "engine": "MockModelClient",
    "authoritative": False,
    "limitations": [
        "This triage is derived from heuristic preflight findings rather than an authoritative full-manuscript editorial review.",
        "Buckets and readiness labels should be treated as planning aids, not final publication decisions.",
    ],
}


def read_prompt(name: str) -> str:
    return read_text(repo_path("prompts", f"{name}.txt"))


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def render_project_report(project_id: str, project: dict[str, Any], triage: dict[str, Any], advisory_only: bool) -> str:
    lines = [
        f"# Heuristic Review Triage: {project_id}",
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
        f"Rewrite readiness: {triage['rewrite_readiness']}",
        "",
        "## Triage Summary",
        triage["triage_summary"],
        "",
        "## Recommended Next Step",
        triage["recommended_next_step"],
        "",
        "## Must Fix",
        render_bucket(triage["must_fix"]),
        "",
        "## Should Fix",
        render_bucket(triage["should_fix"]),
        "",
        "## Style Only",
        render_bucket(triage["style_only"]),
        "",
    ]
    return "\n".join(lines)


def render_bucket(items: list[dict[str, Any]]) -> str:
    if not items:
        return "- None"
    lines: list[str] = []
    for item in items:
        lines.extend(
            [
                f"### [{item['severity']}] {item['title']}",
                f"- Reviewer: {item['reviewer_role_id']}",
                f"- File: {item['file']}",
                f"- Line Hint: {item['line_hint']}",
                f"- Why now: {item['why_now']}",
                f"- Recommended fix: {item['recommended_fix']}",
                "",
            ]
        )
    return "\n".join(lines).rstrip()


def render_summary(results: dict[str, Any]) -> str:
    lines = [
        "# Heuristic Review Triage Report",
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
        triage = result["triage"]
        lines.extend(
            [
                f"## {project_id}",
                f"- Rewrite readiness: {triage['rewrite_readiness']}",
                f"- Advisory only: {'yes' if result['advisory_only'] else 'no'}",
                f"- Must fix: {len(triage['must_fix'])}",
                f"- Should fix: {len(triage['should_fix'])}",
                f"- Style only: {len(triage['style_only'])}",
                f"- Next step: {triage['recommended_next_step']}",
                "",
                triage["triage_summary"],
                "",
            ]
        )
    return "\n".join(lines)


def main() -> int:
    registry = load_yaml(repo_path("configs", "source_registry.yaml"))
    prompt = read_prompt("review_triage_analyst")
    client = MockModelClient()

    review_summary = load_json(repo_path("outputs", "reviews", "summary.json"))
    inventory_summary = load_json(repo_path("outputs", "inventory", "summary.json"))

    results: dict[str, Any] = {}
    for project_id in registry["project_order"]:
        project = registry["projects"][project_id]
        review = review_summary[project_id]
        style_analysis = inventory_summary["style_extraction"][project_id]["analysis"]

        payload = {
            "review_standard": review["reviewer_context"]["review_standard"],
            "project_id": project_id,
            "project_type": project["project_type"],
            "project_name": project["project_name"],
            "advisory_only": review["advisory_only"],
            "editorial_role": project.get("editorial_role", {}),
            "house_style_reuse_level": project["reusable_as_house_style_source"],
            "style_sample_count": len(style_analysis["style_samples"]),
            "anti_pattern_count": len(style_analysis["anti_patterns"]),
            "merged_findings": review["merged_findings"],
        }
        triage = client.analyze("review_triage_analyst", prompt, payload)
        result = {
            "assessment_mode": ASSESSMENT_MODE,
            "project": {
                "project_name": project["project_name"],
                "project_type": project["project_type"],
                "editorial_role": project.get("editorial_role", {}),
            },
            "advisory_only": review["advisory_only"],
            "reviewer_context": review["reviewer_context"],
            "triage": triage,
        }
        results[project_id] = result
        write_json(repo_path("outputs", "review_triage", f"{project_id}.json"), result)
        write_text(
            repo_path("outputs", "review_triage", f"{project_id}.md"),
            render_project_report(project_id, project, triage, review["advisory_only"]),
        )

    write_json(repo_path("outputs", "review_triage", "summary.json"), results)
    write_text(repo_path("reports", "review_triage_report.md"), render_summary(results))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
