# Pilot Rewrite Selection: research-craft

Project type: self_authored
Pilot status: structure_only_after_blockers

## Selector Summary
Research Craft is best treated as a prose_style_source, framing_and_transition_reference. The selected pilot is source_projects/self_authored/research-craft/evidence_and_evaluation/chapters/ch09_ml_evaluation.tex, with status `structure_only_after_blockers`. Current style sample count is 0, so this pilot should be interpreted as a targeted rewrite experiment rather than a final house-style proof.

## Selected Pilot
### source_projects/self_authored/research-craft/evidence_and_evaluation/chapters/ch09_ml_evaluation.tex
- Pilot mode: structure_only
- Why this one: High structural density with 21 sections, 0 theorem-like blocks, and 116 lines.
- Rewrite goal: Use this chapter to test stronger framing, transitions, and claim discipline without over-expanding scope.
- Focus points: opening framing paragraph, section-to-section transitions, claim-evidence discipline
- Success signal: The chapter reads as a coherent argument with cleaner openings and transitions.

## Prerequisite Tasks
### [P0] Canonical entrypoint ambiguity
- Workstream: template_and_entrypoint_cleanup
- Objective: Make the canonical build path explicit and ensure review scripts target the authoritative manuscript only.
- Success signal: canonical entrypoints and local template responsibilities are explicit and stable.

### [P0] Formal scaffolding is light relative to the derivation burden
- Workstream: rigor_scaffold
- Objective: Decide which derivation-heavy sections should become formal theorem/proof units and which should remain expository.
- Success signal: derivation-heavy sections are clearly split into formal results versus expository narrative.

### [P0] Notation consistency is not yet stable enough for cross-project inheritance
- Workstream: notation_map
- Objective: Create a project-local notation map and resolve the highest-impact macro collisions before content-level cleanup.
- Success signal: symbol ownership and macro conventions are explicit and stable across the project.

### [P0] Notation pressure may undermine proof readability
- Workstream: notation_map
- Objective: Stabilize symbol ownership before deeper theorem-level review so derivations do not silently change meaning across sections.
- Success signal: symbol ownership and macro conventions are explicit and stable across the project.

## First Rewrite Tasks
### Rewrite the opening paragraph to foreground the chapter's governing question
- Objective: Anchor the chapter in a single framing problem rather than letting sections accumulate loosely.
- Scope: source_projects/self_authored/research-craft/evidence_and_evaluation/chapters/ch09_ml_evaluation.tex
- Success signal: The opening states the chapter's claim, stakes, and organizing lens.

### Tighten section transitions and signposting
- Objective: Make the prose move intentionally from one idea to the next.
- Scope: source_projects/self_authored/research-craft/evidence_and_evaluation/chapters/ch09_ml_evaluation.tex
- Success signal: A reader can follow the chapter's argument without losing the causal thread.

### Clarify claim-evidence discipline in the most important sections
- Objective: Ensure assertions are framed with enough local support and scope control.
- Scope: source_projects/self_authored/research-craft/evidence_and_evaluation/chapters/ch09_ml_evaluation.tex
- Success signal: Major claims are paired with explicit support or bounded language.

## Backup Pilots
### source_projects/self_authored/research-craft/evidence_and_evaluation/chapters/ch03_confounders_controls.tex
- Reason: High structural density with 20 sections, 0 theorem-like blocks, and 204 lines.

### source_projects/self_authored/research-craft/evidence_and_evaluation/chapters/ch06_uncertainty_bootstrap.tex
- Reason: High structural density with 20 sections, 0 theorem-like blocks, and 170 lines.

## Defer For Now
- Do not use this pilot as proof of house-style maturity; treat it as a structure or framing experiment first.
- Defer `Too few passages currently model top-tier explanatory rhythm` until after prerequisite blocker workstreams are complete.
- Defer `House-style sample pool is still too noisy` until after prerequisite blocker workstreams are complete.
- Defer `Transferable style signal is thinner than the manuscript surface suggests` until after prerequisite blocker workstreams are complete.
- Do not try to solve full technical-depth coverage in the same pilot as prose-framing cleanup.
