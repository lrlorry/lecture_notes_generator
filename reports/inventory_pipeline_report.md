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
- Substantial manuscript surface already exists (21 tex files).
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
- source_projects/course_driven/sml/derived_latex/00a_sml_compact_master_review.tex:160-171 - Shows motivation-first or contrastive framing.
- source_projects/course_driven/sml/derived_latex/17_expectation_maximization_for_gaussian_mixture_models.tex:172-187 - Shows motivation-first or contrastive framing.
- source_projects/course_driven/sml/derived_latex/13_gaussian_process_classification.tex:110-110 - Shows motivation-first or contrastive framing.

### Anti Patterns: 5
- source_projects/course_driven/sml/derived_latex/00a_sml_compact_master_review.tex:173-178 - Readable content, but the fragment is not distinctive enough to become a house-style sample.
- source_projects/course_driven/sml/derived_latex/00_sml_worldview.tex:32-34 - Readable content, but the fragment is not distinctive enough to become a house-style sample.
- source_projects/course_driven/sml/derived_latex/15_probabilistic_pca_and_latent_variable_models.tex:133-144 - Readable content, but the fragment is not distinctive enough to become a house-style sample.
- source_projects/course_driven/sml/derived_latex/17_expectation_maximization_for_gaussian_mixture_models.tex:226-237 - Readable content, but the fragment is not distinctive enough to become a house-style sample.
- source_projects/course_driven/sml/derived_latex/04_bayesian_linear_regression.tex:183-195 - Readable content, but the fragment is not distinctive enough to become a house-style sample.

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
- source_projects/course_driven/dl/derived_latex/00a_compact_review.tex:12-19 - Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.
- source_projects/course_driven/dl/derived_latex/09_attention_and_transformers.tex:23-32 - Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.
- source_projects/course_driven/dl/derived_latex/00a_compact_review.tex:225-229 - Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.
- source_projects/course_driven/dl/derived_latex/07_sequence_models_and_language.tex:11-20 - Shows motivation-first or contrastive framing.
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
- Substantial manuscript surface already exists (34 tex files).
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
- source_projects/self_authored/retrieval-systems/tex/10b_llm_serving.tex:62-66 - Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.
- source_projects/self_authored/retrieval-systems/tex/10c_rag_pipeline.tex:31-37 - Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.
- source_projects/self_authored/retrieval-systems/tex/01_overview.tex:21-23 - Shows motivation-first or contrastive framing.; Demonstrates structured mathematical exposition.; Links abstract content back to system or retrieval context.

### Anti Patterns: 2
- source_projects/self_authored/retrieval-systems/tex/11_hnsw_execution_compact.tex:28-35 - Readable content, but the fragment is not distinctive enough to become a house-style sample.
- source_projects/self_authored/retrieval-systems/tex/00_preface.tex:1-12 - The fragment is useful for systems knowledge, but too domain-shaped for global style rules.

## embedding-design

### Review Board: phase1_inventory_core
- Chief Editor - Global coherence, quality bar, chapter pacing, redundancy removal, final accept/reject judgment.
- Curriculum Architect - Syllabus structure, prerequisite ordering, density control, topic sequencing.
- Notation Guardian - Symbols, macros, terminology, theorem naming, cross-project consistency.
- Style Guardian - House-style candidacy, reusable exposition patterns, anti-pattern detection.
- Production Editor - Template hygiene, entrypoints, preamble discipline, figures, tables, buildability.

### Strengths
- Substantial manuscript surface already exists (17 tex files).
- Metadata already marks the project as a plausible house-style candidate.

### Weaknesses
- Explicit example-style environments are sparse, which reduces reusable teaching assets.

### Recommended Actions
- Mark example-rich chapters manually during phase-one extraction.
- Tag derivation-heavy sections explicitly so they do not get lost in later refactors.

