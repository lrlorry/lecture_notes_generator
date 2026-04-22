# Heuristic Rewrite Backlog: vector-database-internals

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
Vector Database Internals and Hybrid Query Processing is currently in `blockers_first` mode. Its primary value remains general manuscript source. The backlog now contains 1 immediate tasks, 0 deferred tasks, and 2 pilot candidates.

## Recommended Rewrite Mode
Burn down structural blockers first, then choose one narrow pilot rewrite.

## Sequencing Notes
- Burn down P0 items before starting any broad rewrite pass.
- Choose pilot candidates only after their listed prerequisite workstreams are complete.

## Immediate Backlog
### [P0] Formal scaffolding is light relative to the derivation burden
- Workstream: rigor_scaffold
- Objective: Decide which derivation-heavy sections should become formal theorem/proof units and which should remain expository.
- Target files: source_projects/self_authored/vector-database-internals/vector_database_internals.tex
- Source finding: source_projects/self_authored/vector-database-internals/vector_database_internals.tex:derivation sections [theorem_referee]
- Depends on: None
- Success signal: derivation-heavy sections are clearly split into formal results versus expository narrative.

## Deferred Backlog
- None

## Pilot Candidates
### source_projects/self_authored/vector-database-internals/vector_database_internals.tex
- Why this candidate: Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.
- Pilot mode: after_blockers
- Allowed after: rigor_scaffold

### source_projects/self_authored/vector-database-internals/vector_database_internals/foundations/01_system_contract_and_data_model.tex
- Why this candidate: Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.
- Pilot mode: after_blockers
- Allowed after: rigor_scaffold
