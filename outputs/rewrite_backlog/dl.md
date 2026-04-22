# Heuristic Rewrite Backlog: dl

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
Deep Learning is currently in `advisory_pilot_only` mode. Its primary value remains course_knowledge_source, course_structure_reference. The backlog now contains 2 immediate tasks, 2 deferred tasks, and 2 pilot candidates.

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
- Target files: source_projects/course_driven/dl/derived_latex/00a_compact_review.tex
- Source finding: source_projects/course_driven/dl/derived_latex/00a_compact_review.tex:12-19 [pedagogy_reviewer]
- Depends on: sync_and_provenance
- Success signal: dense sections now include motivation, recap, and why-this-matters transitions.

### [P1] Example inventory is too thin for a flagship learning manuscript
- Workstream: example_pass
- Objective: Identify chapter-by-chapter example obligations and tag the best existing worked examples before adding new ones.
- Target files: source_projects/course_driven/dl/derived_latex/07_sequence_models_and_language.tex
- Source finding: source_projects/course_driven/dl/derived_latex/07_sequence_models_and_language.tex:example coverage [example_designer]
- Depends on: sync_and_provenance
- Success signal: key concepts have concrete worked examples or example obligations recorded.

## Deferred Backlog
### [P1] System-facing examples may drift away from actual executable reality
- Workstream: systems_bridge_pass
- Objective: Version-track the notebook and framework assumptions behind system-facing examples.
- Target files: None
- Source finding: source_projects/course_driven/dl/project_meta.yaml:course sync [systems_bridge_reviewer]
- Depends on: sync_and_provenance
- Success signal: theory-to-system claims are tied to concrete mechanisms and engineering constraints.

### [P2] Example fidelity cannot yet be trusted against upstream course assets
- Workstream: sync_and_provenance
- Objective: Validate examples against imported raw sources once the upstream archive is complete.
- Target files: None
- Source finding: source_projects/course_driven/dl/project_meta.yaml:course sync [example_designer]
- Depends on: None
- Success signal: raw_sources, sync_log, and source mapping are complete enough for trusted downstream review.

## Pilot Candidates
### source_projects/course_driven/dl/derived_latex/00a_compact_review.tex
- Why this candidate: Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.
- Pilot mode: after_blockers
- Allowed after: None

### source_projects/course_driven/dl/derived_latex/09_attention_and_transformers.tex
- Why this candidate: Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.
- Pilot mode: after_blockers
- Allowed after: None
