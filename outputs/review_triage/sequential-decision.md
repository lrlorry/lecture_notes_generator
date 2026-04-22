# Heuristic Review Triage: sequential-decision

Assessment mode: heuristic triage
Engine: MockModelClient
Authoritative: no

## Limitations
- This triage is derived from heuristic preflight findings rather than an authoritative full-manuscript editorial review.
- Buckets and readiness labels should be treated as planning aids, not final publication decisions.

Project type: self_authored
Advisory only: no
Rewrite readiness: limited_pilot_only

## Triage Summary
Sequential Decision for AI Systems currently sits at `limited_pilot_only` with 0 must-fix, 1 should-fix, and 2 style-only items. Treat its primary value as general manuscript source while the backlog is burned down.

## Recommended Next Step
Start with the highest-value follow-up issue: Promote a few gold-standard explanatory sections and use them as local models during revision.

## Must Fix
- None

## Should Fix
### [medium] Too few passages currently model top-tier explanatory rhythm
- Reviewer: pedagogy_reviewer
- File: source_projects/self_authored/sequential-decision/sequential_decision/dynamic_control/03_bellman_control.tex
- Line Hint: 43-53
- Why now: This should be addressed before broad rollout, but it is not the first hard gate.
- Recommended fix: Promote a few gold-standard explanatory sections and use them as local models during revision.

## Style Only
### [medium] House-style sample pool is still too noisy
- Reviewer: style_guardian
- File: source_projects/self_authored/sequential-decision/sequential_decision/dynamic_control/03_bellman_control.tex
- Line Hint: 43-53
- Why now: This mainly affects style transfer quality and can follow after structural cleanup.
- Recommended fix: Curate a smaller but cleaner set of gold-standard passages before wider style transfer.

### [medium] Transferable style signal is thinner than the manuscript surface suggests
- Reviewer: chief_editor
- File: source_projects/self_authored/sequential-decision/sequential_decision/dynamic_control/03_bellman_control.tex
- Line Hint: 43-53
- Why now: This mainly affects style transfer quality and can follow after structural cleanup.
- Recommended fix: Curate stronger canonical passages and reduce locally strong but globally non-transferable exposition patterns.
