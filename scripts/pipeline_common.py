#!/usr/bin/env python3
from __future__ import annotations

import glob
import json
import re
import subprocess
from collections import Counter
from pathlib import Path
from typing import Any, Iterable


REPO_ROOT = Path(__file__).resolve().parents[1]

TEX_HEADING_RE = re.compile(r"\\(chapter|section|subsection|subsubsection)\*?\{([^}]*)\}")
TEX_INPUT_RE = re.compile(r"\\(?:input|include)\{([^}]+)\}")
TEX_DOCUMENTCLASS_RE = re.compile(r"\\documentclass(?:\[([^\]]*)\])?\{([^}]+)\}")
TEX_PACKAGE_RE = re.compile(r"\\(?:usepackage|RequirePackage)(?:\[([^\]]*)\])?\{([^}]+)\}")
TEX_NEWCOMMAND_RE = re.compile(r"\\(?:newcommand|renewcommand|providecommand)\s*\{\\([A-Za-z@]+)\}")
TEX_DECLARE_OPERATOR_RE = re.compile(r"\\DeclareMathOperator\*?\s*\{\\([A-Za-z@]+)\}")
TEX_DECLARE_THEOREM_RE = re.compile(r"\\declaretheorem(?:\[([^\]]*)\])?\{([^}]+)\}")
TEX_NEWTHEOREM_RE = re.compile(r"\\newtheorem\{([^}]+)\}(?:\[[^\]]+\])?\{([^}]*)\}")
TEX_INCLUDEGRAPHICS_RE = re.compile(r"\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}")
TEX_BEGIN_RE = re.compile(r"\\begin\{([^}]+)\}")

TOKEN_RE = re.compile(r"[A-Za-z][A-Za-z0-9_+-]*|\d+")
WEEK_RE = re.compile(r"(?:week|w|tutorial|tut|lab|a)(\d+)", re.IGNORECASE)

STOPWORDS = {
    "tex",
    "main",
    "chapter",
    "chapters",
    "section",
    "part",
    "volume",
    "week",
    "notes",
    "lecture",
    "project",
    "course",
    "latex",
    "derived",
    "review",
    "compact",
    "detailed",
    "and",
    "the",
    "for",
    "with",
    "from",
    "into",
    "using",
}


def repo_path(*parts: str) -> Path:
    return REPO_ROOT.joinpath(*parts)


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="ignore")