### Style Samples: 5
- source_projects/self_authored/embedding-design/embedding_design/geometry/06_local_geometry_and_hard_examples.tex:43-46 - Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.
- source_projects/self_authored/embedding-design/embedding_design/interfaces/07_dense_retrieval_and_searchability.tex:37-40 - Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.
- source_projects/self_authored/embedding-design/embedding_design/geometry/05_spectrum_anisotropy_and_collapse.tex:22-29 - Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.
- source_projects/self_authored/embedding-design/embedding_design/geometry/05_spectrum_anisotropy_and_collapse.tex:58-61 - Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.
- source_projects/self_authored/embedding-design/embedding_design/frontier/10_frontier_questions.tex:38-41 - Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.

### Anti Patterns: 3
- source_projects/self_authored/embedding-design/embedding_design/foundations/02_objectives_and_losses.tex:6-16 - Potentially good prose, but not distinctive enough for strict house-style curation.
- source_projects/self_authored/embedding-design/embedding_design/foundations/02_objectives_and_losses.tex:28-35 - Potentially good prose, but not distinctive enough for strict house-style curation.
- source_projects/self_authored/embedding-design/embedding_design/appendices/15_benchmark_and_data_curriculum.tex:27-34 - Potentially good prose, but not distinctive enough for strict house-style curation.

## embedding-geometry

### Review Board: phase1_inventory_core
- Chief Editor - Global coherence, quality bar, chapter pacing, redundancy removal, final accept/reject judgment.
- Curriculum Architect - Syllabus structure, prerequisite ordering, density control, topic sequencing.
- Notation Guardian - Symbols, macros, terminology, theorem naming, cross-project consistency.
- Style Guardian - House-style candidacy, reusable exposition patterns, anti-pattern detection.
- Production Editor - Template hygiene, entrypoints, preamble discipline, figures, tables, buildability.

### Strengths
- Substantial manuscript surface already exists (15 tex files).
- The project already contains strong theorem/definition scaffolding.
- Metadata already marks the project as a plausible house-style candidate.

### Weaknesses
- None

### Recommended Actions
- Tag derivation-heavy sections explicitly so they do not get lost in later refactors.
- Proceed to structured extraction of outlines, notation, and style samples.

### Style Samples: 5
- source_projects/self_authored/embedding-geometry/embedding_geometry/primitives/02_contrastive_objectives.tex:62-64 - Shows motivation-first or contrastive framing.; Demonstrates structured mathematical exposition.; Links abstract content back to system or retrieval context.
- source_projects/self_authored/embedding-geometry/embedding_geometry/primitives/01_representation_priors.tex:30-49 - Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.
- source_projects/self_authored/embedding-geometry/embedding_geometry/failure_geometry/05_filtering_and_metric_mismatch.tex:14-26 - Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.
- source_projects/self_authored/embedding-geometry/embedding_geometry/failure_geometry/05_filtering_and_metric_mismatch.tex:30-44 - Demonstrates structured mathematical exposition.; Links abstract content back to system or retrieval context.
- source_projects/self_authored/embedding-geometry/embedding_geometry/primitives/01_representation_priors.tex:16-26 - Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.

### Anti Patterns: 3
- source_projects/self_authored/embedding-geometry/embedding_geometry/primitives/02_contrastive_objectives.tex:14-29 - Readable content, but the fragment is not distinctive enough to become a house-style sample.
- source_projects/self_authored/embedding-geometry/embedding_geometry/system_extensions/08_open_questions.tex:12-22 - Potentially good prose, but not distinctive enough for strict house-style curation.
- source_projects/self_authored/embedding-geometry/embedding_geometry/failure_geometry/03_anisotropy_and_hubness.tex:30-39 - Potentially good prose, but not distinctive enough for strict house-style curation.

## ann-index-design

### Review Board: phase1_inventory_core
- Chief Editor - Global coherence, quality bar, chapter pacing, redundancy removal, final accept/reject judgment.
- Curriculum Architect - Syllabus structure, prerequisite ordering, density control, topic sequencing.
- Notation Guardian - Symbols, macros, terminology, theorem naming, cross-project consistency.
- Style Guardian - House-style candidacy, reusable exposition patterns, anti-pattern detection.
- Production Editor - Template hygiene, entrypoints, preamble discipline, figures, tables, buildability.

