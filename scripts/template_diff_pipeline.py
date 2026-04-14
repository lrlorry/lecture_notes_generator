#!/usr/bin/env python3
from __future__ import annotations

import sys
from collections import defaultdict
from pathlib import Path
from typing import Any

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from mock_model_client import MockModelClient
from pipeline_common import (
    build_reviewer_context,
    extract_documentclass,
    extract_macro_definitions,
    extract_macro_names,
    extract_packages,
    extract_theorem_environments,
    load_yaml,
    markdown_list,
    read_text,
    rel_path,
    repo_path,
    reviewer_role_lines,
    resolve_local_style_files,
    split_preamble,
    write_json,
    write_text,
)


def read_prompt(name: str) -> str:
    return read_text(repo_path("prompts", f"{name}.txt"))


def inspect_project_template(project: dict[str, Any]) -> dict[str, Any]:
    documentclasses: set[str] = set()
    packages: set[str] = set()
    theorem_envs: set[str] = set()
    theorem_numbering: set[str] = set()
    macro_definitions: dict[str, str] = {}
    local_style_files: set[str] = set()
    chapter_inputs: set[str] = set()
    entrypoint_records: list[dict[str, Any]] = []

    for entry in project["canonical_entrypoints"]:
        entrypoint = repo_path(entry)
        if not entrypoint.exists():
            continue
        entry_text = read_text(entrypoint)
        preamble = split_preamble(entry_text)
        documentclass = extract_documentclass(entry_text)
        if documentclass:
            documentclasses.add(documentclass)
        packages.update(extract_packages(preamble))
        macro_definitions.update(extract_macro_definitions(preamble))
        theorem_envs.update(item["env"] for item in extract_theorem_environments(preamble))
        theorem_numbering.update(extract_theorem_numbering(preamble))
        style_files = resolve_local_style_files(entrypoint)
        for style_file in style_files:
            local_style_files.add(rel_path(style_file))
            style_text = read_text(style_file)
            packages.update(extract_packages(style_text))
            macro_definitions.update(extract_macro_definitions(style_text))
            theorem_envs.update(item["env"] for item in extract_theorem_environments(style_text))
            theorem_numbering.update(extract_theorem_numbering(style_text))

        entrypoint_records.append(
            {
                "path": entry,
                "documentclass": documentclass,
            }
        )
        chapter_inputs.update(extract_body_inputs(entry_text))

    return {
        "project_type": project["project_type"],
        "entrypoints": entrypoint_records,
        "documentclasses": sorted(documentclasses),
        "packages": sorted(packages),
        "macro_definitions": macro_definitions,
        "theorem_envs": sorted(theorem_envs),
        "theorem_numbering": ", ".join(sorted(theorem_numbering)),
        "local_style_files": sorted(local_style_files),
        "chapter_structure": sorted(chapter_inputs),
    }


def extract_theorem_numbering(text: str) -> set[str]:
    patterns: set[str] = set()
    for line in text.splitlines():
        stripped = line.strip()
        if "numberwithin=" in stripped:
            patterns.add(stripped)
        if "\\newtheorem" in stripped and "[" in stripped:
            patterns.add(stripped)
    return patterns


def extract_body_inputs(text: str) -> list[str]:
    from pipeline_common import extract_input_targets

    body = text.split("\\begin{document}", 1)
    if len(body) == 2:
        return extract_input_targets(body[1])
    return []


def inspect_reference_template() -> dict[str, Any]:
    preamble_text = read_text(repo_path("templates", "preamble.tex"))
    macro_text = read_text(repo_path("templates", "macros.tex"))
    combined_macros = extract_macro_definitions(preamble_text)
    combined_macros.update(extract_macro_definitions(macro_text))
    macro_conflicts: dict[str, list[str]] = defaultdict(list)
    for source_name, text in {
        "templates/preamble.tex": preamble_text,
        "templates/macros.tex": macro_text,
    }.items():
        for macro_name in extract_macro_names(text):
            macro_conflicts[macro_name].append(source_name)

    return {
        "packages": sorted(set(extract_packages(preamble_text))),
        "macros": combined_macros,
        "theorem_envs": sorted(item["env"] for item in extract_theorem_environments(preamble_text)),
        "macro_conflicts": {name: sources for name, sources in macro_conflicts.items() if len(sources) > 1},
    }


def build_macro_conflicts(projects: dict[str, Any], reference: dict[str, Any]) -> dict[str, dict[str, str]]:
    conflicts: dict[str, dict[str, str]] = defaultdict(dict)
    for project_id, info in projects.items():
        for macro_name, definition in info["macro_definitions"].items():
            conflicts[macro_name][project_id] = definition
    for macro_name, definition in reference["macros"].items():
        conflicts[macro_name]["reference_template"] = definition
    for macro_name, sources in reference["macro_conflicts"].items():
        if len(sources) > 1 and macro_name in reference["macros"]:
            conflicts[macro_name]["reference_template_duplicate"] = f"duplicate definition in {', '.join(sources)}"

    return {
        macro_name: definitions
        for macro_name, definitions in conflicts.items()
        if len(set(definitions.values())) > 1
    }


def render_report(result: dict[str, Any]) -> str:
    reviewer_context = result["reviewer_context"]
    lines = [
        "# Template Diff Pipeline Report",
        "",
        f"## Review Board: {reviewer_context['role_set_id']}",
        markdown_list(reviewer_role_lines(reviewer_context)),
        "",
        "## Shared Patterns",
        markdown_list(result["analysis"]["shared_patterns"]),
        "",
        "## Conflicting Macros",
    ]
    if result["analysis"]["conflicting_macros"]:
        for conflict in result["analysis"]["conflicting_macros"]:
            lines.append(f"- `{conflict['macro']}` -> {', '.join(conflict['projects'])}")
    else:
        lines.append("- None")
    lines.extend(
        [
            "",
            "## Theorem Environment Differences",
            markdown_list(result["analysis"]["theorem_environment_differences"]),
            "",
            "## Compile Entry Differences",
            markdown_list(result["analysis"]["compile_entry_differences"]),
            "",
            "## Unification Recommendations",
            markdown_list(result["analysis"]["unification_recommendations"]),
            "",
        ]
    )
    return "\n".join(lines)


def main() -> int:
    registry = load_yaml(repo_path("configs", "source_registry.yaml"))
    reviewer_config = load_yaml(repo_path("configs", "reviewer_roles.yaml"))
    prompt = read_prompt("template_analyst")
    client = MockModelClient()

    projects: dict[str, Any] = {}
    for project_id in registry["project_order"]:
        projects[project_id] = inspect_project_template(registry["projects"][project_id])

    reference = inspect_reference_template()
    reviewer_context = build_reviewer_context(reviewer_config, "phase2_template_unification")
    payload = {
        "projects": projects,
        "template_reference": reference,
        "macro_conflicts": build_macro_conflicts(projects, reference),
        "reviewer_context": reviewer_context,
        "review_standard": reviewer_context["review_standard"],
        "role_set_id": reviewer_context["role_set_id"],
        "active_roles": reviewer_context["active_roles"],
    }

    analysis = client.analyze("template_analyst", prompt, payload)
    result = {
        "reviewer_context": reviewer_context,
        "analysis": analysis,
    }
    write_json(repo_path("outputs", "template_diff", "template_diff.json"), result)
    write_text(repo_path("reports", "template_diff_report.md"), render_report(result))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
