# Inventory Pipeline Report

## sml

### Review Board: phase1_course_driven_inventory
- Chief Editor - Global coherence, quality bar, chapter pacing, redundancy removal, final accept/reject judgment.
- Curriculum Architect - Syllabus structure, prerequisite ordering, density control, topic sequencing.
- Notation Guardian - Symbols, macros, terminology, theorem naming, cross-project consistency.
- Provenance Reviewer - Upstream tracking, source hygiene, SOURCE comments, mixed-provenance detection.
- Production Editor - Template hygiene, entrypoints, preamble discipline, figures, tables, buildability.
- Theorem Referee - Definitions, theorems, proofs, derivations, hidden assumptions, mathematical precision.
- Pedagogy Reviewer - Motivation, intuition, explanation flow, local teachability, cognitive load.
- Example Designer - Worked examples, counterexamples, bridge examples, exercises, concrete intuition.

### Strengths
- Substantial manuscript surface already exists (19 tex files).
- Figures and visual anchors are already integrated into the manuscript.
- A project-local notation map already exists, which lowers cross-chapter symbol drift risk.
- Course-shaped progression makes this project a reliable knowledge and structure source.

### Weaknesses
- Explicit example-style environments are sparse, which reduces reusable teaching assets.
- Formal theorem/definition density is light for a board that includes theorem-level scrutiny.
- Pedagogical scaffolding is thin relative to the desired top-tier teaching bar.

### Recommended Actions
- Mark example-rich chapters manually during phase-one extraction.
- Flag which sections are intended to carry theorem-proof rigor and which are expository only.
- Prioritize extraction of motivation-first and example-rich passages for later pedagogy review.
- Extract example candidates manually because file-level heuristics found few obvious example blocks.

### Style Samples: 3
- source_projects/course_driven/sml/derived_latex/00a_sml_compact_master_review.tex:156-167 - Shows motivation-first or contrastive framing.
- source_projects/course_driven/sml/derived_latex/00a_sml_compact_master_review.tex:313-320 - Shows motivation-first or contrastive framing.
- source_projects/course_driven/sml/derived_latex/13_gaussian_process_classification.tex:110-110 - Shows motivation-first or contrastive framing.

### Anti Patterns: 5
- source_projects/course_driven/sml/derived_latex/00_sml_worldview.tex:32-34 - Readable content, but the fragment is not distinctive enough to become a house-style sample.
- source_projects/course_driven/sml/derived_latex/15_probabilistic_pca_and_latent_variable_models.tex:133-144 - Readable content, but the fragment is not distinctive enough to become a house-style sample.
- source_projects/course_driven/sml/derived_latex/02_probability_gaussian_mle_toolkit.tex:358-364 - Readable content, but the fragment is not distinctive enough to become a house-style sample.
- source_projects/course_driven/sml/derived_latex/04_bayesian_linear_regression.tex:183-195 - Readable content, but the fragment is not distinctive enough to become a house-style sample.
- source_projects/course_driven/sml/derived_latex/13_gaussian_process_classification.tex:307-307 - Readable content, but the fragment is not distinctive enough to become a house-style sample.

## dl

### Review Board: phase1_course_driven_inventory
- Chief Editor - Global coherence, quality bar, chapter pacing, redundancy removal, final accept/reject judgment.
- Curriculum Architect - Syllabus structure, prerequisite ordering, density control, topic sequencing.
- Notation Guardian - Symbols, macros, terminology, theorem naming, cross-project consistency.
- Provenance Reviewer - Upstream tracking, source hygiene, SOURCE comments, mixed-provenance detection.
- Production Editor - Template hygiene, entrypoints, preamble discipline, figures, tables, buildability.
- Pedagogy Reviewer - Motivation, intuition, explanation flow, local teachability, cognitive load.
- Example Designer - Worked examples, counterexamples, bridge examples, exercises, concrete intuition.
- Systems Bridge Reviewer - ANN, retrieval, systems, serving, RAG, and engineering linkage quality.