### Strengths
- Substantial manuscript surface already exists (11 tex files).
- Metadata already marks the project as a plausible house-style candidate.

### Weaknesses
- Explicit example-style environments are sparse, which reduces reusable teaching assets.

### Recommended Actions
- Mark example-rich chapters manually during phase-one extraction.
- Tag derivation-heavy sections explicitly so they do not get lost in later refactors.

### Style Samples: 7
- source_projects/self_authored/ann-index-design/ann_index_design/foundations/01_problem_setting_and_workload_contract.tex:6-11 - Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.
- source_projects/self_authored/ann-index-design/ann_index_design/foundations/02_exact_baselines_and_candidate_pruning.tex:6-7 - Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.
- source_projects/self_authored/ann-index-design/ann_index_design/index_families/05_filtered_search_updates_and_special_cases.tex:6-7 - Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.
- source_projects/self_authored/ann-index-design/ann_index_design/index_families/03_ivf_pq_and_quantization.tex:33-33 - Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.
- source_projects/self_authored/ann-index-design/ann_index_design/evaluation/06_recall_latency_tuning_and_runbooks.tex:33-36 - Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.

### Anti Patterns: 1
- source_projects/self_authored/ann-index-design/ann_index_design/index_families/05_filtered_search_updates_and_special_cases.tex:11-12 - Potentially good prose, but not distinctive enough for strict house-style curation.

## gpu-vector-search

### Review Board: phase1_inventory_core
- Chief Editor - Global coherence, quality bar, chapter pacing, redundancy removal, final accept/reject judgment.
- Curriculum Architect - Syllabus structure, prerequisite ordering, density control, topic sequencing.
- Notation Guardian - Symbols, macros, terminology, theorem naming, cross-project consistency.
- Style Guardian - House-style candidacy, reusable exposition patterns, anti-pattern detection.
- Production Editor - Template hygiene, entrypoints, preamble discipline, figures, tables, buildability.

### Strengths
- Substantial manuscript surface already exists (10 tex files).
- Metadata already marks the project as a plausible house-style candidate.

### Weaknesses
- Explicit example-style environments are sparse, which reduces reusable teaching assets.

### Recommended Actions
- Mark example-rich chapters manually during phase-one extraction.
- Tag derivation-heavy sections explicitly so they do not get lost in later refactors.

### Style Samples: 4
- source_projects/self_authored/gpu-vector-search/gpu_vector_search.tex:2-41 - Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.
- source_projects/self_authored/gpu-vector-search/gpu_vector_search/indices/03_ivf_flat_ivf_pq_on_gpu.tex:50-51 - Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.
- source_projects/self_authored/gpu-vector-search/gpu_vector_search/indices/05_graph_ann_and_filtered_processing_on_gpu.tex:274-277 - Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.
- source_projects/self_authored/gpu-vector-search/gpu_vector_search/frontier/06_frontier_questions.tex:15-16 - Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.

### Anti Patterns: 4
- source_projects/self_authored/gpu-vector-search/gpu_vector_search/foundations/01_cuda_mental_model_for_vector_search.tex:13-13 - Potentially good prose, but not distinctive enough for strict house-style curation.
- source_projects/self_authored/gpu-vector-search/gpu_vector_search/foundations/01_cuda_mental_model_for_vector_search.tex:15-15 - Potentially good prose, but not distinctive enough for strict house-style curation.
- source_projects/self_authored/gpu-vector-search/gpu_vector_search/indices/05_graph_ann_and_filtered_processing_on_gpu.tex:112-113 - Potentially good prose, but not distinctive enough for strict house-style curation.
- source_projects/self_authored/gpu-vector-search/gpu_vector_search/indices/03_ivf_flat_ivf_pq_on_gpu.tex:12-12 - Potentially good prose, but not distinctive enough for strict house-style curation.

## vector-database-internals

### Review Board: phase1_inventory_core
- Chief Editor - Global coherence, quality bar, chapter pacing, redundancy removal, final accept/reject judgment.
- Curriculum Architect - Syllabus structure, prerequisite ordering, density control, topic sequencing.
- Notation Guardian - Symbols, macros, terminology, theorem naming, cross-project consistency.
- Style Guardian - House-style candidacy, reusable exposition patterns, anti-pattern detection.
- Production Editor - Template hygiene, entrypoints, preamble discipline, figures, tables, buildability.

