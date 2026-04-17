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
from pipeline_common import (
    build_reviewer_context,
    load_yaml,
    markdown_list,
    read_text,
    repo_path,
    reviewer_role_lines,
    summarize_tex_file,
    tex_files_under,
    write_json,
    write_text,
)

ASSESSMENT_MODE = {
    "id": "heuristic_preflight",
    "label": "heuristic preflight",
    "engine": "MockModelClient",
    "authoritative": False,
    "limitations": [
        "This pass is heuristic and should not be treated as authoritative professor-level review.",
        "Negative findings are useful triage signals, but the absence of findings is not evidence that a manuscript is publication-ready.",
    ],
}


def read_prompt(name: str) -> str:
    return read_text(repo_path("prompts", f"{name}.txt"))


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def project_scan(project: dict[str, Any]) -> dict[str, Any]:
    root = repo_path(project["root_path"])
    tex_files = tex_files_under(root)
    summaries = [summarize_tex_file(path) for path in tex_files]
    local_style_files: list[str] = []
    for entry in project["canonical_entrypoints"]:
        entry_path = repo_path(entry)
        if entry_path.exists():
            local_style_files.append(entry)
    aggregate = {
        "tex_file_count": len(summaries),
        "theorem_like_count": sum(item["theorem_like_count"] for item in summaries),
        "example_like_count": sum(item["example_like_count"] for item in summaries),
        "includegraphics_count": sum(item["includegraphics_count"] for item in summaries),
    }
    return {
        "aggregate": aggregate,
        "local_style_files": local_style_files,
        "canonical_entrypoints": project["canonical_entrypoints"],
    }


def template_view_for_project(template_diff: dict[str, Any], project_id: str) -> dict[str, Any]:
    conflicts = []
    for item in template_diff["analysis"]["conflicting_macros"]:
        if project_id in item["projects"]:
            conflicts.append(item)
    return {
        "project_macro_conflicts": conflicts,
        "compile_entry_differences": [
            line for line in template_diff["analysis"]["compile_entry_differences"] if line.startswith(f"{project_id}:")
        ],
    }


def merge_findings(
    reviewer_results: list[dict[str, Any]], severity_order: list[str]
) -> list[dict[str, Any]]:
    order = {severity: index for index, severity in enumerate(severity_order)}
    merged: list[dict[str, Any]] = []
    seen: set[tuple[str, str, str]] = set()
    for review in reviewer_results:
        for finding in review["findings"]:
            key = (finding["severity"], finding["title"], finding["file"])
            if key in seen:
                continue
            seen.add(key)
            merged.append(
                {
                    **finding,
                    "reviewer_role_id": review["reviewer_role_id"],
                }
            )
    merged.sort(key=lambda item: (order.get(item["severity"], 999), item["file"], item["title"]))
    return merged


def advisory_only(project: dict[str, Any]) -> bool:
    return project["project_type"] == "course_driven"


def render_project_report(project_id: str, result: dict[str, Any]) -> str:
    reviewer_context = result["reviewer_context"]
    assessment_mode = result["assessment_mode"]
    lines = [
        f"# Phase 3 Heuristic Preflight: {project_id}",
        "",
        f"Assessment mode: {assessment_mode['label']}",
        f"Engine: {assessment_mode['engine']}",
        f"Authoritative: {'yes' if assessment_mode['authoritative'] else 'no'}",
        "",
        "## Limitations",
        markdown_list(assessment_mode["limitations"]),
        "",
        f"Advisory only: {'yes' if result['advisory_only'] else 'no'}",
        "",
        f"## Review Board: {reviewer_context['role_set_id']}",
        markdown_list(reviewer_role_lines(reviewer_context)),
        "",
        "## Merged Findings",
    ]
    findings = result["merged_findings"]
    if findings:
        for finding in findings:
            lines.extend(
                [
                    f"### [{finding['severity']}] {finding['title']}",
                    f"- Reviewer: {finding['reviewer_role_id']}",
                    f"- File: {finding['file']}",
                    f"- Line Hint: {finding['line_hint']}",
                    f"- Why it matters: {finding['rationale']}",
                    f"- Recommended fix: {finding['recommended_fix']}",
                    "",
                ]
            )
    else:
        lines.append("- No merged findings from this heuristic pass.")
        lines.append("")

    lines.append("## Reviewer Summaries")
    for review in result["role_reviews"]:
        lines.append(f"### {review['reviewer_role_id']}")
        lines.append(review["summary"])
        if review["residual_risks"]:
            lines.append("")
            lines.append(markdown_list(review["residual_risks"]))
        lines.append("")
    return "\n".join(lines)


