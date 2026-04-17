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
    REPO_ROOT,
    aggregate_tex_summaries,
    build_reviewer_context,
    extract_macro_definitions,
    load_yaml,
    markdown_list,
    read_text,
    rel_path,
    repo_path,
    reviewer_role_lines,
    resolve_local_style_files,
    select_text_fragments,
    short_excerpt,
    summarize_tex_file,
    tex_files_under,
    write_json,
    write_text,
)


def read_prompt(name: str) -> str:
    return read_text(repo_path("prompts", f"{name}.txt"))


def default_line_hint(summary: dict[str, Any]) -> str:
    headings = summary.get("headings", [])
    if headings:
        return f"{headings[0]['line']}-{headings[-1]['line']}"
    return f"1-{summary['line_count']}"


def build_project_scan(project_id: str, project: dict[str, Any], template_macros: set[str]) -> dict[str, Any]:
    project_root = repo_path(project["root_path"])
    project_meta = load_yaml(repo_path(project["project_meta_file"]))
    extraction_bias = project_meta.get("editorial_role", {}).get("extraction_bias", {})
    avoid_by_default = set(extraction_bias.get("avoid_by_default", []))
    tex_files = tex_files_under(project_root)
    file_summaries = [summarize_tex_file(path) for path in tex_files]
    aggregate = aggregate_tex_summaries(file_summaries)
    headings: list[dict[str, Any]] = []
    local_macros: dict[str, str] = {}
    local_macro_sources: dict[str, dict[str, Any]] = {}
    theorem_envs: set[str] = set()
    theorem_environment_sources: dict[str, dict[str, Any]] = {}
    fragments: list[dict[str, Any]] = []

    for summary in file_summaries:
        headings.extend({**item, "file": summary["path"]} for item in summary["headings"])
        local_macros.update(summary["macro_definitions"])
        theorem_envs.update(item["env"] for item in summary["theorem_environments"])
        for item in summary.get("macro_definition_sources", []):
            local_macro_sources.setdefault(
                item["name"],
                {
                    "name": item["name"],
                    "file": summary["path"],
                    "line": item["line"],
                    "definition": item["definition"],
                },
            )
        for item in summary.get("theorem_environment_sources", []):
            theorem_environment_sources.setdefault(
                item["env"],
                {
                    "env": item["env"],
                    "file": summary["path"],
                    "line": item["line"],
                    "definition": item["definition"],
                },
            )

    fragment_files = [
        path
        for path in tex_files
        if path.suffix == ".tex" and path.name not in {"sml_style.tex", "preamble.tex"} and path.parent.name != "common"
    ]
    if "repetitive_detailed_expansion_sections" in avoid_by_default or "late_stage_duplicate_exposition" in avoid_by_default:
        compact_candidates = [path for path in fragment_files if "detailed_tex" not in path.parts]
        if compact_candidates:
            fragment_files = compact_candidates
    if "using_prose_strength_as_a_proxy_for_technical_depth" in avoid_by_default:
        chapter_candidates = [
            path
            for path in fragment_files
            if "appendices" not in path.parts and path.parent != project_root
        ]
        if chapter_candidates:
            fragment_files = chapter_candidates
    for path in fragment_files:
        fragments.extend(select_text_fragments(path, max_fragments=2))
    if "using_prose_strength_as_a_proxy_for_technical_depth" in avoid_by_default:
        theory_markers = ("\\begin{definition}", "\\begin{theorem}", "\\begin{proposition}", "\\begin{example}", "\\begin{proof}")
        fragments = [
            fragment
            for fragment in fragments
            if not (
                any(marker in fragment["text"] for marker in ("\\begin{quote}", "\\begin{writingbox}", "\\enquote{"))
                and not any(marker in fragment["text"] for marker in theory_markers)
            )
        ]
        fragments = [
            fragment
            for fragment in fragments
            if not (
                fragment["line_start"] == fragment["line_end"]
                and not any(marker in fragment["text"] for marker in theory_markers)
            )
        ]
    fragments.sort(key=lambda item: item["score"], reverse=True)
    fragments = fragments[:8]

    style_source_files: list[str] = []
    for entry in project["canonical_entrypoints"]:
        entrypoint = repo_path(entry)
        if entrypoint.exists():
            style_source_files.extend(rel_path(path) for path in resolve_local_style_files(entrypoint))

    section_candidates = rank_section_candidates(file_summaries)
    derivation_candidates = rank_derivation_candidates(file_summaries)
    example_candidates = rank_example_candidates(file_summaries)

    entrypoint_stub = False
    if project_id == "research-craft":
        stub_entry = repo_path("source_projects", "self_authored", "research-craft", "main.tex")
        if stub_entry.exists() and len(read_text(stub_entry).splitlines()) <= 20:
            entrypoint_stub = True

    notation_map_files = sorted(
        rel_path(path)
        for path in project_root.rglob("notation_map.md")
        if "notes" in path.parts
    )

    return {
        "project_id": project_id,
        "project": project,
        "project_meta": project_meta,
        "aggregate_tex_metrics": aggregate,
        "chapter_or_section_titles": headings[:50],
        "local_macros": sorted(local_macros),
        "local_macro_sources": [local_macro_sources[name] for name in sorted(local_macro_sources)],
        "local_macro_count": len(local_macros),
        "theorem_environments": sorted(theorem_envs),
        "theorem_environment_sources": [theorem_environment_sources[name] for name in sorted(theorem_environment_sources)],
        "template_macro_collisions": sorted(set(local_macros) & template_macros),
        "sampled_fragments_summary": [
            {
                "file": fragment["file"],
                "lines": f"{fragment['line_start']}-{fragment['line_end']}",
                "excerpt": short_excerpt(fragment["text"]),
            }
            for fragment in fragments
        ],
        "fragments": fragments,
        "tex_file_inventory": file_summaries,
        "section_candidates": section_candidates,
        "derivation_candidates": derivation_candidates,
        "example_candidates": example_candidates,
        "style_source_files": sorted(set(style_source_files)),
        "notation_map_files": notation_map_files,
        "notation_map_present": bool(notation_map_files),
        "entrypoint_stub": entrypoint_stub,
    }