### Strengths
- Substantial manuscript surface already exists (10 tex files).
- Metadata already marks the project as a plausible house-style candidate.

### Weaknesses
- Explicit example-style environments are sparse, which reduces reusable teaching assets.

### Recommended Actions
- Mark example-rich chapters manually during phase-one extraction.
- Tag derivation-heavy sections explicitly so they do not get lost in later refactors.

### Style Samples: 6
- source_projects/self_authored/vector-database-internals/vector_database_internals.tex:2-41 - Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.
- source_projects/self_authored/vector-database-internals/vector_database_internals/foundations/01_system_contract_and_data_model.tex:6-7 - Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.
- source_projects/self_authored/vector-database-internals/vector_database_internals/query_processing/03_hybrid_query_planning_and_filtering.tex:23-31 - Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.
- source_projects/self_authored/vector-database-internals/vector_database_internals/frontier/06_frontier_questions.tex:27-30 - Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.
- source_projects/self_authored/vector-database-internals/vector_database_internals/query_processing/03_hybrid_query_planning_and_filtering.tex:51-54 - Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.

### Anti Patterns: 2
- source_projects/self_authored/vector-database-internals/vector_database_internals/serving/05_observability_slos_and_evaluation.tex:15-22 - Potentially good prose, but not distinctive enough for strict house-style curation.
- source_projects/self_authored/vector-database-internals/vector_database_internals/storage/02_storage_layout_and_index_lifecycle.tex:6-7 - Readable content, but the fragment is not distinctive enough to become a house-style sample.

## modern-retrieval

### Review Board: phase1_inventory_core
- Chief Editor - Global coherence, quality bar, chapter pacing, redundancy removal, final accept/reject judgment.
- Curriculum Architect - Syllabus structure, prerequisite ordering, density control, topic sequencing.
- Notation Guardian - Symbols, macros, terminology, theorem naming, cross-project consistency.
- Style Guardian - House-style candidacy, reusable exposition patterns, anti-pattern detection.
- Production Editor - Template hygiene, entrypoints, preamble discipline, figures, tables, buildability.

### Strengths
- Substantial manuscript surface already exists (34 tex files).
- The project already contains strong theorem/definition scaffolding.
- Metadata already marks the project as a plausible house-style candidate.

### Weaknesses
- None

### Recommended Actions
- Tag derivation-heavy sections explicitly so they do not get lost in later refactors.
- Proceed to structured extraction of outlines, notation, and style samples.

### Style Samples: 5
- source_projects/self_authored/modern-retrieval/modern_retrieval.tex:2-12 - Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.
- source_projects/self_authored/modern-retrieval/modern_retrieval/retrieval_primitives/01_lexical_retrieval.tex:47-49 - Shows motivation-first or contrastive framing.; Demonstrates structured mathematical exposition.; Links abstract content back to system or retrieval context.
- source_projects/self_authored/modern-retrieval/modern_retrieval/evaluation_and_rag/06_rag_evidence_pipeline.tex:29-35 - Shows motivation-first or contrastive framing.; Demonstrates structured mathematical exposition.; Links abstract content back to system or retrieval context.
- source_projects/self_authored/modern-retrieval/modern_retrieval/frontier/08_frontier_questions.tex:32-34 - Shows motivation-first or contrastive framing.; Demonstrates structured mathematical exposition.; Links abstract content back to system or retrieval context.
- source_projects/self_authored/modern-retrieval/modern_retrieval/evaluation_and_rag/06_rag_evidence_pipeline.tex:37-39 - Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.

### Anti Patterns: 3
- source_projects/self_authored/modern-retrieval/modern_retrieval/evaluation_and_rag/05_multistage_evaluation.tex:33-44 - Potentially good prose, but not distinctive enough for strict house-style curation.
- source_projects/self_authored/modern-retrieval/modern_retrieval/evaluation_and_rag/07_failure_atlas.tex:26-28 - Potentially good prose, but not distinctive enough for strict house-style curation.
- source_projects/self_authored/modern-retrieval/modern_retrieval/retrieval_primitives/02_dense_retrieval.tex:12-24 - Potentially good prose, but not distinctive enough for strict house-style curation.

