# Heuristic Rewrite Backlog: sequential-decision

Assessment mode: heuristic rewrite backlog
Engine: MockModelClient
Authoritative: no

## Limitations
- This backlog is derived from heuristic preflight and should be treated as rewrite planning support.
- A task appearing here does not by itself authorize content production past the repo's phase gates.

Project type: self_authored
Advisory only: no
Gating status: blockers_first

## Backlog Summary
Sequential Decision for AI Systems is currently in `blockers_first` mode. Its primary value remains general manuscript source. The backlog now contains 1 immediate tasks, 2 deferred tasks, and 2 pilot candidates.

## Recommended Rewrite Mode
Burn down structural blockers first, then choose one narrow pilot rewrite.

## Sequencing Notes
- Burn down P0 items before starting any broad rewrite pass.
- Use deferred tasks to shape the second wave after the first structural pass is stable.
- Choose pilot candidates only after their listed prerequisite workstreams are complete.

## Immediate Backlog
### [P2] Too few passages currently model top-tier explanatory rhythm
- Workstream: pedagogy_pass
- Objective: Promote a few gold-standard explanatory sections and use them as local models during revision.
- Target files: source_projects/self_authored/sequential-decision/sequential_decision/dynamic_control/03_bellman_control.tex
- Source finding: source_projects/self_authored/sequential-decision/sequential_decision/dynamic_control/03_bellman_control.tex:43-53 [pedagogy_reviewer]
- Depends on: notation_map
- Success signal: dense sections now include motivation, recap, and why-this-matters transitions.

## Deferred Backlog
### [P3] House-style sample pool is still too noisy
- Workstream: style_curation
- Objective: Curate a smaller but cleaner set of gold-standard passages before wider style transfer.
- Target files: source_projects/self_authored/sequential-decision/sequential_decision/dynamic_control/03_bellman_control.tex
- Source finding: source_projects/self_authored/sequential-decision/sequential_decision/dynamic_control/03_bellman_control.tex:43-53 [style_guardian]
- Depends on: notation_map
- Success signal: a small, clean set of reusable style samples exists without obvious anti-pattern bleed.

### [P3] Transferable style signal is thinner than the manuscript surface suggests
- Workstream: editorial_cleanup
- Objective: Curate stronger canonical passages and reduce locally strong but globally non-transferable exposition patterns.
- Target files: source_projects/self_authored/sequential-decision/sequential_decision/dynamic_control/03_bellman_control.tex
- Source finding: source_projects/self_authored/sequential-decision/sequential_decision/dynamic_control/03_bellman_control.tex:43-53 [chief_editor]
- Depends on: None
- Success signal: the issue behind 'Transferable style signal is thinner than the manuscript surface suggests' no longer blocks the next rewrite phase.

## Pilot Candidates
### source_projects/self_authored/sequential-decision/sequential_decision.tex
- Why this candidate: Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.
- Pilot mode: after_blockers
- Allowed after: None

### source_projects/self_authored/sequential-decision/sequential_decision/dynamic_control/04_policy_optimization.tex
- Why this candidate: Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.
- Pilot mode: after_blockers
- Allowed after: None