### Strengths
- Substantial manuscript surface already exists (12 tex files).
- Figures and visual anchors are already integrated into the manuscript.
- A project-local notation map already exists, which lowers cross-chapter symbol drift risk.
- Course-shaped progression makes this project a reliable knowledge and structure source.

### Weaknesses
- Explicit example-style environments are sparse, which reduces reusable teaching assets.
- Pedagogical scaffolding is thin relative to the desired top-tier teaching bar.

### Recommended Actions
- Mark example-rich chapters manually during phase-one extraction.
- Prioritize extraction of motivation-first and example-rich passages for later pedagogy review.
- Extract example candidates manually because file-level heuristics found few obvious example blocks.
- Audit whether theory-to-systems bridges are explicit enough for later reuse in ANN or engineering notes.

### Style Samples: 8
- source_projects/course_driven/dl/derived_latex/00a_compact_review.tex:17-24 - Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.
- source_projects/course_driven/dl/derived_latex/09_attention_and_transformers.tex:23-32 - Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.
- source_projects/course_driven/dl/derived_latex/00a_compact_review.tex:229-233 - Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.
- source_projects/course_driven/dl/derived_latex/07_sequence_models_and_language.tex:20-29 - Shows motivation-first or contrastive framing.
- source_projects/course_driven/dl/derived_latex/00_worldview.tex:134-145 - Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.

### Anti Patterns: 0
- None

## hd-foundations

### Review Board: phase1_inventory_core
- Chief Editor - Global coherence, quality bar, chapter pacing, redundancy removal, final accept/reject judgment.
- Curriculum Architect - Syllabus structure, prerequisite ordering, density control, topic sequencing.
- Notation Guardian - Symbols, macros, terminology, theorem naming, cross-project consistency.
- Style Guardian - House-style candidacy, reusable exposition patterns, anti-pattern detection.
- Production Editor - Template hygiene, entrypoints, preamble discipline, figures, tables, buildability.
- Theorem Referee - Definitions, theorems, proofs, derivations, hidden assumptions, mathematical precision.
- Pedagogy Reviewer - Motivation, intuition, explanation flow, local teachability, cognitive load.

### Strengths
- Substantial manuscript surface already exists (31 tex files).
- The project already contains strong theorem/definition scaffolding.
- A project-local notation map already exists, which lowers cross-chapter symbol drift risk.
- Metadata already marks the project as a plausible house-style candidate.

### Weaknesses
- None

### Recommended Actions
- Isolate project-local style logic into explicit shared files before template unification.
- Proceed to structured extraction of outlines, notation, and style samples.

### Style Samples: 5
- source_projects/self_authored/hd-foundations/tex/06_statistics.tex:50-52 - Shows motivation-first or contrastive framing.; Demonstrates structured mathematical exposition.; Matches the project's preferred compact rigor source for reusable sampling.; Aligns with the project's theorem-first extraction bias.
- source_projects/self_authored/hd-foundations/tex/00_navigation.tex:72-72 - Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.
- source_projects/self_authored/hd-foundations/tex/00_navigation.tex:42-44 - Shows motivation-first or contrastive framing.; Demonstrates structured mathematical exposition.; Matches the project's preferred compact rigor source for reusable sampling.; Aligns with the project's theorem-first extraction bias.
- source_projects/self_authored/hd-foundations/tex/05b_bridge_modern_ml_retrieval_ann.tex:23-24 - Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.
- source_projects/self_authored/hd-foundations/tex/09_canonical_models.tex:25-27 - Shows motivation-first or contrastive framing.; Demonstrates structured mathematical exposition.; Links abstract content back to system or retrieval context.; Matches the project's preferred compact rigor source for reusable sampling.; Aligns with the project's theorem-first extraction bias.

### Anti Patterns: 3
- source_projects/self_authored/hd-foundations/tex/05b_bridge_modern_ml_retrieval_ann.tex:285-286 - Readable content, but the fragment is not distinctive enough to become a house-style sample.
- source_projects/self_authored/hd-foundations/tex/09_canonical_models.tex:78-83 - Potentially good prose, but not distinctive enough for strict house-style curation.
- source_projects/self_authored/hd-foundations/tex/06_statistics.tex:34-39 - Potentially good prose, but not distinctive enough for strict house-style curation.