def rank_section_candidates(file_summaries: list[dict[str, Any]]) -> list[dict[str, str]]:
    ranked = sorted(
        file_summaries,
        key=lambda item: (item["section_count"] + item["chapter_count"], item["theorem_like_count"], item["line_count"]),
        reverse=True,
    )
    candidates: list[dict[str, str]] = []
    for item in ranked[:6]:
        reason = (
            f"High structural density with {item['section_count']} sections, "
            f"{item['theorem_like_count']} theorem-like blocks, and {item['line_count']} lines."
        )
        candidates.append({"path": item["path"], "line_hint": default_line_hint(item), "reason": reason})
    return candidates


def rank_derivation_candidates(file_summaries: list[dict[str, Any]]) -> list[dict[str, str]]:
    keywords = ("probability", "regression", "bayesian", "backprop", "optimization", "bellman", "pca", "laplace")
    matches: list[dict[str, str]] = []
    for item in file_summaries:
        path = item["path"].lower()
        if any(keyword in path for keyword in keywords):
            matches.append(
                {
                    "path": item["path"],
                    "line_hint": default_line_hint(item),
                    "reason": "Filename/topic strongly suggests derivation-heavy content.",
                }
            )
    return matches


def rank_example_candidates(file_summaries: list[dict[str, Any]]) -> list[dict[str, str]]:
    keywords = ("example", "case", "casebook", "bridge", "diagnosis", "faq", "atlas", "playbook")
    matches: list[dict[str, str]] = []
    for item in file_summaries:
        path = item["path"].lower()
        if item["example_like_count"] > 0 or any(keyword in path for keyword in keywords):
            matches.append(
                {
                    "path": item["path"],
                    "line_hint": default_line_hint(item),
                    "reason": "Contains explicit example-like environments or case-study-oriented chapter naming.",
                }
            )
    return matches


