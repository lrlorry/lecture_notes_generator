# Heuristic Rewrite Backlog: sml

Assessment mode: heuristic rewrite backlog
Engine: MockModelClient
Authoritative: no

## Limitations
- This backlog is derived from heuristic preflight and should be treated as rewrite planning support.
- A task appearing here does not by itself authorize content production past the repo's phase gates.

Project type: course_driven
Advisory only: yes
Gating status: advisory_pilot_only

## Backlog Summary
Statistical Machine Learning is currently in `advisory_pilot_only` mode. Its primary value remains course_knowledge_source, course_structure_reference. The backlog now contains 2 immediate tasks, 3 deferred tasks, and 3 pilot candidates.

## Recommended Rewrite Mode
Keep rewrites narrow and provenance-aware: finish SOURCE mapping, then test only small advisory pilots tied to imported course assets.

## Sequencing Notes
- Burn down P0 items before starting any broad rewrite pass.
- Use deferred tasks to shape the second wave after the first structural pass is stable.
- Choose pilot candidates only after their listed prerequisite workstreams are complete.

## Immediate Backlog
### [P1] Teachability lags behind content density
- Workstream: pedagogy_pass
- Objective: Add more motivation-first transitions, local recaps, and explicit 'why this matters' moments before dense sections.
- Target files: source_projects/course_driven/sml/derived_latex/00a_sml_compact_master_review.tex
- Source finding: source_projects/course_driven/sml/derived_latex/00a_sml_compact_master_review.tex:156-167 [pedagogy_reviewer]
- Depends on: sync_and_provenance
- Success signal: dense sections now include motivation, recap, and why-this-matters transitions.

### [P1] Formal scaffolding is light relative to the derivation burden
- Workstream: rigor_scaffold
- Objective: Decide which derivation-heavy sections should become formal theorem/proof units and which should remain expository.
- Target files: source_projects/course_driven/sml/derived_latex/02_probability_gaussian_mle_toolkit.tex
- Source finding: source_projects/course_driven/sml/derived_latex/02_probability_gaussian_mle_toolkit.tex:derivation sections [theorem_referee]
- Depends on: sync_and_provenance
- Success signal: derivation-heavy sections are clearly split into formal results versus expository narrative.

## Deferred Backlog
### [P1] Example inventory is too thin for a flagship learning manuscript
- Workstream: example_pass
- Objective: Identify chapter-by-chapter example obligations and tag the best existing worked examples before adding new ones.
- Target files: source_projects/course_driven/sml/derived_latex/03_linear_regression_core.tex
- Source finding: source_projects/course_driven/sml/derived_latex/03_linear_regression_core.tex:example coverage [example_designer]
- Depends on: sync_and_provenance
- Success signal: key concepts have concrete worked examples or example obligations recorded.

### [P2] Too few passages currently model top-tier explanatory rhythm
- Workstream: pedagogy_pass
- Objective: Promote a few gold-standard explanatory sections and use them as local models during revision.
- Target files: source_projects/course_driven/sml/derived_latex/00_sml_worldview.tex
- Source finding: source_projects/course_driven/sml/derived_latex/00_sml_worldview.tex:32-34 [pedagogy_reviewer]
- Depends on: sync_and_provenance
- Success signal: dense sections now include motivation, recap, and why-this-matters transitions.

### [P3] Transferable style signal is thinner than the manuscript surface suggests
- Workstream: editorial_cleanup
- Objective: Curate stronger canonical passages and reduce locally strong but globally non-transferable exposition patterns.
- Target files: source_projects/course_driven/sml/derived_latex/00_sml_worldview.tex
- Source finding: source_projects/course_driven/sml/derived_latex/00_sml_worldview.tex:32-34 [chief_editor]
- Depends on: sync_and_provenance
- Success signal: the issue behind 'Transferable style signal is thinner than the manuscript surface suggests' no longer blocks the next rewrite phase.

## Pilot Candidates
### source_projects/course_driven/sml/derived_latex/00a_sml_compact_master_review.tex
- Why this candidate: Shows motivation-first or contrastive framing.
- Pilot mode: after_blockers
- Allowed after: None

### source_projects/course_driven/sml/derived_latex/03_linear_regression_core.tex
- Why this candidate: High structural density with 1 sections, 0 theorem-like blocks, and 863 lines.
- Pilot mode: after_blockers
- Allowed after: None

### source_projects/course_driven/sml/derived_latex/02_probability_gaussian_mle_toolkit.tex
- Why this candidate: High structural density with 1 sections, 0 theorem-like blocks, and 704 lines.
- Pilot mode: after_blockers
- Allowed after: None
