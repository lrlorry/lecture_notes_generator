# Course Sync Pipeline Report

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

### Risk Buckets
#### notation_guardian
- Course notation may diverge from repo macros, creating silent inconsistency across derived chapters.

### Update Risk Points
- SML has higher notation drift risk because course symbols may diverge from repo macros.

### Recommended Actions
- Treat SOURCE comments and mapping metadata as required before trusting downstream reuse.
- Record symbol mappings whenever course notation differs from repo macros.
- Continue chapter-to-source mapping at finer granularity using SOURCE comments.

### Likely Missing Materials
- None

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

### Risk Buckets
#### systems_bridge_reviewer
- Notebook and framework drift can silently break the link between conceptual notes and actual system behavior.
#### example_designer
- Code-linked examples may age badly if notebook assumptions are not version-tracked.

### Update Risk Points
- DL has notebook/code drift risk because derived notes may depend on changing framework behavior.

### Recommended Actions
- Treat SOURCE comments and mapping metadata as required before trusting downstream reuse.
- Review notebook-derived code snippets whenever labs or notebooks change.
- Continue chapter-to-source mapping at finer granularity using SOURCE comments.

### Likely Missing Materials
- None
