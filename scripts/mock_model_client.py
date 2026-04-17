#!/usr/bin/env python3
from __future__ import annotations

from collections import Counter
import re
from typing import Any

from pipeline_common import short_excerpt


class MockModelClient:
    @staticmethod
    def _fragment_length_units(text: str) -> int:
        latin_like = re.findall(r"[A-Za-z0-9_./:-]+", text)
        cjk_chars = re.findall(r"[\u4e00-\u9fff]", text)
        return len(latin_like) + max(1, len(cjk_chars) // 2)

    def analyze(self, prompt_name: str, prompt_text: str, payload: dict[str, Any]) -> dict[str, Any]:
        if prompt_name == "inventory_analyst":
            return self._inventory_analysis(payload)
        if prompt_name == "template_analyst":
            return self._template_analysis(payload)
        if prompt_name == "style_extractor":
            return self._style_extraction(payload)
        if prompt_name == "course_sync_analyst":
            return self._course_sync_analysis(payload)
        if prompt_name == "phase3_role_reviewer":
            return self._phase3_role_review(payload)
        if prompt_name == "review_triage_analyst":
            return self._review_triage(payload)
        if prompt_name == "rewrite_backlog_analyst":
            return self._rewrite_backlog(payload)
        if prompt_name == "pilot_rewrite_selector":
            return self._pilot_rewrite_selection(payload)
        raise ValueError(f"Unsupported prompt: {prompt_name}")

    def _inventory_analysis(self, payload: dict[str, Any]) -> dict[str, Any]:
        project = payload["project"]
        metrics = payload["aggregate_tex_metrics"]
        project_id = payload["project_id"]
        active_role_ids = payload.get("reviewer_context", {}).get("active_role_ids", [])

        strengths: list[str] = []
        weaknesses: list[str] = []
        reusable_sections: list[dict[str, str]] = []
        reusable_derivations: list[dict[str, str]] = []
        reusable_examples: list[dict[str, str]] = []
        notation_issues: list[str] = []
        recommended_actions: list[str] = []

        if metrics["tex_file_count"] >= 10:
            strengths.append(f"Substantial manuscript surface already exists ({metrics['tex_file_count']} tex files).")
        if metrics["theorem_like_count"] >= 8:
            strengths.append("The project already contains strong theorem/definition scaffolding.")
        if metrics["includegraphics_count"] >= 5:
            strengths.append("Figures and visual anchors are already integrated into the manuscript.")
        if payload.get("notation_map_present"):
            strengths.append("A project-local notation map already exists, which lowers cross-chapter symbol drift risk.")
        if project["project_type"] == "course_driven":
            strengths.append("Course-shaped progression makes this project a reliable knowledge and structure source.")
        if project["reusable_as_house_style_source"] == "candidate":
            strengths.append("Metadata already marks the project as a plausible house-style candidate.")

        if project["project_type"] == "course_driven" and not project["current_state"].get("raw_sources_imported", False):
            weaknesses.append("Upstream raw_sources are not imported yet, so provenance and sync coverage remain weak.")
            recommended_actions.append("Import raw course materials into raw_sources before deeper content extraction.")
        if payload.get("entrypoint_stub"):
            weaknesses.append("The top-level entrypoint is a stub, so automated analysis must target alternate canonical files.")
            recommended_actions.append("Keep canonical entrypoints explicit and avoid treating the stub main file as authoritative.")
        if metrics["example_like_count"] == 0:
            weaknesses.append("Explicit example-style environments are sparse, which reduces reusable teaching assets.")
            recommended_actions.append("Mark example-rich chapters manually during phase-one extraction.")
        if payload["template_macro_collisions"] and not payload.get("notation_map_present"):
            notation_issues.append(
                "Template macro overlaps detected: "
                + ", ".join(sorted(payload["template_macro_collisions"])[:8])
            )
            recommended_actions.append("Build a notation map before template unification.")
        if payload["local_macro_count"] >= 12 and not payload.get("notation_map_present"):
            notation_issues.append("Project defines many local macros, increasing notation ownership ambiguity.")
        if "theorem_referee" in active_role_ids and metrics["theorem_like_count"] < 6:
            weaknesses.append("Formal theorem/definition density is light for a board that includes theorem-level scrutiny.")
            recommended_actions.append("Flag which sections are intended to carry theorem-proof rigor and which are expository only.")
        if "pedagogy_reviewer" in active_role_ids and metrics["example_like_count"] < 2:
            weaknesses.append("Pedagogical scaffolding is thin relative to the desired top-tier teaching bar.")
            recommended_actions.append("Prioritize extraction of motivation-first and example-rich passages for later pedagogy review.")
        if "production_editor" in active_role_ids and not payload["style_source_files"] and payload["local_macro_count"] > 8:
            recommended_actions.append("Isolate project-local style logic into explicit shared files before template unification.")

        for candidate in payload["section_candidates"][:5]:
            reusable_sections.append(
                {
                    "file": candidate["path"],
                    "line_hint": candidate.get("line_hint", "line_hint_missing"),
                    "reason": candidate["reason"],
                }
            )

        for candidate in payload["derivation_candidates"][:5]:
            reusable_derivations.append(
                {
                    "file": candidate["path"],
                    "line_hint": candidate.get("line_hint", "line_hint_missing"),
                    "reason": candidate["reason"],
                }
            )

        for candidate in payload["example_candidates"][:5]:
            reusable_examples.append(
                {
                    "file": candidate["path"],
                    "line_hint": candidate.get("line_hint", "line_hint_missing"),
                    "reason": candidate["reason"],
                }
            )

        if not reusable_derivations:
            recommended_actions.append("Tag derivation-heavy sections explicitly so they do not get lost in later refactors.")
        if not reusable_examples:
            recommended_actions.append("Extract example candidates manually because file-level heuristics found few obvious example blocks.")

        template_level = "medium"
        if project["style_representativeness"] == "high" and metrics["tex_file_count"] >= 10:
            template_level = "high"
        if project["project_type"] == "course_driven":
            template_level = "low"

        template_like_writing = {
            "level": template_level,
            "reason": self._template_like_reason(project, template_level),
        }

        ann_or_system_linkage_quality = self._ann_linkage(payload)
        if "systems_bridge_reviewer" in active_role_ids and ann_or_system_linkage_quality["level"] in {"medium", "not_applicable"}:
            recommended_actions.append("Audit whether theory-to-systems bridges are explicit enough for later reuse in ANN or engineering notes.")

        if not weaknesses:
            recommended_actions.append("Proceed to structured extraction of outlines, notation, and style samples.")
        return {
            "strengths": strengths,
            "weaknesses": weaknesses,
            "reusable_sections": reusable_sections,
            "reusable_derivations": reusable_derivations,
            "reusable_examples": reusable_examples,
            "notation_issues": notation_issues,
            "template_like_writing": template_like_writing,
            "ann_or_system_linkage_quality": ann_or_system_linkage_quality,
            "recommended_actions": list(dict.fromkeys(recommended_actions)),
        }

    def _template_analysis(self, payload: dict[str, Any]) -> dict[str, Any]:
        active_role_ids = payload.get("reviewer_context", {}).get("active_role_ids", [])
        shared_patterns: list[str] = []
        conflicting_macros: list[dict[str, Any]] = []
        theorem_environment_differences: list[str] = []
        compile_entry_differences: list[str] = []
        unification_recommendations: list[str] = []

        package_counter = Counter()
        for project_info in payload["projects"].values():
            package_counter.update(project_info["packages"])
        common_packages = [name for name, count in package_counter.items() if count >= 3]
        if common_packages:
            shared_patterns.append(
                "Common package backbone across multiple projects: " + ", ".join(sorted(common_packages)[:12]) + "."
            )

        for project_id, info in payload["projects"].items():
            if info["local_style_files"]:
                shared_patterns.append(
                    f"{project_id} already centralizes part of its local style in shared files: "
                    + ", ".join(info["local_style_files"])
                    + "."
                )

        for macro_name, definitions in payload["macro_conflicts"].items():
            if len(definitions) < 2:
                continue
            conflicting_macros.append(
                {
                    "macro": macro_name,
                    "projects": sorted(definitions.keys()),
                    "definitions": definitions,
                }
            )

        for project_id, info in payload["projects"].items():
            theorem_environment_differences.append(
                f"{project_id}: environments={', '.join(info['theorem_envs']) or 'none'}, numbering={info['theorem_numbering'] or 'unknown'}."
            )
            compile_entry_differences.append(
                f"{project_id}: entrypoints={len(info['entrypoints'])}, documentclasses={', '.join(info['documentclasses']) or 'unknown'}, shared_style_files={len(info['local_style_files'])}."
            )

        if conflicting_macros:
            unification_recommendations.append("Centralize core math macros first and resolve semantic collisions before broader preamble unification.")
        else:
            unification_recommendations.append("Start unification from shared package layout because macro conflicts are currently limited.")
        if "style_guardian" in active_role_ids:
            unification_recommendations.append("Separate transferable house-style primitives from project-specific rhetorical box vocabularies.")
        if "production_editor" in active_role_ids:
            unification_recommendations.append("Prefer shared preamble fragments plus local extensions over monolithic project main files.")

        if any("ctexbook" in value for project in payload["projects"].values() for value in project["documentclasses"]):
            unification_recommendations.append("Preserve both article-like and book-like entrypoints; unify shared preamble fragments instead of forcing one documentclass.")
        if payload["template_reference"].get("macro_conflicts"):
            unification_recommendations.append("Fix conflicts inside the repo reference template itself before asking projects to conform.")
        if any(project["project_type"] == "course_driven" for project in payload["projects"].values()):
            unification_recommendations.append("Keep course-driven projects on a lighter-touch path: align macros and theorem names, but do not erase course-specific structure.")

        return {
            "shared_patterns": list(dict.fromkeys(shared_patterns)),
            "conflicting_macros": conflicting_macros,
            "theorem_environment_differences": theorem_environment_differences,
            "compile_entry_differences": compile_entry_differences,
            "unification_recommendations": list(dict.fromkeys(unification_recommendations)),
        }

    def _style_extraction(self, payload: dict[str, Any]) -> dict[str, Any]:
        active_role_ids = payload.get("reviewer_context", {}).get("active_role_ids", [])
        editorial_role = payload.get("editorial_role", {})
        extraction_bias = editorial_role.get("extraction_bias", {})
        avoid_by_default = set(extraction_bias.get("avoid_by_default", []))
        prefer_bias = set(extraction_bias.get("prefer", []))
        style_samples: list[dict[str, Any]] = []
        anti_patterns: list[dict[str, Any]] = []

        for fragment in payload["fragments"]:
            text = fragment["text"]
            lowered = text.lower()
            path_lower = fragment["file"].lower()
            length_units = self._fragment_length_units(text)
            reasons: list[str] = []
            anti_reasons: list[str] = []

            if any(marker in text for marker in ("TODO", "待填写", "迁移后", "placeholder", "[项目标题]", "[章节引言]")):
                anti_reasons.append("Contains obvious placeholder or workflow text rather than reusable prose.")
            if any(marker in text for marker in ("教授会怎么出题", "考前", "复盘", "必须记住")):
                anti_reasons.append("Too course-exam-specific to serve as repo-wide house style.")
            if any(marker in lowered for marker in ("the goal", "rather than", "because", "therefore")) or any(
                marker in text for marker in ("目标", "本章", "本卷", "换句话说", "不是", "而是")
            ):
                reasons.append("Shows motivation-first or contrastive framing.")
            if any(marker in text for marker in ("\\begin{definition}", "\\begin{theorem}", "\\begin{example}", "\\begin{proof}")):
                reasons.append("Demonstrates structured mathematical exposition.")
            if any(marker in text for marker in ("检索", "ANN", "RAG", "系统", "retrieval", "serving", "system")):
                reasons.append("Links abstract content back to system or retrieval context.")
            if "compact_edition_core_sections" in prefer_bias and "/tex/" in path_lower and any(
                marker in text for marker in ("\\begin{definition}", "\\begin{theorem}", "\\begin{example}", "\\begin{proof}")
            ):
                reasons.append("Matches the project's preferred compact rigor source for reusable sampling.")
            if (
                "high_signal_theorem_runs" in prefer_bias
                or "high_signal_definition_theorem_example_runs" in prefer_bias
            ) and any(marker in text for marker in ("\\begin{definition}", "\\begin{theorem}", "\\begin{example}", "\\begin{proof}")):
                reasons.append("Aligns with the project's theorem-first extraction bias.")
            if "chapter_openings" in prefer_bias and fragment["line_start"] <= 40:
                reasons.append("Matches the project's preference for chapter-opening or local framing passages.")
            if "volume_level_framing" in prefer_bias and any(marker in text for marker in ("本卷", "This volume", "In this volume")):
                reasons.append("Matches the project's role as a volume-framing source.")
            if "knowledge_map_sections" in prefer_bias and (
                any(marker in lowered for marker in ("overview", "map", "landscape", "stack", "pipeline"))
                or any(marker in text for marker in ("导读", "导航", "地图", "主线"))
            ):
                reasons.append("Matches the project's role as a knowledge-map source.")
            if "introduction_fragments" in prefer_bias and fragment["line_start"] <= 40:
                reasons.append("Fits the project's intended use as an introduction and framing source.")
            if "framing_passages" in prefer_bias and (
                any(marker in lowered for marker in ("goal", "why", "rather than", "instead", "framing"))
                or any(marker in text for marker in ("目标", "为什么", "而不是", "不是", "框架"))
            ):
                reasons.append("Fits the project's framing-oriented editorial role.")
            if (
                "transition_sections" in prefer_bias
                or "transition_and_synthesis_sections" in prefer_bias
            ) and (
                any(marker in lowered for marker in ("therefore", "however", "next", "now", "so that"))
                or any(marker in text for marker in ("因此", "但是", "接下来", "现在", "所以"))
            ):
                reasons.append("Fits the project's transition-oriented editorial role.")
            if "system_explanation_sections" in prefer_bias and any(
                marker in text for marker in ("执行路径", "资源对象", "工程动作", "系统", "观测", "关键路径")
            ):
                reasons.append("Matches the project's reusable systems-explanation role.")
            if "execution_casebooks" in prefer_bias and any(
                marker in lowered for marker in ("casebook", "atlas", "workflow", "diagnosis")
            ):
                reasons.append("Matches the project's execution-casebook role.")
            if "checklist_or_appendix_patterns" in prefer_bias and any(
                marker in text for marker in ("检查清单", "附录", "workflow", "rubric")
            ):
                reasons.append("Matches the project's checklist and appendix pattern role.")

            if "repetitive_detailed_expansion_sections" in avoid_by_default and "detailed_tex" in path_lower:
                anti_reasons.append("Project guidance says detailed expansion sections should not be the default house-style source.")
            if "late_stage_duplicate_exposition" in avoid_by_default and "detailed_tex" in path_lower:
                anti_reasons.append("This project's later expanded material is more repetition-prone than its compact core.")
            if "assuming_current_chapters_are_content_complete" in avoid_by_default and length_units < 90:
                anti_reasons.append("This fragment reads more like scaffold or framing than a content-complete exemplar.")
            if "treating_skeletal_sections_as_finished_style_samples" in avoid_by_default and len(reasons) <= 1:
                anti_reasons.append("Project guidance says not to treat skeletal structure alone as a finished style sample.")
            if "using_prose_strength_as_a_proxy_for_technical_depth" in avoid_by_default and length_units < 110:
                anti_reasons.append("Strong prose alone is not enough here; the fragment is too light to stand in for full technical style.")
            if (
                "highly_domain_specific_profiling_language_for_global_style" in avoid_by_default
                or "highly_domain_specific_profiling_language_when_building_global_style" in avoid_by_default
            ) and any(
                marker in lowered for marker in ("latency", "throughput", "profiling", "benchmark")
            ):
                anti_reasons.append("The fragment is useful for systems knowledge, but too domain-shaped for global style rules.")

            preview = short_excerpt(text)
            record = {
                "file": fragment["file"],
                "lines": f"{fragment['line_start']}-{fragment['line_end']}",
                "reason": "; ".join(anti_reasons or reasons or ["Requires manual review."]),
                "excerpt_preview": preview,
            }

            if anti_reasons:
                anti_patterns.append(record)
            elif reasons:
                if "style_guardian" in active_role_ids and len(reasons) < 2:
                    anti_patterns.append(
                        {
                            **record,
                            "reason": "Potentially good prose, but not distinctive enough for strict house-style curation.",
                        }
                    )
                    continue
                style_samples.append(record)
            else:
                anti_patterns.append(
                    {
                        **record,
                        "reason": "Readable content, but the fragment is not distinctive enough to become a house-style sample.",
                    }
                )

        return {
            "style_samples": style_samples,
            "anti_patterns": anti_patterns,
        }

    def _course_sync_analysis(self, payload: dict[str, Any]) -> dict[str, Any]:
        active_role_ids = payload.get("reviewer_context", {}).get("active_role_ids", [])
        risk_buckets: dict[str, list[str]] = {}
        mapped_upstream_materials: list[dict[str, Any]] = []
        likely_missing_materials: list[dict[str, Any]] = []
        chapters_requiring_sync_review: list[dict[str, Any]] = []
        update_risk_points: list[str] = []
        recommended_actions: list[str] = []

        for material_type, status in payload["materials"].items():
            mapped_upstream_materials.append(
                {
                    "material_type": material_type,
                    "repo_imported_count": status["repo_imported_count"],
                    "external_available_count": status["external_available_count"],
                    "mapped_chapters": status["mapped_chapters"],
                    "mapping_confidence": status["mapping_confidence"],
                }
            )
            if status["external_available_count"] > 0 and status["repo_imported_count"] == 0:
                likely_missing_materials.append(
                    {
                        "material_type": material_type,
                        "reason": "External material appears available but repo raw_sources for this type are still empty.",
                    }
                )
            if status["configured_pattern"] is None:
                likely_missing_materials.append(
                    {
                        "material_type": material_type,
                        "reason": "No machine-local source path is configured yet.",
                    }
                )

        if payload["sync_log_entry_count"] == 0:
            update_risk_points.append("No concrete sync log entries exist yet, so upstream-to-derived change history is missing.")
            recommended_actions.append("Write the first sync_log entry as soon as raw sources are imported.")
            if "provenance_reviewer" in active_role_ids:
                risk_buckets.setdefault("provenance_reviewer", []).append(
                    "Sync history is empty, so downstream readers cannot reconstruct when derived content diverged from upstream."
                )
        if "provenance_reviewer" in active_role_ids:
            recommended_actions.append("Treat SOURCE comments and mapping metadata as required before trusting downstream reuse.")

        if any(item["external_available_count"] > 0 and item["repo_imported_count"] == 0 for item in payload["materials"].values()):
            update_risk_points.append("External course assets exist outside the repo, but the repo copy is incomplete.")
            recommended_actions.append("Import externally available course files into repo raw_sources before trusting coverage.")
            risk_buckets.setdefault("provenance_reviewer", []).append(
                "External assets exist outside the repo, but raw_sources remains incomplete."
            )
            risk_buckets.setdefault("production_editor", []).append(
                "Repo-visible course state is incomplete, so any automation built on raw_sources will produce misleading reports."
            )

        if payload["project_id"] == "dl":
            update_risk_points.append("DL has notebook/code drift risk because derived notes may depend on changing framework behavior.")
            recommended_actions.append("Review notebook-derived code snippets whenever labs or notebooks change.")
            if "systems_bridge_reviewer" in active_role_ids:
                risk_buckets.setdefault("systems_bridge_reviewer", []).append(
                    "Notebook and framework drift can silently break the link between conceptual notes and actual system behavior."
                )
            if "example_designer" in active_role_ids:
                risk_buckets.setdefault("example_designer", []).append(
                    "Code-linked examples may age badly if notebook assumptions are not version-tracked."
                )
        if payload["project_id"] == "sml":
            update_risk_points.append("SML has higher notation drift risk because course symbols may diverge from repo macros.")
            recommended_actions.append("Record symbol mappings whenever course notation differs from repo macros.")
            if "notation_guardian" in active_role_ids:
                risk_buckets.setdefault("notation_guardian", []).append(
                    "Course notation may diverge from repo macros, creating silent inconsistency across derived chapters."
                )

        if "pedagogy_reviewer" in active_role_ids and payload["sync_log_entry_count"] == 0:
            risk_buckets.setdefault("pedagogy_reviewer", []).append(
                "Without sync history, it is hard to know whether the current chapter ordering still matches the latest teaching sequence."
            )
        if "example_designer" in active_role_ids and likely_missing_materials:
            risk_buckets.setdefault("example_designer", []).append(
                "Missing upstream materials make it difficult to verify whether examples and exercises still reflect the current course assets."
            )

        for chapter in payload["derived_chapters"]:
            if chapter["weeks"] or chapter["includegraphics_count"] or not payload["sync_log_entry_count"]:
                chapters_requiring_sync_review.append(
                    {
                        "chapter": chapter["path"],
                        "reason": chapter["sync_reason"],
                    }
                )

        if not likely_missing_materials:
            recommended_actions.append("Continue chapter-to-source mapping at finer granularity using SOURCE comments.")

        return {
            "risk_buckets": risk_buckets,
            "mapped_upstream_materials": mapped_upstream_materials,
            "likely_missing_materials": likely_missing_materials,
            "chapters_requiring_sync_review": chapters_requiring_sync_review[:10],
            "update_risk_points": list(dict.fromkeys(update_risk_points)),
            "recommended_actions": list(dict.fromkeys(recommended_actions)),
        }

    def _template_like_reason(self, project: dict[str, Any], level: str) -> str:
        if level == "high":
            return f"{project['project_name']} already reads like a reusable style source and is metadata-marked as a house-style candidate."
        if level == "low":
            return f"{project['project_name']} is useful as knowledge/structure, but its current voice is too course-shaped for default house-style reuse."
        return f"{project['project_name']} has reusable writing patterns, but they still need selective sampling rather than full-template adoption."

    def _ann_linkage(self, payload: dict[str, Any]) -> dict[str, str]:
        keywords = " ".join(item["path"] for item in payload["section_candidates"]).lower()
        project_id = payload["project_id"]
        if any(marker in keywords for marker in ("ann", "retrieval", "gpu", "serving", "rag", "systems")):
            return {
                "level": "high",
                "reason": "File-level structure already exposes explicit ANN/systems/retrieval linkage.",
            }
        if project_id == "hd-foundations":
            return {
                "level": "medium",
                "reason": "The project includes bridge material to modern ML and retrieval, but the manuscript remains primarily foundational.",
            }
        return {
            "level": "not_applicable",
            "reason": "ANN or systems linkage is not a central evaluation axis for this project.",
        }

    def _phase3_role_review(self, payload: dict[str, Any]) -> dict[str, Any]:
        role_id = payload["reviewer_role_id"]
        project = payload["project"]
        inventory = payload["inventory_analysis"]
        style = payload["style_analysis"]
        scan = payload["project_scan"]
        template_view = payload.get("template_diff_project_view", {})
        course_sync = payload.get("course_sync_analysis")
        findings: list[dict[str, str]] = []
        residual_risks: list[str] = []

        def add_finding(
            severity: str,
            title: str,
            file: str,
            line_hint: str,
            rationale: str,
            recommended_fix: str,
        ) -> None:
            if len(findings) >= 3:
                residual_risks.append(title)
                return
            findings.append(
                {
                    "severity": severity,
                    "title": title,
                    "file": file,
                    "line_hint": line_hint,
                    "rationale": rationale,
                    "recommended_fix": recommended_fix,
                }
            )

        first_entry = project["canonical_entrypoints"][0]
        first_style = first_style_item(style)
        first_anti = first_anti_item(style)
        notation_issue = first_item(inventory.get("notation_issues", []))
        weak_example = not inventory.get("reusable_examples")
        advisory_only = payload.get("advisory_only", False)
        primary_function = set(project.get("editorial_role", {}).get("primary_function", []))
        course_sync_risk_buckets = course_sync.get("risk_buckets", {}) if course_sync else {}
        course_sync_risks_present = bool(
            course_sync
            and (
                course_sync.get("likely_missing_materials")
                or course_sync_risk_buckets.get("provenance_reviewer")
                or any(
                    marker in item.lower()
                    for item in course_sync.get("update_risk_points", [])
                    for marker in ("sync log", "outside the repo", "change history is missing")
                )
            )
        )

        if role_id == "chief_editor":
            if advisory_only and course_sync_risks_present:
                add_finding(
                    "very_high",
                    "Provenance state still gates publication-level judgment",
                    project["project_meta_file"],
                    "metadata",
                    "The project is course-driven and still carries unresolved sync/provenance risk, so stronger editorial judgments would be premature.",
                    "Treat content review as advisory until raw_sources import, SOURCE tracking, and sync logging are in place.",
                )
            if "stub" in " ".join(inventory.get("weaknesses", [])).lower():
                add_finding(
                    "high",
                    "Canonical entrypoint ambiguity",
                    first_entry,
                    "entrypoint",
                    "The project still has entrypoint ambiguity, which weakens global coherence and review reproducibility.",
                    "Make the canonical build path explicit and ensure review scripts target the authoritative manuscript only.",
                )
            if len(style.get("anti_patterns", [])) > len(style.get("style_samples", [])):
                add_finding(
                    "medium",
                    "Transferable style signal is thinner than the manuscript surface suggests",
                    first_anti["file"] if first_anti else first_entry,
                    first_anti["lines"] if first_anti else "style sample scan",
                    "The project has substantial content, but comparatively few fragments currently read as reusable top-tier lecture-note prose.",
                    "Curate stronger canonical passages and reduce locally strong but globally non-transferable exposition patterns.",
                )

        elif role_id == "curriculum_architect":
            if any("Pedagogical scaffolding" in item for item in inventory.get("weaknesses", [])):
                add_finding(
                    "high",
                    "Learning progression needs more visible motivation checkpoints",
                    first_style["file"] if first_style else first_entry,
                    first_style["lines"] if first_style else "chapter flow",
                    "The manuscript carries significant conceptual load, but the current progression does not always expose enough motivation or dependency checkpoints.",
                    "Introduce clearer section-level motivation markers and dependency transitions before dense concept jumps.",
                )
            if course_sync and "pedagogy_reviewer" in course_sync.get("risk_buckets", {}):
                add_finding(
                    "medium",
                    "Current structure may already be drifting from live teaching order",
                    first_entry,
                    "course arc",
                    "The course-driven structure may no longer match the latest teaching sequence, which weakens curricular clarity.",
                    "Review chapter order against the latest upstream release before treating the current sequence as settled.",
                )

        elif role_id == "theorem_referee":
            if scan["aggregate"]["theorem_like_count"] < 6:
                candidate_file = first_item_path(inventory.get("reusable_derivations", []), first_entry)
                severity = "high"
                if "mathematical_rigor_source" not in primary_function and (
                    "systems_knowledge_source" in primary_function
                    or "prose_style_source" in primary_function
                    or "framing_and_transition_reference" in primary_function
                ):
                    severity = "medium"
                add_finding(
                    severity,
                    "Formal scaffolding is light relative to the derivation burden",
                    candidate_file,
                    "derivation sections",
                    "The project asks the reader to trust substantial mathematical movement without enough explicit theorem/proof or lemma-style scaffolding.",
                    "Decide which derivation-heavy sections should become formal theorem/proof units and which should remain expository.",
                )
            if notation_issue:
                add_finding(
                    "high",
                    "Notation pressure may undermine proof readability",
                    project["project_meta_file"],
                    "notation metadata",
                    notation_issue,
                    "Stabilize symbol ownership before deeper theorem-level review so derivations do not silently change meaning across sections.",
                )

        elif role_id == "pedagogy_reviewer":
            if any("Pedagogical scaffolding" in item for item in inventory.get("weaknesses", [])):
                target = first_style or first_anti
                add_finding(
                    "high",
                    "Teachability lags behind content density",
                    target["file"] if target else first_entry,
                    target["lines"] if target else "teaching flow",
                    "The manuscript contains strong material, but the current explanation rhythm leaves too much inferential work to the student.",
                    "Add more motivation-first transitions, local recaps, and explicit 'why this matters' moments before dense sections.",
                )
            if len(style.get("style_samples", [])) <= 3:
                target = first_anti or first_style
                add_finding(
                    "medium",
                    "Too few passages currently model top-tier explanatory rhythm",
                    target["file"] if target else first_entry,
                    target["lines"] if target else "style scan",
                    "The current sample pool suggests that consistently teachable exposition is not yet widespread across the manuscript.",
                    "Promote a few gold-standard explanatory sections and use them as local models during revision.",
                )

        elif role_id == "notation_guardian":
            if notation_issue:
                add_finding(
                    "high",
                    "Notation consistency is not yet stable enough for cross-project inheritance",
                    project["project_meta_file"],
                    "notation issues",
                    notation_issue,
                    "Create a project-local notation map and resolve the highest-impact macro collisions before content-level cleanup.",
                )
            if template_view.get("project_macro_conflicts"):
                add_finding(
                    "medium",
                    "Template-level macro conflicts remain unresolved",
                    "templates/macros.tex",
                    "macro conflict set",
                    "This project still overlaps with repo-wide macro names whose definitions are not yet fully unified.",
                    "Align local macros with the template unification plan so notation review does not stay project-specific forever.",
                )

        elif role_id == "example_designer":
            if weak_example:
                target = first_item_path(inventory.get("reusable_sections", []), first_entry)
                add_finding(
                    "high",
                    "Example inventory is too thin for a flagship learning manuscript",
                    target,
                    "example coverage",
                    "The current scan found little explicit reusable example material, which weakens both pedagogy and later exercise generation.",
                    "Identify chapter-by-chapter example obligations and tag the best existing worked examples before adding new ones.",
                )
            if course_sync and "example_designer" in course_sync.get("risk_buckets", {}):
                add_finding(
                    "medium",
                    "Example fidelity cannot yet be trusted against upstream course assets",
                    project["project_meta_file"],
                    "course sync",
                    first_item(course_sync["risk_buckets"]["example_designer"]),
                    "Validate examples against imported raw sources once the upstream archive is complete.",
                )

        elif role_id == "systems_bridge_reviewer":
            linkage = inventory.get("ann_or_system_linkage_quality", {})
            if linkage.get("level") not in {"high", "not_applicable"}:
                add_finding(
                    "high",
                    "Theory-to-systems bridge is present but not yet convincing",
                    first_item_path(inventory.get("reusable_sections", []), first_entry),
                    "bridge sections",
                    linkage.get("reason", "Systems linkage is not yet strong enough."),
                    "Tighten the mechanism-level bridge from theory to ANN / retrieval / serving decisions.",
                )
            if course_sync and "systems_bridge_reviewer" in course_sync.get("risk_buckets", {}):
                add_finding(
                    "high",
                    "System-facing examples may drift away from actual executable reality",
                    project["project_meta_file"],
                    "course sync",
                    first_item(course_sync["risk_buckets"]["systems_bridge_reviewer"]),
                    "Version-track the notebook and framework assumptions behind system-facing examples.",
                )
            if linkage.get("level") == "not_applicable":
                residual_risks.append("Systems linkage is not the central review axis for this project.")

        elif role_id == "style_guardian":
            if inventory.get("template_like_writing", {}).get("level") == "low":
                add_finding(
                    "medium",
                    "Project should not currently shape repo-wide house style",
                    project["project_meta_file"],
                    "style metadata",
                    inventory["template_like_writing"]["reason"],
                    "Use the manuscript as a knowledge or structure source first, and promote style passages only selectively.",
                )
            if len(style.get("anti_patterns", [])) >= len(style.get("style_samples", [])):
                target = first_anti or first_style
                add_finding(
                    "medium",
                    "House-style sample pool is still too noisy",
                    target["file"] if target else first_entry,
                    target["lines"] if target else "style scan",
                    "Anti-patterns currently compete too closely with style samples, which makes house-style extraction fragile.",
                    "Curate a smaller but cleaner set of gold-standard passages before wider style transfer.",
                )

        elif role_id == "provenance_reviewer":
            if course_sync_risks_present:
                add_finding(
                    "very_high",
                    "Upstream mapping is not yet strong enough for trusted downstream reuse",
                    project["project_meta_file"],
                    "course sync",
                    first_item(course_sync.get("update_risk_points", [])),
                    "Import raw sources, write sync history, and add SOURCE comments before treating this manuscript as a stable derivative asset.",
                )
                if course_sync.get("likely_missing_materials"):
                    first_missing = course_sync["likely_missing_materials"][0]
                    add_finding(
                        "high",
                        "Material classes are still missing from the repo archive",
                        project["project_meta_file"],
                        first_missing["material_type"],
                        first_missing["reason"],
                        "Complete the raw_sources mirror for missing upstream categories so provenance checks become meaningful.",
                    )

        elif role_id == "production_editor":
            if template_view.get("project_macro_conflicts"):
                add_finding(
                    "medium",
                    "Project still sits on unresolved template drift",
                    first_entry,
                    "template surface",
                    "Macro and style divergence from the repo template remain high enough to complicate future unification.",
                    "Separate what must stay project-local from what can be centralized now.",
                )
            if advisory_only and course_sync_risks_present:
                add_finding(
                    "medium",
                    "Build-healthy output is not the same as production-ready provenance",
                    first_entry,
                    "production scope",
                    "The manuscript may compile, but the surrounding source archive is still incomplete enough to weaken production trust.",
                    "Treat source import and sync logging as part of production readiness, not as optional metadata.",
                )
            if not scan["local_style_files"] and scan["aggregate"]["tex_file_count"] > 20:
                add_finding(
                    "low",
                    "Large manuscript lacks explicit local style consolidation",
                    first_entry,
                    "style structure",
                    "A project of this size will be harder to maintain if all presentation logic remains distributed across chapter files.",
                    "Extract stable local style logic into explicit shared preamble/style files where appropriate.",
                )

        if not findings:
            residual_risks.append("No high-confidence role-specific finding was triggered by the current heuristic pass.")

        summary = self._role_summary(role_id, project["project_name"], findings, advisory_only)
        return {
            "reviewer_role_id": role_id,
            "summary": summary,
            "findings": findings,
            "residual_risks": residual_risks,
        }

    def _role_summary(self, role_id: str, project_name: str, findings: list[dict[str, str]], advisory_only: bool) -> str:
        if not findings:
            if advisory_only:
                return f"{role_id} found no strong blocking issue in {project_name}, but this remains an advisory read because provenance state is still evolving."
            return f"{role_id} found no strong blocking issue in {project_name} during this heuristic pass."
        highest = findings[0]["severity"]
        if advisory_only:
            return f"{role_id} sees {project_name} as promising but still advisory-only, with the strongest current concern at severity {highest}."
        return f"{role_id} flags {project_name} with a top finding at severity {highest}."

    def _review_triage(self, payload: dict[str, Any]) -> dict[str, Any]:
        must_fix: list[dict[str, Any]] = []
        should_fix: list[dict[str, Any]] = []
        style_only: list[dict[str, Any]] = []
        advisory_only = payload.get("advisory_only", False)
        project_type = payload["project_type"]
        house_style_level = payload.get("house_style_reuse_level")
        editorial_role = payload.get("editorial_role", {})
        primary_function = editorial_role.get("primary_function", [])
        style_sample_count = payload.get("style_sample_count", 0)
        anti_pattern_count = payload.get("anti_pattern_count", 0)

        for finding in payload["merged_findings"]:
            bucket = triage_bucket(finding, advisory_only=advisory_only, project_type=project_type)
            record = {
                **finding,
                "why_now": triage_why_now(bucket, finding, advisory_only=advisory_only),
            }
            if bucket == "must_fix":
                must_fix.append(record)
            elif bucket == "should_fix":
                should_fix.append(record)
            else:
                style_only.append(record)

        if house_style_level == "candidate" and style_sample_count == 0:
            style_only.append(
                {
                    "severity": "medium",
                    "title": "Do not promote this project as a house-style source yet",
                    "file": payload["project_id"],
                    "line_hint": "style sample inventory",
                    "rationale": "The current extraction pass found no strong transferable style samples.",
                    "recommended_fix": "Use the project for its primary editorial role first and revisit house-style candidacy after content maturation.",
                    "reviewer_role_id": "style_guardian",
                    "why_now": "House-style promotion would be premature until stronger sample passages exist.",
                }
            )

        if "learning_oriented_knowledge_source" in primary_function and style_sample_count == 0:
            style_only.append(
                {
                    "severity": "medium",
                    "title": "Treat current manuscript value as structure-first, not prose-authoritative",
                    "file": payload["project_id"],
                    "line_hint": "editorial role",
                    "rationale": "The project's current strength is chapter map and sequencing rather than content-complete style exemplars.",
                    "recommended_fix": "Keep using the project for structure and knowledge mapping while adding technical payload and worked examples.",
                    "reviewer_role_id": "chief_editor",
                    "why_now": "This prevents later rewrite passes from copying skeletal structure as if it were mature final prose.",
                }
            )

        rewrite_readiness = compute_rewrite_readiness(
            advisory_only=advisory_only,
            must_fix=must_fix,
            should_fix=should_fix,
            style_sample_count=style_sample_count,
            primary_function=primary_function,
        )
        recommended_next_step = recommend_next_step(
            project_type=project_type,
            advisory_only=advisory_only,
            rewrite_readiness=rewrite_readiness,
            primary_function=primary_function,
            must_fix=must_fix,
            should_fix=should_fix,
            style_sample_count=style_sample_count,
        )
        triage_summary = build_triage_summary(
            project_name=payload["project_name"],
            project_type=project_type,
            advisory_only=advisory_only,
            rewrite_readiness=rewrite_readiness,
            primary_function=primary_function,
            must_fix_count=len(must_fix),
            should_fix_count=len(should_fix),
            style_only_count=len(style_only),
            style_sample_count=style_sample_count,
            anti_pattern_count=anti_pattern_count,
        )

        return {
            "must_fix": must_fix,
            "should_fix": should_fix,
            "style_only": style_only,
            "rewrite_readiness": rewrite_readiness,
            "recommended_next_step": recommended_next_step,
            "triage_summary": triage_summary,
        }

    def _rewrite_backlog(self, payload: dict[str, Any]) -> dict[str, Any]:
        triage = payload["triage"]
        inventory = payload["inventory_analysis"]
        style = payload["style_analysis"]
        project_type = payload["project_type"]
        advisory_only = payload.get("advisory_only", False)
        primary_function = payload.get("editorial_role", {}).get("primary_function", [])
        rewrite_readiness = payload["rewrite_readiness"]

        gating_status = backlog_gating_status(
            project_type=project_type,
            advisory_only=advisory_only,
            rewrite_readiness=rewrite_readiness,
            primary_function=primary_function,
        )
        recommended_rewrite_mode = backlog_rewrite_mode(
            gating_status=gating_status,
            primary_function=primary_function,
            advisory_only=advisory_only,
        )

        immediate_backlog = build_backlog_items(
            triage["must_fix"],
            bucket="must_fix",
            max_items=4,
            project_type=project_type,
        )
        should_fix_items = build_backlog_items(
            triage["should_fix"],
            bucket="should_fix",
            max_items=5,
            project_type=project_type,
        )
        if not immediate_backlog:
            immediate_backlog.extend(should_fix_items[:2])
            deferred_backlog = should_fix_items[2:]
        else:
            deferred_backlog = should_fix_items
        deferred_backlog.extend(
            build_backlog_items(
                triage["style_only"],
                bucket="style_only",
                max_items=5,
                project_type=project_type,
            )
        )

        if immediate_backlog and deferred_backlog:
            existing_ids = {item["task_id"] for item in immediate_backlog}
            deferred_backlog = [item for item in deferred_backlog if item["task_id"] not in existing_ids]

        pilot_candidates = build_pilot_candidates(
            inventory=inventory,
            style=style,
            gating_status=gating_status,
            primary_function=primary_function,
            immediate_backlog=immediate_backlog,
        )
        sequencing_notes = build_sequencing_notes(
            gating_status=gating_status,
            primary_function=primary_function,
            immediate_backlog=immediate_backlog,
            deferred_backlog=deferred_backlog,
            pilot_candidates=pilot_candidates,
        )
        backlog_summary = build_backlog_summary(
            project_name=payload["project_name"],
            gating_status=gating_status,
            primary_function=primary_function,
            immediate_count=len(immediate_backlog),
            deferred_count=len(deferred_backlog),
            pilot_count=len(pilot_candidates),
        )

        return {
            "gating_status": gating_status,
            "recommended_rewrite_mode": recommended_rewrite_mode,
            "immediate_backlog": immediate_backlog,
            "deferred_backlog": deferred_backlog,
            "pilot_candidates": pilot_candidates,
            "sequencing_notes": sequencing_notes,
            "backlog_summary": backlog_summary,
        }

    def _pilot_rewrite_selection(self, payload: dict[str, Any]) -> dict[str, Any]:
        backlog = payload["backlog"]
        style = payload["style_analysis"]
        primary_function = payload.get("editorial_role", {}).get("primary_function", [])
        gating_status = backlog["gating_status"]
        immediate = backlog["immediate_backlog"]
        deferred = backlog["deferred_backlog"]
        candidates = backlog["pilot_candidates"]
        style_sample_count = len(style.get("style_samples", []))

        if gating_status == "sync_first":
            return {
                "pilot_status": "blocked",
                "selected_pilot": None,
                "backup_pilots": [],
                "prerequisite_tasks": immediate[:3],
                "first_rewrite_tasks": [],
                "defer_for_now": [
                    "Do not select a chapter-level pilot until sync, SOURCE mapping, and notation cleanup are complete.",
                ],
                "selector_summary": (
                    f"{payload['project_name']} remains blocked for pilot rewrite selection because it is still in sync-first mode."
                ),
            }

        selected = choose_pilot_candidate(candidates, deferred, primary_function)
        backup_pilots = [
            {"file": item["file"], "reason": item["reason"]}
            for item in candidates
            if not selected or item["file"] != selected["file"]
        ][:2]
        prerequisite_tasks = prerequisite_tasks_for_pilot(selected, immediate)
        first_rewrite_tasks = first_rewrite_tasks_for_pilot(selected, primary_function, style_sample_count)
        defer_for_now = defer_items_for_pilot(deferred, style_sample_count, primary_function)
        pilot_status = "ready_after_blockers"
        if selected and selected["pilot_mode"] == "structure_only":
            pilot_status = "structure_only_after_blockers"
        selector_summary = build_selector_summary(
            project_name=payload["project_name"],
            pilot_status=pilot_status,
            selected=selected,
            primary_function=primary_function,
            style_sample_count=style_sample_count,
        )

        return {
            "pilot_status": pilot_status,
            "selected_pilot": selected,
            "backup_pilots": backup_pilots,
            "prerequisite_tasks": prerequisite_tasks,
            "first_rewrite_tasks": first_rewrite_tasks,
            "defer_for_now": defer_for_now,
            "selector_summary": selector_summary,
        }


def first_item(values: list[str]) -> str:
    return values[0] if values else ""


def first_style_item(style: dict[str, Any]) -> dict[str, Any] | None:
    items = style.get("style_samples", [])
    return items[0] if items else None


def first_anti_item(style: dict[str, Any]) -> dict[str, Any] | None:
    items = style.get("anti_patterns", [])
    return items[0] if items else None


def first_item_path(items: list[dict[str, str]], fallback: str) -> str:
    if items:
        return items[0]["file"]
    return fallback


def triage_bucket(finding: dict[str, Any], *, advisory_only: bool, project_type: str) -> str:
    severity = finding["severity"]
    role_id = finding["reviewer_role_id"]
    title = finding["title"].lower()

    if severity == "very_high":
        return "must_fix"
    if advisory_only and role_id in {"provenance_reviewer", "production_editor", "notation_guardian"}:
        return "must_fix"
    if advisory_only and role_id == "theorem_referee":
        return "should_fix"
    if severity == "high" and role_id in {"chief_editor", "theorem_referee", "notation_guardian", "provenance_reviewer"}:
        return "must_fix"
    if severity == "high" and "canonical entrypoint ambiguity" in title:
        return "must_fix"
    if severity == "high":
        return "should_fix"
    if severity == "medium" and role_id in {"pedagogy_reviewer", "example_designer", "systems_bridge_reviewer", "curriculum_architect"}:
        return "should_fix"
    if severity == "medium" and role_id in {"notation_guardian", "production_editor"} and project_type == "self_authored":
        return "should_fix"
    return "style_only"


def triage_why_now(bucket: str, finding: dict[str, Any], *, advisory_only: bool) -> str:
    if bucket == "must_fix":
        if advisory_only:
            return "This blocks trusted reuse or rewrite while the project remains sync- or provenance-gated."
        return "This is a structural blocker for reliable rewrite or downstream reuse."
    if bucket == "should_fix":
        return "This should be addressed before broad rollout, but it is not the first hard gate."
    return "This mainly affects style transfer quality and can follow after structural cleanup."


def compute_rewrite_readiness(
    *,
    advisory_only: bool,
    must_fix: list[dict[str, Any]],
    should_fix: list[dict[str, Any]],
    style_sample_count: int,
    primary_function: list[str],
) -> str:
    if advisory_only and must_fix:
        return "blocked_on_sync"
    if must_fix:
        return "not_ready"
    if "learning_oriented_knowledge_source" in primary_function and style_sample_count == 0:
        return "structure_only"
    if should_fix:
        return "limited_pilot_only"
    if style_sample_count == 0:
        return "structure_only"
    return "ready_for_targeted_pilot"


def recommend_next_step(
    *,
    project_type: str,
    advisory_only: bool,
    rewrite_readiness: str,
    primary_function: list[str],
    must_fix: list[dict[str, Any]],
    should_fix: list[dict[str, Any]],
    style_sample_count: int,
) -> str:
    if rewrite_readiness == "blocked_on_sync":
        return "Finish SOURCE mapping and chapter-to-upstream audit before any rewrite work."
    if advisory_only:
        if should_fix:
            top = should_fix[0]
            return f"Keep this course project advisory-only and start with the highest-value follow-up issue: {top['recommended_fix']}"
        return "Keep this course project advisory-only: continue SOURCE mapping and then test only narrow, provenance-aware pilots."
    if must_fix:
        top = must_fix[0]
        return f"Address the top structural blocker first: {top['recommended_fix']}"
    if "learning_oriented_knowledge_source" in primary_function and style_sample_count == 0:
        return "Keep this project as a structure and knowledge-map source while adding worked examples and denser technical payload."
    if "prose_style_source" in primary_function and style_sample_count == 0:
        return "Use the project for framing and transitions only, and avoid treating it as a full technical rewrite template yet."
    if should_fix:
        top = should_fix[0]
        return f"Start with the highest-value follow-up issue: {top['recommended_fix']}"
    if style_sample_count == 0:
        return "Curate stronger style samples before using this project as a rewrite model."
    return "Choose one narrow pilot chapter and test a targeted rewrite against the curated backlog."


def build_triage_summary(
    *,
    project_name: str,
    project_type: str,
    advisory_only: bool,
    rewrite_readiness: str,
    primary_function: list[str],
    must_fix_count: int,
    should_fix_count: int,
    style_only_count: int,
    style_sample_count: int,
    anti_pattern_count: int,
) -> str:
    role_summary = ", ".join(primary_function) or "general manuscript source"
    if advisory_only and rewrite_readiness == "blocked_on_sync":
        return (
            f"{project_name} is still sync-first: it currently has {must_fix_count} must-fix items before trusted reuse, "
            f"and should be treated mainly as a {role_summary} until provenance work is complete."
        )
    if advisory_only:
        return (
            f"{project_name} remains advisory-only at `{rewrite_readiness}`. The source archive is now seeded, "
            f"but the project still has {should_fix_count} should-fix and {style_only_count} style-only issues before broader rewrite work."
        )
    if rewrite_readiness == "structure_only":
        return (
            f"{project_name} is useful mainly as a {role_summary}. The current asset pass found {style_sample_count} strong style samples "
            f"against {anti_pattern_count} anti-patterns, so structure is ahead of prose maturity."
        )
    return (
        f"{project_name} currently sits at `{rewrite_readiness}` with {must_fix_count} must-fix, {should_fix_count} should-fix, "
        f"and {style_only_count} style-only items. Treat its primary value as {role_summary} while the backlog is burned down."
    )


def backlog_gating_status(
    *,
    project_type: str,
    advisory_only: bool,
    rewrite_readiness: str,
    primary_function: list[str],
) -> str:
    if rewrite_readiness == "blocked_on_sync":
        return "sync_first"
    if project_type == "course_driven" or advisory_only:
        return "advisory_pilot_only"
    if rewrite_readiness == "structure_only":
        return "structure_first"
    if rewrite_readiness in {"not_ready", "limited_pilot_only"}:
        return "blockers_first"
    if "prose_style_source" in primary_function:
        return "targeted_pilot_after_blockers"
    return "targeted_pilot_after_blockers"


def backlog_rewrite_mode(*, gating_status: str, primary_function: list[str], advisory_only: bool) -> str:
    if gating_status == "sync_first":
        return "Do not start chapter rewrites yet; finish source sync, mapping, and notation stabilization first."
    if gating_status == "advisory_pilot_only":
        return "Keep rewrites narrow and provenance-aware: finish SOURCE mapping, then test only small advisory pilots tied to imported course assets."
    if gating_status == "structure_first":
        return "Use the project mainly for structure and content thickening, not as a finished prose template."
    if "mathematical_rigor_source" in primary_function:
        return "Run a rigor-first rewrite pass: notation map, theorem scaffolding, then pedagogy cleanup."
    if "learning_oriented_knowledge_source" in primary_function:
        return "Run a learning-first rewrite pass: notation stabilization, then examples, then motivation and recap layers."
    if "prose_style_source" in primary_function:
        return "Run a prose-framing rewrite pass: stabilize entrypoints and notation, then refine openings, transitions, and claim discipline."
    if advisory_only:
        return "Keep this project advisory-only until external dependencies are stabilized."
    return "Burn down structural blockers first, then choose one narrow pilot rewrite."


def build_backlog_items(
    findings: list[dict[str, Any]],
    *,
    bucket: str,
    max_items: int,
    project_type: str,
) -> list[dict[str, Any]]:
    items: list[dict[str, Any]] = []
    for index, finding in enumerate(findings[:max_items], start=1):
        workstream = classify_workstream(finding)
        priority = priority_for_bucket(bucket, finding["severity"])
        task_id = f"{bucket}-{workstream}-{index:02d}"
        depends_on = depends_on_for_workstream(workstream, project_type=project_type)
        items.append(
            {
                "task_id": task_id,
                "priority": priority,
                "workstream": workstream,
                "title": finding["title"],
                "objective": finding["recommended_fix"],
                "target_files": normalize_target_files(finding["file"]),
                "source_file": finding["file"],
                "source_line_hint": finding["line_hint"],
                "source_reviewer_role_id": finding["reviewer_role_id"],
                "depends_on": depends_on,
                "success_signal": success_signal_for_workstream(workstream, finding["title"]),
            }
        )
    return items


def classify_workstream(finding: dict[str, Any]) -> str:
    title = finding["title"].lower()
    role_id = finding["reviewer_role_id"]
    if role_id == "provenance_reviewer" or "upstream" in title or "material classes" in title:
        return "sync_and_provenance"
    if role_id == "notation_guardian" or "notation" in title or "macro" in title:
        return "notation_map"
    if role_id == "theorem_referee" or "formal scaffolding" in title:
        return "rigor_scaffold"
    if role_id == "pedagogy_reviewer":
        return "pedagogy_pass"
    if role_id == "example_designer":
        return "example_pass"
    if role_id == "systems_bridge_reviewer":
        return "systems_bridge_pass"
    if role_id == "production_editor" or "entrypoint" in title or "template" in title:
        return "template_and_entrypoint_cleanup"
    if role_id == "style_guardian":
        return "style_curation"
    return "editorial_cleanup"


def priority_for_bucket(bucket: str, severity: str) -> str:
    if bucket == "must_fix":
        return "P0"
    if bucket == "should_fix" and severity == "high":
        return "P1"
    if bucket == "should_fix":
        return "P2"
    return "P3"


def depends_on_for_workstream(workstream: str, *, project_type: str) -> list[str]:
    if workstream == "sync_and_provenance":
        return []
    if project_type == "course_driven":
        return ["sync_and_provenance"]
    if workstream in {"pedagogy_pass", "example_pass", "systems_bridge_pass", "style_curation"}:
        return ["notation_map"]
    if workstream == "style_curation":
        return ["pedagogy_pass"]
    return []


def normalize_target_files(file_value: str) -> list[str]:
    if not file_value or file_value.endswith(".yaml") or file_value in {"ai-stack", "sml", "dl", "hd-foundations", "research-craft", "retrieval-systems"}:
        return []
    return [file_value]


def success_signal_for_workstream(workstream: str, title: str) -> str:
    if workstream == "sync_and_provenance":
        return "raw_sources, sync_log, and source mapping are complete enough for trusted downstream review."
    if workstream == "notation_map":
        return "symbol ownership and macro conventions are explicit and stable across the project."
    if workstream == "rigor_scaffold":
        return "derivation-heavy sections are clearly split into formal results versus expository narrative."
    if workstream == "pedagogy_pass":
        return "dense sections now include motivation, recap, and why-this-matters transitions."
    if workstream == "example_pass":
        return "key concepts have concrete worked examples or example obligations recorded."
    if workstream == "systems_bridge_pass":
        return "theory-to-system claims are tied to concrete mechanisms and engineering constraints."
    if workstream == "template_and_entrypoint_cleanup":
        return "canonical entrypoints and local template responsibilities are explicit and stable."
    if workstream == "style_curation":
        return "a small, clean set of reusable style samples exists without obvious anti-pattern bleed."
    return f"the issue behind '{title}' no longer blocks the next rewrite phase."


def build_pilot_candidates(
    *,
    inventory: dict[str, Any],
    style: dict[str, Any],
    gating_status: str,
    primary_function: list[str],
    immediate_backlog: list[dict[str, Any]],
) -> list[dict[str, Any]]:
    if gating_status == "sync_first":
        return []
    allowed_after = sorted({dep for item in immediate_backlog for dep in ([item["workstream"]] if item["priority"] == "P0" else [])})
    candidates: list[dict[str, Any]] = []
    seen_files: set[str] = set()
    for item in style.get("style_samples", [])[:2]:
        if item["file"] in seen_files:
            continue
        seen_files.add(item["file"])
        candidates.append(
            {
                "file": item["file"],
                "reason": item["reason"],
                "pilot_mode": "after_blockers",
                "allowed_after": allowed_after,
            }
        )
    if len(candidates) < 2:
        source_pool = inventory.get("reusable_sections", [])
        if "mathematical_rigor_source" in primary_function:
            source_pool = inventory.get("reusable_derivations", []) or source_pool
        elif "learning_oriented_knowledge_source" in primary_function:
            source_pool = inventory.get("reusable_examples", []) or source_pool
        for item in source_pool:
            file_path = item["file"]
            if file_path in seen_files:
                continue
            seen_files.add(file_path)
            candidates.append(
                {
                    "file": file_path,
                    "reason": item["reason"],
                    "pilot_mode": "structure_only" if not style.get("style_samples") else "after_blockers",
                    "allowed_after": allowed_after,
                }
            )
            if len(candidates) >= 3:
                break
    return candidates[:3]


def build_sequencing_notes(
    *,
    gating_status: str,
    primary_function: list[str],
    immediate_backlog: list[dict[str, Any]],
    deferred_backlog: list[dict[str, Any]],
    pilot_candidates: list[dict[str, Any]],
) -> list[str]:
    notes: list[str] = []
    if gating_status == "sync_first":
        notes.append("Finish sync and provenance work before any chapter-level rewrite planning.")
    else:
        notes.append("Burn down P0 items before starting any broad rewrite pass.")
    if "mathematical_rigor_source" in primary_function:
        notes.append("Keep theorem and notation cleanup ahead of pedagogy and style cleanup.")
    if "learning_oriented_knowledge_source" in primary_function:
        notes.append("After notation cleanup, prioritize worked examples and motivation layers before prose polish.")
    if "prose_style_source" in primary_function:
        notes.append("Treat framing and transitions as the main reusable asset; do not overread current prose as full technical depth.")
    if deferred_backlog:
        notes.append("Use deferred tasks to shape the second wave after the first structural pass is stable.")
    if pilot_candidates:
        notes.append("Choose pilot candidates only after their listed prerequisite workstreams are complete.")
    return notes


def build_backlog_summary(
    *,
    project_name: str,
    gating_status: str,
    primary_function: list[str],
    immediate_count: int,
    deferred_count: int,
    pilot_count: int,
) -> str:
    role_summary = ", ".join(primary_function) or "general manuscript source"
    return (
        f"{project_name} is currently in `{gating_status}` mode. Its primary value remains {role_summary}. "
        f"The backlog now contains {immediate_count} immediate tasks, {deferred_count} deferred tasks, and {pilot_count} pilot candidates."
    )


def choose_pilot_candidate(
    candidates: list[dict[str, Any]],
    deferred: list[dict[str, Any]],
    primary_function: list[str],
) -> dict[str, Any] | None:
    if not candidates:
        return None
    deferred_targets = {target for item in deferred for target in item.get("target_files", [])}
    if "learning_oriented_knowledge_source" in primary_function:
        for item in candidates:
            if "foundations" in item["file"]:
                return augment_selected_pilot(
                    item,
                    "Best first structure-and-learning pilot because it sits near the front of the manuscript and already carries pedagogy/example pressure.",
                    primary_function,
                )
    if "prose_style_source" in primary_function:
        for item in candidates:
            if item["file"] in deferred_targets:
                return augment_selected_pilot(
                    item,
                    "Best first prose pilot because existing follow-up tasks already point at this chapter's framing and transition quality.",
                    primary_function,
                )
    return augment_selected_pilot(candidates[0], candidates[0]["reason"], primary_function)


def augment_selected_pilot(item: dict[str, Any], reason: str, primary_function: list[str]) -> dict[str, Any]:
    if "learning_oriented_knowledge_source" in primary_function:
        rewrite_goal = "Use this chapter to test content thickening: examples, local recaps, and clearer motivation flow."
        focus_points = [
            "chapter opening and motivation",
            "worked examples or example obligations",
            "local recap and transition sentences",
        ]
        success_signal = "The chapter becomes learnable without relying on unstated inferential jumps."
    elif "prose_style_source" in primary_function:
        rewrite_goal = "Use this chapter to test stronger framing, transitions, and claim discipline without over-expanding scope."
        focus_points = [
            "opening framing paragraph",
            "section-to-section transitions",
            "claim-evidence discipline",
        ]
        success_signal = "The chapter reads as a coherent argument with cleaner openings and transitions."
    else:
        rewrite_goal = "Use this chapter to test a narrow rewrite after blockers are cleared."
        focus_points = ["local structure", "clarity", "section sequencing"]
        success_signal = "The chapter improves while preserving project-local structure and intent."
    return {
        "file": item["file"],
        "pilot_mode": item["pilot_mode"],
        "reason": reason,
        "rewrite_goal": rewrite_goal,
        "focus_points": focus_points,
        "success_signal": success_signal,
        "allowed_after": item.get("allowed_after", []),
    }


def prerequisite_tasks_for_pilot(selected: dict[str, Any] | None, immediate: list[dict[str, Any]]) -> list[dict[str, Any]]:
    if not selected:
        return []
    required_workstreams = set(selected.get("allowed_after", []))
    if not required_workstreams:
        return immediate[:2]
    tasks = [item for item in immediate if item["workstream"] in required_workstreams]
    if tasks:
        return tasks
    return immediate[:2]


def first_rewrite_tasks_for_pilot(
    selected: dict[str, Any] | None,
    primary_function: list[str],
    style_sample_count: int,
) -> list[dict[str, Any]]:
    if not selected:
        return []
    if "learning_oriented_knowledge_source" in primary_function:
        return [
            {
                "title": "Rewrite the chapter opening around a clearer problem statement",
                "objective": "Make the first screen tell the reader what problem the chapter solves and why it matters now.",
                "scope": selected["file"],
                "success_signal": "The opening exposes motivation, scope, and downstream payoff in a few paragraphs.",
            },
            {
                "title": "Insert at least one worked example or explicit example obligation",
                "objective": "Turn abstract discussion into a concrete learning anchor.",
                "scope": selected["file"],
                "success_signal": "A reader can point to a concrete example path rather than only conceptual exposition.",
            },
            {
                "title": "Add local recap and transition sentences between dense sections",
                "objective": "Reduce inferential jumps and make section boundaries easier to follow.",
                "scope": selected["file"],
                "success_signal": "Each dense section has a visible entry and exit ramp.",
            },
        ]
    if "prose_style_source" in primary_function:
        return [
            {
                "title": "Rewrite the opening paragraph to foreground the chapter's governing question",
                "objective": "Anchor the chapter in a single framing problem rather than letting sections accumulate loosely.",
                "scope": selected["file"],
                "success_signal": "The opening states the chapter's claim, stakes, and organizing lens.",
            },
            {
                "title": "Tighten section transitions and signposting",
                "objective": "Make the prose move intentionally from one idea to the next.",
                "scope": selected["file"],
                "success_signal": "A reader can follow the chapter's argument without losing the causal thread.",
            },
            {
                "title": "Clarify claim-evidence discipline in the most important sections",
                "objective": "Ensure assertions are framed with enough local support and scope control.",
                "scope": selected["file"],
                "success_signal": "Major claims are paired with explicit support or bounded language.",
            },
        ]
    return [
        {
            "title": "Run a narrow clarity pass",
            "objective": "Improve local readability without changing project scope.",
            "scope": selected["file"],
            "success_signal": "The chapter is easier to read and review than before.",
        }
    ]


def defer_items_for_pilot(
    deferred: list[dict[str, Any]],
    style_sample_count: int,
    primary_function: list[str],
) -> list[str]:
    items: list[str] = []
    if style_sample_count == 0:
        items.append("Do not use this pilot as proof of house-style maturity; treat it as a structure or framing experiment first.")
    for item in deferred[:3]:
        items.append(f"Defer `{item['title']}` until after prerequisite blocker workstreams are complete.")
    if "prose_style_source" in primary_function:
        items.append("Do not try to solve full technical-depth coverage in the same pilot as prose-framing cleanup.")
    return items


def build_selector_summary(
    *,
    project_name: str,
    pilot_status: str,
    selected: dict[str, Any] | None,
    primary_function: list[str],
    style_sample_count: int,
) -> str:
    role_summary = ", ".join(primary_function) or "general manuscript source"
    if not selected:
        return f"{project_name} currently has no safe pilot selection because it remains blocked on earlier work."
    return (
        f"{project_name} is best treated as a {role_summary}. The selected pilot is {selected['file']}, "
        f"with status `{pilot_status}`. Current style sample count is {style_sample_count}, so this pilot should be interpreted "
        f"as a targeted rewrite experiment rather than a final house-style proof."
    )