## sequential-decision

### Review Board: phase1_inventory_core
- Chief Editor - Global coherence, quality bar, chapter pacing, redundancy removal, final accept/reject judgment.
- Curriculum Architect - Syllabus structure, prerequisite ordering, density control, topic sequencing.
- Notation Guardian - Symbols, macros, terminology, theorem naming, cross-project consistency.
- Style Guardian - House-style candidacy, reusable exposition patterns, anti-pattern detection.
- Production Editor - Template hygiene, entrypoints, preamble discipline, figures, tables, buildability.

### Strengths
- Substantial manuscript surface already exists (17 tex files).
- The project already contains strong theorem/definition scaffolding.
- Metadata already marks the project as a plausible house-style candidate.

### Weaknesses
- Explicit example-style environments are sparse, which reduces reusable teaching assets.

### Recommended Actions
- Mark example-rich chapters manually during phase-one extraction.

### Style Samples: 3
- source_projects/self_authored/sequential-decision/sequential_decision.tex:2-12 - Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.
- source_projects/self_authored/sequential-decision/sequential_decision/dynamic_control/04_policy_optimization.tex:47-54 - Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.
- source_projects/self_authored/sequential-decision/sequential_decision/frontier/08_decision_frontiers.tex:58-60 - Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.

### Anti Patterns: 5
- source_projects/self_authored/sequential-decision/sequential_decision/dynamic_control/03_bellman_control.tex:43-53 - Potentially good prose, but not distinctive enough for strict house-style curation.
- source_projects/self_authored/sequential-decision/sequential_decision/frontier/08_decision_frontiers.tex:32-41 - Potentially good prose, but not distinctive enough for strict house-style curation.
- source_projects/self_authored/sequential-decision/sequential_decision/dynamic_control/03_bellman_control.tex:20-27 - Potentially good prose, but not distinctive enough for strict house-style curation.
- source_projects/self_authored/sequential-decision/sequential_decision/dynamic_control/04_policy_optimization.tex:12-25 - Potentially good prose, but not distinctive enough for strict house-style curation.
- source_projects/self_authored/sequential-decision/sequential_decision/system_decisions/06_offline_control_under_drift.tex:32-34 - Potentially good prose, but not distinctive enough for strict house-style curation.

## llm-rag-systems

### Review Board: phase1_inventory_core
- Chief Editor - Global coherence, quality bar, chapter pacing, redundancy removal, final accept/reject judgment.
- Curriculum Architect - Syllabus structure, prerequisite ordering, density control, topic sequencing.
- Notation Guardian - Symbols, macros, terminology, theorem naming, cross-project consistency.
- Style Guardian - House-style candidacy, reusable exposition patterns, anti-pattern detection.
- Production Editor - Template hygiene, entrypoints, preamble discipline, figures, tables, buildability.

### Strengths
- Substantial manuscript surface already exists (10 tex files).
- The project already contains strong theorem/definition scaffolding.
- Metadata already marks the project as a plausible house-style candidate.

### Weaknesses
- None

### Recommended Actions
- Tag derivation-heavy sections explicitly so they do not get lost in later refactors.
- Proceed to structured extraction of outlines, notation, and style samples.

### Style Samples: 5
- source_projects/self_authored/llm-rag-systems/llm_rag_systems.tex:2-12 - Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.
- source_projects/self_authored/llm-rag-systems/llm_rag_systems/retrieval_interfaces/04_rag_system_design.tex:62-64 - Shows motivation-first or contrastive framing.; Demonstrates structured mathematical exposition.; Links abstract content back to system or retrieval context.
- source_projects/self_authored/llm-rag-systems/llm_rag_systems/inference_stack/03_quantization_and_serving.tex:42-48 - Demonstrates structured mathematical exposition.; Links abstract content back to system or retrieval context.
- source_projects/self_authored/llm-rag-systems/llm_rag_systems/retrieval_interfaces/05_chunking_context_and_quality.tex:28-35 - Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.
- source_projects/self_authored/llm-rag-systems/llm_rag_systems/inference_stack/01_transformer_inference.tex:64-66 - Demonstrates structured mathematical exposition.; Links abstract content back to system or retrieval context.

