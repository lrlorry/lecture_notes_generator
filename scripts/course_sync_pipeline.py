#!/usr/bin/env python3
from __future__ import annotations

import sys
from pathlib import Path
from typing import Any

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from mock_model_client import MockModelClient
from pipeline_common import (
    build_token_overlap_score,
    build_reviewer_context,
    external_files_from_pattern,
    load_yaml,
    markdown_list,
    read_text,
    rel_path,
    repo_files_in_directory,
    repo_path,
    reviewer_role_lines,
    summarize_tex_file,
    write_json,
    write_text,
)


def read_prompt(name: str) -> str:
    return read_text(repo_path("prompts", f"{name}.txt"))


def collect_sync_status(project_id: str, project: dict[str, Any], path_config: dict[str, Any]) -> dict[str, Any]:
    raw_root = repo_path(project["artifact_roots"]["raw_sources"])
    derived_root = repo_path(project["artifact_roots"]["derived_latex"])
    sync_log_path = repo_path(project["artifact_roots"]["notes"], "sync_log.md")

    materials: dict[str, Any] = {}
    derived_chapters = [
        summarize_tex_file(path)
        for path in sorted(derived_root.glob("*.tex"))
        if path.name.endswith(".tex") and path.name not in {"main.tex", "sml_style.tex"}
    ]
    for chapter in derived_chapters:
        chapter["sync_reason"] = build_sync_reason(chapter)

    for material_type in project["upstream_material_types"]:
        configured_pattern = path_config.get("raw_sources", {}).get(material_type)
        external_files = external_files_from_pattern(configured_pattern)
        repo_files = repo_files_in_directory(raw_root / material_type)
        mapped_chapters, confidence = infer_material_mapping(material_type, external_files, derived_chapters)
        materials[material_type] = {
            "configured_pattern": configured_pattern,
            "external_available_count": len(external_files),
            "repo_imported_count": len(repo_files),
            "mapped_chapters": mapped_chapters,
            "mapping_confidence": confidence,
        }

    sync_log_entry_count = 0
    if sync_log_path.exists():
        sync_log_entry_count = count_sync_entries(read_text(sync_log_path))

    return {
        "project_id": project_id,
        "materials": materials,
        "derived_chapters": derived_chapters,
        "sync_log_entry_count": sync_log_entry_count,
    }


def infer_material_mapping(material_type: str, external_files: list[Path], derived_chapters: list[dict[str, Any]]) -> tuple[list[str], str]:
    if not external_files:
        return [], "none"

    matched: list[str] = []
    best_score = 0
    for chapter in derived_chapters:
        chapter_text = " ".join(
            [chapter["path"]]
            + [heading["title"] for heading in chapter["headings"][:5]]
            + chapter["weeks"]
        )
        chapter_score = 0
        for external_file in external_files[:20]:
            chapter_score = max(chapter_score, build_token_overlap_score(external_file.as_posix(), chapter_text))
        if chapter_score > 0 or chapter["weeks"]:
            matched.append(chapter["path"])
            best_score = max(best_score, chapter_score)

    if not matched:
        return [], "low"
    if best_score >= 3:
        return matched[:8], "medium"
    return matched[:8], "low"


def build_sync_reason(chapter: dict[str, Any]) -> str:
    if chapter["weeks"]:
        return f"References week-linked figure assets ({', '.join(chapter['weeks'])}), so upstream slide changes can affect it."
    if chapter["includegraphics_count"]:
        return "Contains embedded figures, so source-to-chapter mapping should be reviewed when course assets change."
    return "No sync log history exists yet, so chapter coverage should be reviewed once raw sources are imported."


def count_sync_entries(text: str) -> int:
    in_comment = False
    count = 0
    for line in text.splitlines():
        if "<!--" in line:
            in_comment = True
        if not in_comment and line.startswith("## "):
            count += 1
        if "-->" in line:
            in_comment = False
    return count


def render_report(results: dict[str, Any]) -> str:
    lines = ["# Course Sync Pipeline Report", ""]
    for project_id, result in results.items():
        reviewer_context = result["reviewer_context"]
        analysis = result["analysis"]
        lines.extend([f"## {project_id}", ""])
        lines.append(f"### Review Board: {reviewer_context['role_set_id']}")
        lines.append(markdown_list(reviewer_role_lines(reviewer_context)))
        lines.append("")
        lines.append("### Risk Buckets")
        risk_buckets = analysis["risk_buckets"]
        if risk_buckets:
            for role_id, role_lines in risk_buckets.items():
                lines.append(f"#### {role_id}")
                lines.append(markdown_list(role_lines))
        else:
            lines.append("- None")
        lines.append("")
        lines.append("### Update Risk Points")
        lines.append(markdown_list(analysis["update_risk_points"]))
        lines.append("")
        lines.append("### Recommended Actions")
        lines.append(markdown_list(analysis["recommended_actions"]))
        lines.append("")
        lines.append("### Likely Missing Materials")
        lines.append(
            markdown_list(
                f"{item['material_type']} - {item['reason']}" for item in analysis["likely_missing_materials"]
            )
        )
        lines.append("")
    return "\n".join(lines)


def main() -> int:
    registry = load_yaml(repo_path("configs", "source_registry.yaml"))
    path_config = load_yaml(repo_path("configs", "course_driven_source_paths.yaml"))
    reviewer_config = load_yaml(repo_path("configs", "reviewer_roles.yaml"))
    prompt = read_prompt("course_sync_analyst")
    client = MockModelClient()

    results: dict[str, Any] = {}
    for project_id in registry["project_groups"]["course_driven"]:
        project = registry["projects"][project_id]
        status = collect_sync_status(project_id, project, path_config["projects"].get(project_id, {}))
        reviewer_context = build_reviewer_context(
            reviewer_config,
            "phase1_course_driven_inventory",
            project_type=project["project_type"],
            project_id=project_id,
        )
        payload = {
            **status,
            "reviewer_context": reviewer_context,
            "review_standard": reviewer_context["review_standard"],
            "role_set_id": reviewer_context["role_set_id"],
            "active_roles": reviewer_context["active_roles"],
        }
        analysis = client.analyze("course_sync_analyst", prompt, payload)
        results[project_id] = {
            "reviewer_context": reviewer_context,
            "analysis": analysis,
        }
        write_json(repo_path("outputs", "course_sync", f"{project_id}.json"), results[project_id])

    write_json(repo_path("outputs", "course_sync", "summary.json"), results)
    write_text(repo_path("reports", "course_sync_report.md"), render_report(results))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