def render_report(results: dict[str, Any], style_results: dict[str, Any]) -> str:
    lines = ["# Inventory Pipeline Report", ""]
    for project_id, analysis in results.items():
        style = style_results[project_id]
        reviewer_context = analysis["reviewer_context"]
        lines.extend(
            [
                f"## {project_id}",
                "",
                f"### Review Board: {reviewer_context['role_set_id']}",
                markdown_list(reviewer_role_lines(reviewer_context)),
                "",
                "### Strengths",
                markdown_list(analysis["analysis"]["strengths"]),
                "",
                "### Weaknesses",
                markdown_list(analysis["analysis"]["weaknesses"]),
                "",
                "### Recommended Actions",
                markdown_list(analysis["analysis"]["recommended_actions"]),
                "",
                f"### Style Samples: {len(style['analysis']['style_samples'])}",
                markdown_list(
                    f"{item['file']}:{item['lines']} - {item['reason']}"
                    for item in style["analysis"]["style_samples"][:5]
                ),
                "",
                f"### Anti Patterns: {len(style['analysis']['anti_patterns'])}",
                markdown_list(
                    f"{item['file']}:{item['lines']} - {item['reason']}"
                    for item in style["analysis"]["anti_patterns"][:5]
                ),
                "",
            ]
        )
    return "\n".join(lines).strip() + "\n"


def render_outline_asset(
    project_id: str,
    project: dict[str, Any],
    reviewer_context: dict[str, Any],
    scan: dict[str, Any],
    inventory_analysis: dict[str, Any],
) -> str:
    role = project.get("editorial_role", {})
    strongest_for = role.get("strongest_for", [])
    headings = scan["chapter_or_section_titles"][:40]
    lines = [
        f"# Outline Asset: {project_id}",
        "",
        f"Project type: {project['project_type']}",
        f"Review board: {reviewer_context['role_set_id']}",
        "",
        "## Editorial Role",
        markdown_list(role.get("primary_function", [])),
        "",
        "## Strongest For",
        markdown_list(strongest_for),
        "",
        "## Canonical Entrypoints",
        markdown_list(project["canonical_entrypoints"]),
        "",
        "## Reusable Sections",
        markdown_list(
            f"{item['file']}:{item.get('line_hint', 'line_hint_missing')} - {item['reason']}"
            for item in inventory_analysis["reusable_sections"]
        ),
        "",
        "## Detected Heading Skeleton",
        markdown_list(f"[{item['kind']}] {item['title']} ({item['file']}:{item['line']})" for item in headings),
        "",
    ]
    return "\n".join(lines)


def render_notation_asset(
    project_id: str,
    project: dict[str, Any],
    scan: dict[str, Any],
    inventory_analysis: dict[str, Any],
) -> str:
    role = project.get("editorial_role", {})
    theorem_envs = scan["theorem_environment_sources"][:20]
    local_macros = scan["local_macro_sources"][:30]
    lines = [
        f"# Notation Asset: {project_id}",
        "",
        f"Project type: {project['project_type']}",
        "",
        "## Role Reminder",
        markdown_list(role.get("primary_function", [])),
        "",
        "## Notation Issues",
        markdown_list(inventory_analysis["notation_issues"]),
        "",
        "## Local Macros",
        markdown_list(
            f"`\\{item['name']}` - {item['file']}:{item['line']}"
            for item in local_macros
        ),
        "",
        "## Theorem Environments",
        markdown_list(
            f"{item['env']} - {item['file']}:{item['line']}"
            for item in theorem_envs
        ),
        "",
    ]
    return "\n".join(lines)


def render_style_asset(
    project_id: str,
    project: dict[str, Any],
    reviewer_context: dict[str, Any],
    style_analysis: dict[str, Any],
    *,
    kind: str,
) -> str:
    role = project.get("editorial_role", {})
    title = "Style Samples" if kind == "style_samples" else "Anti Patterns"
    items = style_analysis[kind]
    lines = [
        f"# {title}: {project_id}",
        "",
        f"Project type: {project['project_type']}",
        f"Review board: {reviewer_context['role_set_id']}",
        "",
        "## Editorial Role",
        markdown_list(role.get("primary_function", [])),
        "",
        "## Extraction Bias",
        markdown_list(role.get("extraction_bias", {}).get("prefer" if kind == "style_samples" else "avoid_by_default", [])),
        "",
    ]
    if not items:
        lines.extend(["- No items extracted.", ""])
        return "\n".join(lines)

    lines.append("## Items")
    lines.append("")
    for index, item in enumerate(items, start=1):
        lines.extend(
            [
                f"### {index}. {item['file']}:{item['lines']}",
                f"- Reason: {item['reason']}",
                f"- Excerpt preview: {item['excerpt_preview']}",
                "",
            ]
        )
    return "\n".join(lines)