## retrieval-systems

### Review Board: phase1_inventory_core
- Chief Editor - Global coherence, quality bar, chapter pacing, redundancy removal, final accept/reject judgment.
- Curriculum Architect - Syllabus structure, prerequisite ordering, density control, topic sequencing.
- Notation Guardian - Symbols, macros, terminology, theorem naming, cross-project consistency.
- Style Guardian - House-style candidacy, reusable exposition patterns, anti-pattern detection.
- Production Editor - Template hygiene, entrypoints, preamble discipline, figures, tables, buildability.
- Systems Bridge Reviewer - ANN, retrieval, systems, serving, RAG, and engineering linkage quality.
- Example Designer - Worked examples, counterexamples, bridge examples, exercises, concrete intuition.

### Strengths
- Substantial manuscript surface already exists (67 tex files).
- The project already contains strong theorem/definition scaffolding.
- A project-local notation map already exists, which lowers cross-chapter symbol drift risk.
- Metadata already marks the project as a plausible house-style candidate.

### Weaknesses
- None

### Recommended Actions
- Tag derivation-heavy sections explicitly so they do not get lost in later refactors.
- Proceed to structured extraction of outlines, notation, and style samples.

### Style Samples: 6
- source_projects/self_authored/retrieval-systems/tex/00_preface.tex:77-79 - Shows motivation-first or contrastive framing.; Demonstrates structured mathematical exposition.; Links abstract content back to system or retrieval context.
- source_projects/self_authored/retrieval-systems/tex/10_retrieval_serving_bridge.tex:13-15 - Shows motivation-first or contrastive framing.; Demonstrates structured mathematical exposition.; Links abstract content back to system or retrieval context.
- source_projects/self_authored/retrieval-systems/tex/10_ann_mapping.tex:182-182 - Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.
- source_projects/self_authored/retrieval-systems/tex/01_cpu.tex:250-250 - Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.
- source_projects/self_authored/retrieval-systems/tex/05_storage.tex:386-386 - Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.

### Anti Patterns: 2
- source_projects/self_authored/retrieval-systems/tex/11_hnsw_execution_compact.tex:28-35 - Readable content, but the fragment is not distinctive enough to become a house-style sample.
- source_projects/self_authored/retrieval-systems/tex/00_preface.tex:1-12 - The fragment is useful for systems knowledge, but too domain-shaped for global style rules.

## ai-stack

### Review Board: phase1_inventory_core
- Chief Editor - Global coherence, quality bar, chapter pacing, redundancy removal, final accept/reject judgment.
- Curriculum Architect - Syllabus structure, prerequisite ordering, density control, topic sequencing.
- Notation Guardian - Symbols, macros, terminology, theorem naming, cross-project consistency.
- Style Guardian - House-style candidacy, reusable exposition patterns, anti-pattern detection.
- Production Editor - Template hygiene, entrypoints, preamble discipline, figures, tables, buildability.
- Systems Bridge Reviewer - ANN, retrieval, systems, serving, RAG, and engineering linkage quality.
- Pedagogy Reviewer - Motivation, intuition, explanation flow, local teachability, cognitive load.
- Example Designer - Worked examples, counterexamples, bridge examples, exercises, concrete intuition.

### Strengths
- Substantial manuscript surface already exists (137 tex files).
- The project already contains strong theorem/definition scaffolding.
- A project-local notation map already exists, which lowers cross-chapter symbol drift risk.
- Metadata already marks the project as a plausible house-style candidate.

### Weaknesses
- None

### Recommended Actions
- Proceed to structured extraction of outlines, notation, and style samples.

