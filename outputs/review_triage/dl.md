# Heuristic Review Triage: dl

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
Deep Learning remains advisory-only at `limited_pilot_only`. The source archive is now seeded, but the project still has 4 should-fix and 0 style-only issues before broader rewrite work.

## Recommended Next Step
Keep this course project advisory-only and start with the highest-value follow-up issue: Add more motivation-first transitions, local recaps, and explicit 'why this matters' moments before dense sections.

## Must Fix
- None

## Should Fix
### [high] Teachability lags behind content density
- Reviewer: pedagogy_reviewer
- File: source_projects/course_driven/dl/derived_latex/00a_compact_review.tex
- Line Hint: 12-19
- Why now: This should be addressed before broad rollout, but it is not the first hard gate.
- Recommended fix: Add more motivation-first transitions, local recaps, and explicit 'why this matters' moments before dense sections.

### [high] Example inventory is too thin for a flagship learning manuscript
- Reviewer: example_designer
- File: source_projects/course_driven/dl/derived_latex/07_sequence_models_and_language.tex
- Line Hint: example coverage
- Why now: This should be addressed before broad rollout, but it is not the first hard gate.
- Recommended fix: Identify chapter-by-chapter example obligations and tag the best existing worked examples before adding new ones.

### [high] System-facing examples may drift away from actual executable reality
- Reviewer: systems_bridge_reviewer
- File: source_projects/course_driven/dl/project_meta.yaml
- Line Hint: course sync
- Why now: This should be addressed before broad rollout, but it is not the first hard gate.
- Recommended fix: Version-track the notebook and framework assumptions behind system-facing examples.

### [medium] Example fidelity cannot yet be trusted against upstream course assets
- Reviewer: example_designer
- File: source_projects/course_driven/dl/project_meta.yaml
- Line Hint: course sync
- Why now: This should be addressed before broad rollout, but it is not the first hard gate.
- Recommended fix: Validate examples against imported raw sources once the upstream archive is complete.

## Style Only
- None