def write_text(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def write_json(path: Path, payload: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def load_yaml(path: Path) -> Any:
    try:
        import yaml  # type: ignore

        with path.open("r", encoding="utf-8") as handle:
            return yaml.safe_load(handle)
    except ModuleNotFoundError:
        command = [
            "ruby",
            "-rjson",
            "-ryaml",
            "-e",
            "puts JSON.generate(YAML.load_file(ARGV[0]))",
            str(path),
        ]
        result = subprocess.run(command, check=True, capture_output=True, text=True)
        return json.loads(result.stdout)


def strip_tex_comments(text: str) -> str:
    stripped_lines: list[str] = []
    for line in text.splitlines():
        current: list[str] = []
        escape = False
        for char in line:
            if char == "%" and not escape:
                break
            current.append(char)
            escape = char == "\\"
        stripped_lines.append("".join(current))
    return "\n".join(stripped_lines)


def split_preamble(text: str) -> str:
    marker = "\\begin{document}"
    return text.split(marker, 1)[0]


def rel_path(path: Path) -> str:
    try:
        return str(path.relative_to(REPO_ROOT))
    except ValueError:
        return str(path)


def tokenize(text: str) -> set[str]:
    tokens = {token.lower() for token in TOKEN_RE.findall(text)}
    return {token for token in tokens if token not in STOPWORDS}


def extract_week_tokens(text: str) -> set[str]:
    return {match.lstrip("0") or "0" for match in WEEK_RE.findall(text)}


def tex_files_under(path: Path) -> list[Path]:
    return sorted(candidate for candidate in path.rglob("*.tex") if candidate.is_file())


def count_nonempty_lines(text: str) -> int:
    return sum(1 for line in text.splitlines() if line.strip())


def extract_headings(text: str) -> list[dict[str, Any]]:
    headings: list[dict[str, Any]] = []
    for line_number, line in enumerate(text.splitlines(), start=1):
        for kind, title in TEX_HEADING_RE.findall(line):
            headings.append({"kind": kind, "title": title.strip(), "line": line_number})
    return headings


def extract_packages(text: str) -> list[str]:
    packages: list[str] = []
    for _, block in TEX_PACKAGE_RE.findall(text):
        packages.extend(part.strip() for part in block.split(",") if part.strip())
    return sorted(set(packages))


def extract_macro_definitions(text: str) -> dict[str, str]:
    definitions: dict[str, str] = {}
    for line in strip_tex_comments(text).splitlines():
        stripped = line.strip()
        if not stripped:
            continue
        newcommand_match = TEX_NEWCOMMAND_RE.search(stripped)
        if newcommand_match:
            definitions[newcommand_match.group(1)] = stripped
            continue
        operator_match = TEX_DECLARE_OPERATOR_RE.search(stripped)
        if operator_match:
            definitions[operator_match.group(1)] = stripped
    return definitions


def extract_macro_definition_sources(text: str) -> list[dict[str, Any]]:
    sources: list[dict[str, Any]] = []
    for line_number, line in enumerate(strip_tex_comments(text).splitlines(), start=1):
        stripped = line.strip()
        if not stripped:
            continue
        newcommand_match = TEX_NEWCOMMAND_RE.search(stripped)
        if newcommand_match:
            sources.append(
                {
                    "name": newcommand_match.group(1),
                    "definition": stripped,
                    "line": line_number,
                }
            )
            continue
        operator_match = TEX_DECLARE_OPERATOR_RE.search(stripped)
        if operator_match:
            sources.append(
                {
                    "name": operator_match.group(1),
                    "definition": stripped,
                    "line": line_number,
                }
            )
    return sources


def extract_macro_names(text: str) -> list[str]:
    names: list[str] = []
    for line in strip_tex_comments(text).splitlines():
        stripped = line.strip()
        if not stripped:
            continue
        newcommand_match = TEX_NEWCOMMAND_RE.search(stripped)
        if newcommand_match:
            names.append(newcommand_match.group(1))
            continue
        operator_match = TEX_DECLARE_OPERATOR_RE.search(stripped)
        if operator_match:
            names.append(operator_match.group(1))
    return names


def extract_theorem_environments(text: str) -> list[dict[str, str]]:
    environments: list[dict[str, str]] = []
    for options, env_name in TEX_DECLARE_THEOREM_RE.findall(text):
        environments.append(
            {
                "env": env_name.strip(),
                "definition": f"declaretheorem[{options}]{{{env_name}}}".strip(),
            }
        )
    for env_name, title in TEX_NEWTHEOREM_RE.findall(text):
        environments.append(
            {
                "env": env_name.strip(),
                "definition": f"newtheorem{{{env_name}}}{{{title}}}".strip(),
            }
        )
    return environments


def extract_theorem_environment_sources(text: str) -> list[dict[str, Any]]:
    environments: list[dict[str, Any]] = []
    for line_number, line in enumerate(strip_tex_comments(text).splitlines(), start=1):
        stripped = line.strip()
        if not stripped:
            continue
        for options, env_name in TEX_DECLARE_THEOREM_RE.findall(stripped):
            environments.append(
                {
                    "env": env_name.strip(),
                    "definition": f"declaretheorem[{options}]{{{env_name}}}".strip(),
                    "line": line_number,
                }
            )
        for env_name, title in TEX_NEWTHEOREM_RE.findall(stripped):
            environments.append(
                {
                    "env": env_name.strip(),
                    "definition": f"newtheorem{{{env_name}}}{{{title}}}".strip(),
                    "line": line_number,
                }
            )
    return environments


def extract_documentclass(text: str) -> str | None:
    match = TEX_DOCUMENTCLASS_RE.search(text)
    if not match:
        return None
    options, class_name = match.groups()
    if options:
        return f"{class_name}[{options}]"
    return class_name


def extract_input_targets(text: str) -> list[str]:
    return [target.strip() for target in TEX_INPUT_RE.findall(text)]


def resolve_local_reference(base_file: Path, target: str) -> Path | None:
    candidate = base_file.parent / target
    if candidate.exists():
        return candidate
    if not candidate.suffix:
        tex_candidate = candidate.with_suffix(".tex")
        if tex_candidate.exists():
            return tex_candidate
        sty_candidate = candidate.with_suffix(".sty")
        if sty_candidate.exists():
            return sty_candidate
    return None


def resolve_local_style_files(entrypoint: Path) -> list[Path]:
    preamble = split_preamble(read_text(entrypoint))
    discovered: list[Path] = []
    pending: list[Path] = []

    for target in extract_input_targets(preamble):
        resolved = resolve_local_reference(entrypoint, target)
        if resolved is not None:
            pending.append(resolved)

    for _, block in TEX_PACKAGE_RE.findall(preamble):
        for package in (part.strip() for part in block.split(",") if part.strip()):
            if "/" not in package and package not in {"sml_style"}:
                continue
            resolved = resolve_local_reference(entrypoint, package)
            if resolved is not None:
                pending.append(resolved)

    seen: set[Path] = set()
    while pending:
        current = pending.pop()
        if current in seen or not current.exists():
            continue
        seen.add(current)
        discovered.append(current)
        text = read_text(current)
        for target in extract_input_targets(text):
            resolved = resolve_local_reference(current, target)
            if resolved is not None:
                pending.append(resolved)
        for _, block in TEX_PACKAGE_RE.findall(text):
            for package in (part.strip() for part in block.split(",") if part.strip()):
                if "/" not in package:
                    continue
                resolved = resolve_local_reference(current, package)
                if resolved is not None:
                    pending.append(resolved)
    return sorted(discovered)


def summarize_tex_file(path: Path) -> dict[str, Any]:
    raw_text = read_text(path)
    text = strip_tex_comments(raw_text)
    headings = extract_headings(text)
    begin_envs = TEX_BEGIN_RE.findall(text)
    env_counter = Counter(begin_envs)
    figures = TEX_INCLUDEGRAPHICS_RE.findall(text)
    return {
        "path": rel_path(path),
        "line_count": len(raw_text.splitlines()),
        "nonempty_line_count": count_nonempty_lines(raw_text),
        "headings": headings,
        "section_count": sum(1 for item in headings if item["kind"] == "section"),
        "subsection_count": sum(1 for item in headings if item["kind"] == "subsection"),
        "chapter_count": sum(1 for item in headings if item["kind"] == "chapter"),
        "equation_like_count": sum(env_counter.get(name, 0) for name in ("equation", "align", "align*", "gather")),
        "theorem_like_count": sum(
            env_counter.get(name, 0)
            for name in ("definition", "theorem", "lemma", "proposition", "remark", "example", "proof")
        ),
        "example_like_count": sum(env_counter.get(name, 0) for name in ("example", "remark", "casebox")),
        "includegraphics_count": len(figures),
        "figure_paths": figures,
        "macro_definitions": extract_macro_definitions(text),
        "macro_definition_sources": extract_macro_definition_sources(text),
        "theorem_environments": extract_theorem_environments(text),
        "theorem_environment_sources": extract_theorem_environment_sources(text),
        "documentclass": extract_documentclass(text),
        "packages": extract_packages(text),
        "inputs": extract_input_targets(text),
        "weeks": sorted(extract_week_tokens(" ".join(figures) + " " + path.name)),
    }


def aggregate_tex_summaries(file_summaries: Iterable[dict[str, Any]]) -> dict[str, Any]:
    summaries = list(file_summaries)
    return {
        "tex_file_count": len(summaries),
        "line_count": sum(item["line_count"] for item in summaries),
        "nonempty_line_count": sum(item["nonempty_line_count"] for item in summaries),
        "chapter_count": sum(item["chapter_count"] for item in summaries),
        "section_count": sum(item["section_count"] for item in summaries),
        "subsection_count": sum(item["subsection_count"] for item in summaries),
        "equation_like_count": sum(item["equation_like_count"] for item in summaries),
        "theorem_like_count": sum(item["theorem_like_count"] for item in summaries),
        "example_like_count": sum(item["example_like_count"] for item in summaries),
        "includegraphics_count": sum(item["includegraphics_count"] for item in summaries),
    }


def select_text_fragments(path: Path, max_fragments: int = 3) -> list[dict[str, Any]]:
    raw_text = read_text(path)
    if "\\begin{document}" in raw_text:
        raw_text = raw_text.split("\\begin{document}", 1)[1]
    lines = raw_text.splitlines()
    fragments: list[dict[str, Any]] = []
    block: list[str] = []
    start_line = 1

    def flush(end_line: int) -> None:
        nonlocal block, start_line
        if not block:
            return
        text = "\n".join(block).strip()
        clean = strip_tex_comments(text).strip()
        if len(clean) < 180:
            block = []
            return
        if any(marker in clean for marker in ("\\begin{longtable}", "\\begin{tabular}", "\\begin{tabularx}")):
            block = []
            return
        line_count = len(block)
        command_lines = sum(1 for item in block if item.strip().startswith("\\"))
        if line_count and command_lines / line_count > 0.75:
            block = []
            return
        score = len(clean)
        if any(marker in clean.lower() for marker in ("therefore", "because", "rather than", "goal", "motivation")):
            score += 120
        if any(marker in clean for marker in ("因此", "目标", "本章", "本卷", "换句话说", "直觉", "例子")):
            score += 120
        if any(marker in clean for marker in ("\\begin{definition}", "\\begin{theorem}", "\\begin{example}", "\\begin{remark}")):
            score += 160
        fragments.append(
            {
                "file": rel_path(path),
                "line_start": start_line,
                "line_end": end_line,
                "text": clean,
                "score": score,
            }
        )
        block = []

    for index, line in enumerate(lines, start=1):
        if line.strip():
            if not block:
                start_line = index
            block.append(line)
        else:
            flush(index - 1)
    flush(len(lines))
    fragments.sort(key=lambda item: item["score"], reverse=True)
    return fragments[:max_fragments]


def external_files_from_pattern(pattern: str | None) -> list[Path]:
    if not pattern:
        return []
    matches = [Path(item) for item in glob.glob(pattern)]
    discovered: list[Path] = []
    for match in matches:
        if match.is_dir():
            discovered.extend(path for path in match.rglob("*") if path.is_file())
        elif match.is_file():
            discovered.append(match)
    return sorted(set(discovered))


def repo_files_in_directory(path: Path) -> list[Path]:
    if not path.exists():
        return []
    return sorted(candidate for candidate in path.rglob("*") if candidate.is_file())


def short_excerpt(text: str, length: int = 160) -> str:
    compact = re.sub(r"\s+", " ", text).strip()
    if len(compact) <= length:
        return compact
    return compact[: length - 3] + "..."


def markdown_list(items: Iterable[str]) -> str:
    values = list(items)
    if not values:
        return "- None"
    return "\n".join(f"- {item}" for item in values)


def build_token_overlap_score(left: str, right: str) -> int:
    left_tokens = tokenize(left)
    right_tokens = tokenize(right)
    score = len(left_tokens & right_tokens)
    left_weeks = extract_week_tokens(left)
    right_weeks = extract_week_tokens(right)
    if left_weeks and right_weeks and left_weeks & right_weeks:
        score += 2
    return score


def build_reviewer_context(
    reviewer_config: dict[str, Any],
    role_set_id: str,
    *,
    project_type: str | None = None,
    project_id: str | None = None,
) -> dict[str, Any]:
    board = reviewer_config["review_board"]
    role_set = reviewer_config["role_sets"][role_set_id]
    active_role_ids: list[str] = list(role_set["roles"])
    applied_override_notes: list[str] = []

    if project_type and project_type in reviewer_config.get("project_overrides", {}):
        override = reviewer_config["project_overrides"][project_type]
        for role_id in override.get("must_include_roles", []):
            if role_id not in active_role_ids:
                active_role_ids.append(role_id)
        for role_id in override.get("recommended_extra_roles", []):
            if role_id not in active_role_ids:
                active_role_ids.append(role_id)
        if override.get("notes"):
            applied_override_notes.append(override["notes"])

    if project_id and project_id in reviewer_config.get("project_overrides", {}):
        override = reviewer_config["project_overrides"][project_id]
        for role_id in override.get("must_include_roles", []):
            if role_id not in active_role_ids:
                active_role_ids.append(role_id)
        for role_id in override.get("recommended_extra_roles", []):
            if role_id not in active_role_ids:
                active_role_ids.append(role_id)
        if override.get("notes"):
            applied_override_notes.append(override["notes"])

    active_roles = {
        role_id: {
            "label": board[role_id]["label"],
            "focus": board[role_id]["focus"],
            "severity_default": board[role_id]["severity_default"],
        }
        for role_id in active_role_ids
        if role_id in board
    }

    return {
        "role_set_id": role_set_id,
        "role_set_description": role_set.get("description"),
        "review_standard": reviewer_config["review_standard"],
        "active_role_ids": active_role_ids,
        "active_roles": active_roles,
        "project_override_notes": applied_override_notes,
    }


def reviewer_role_lines(reviewer_context: dict[str, Any]) -> list[str]:
    lines: list[str] = []
    for role_id in reviewer_context.get("active_role_ids", []):
        role = reviewer_context.get("active_roles", {}).get(role_id)
        if not role:
            continue
        lines.append(f"{role['label']} - {role['focus']}")
    return lines
