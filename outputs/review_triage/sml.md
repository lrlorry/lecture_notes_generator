# Heuristic Review Triage: sml

Assessment mode: heuristic triage
Engine: MockModelClient
Authoritative: no

## Limitations
- This triage is derived from heuristic preflight findings rather than an authoritative full-manuscript editorial review.
- Buckets and readiness labels should be treated as planning aids, not final publication decisions.

Project type: course_driven
Advisory only: yes
Rewrite readiness: limited_pilot_only

## Triage Summary
Statistical Machine Learning remains advisory-only at `limited_pilot_only`. The source archive is now seeded, but the project still has 4 should-fix and 1 style-only issues before broader rewrite work.

## Recommended Next Step
Keep this course project advisory-only and start with the highest-value follow-up issue: Add more motivation-first transitions, local recaps, and explicit 'why this matters' moments before dense sections.

## Must Fix
- None

## Should Fix
### [high] Teachability lags behind content density
- Reviewer: pedagogy_reviewer
- File: source_projects/course_driven/sml/derived_latex/00a_sml_compact_master_review.tex
- Line Hint: 160-171
- Why now: This should be addressed before broad rollout, but it is not the first hard gate.
- Recommended fix: Add more motivation-first transitions, local recaps, and explicit 'why this matters' moments before dense sections.

### [high] Formal scaffolding is light relative to the derivation burden
- Reviewer: theorem_referee
- File: source_projects/course_driven/sml/derived_latex/02_probability_gaussian_mle_toolkit.tex
- Line Hint: derivation sections
- Why now: This should be addressed before broad rollout, but it is not the first hard gate.
- Recommended fix: Decide which derivation-heavy sections should become formal theorem/proof units and which should remain expository.

### [high] Example inventory is too thin for a flagship learning manuscript
- Reviewer: example_designer
- File: source_projects/course_driven/sml/derived_latex/03_linear_regression_core.tex
- Line Hint: example coverage
- Why now: This should be addressed before broad rollout, but it is not the first hard gate.
- Recommended fix: Identify chapter-by-chapter example obligations and tag the best existing worked examples before adding new ones.

### [medium] Too few passages currently model top-tier explanatory rhythm
- Reviewer: pedagogy_reviewer
- File: source_projects/course_driven/sml/derived_latex/00a_sml_compact_master_review.tex
- Line Hint: 173-178
- Why now: This should be addressed before broad rollout, but it is not the first hard gate.
- Recommended fix: Promote a few gold-standard explanatory sections and use them as local models during revision.

## Style Only
### [medium] Transferable style signal is thinner than the manuscript surface suggests
- Reviewer: chief_editor
- File: source_projects/course_driven/sml/derived_latex/00a_sml_compact_master_review.tex
- Line Hint: 173-178
- Why now: This mainly affects style transfer quality and can follow after structural cleanup.
- Recommended fix: Curate stronger canonical passages and reduce locally strong but globally non-transferable exposition patterns.