def main() -> int:
    registry = load_yaml(repo_path("configs", "source_registry.yaml"))
    reviewer_config = load_yaml(repo_path("configs", "reviewer_roles.yaml"))
    template_macros = set(load_template_macros())
    inventory_prompt = read_prompt("inventory_analyst")
    style_prompt = read_prompt("style_extractor")
    client = MockModelClient()

    inventory_results: dict[str, Any] = {}
    style_results: dict[str, Any] = {}

    for project_id in registry["project_order"]:
        project = registry["projects"][project_id]
        scan = build_project_scan(project_id, project, template_macros)
        role_set_id = "phase1_course_driven_inventory" if project["project_type"] == "course_driven" else "phase1_inventory_core"
        reviewer_context = build_reviewer_context(
            reviewer_config,
            role_set_id,
            project_type=project["project_type"],
            project_id=project_id,
        )
        inventory_payload = {
            **scan,
            "reviewer_context": reviewer_context,
            "review_standard": reviewer_context["review_standard"],
            "role_set_id": reviewer_context["role_set_id"],
            "active_roles": reviewer_context["active_roles"],
            "project_override_notes": reviewer_context["project_override_notes"],
        }
        inventory_analysis = client.analyze("inventory_analyst", inventory_prompt, inventory_payload)
        style_payload = {
            "project_id": project_id,
            "project_type": project["project_type"],
            "style_representativeness": project["style_representativeness"],
            "editorial_role": project.get("editorial_role", {}),
            "fragments": scan["fragments"],
            "reviewer_context": reviewer_context,
            "review_standard": reviewer_context["review_standard"],
            "role_set_id": reviewer_context["role_set_id"],
            "active_roles": reviewer_context["active_roles"],
        }
        style_analysis = client.analyze("style_extractor", style_prompt, style_payload)
        inventory_results[project_id] = {
            "reviewer_context": reviewer_context,
            "analysis": inventory_analysis,
        }
        style_results[project_id] = {
            "reviewer_context": reviewer_context,
            "analysis": style_analysis,
        }

        write_json(repo_path("outputs", "inventory", f"{project_id}.json"), inventory_results[project_id])
        write_json(repo_path("outputs", "style_extraction", f"{project_id}.json"), style_results[project_id])
        write_text(
            repo_path("extracted_assets", "outlines", f"{project_id}.md"),
            render_outline_asset(project_id, project, reviewer_context, scan, inventory_analysis),
        )
        write_text(
            repo_path("extracted_assets", "notation", f"{project_id}.md"),
            render_notation_asset(project_id, project, scan, inventory_analysis),
        )
        write_text(
            repo_path("extracted_assets", "style_samples", f"{project_id}.md"),
            render_style_asset(
                project_id,
                project,
                reviewer_context,
                style_analysis,
                kind="style_samples",
            ),
        )
        write_text(
            repo_path("extracted_assets", "anti_patterns", f"{project_id}.md"),
            render_style_asset(
                project_id,
                project,
                reviewer_context,
                style_analysis,
                kind="anti_patterns",
            ),
        )

    report = render_report(inventory_results, style_results)
    write_text(repo_path("reports", "inventory_pipeline_report.md"), report)
    write_json(
        repo_path("outputs", "inventory", "summary.json"),
        {
            "inventory": inventory_results,
            "style_extraction": style_results,
        },
    )
    return 0


def load_template_macros() -> list[str]:
    template_text = read_text(repo_path("templates", "macros.tex"))
    return sorted(extract_macro_definitions(template_text))


if __name__ == "__main__":
    raise SystemExit(main())