### Anti Patterns: 3
- source_projects/self_authored/llm-rag-systems/llm_rag_systems/retrieval_interfaces/05_chunking_context_and_quality.tex:67-74 - Potentially good prose, but not distinctive enough for strict house-style curation.
- source_projects/self_authored/llm-rag-systems/llm_rag_systems/inference_stack/02_attention_and_kv_cache.tex:64-71 - Readable content, but the fragment is not distinctive enough to become a house-style sample.
- source_projects/self_authored/llm-rag-systems/llm_rag_systems/retrieval_interfaces/04_rag_system_design.tex:71-78 - Potentially good prose, but not distinctive enough for strict house-style curation.

## research-craft

### Review Board: phase1_inventory_core
- Chief Editor - Global coherence, quality bar, chapter pacing, redundancy removal, final accept/reject judgment.
- Curriculum Architect - Syllabus structure, prerequisite ordering, density control, topic sequencing.
- Notation Guardian - Symbols, macros, terminology, theorem naming, cross-project consistency.
- Style Guardian - House-style candidacy, reusable exposition patterns, anti-pattern detection.
- Production Editor - Template hygiene, entrypoints, preamble discipline, figures, tables, buildability.
- Pedagogy Reviewer - Motivation, intuition, explanation flow, local teachability, cognitive load.

### Strengths
- Substantial manuscript surface already exists (38 tex files).
- The project already contains strong theorem/definition scaffolding.
- A project-local notation map already exists, which lowers cross-chapter symbol drift risk.
- Metadata already marks the project as a plausible house-style candidate.

### Weaknesses
- None

### Recommended Actions
- Tag derivation-heavy sections explicitly so they do not get lost in later refactors.
- Proceed to structured extraction of outlines, notation, and style samples.

### Style Samples: 3
- source_projects/self_authored/research-craft/evidence_and_evaluation/chapters/ch09_ml_evaluation.tex:104-122 - Shows motivation-first or contrastive framing.; Demonstrates structured mathematical exposition.; Fits the project's framing-oriented editorial role.; Fits the project's transition-oriented editorial role.
- source_projects/self_authored/research-craft/problem_framing_and_writing/chapters/ch09_titles_abstracts_intros.tex:67-78 - Shows motivation-first or contrastive framing.; Demonstrates structured mathematical exposition.; Fits the project's framing-oriented editorial role.
- source_projects/self_authored/research-craft/problem_framing_and_writing/chapters/ch10_figures_style_and_positioning.tex:80-88 - Shows motivation-first or contrastive framing.; Demonstrates structured mathematical exposition.; Fits the project's framing-oriented editorial role.

### Anti Patterns: 5
- source_projects/self_authored/research-craft/evidence_and_evaluation/chapters/ch07_benchmark_pathology.tex:17-19 - Strong prose alone is not enough here; the fragment is too light to stand in for full technical style.
- source_projects/self_authored/research-craft/evidence_and_evaluation/chapters/ch07_benchmark_pathology.tex:57-64 - Strong prose alone is not enough here; the fragment is too light to stand in for full technical style.
- source_projects/self_authored/research-craft/evidence_and_evaluation/chapters/ch14_casebook_failures.tex:66-73 - Strong prose alone is not enough here; the fragment is too light to stand in for full technical style.
- source_projects/self_authored/research-craft/evidence_and_evaluation/chapters/ch02_causal_framing.tex:148-155 - Potentially good prose, but not distinctive enough for strict house-style curation.
- source_projects/self_authored/research-craft/evidence_and_evaluation/chapters/ch08_systems_measurement.tex:126-133 - Strong prose alone is not enough here; the fragment is too light to stand in for full technical style.