### Style Samples: 7
- source_projects/self_authored/ai-stack/sequential_decision.tex:2-12 - Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.; Matches the project's preference for chapter-opening or local framing passages.; Matches the project's role as a volume-framing source.; Matches the project's role as a knowledge-map source.
- source_projects/self_authored/ai-stack/modern_retrieval.tex:2-12 - Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.; Matches the project's preference for chapter-opening or local framing passages.; Matches the project's role as a volume-framing source.; Matches the project's role as a knowledge-map source.
- source_projects/self_authored/ai-stack/llm_rag_systems.tex:2-12 - Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.; Matches the project's preference for chapter-opening or local framing passages.; Matches the project's role as a volume-framing source.; Matches the project's role as a knowledge-map source.
- source_projects/self_authored/ai-stack/llm_rag_systems/retrieval_interfaces/04_rag_system_design.tex:62-64 - Shows motivation-first or contrastive framing.; Demonstrates structured mathematical exposition.; Links abstract content back to system or retrieval context.; Matches the project's role as a knowledge-map source.
- source_projects/self_authored/ai-stack/modern_retrieval/retrieval_primitives/01_lexical_retrieval.tex:47-49 - Shows motivation-first or contrastive framing.; Demonstrates structured mathematical exposition.; Links abstract content back to system or retrieval context.

### Anti Patterns: 1
- source_projects/self_authored/ai-stack/representation_geometry/primitives/02_contrastive_objectives.tex:14-29 - Potentially good prose, but not distinctive enough for strict house-style curation.

## research-craft

### Review Board: phase1_inventory_core
- Chief Editor - Global coherence, quality bar, chapter pacing, redundancy removal, final accept/reject judgment.
- Curriculum Architect - Syllabus structure, prerequisite ordering, density control, topic sequencing.
- Notation Guardian - Symbols, macros, terminology, theorem naming, cross-project consistency.
- Style Guardian - House-style candidacy, reusable exposition patterns, anti-pattern detection.
- Production Editor - Template hygiene, entrypoints, preamble discipline, figures, tables, buildability.
- Pedagogy Reviewer - Motivation, intuition, explanation flow, local teachability, cognitive load.

### Strengths
- Substantial manuscript surface already exists (39 tex files).
- The project already contains strong theorem/definition scaffolding.
- A project-local notation map already exists, which lowers cross-chapter symbol drift risk.
- Metadata already marks the project as a plausible house-style candidate.

### Weaknesses
- None

### Recommended Actions
- Tag derivation-heavy sections explicitly so they do not get lost in later refactors.
- Proceed to structured extraction of outlines, notation, and style samples.

### Style Samples: 4
- source_projects/self_authored/research-craft/evidence_and_evaluation/chapters/ch09_ml_evaluation.tex:104-122 - Shows motivation-first or contrastive framing.; Demonstrates structured mathematical exposition.; Fits the project's framing-oriented editorial role.; Fits the project's transition-oriented editorial role.
- source_projects/self_authored/research-craft/problem_framing_and_writing/chapters/ch09_titles_abstracts_intros.tex:67-78 - Shows motivation-first or contrastive framing.; Demonstrates structured mathematical exposition.; Fits the project's framing-oriented editorial role.
- source_projects/self_authored/research-craft/problem_framing_and_writing/chapters/ch10_figures_style_and_positioning.tex:80-88 - Shows motivation-first or contrastive framing.; Demonstrates structured mathematical exposition.; Fits the project's framing-oriented editorial role.
- source_projects/self_authored/research-craft/evidence_and_evaluation/chapters/ch03_confounders_controls.tex:163-170 - Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.; Fits the project's framing-oriented editorial role.

### Anti Patterns: 4
- source_projects/self_authored/research-craft/evidence_and_evaluation/chapters/ch05_sensitivity_robustness.tex:130-137 - Strong prose alone is not enough here; the fragment is too light to stand in for full technical style.
- source_projects/self_authored/research-craft/evidence_and_evaluation/chapters/ch03_confounders_controls.tex:186-193 - Strong prose alone is not enough here; the fragment is too light to stand in for full technical style.
- source_projects/self_authored/research-craft/evidence_and_evaluation/chapters/ch07_benchmark_pathology.tex:113-120 - Strong prose alone is not enough here; the fragment is too light to stand in for full technical style.
- source_projects/self_authored/research-craft/evidence_and_evaluation/chapters/ch14_casebook_failures.tex:66-73 - Strong prose alone is not enough here; the fragment is too light to stand in for full technical style.