def render_summary(results: dict[str, Any], severity_order: list[str]) -> str:
    lines = [
        "# Phase 3 Heuristic Preflight Report",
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
        lines.extend(
            [
                f"## {project_id}",
                f"Advisory only: {'yes' if result['advisory_only'] else 'no'}",
                f"Review board: {result['reviewer_context']['role_set_id']}",
                "",
            ]
        )
        if result["merged_findings"]:
            for severity in severity_order:
                scoped = [item for item in result["merged_findings"] if item["severity"] == severity]
                if not scoped:
                    continue
                lines.append(f"### {severity}")
                lines.append(
                    markdown_list(
                        f"{item['title']} ({item['file']}) [{item['reviewer_role_id']}]"
                        for item in scoped[:5]
                    )
                )
                lines.append("")
        else:
            lines.append("- No merged findings from this heuristic pass.")
            lines.append("")
    return "\n".join(lines)


def main() -> int:
    registry = load_yaml(repo_path("configs", "source_registry.yaml"))
    reviewer_config = load_yaml(repo_path("configs", "reviewer_roles.yaml"))
    prompt = read_prompt("phase3_role_reviewer")
    client = MockModelClient()

    inventory = load_json(repo_path("outputs", "inventory", "summary.json"))
    template_diff = load_json(repo_path("outputs", "template_diff", "template_diff.json"))
    course_sync_summary = load_json(repo_path("outputs", "course_sync", "summary.json"))

    severity_order = reviewer_config["output_expectations"]["findings_order"]
    all_results: dict[str, Any] = {}

    for project_id in registry["project_order"]:
        project = registry["projects"][project_id]
        role_set_id = "phase3_course_driven_review" if project["project_type"] == "course_driven" else "phase3_self_authored_review"
        reviewer_context = build_reviewer_context(
            reviewer_config,
            role_set_id,
            project_type=project["project_type"],
            project_id=project_id,
        )
        project_inventory = inventory["inventory"][project_id]["analysis"]
        project_style = inventory["style_extraction"][project_id]["analysis"]
        project_sync = course_sync_summary.get(project_id, {}).get("analysis")
        scan = project_scan(project)
        role_reviews: list[dict[str, Any]] = []

        for role_id in reviewer_context["active_role_ids"]:
            role_payload = {
                "review_standard": reviewer_context["review_standard"],
                "reviewer_context": reviewer_context,
                "reviewer_role_id": role_id,
                "reviewer_role": reviewer_context["active_roles"][role_id],
                "advisory_only": advisory_only(project),
                "project": project,
                "project_meta": load_yaml(repo_path(project["project_meta_file"])),
                "project_scan": scan,
                "inventory_analysis": project_inventory,
                "style_analysis": project_style,
                "template_diff_project_view": template_view_for_project(template_diff, project_id),
                "course_sync_analysis": project_sync,
            }
            role_reviews.append(client.analyze("phase3_role_reviewer", prompt, role_payload))

        merged_findings = merge_findings(role_reviews, severity_order)
        result = {
            "assessment_mode": ASSESSMENT_MODE,
            "advisory_only": advisory_only(project),
            "reviewer_context": reviewer_context,
            "role_reviews": role_reviews,
            "merged_findings": merged_findings,
        }
        all_results[project_id] = result
        write_json(repo_path("outputs", "reviews", f"{project_id}.json"), result)
        write_text(repo_path("outputs", "reviews", f"{project_id}.md"), render_project_report(project_id, result))

    write_json(repo_path("outputs", "reviews", "summary.json"), all_results)
    write_text(repo_path("reports", "phase3_review_report.md"), render_summary(all_results, severity_order))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
