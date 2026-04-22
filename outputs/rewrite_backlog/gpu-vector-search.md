# Heuristic Rewrite Backlog: gpu-vector-search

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
GPU Vector Search and CUDA Acceleration is currently in `blockers_first` mode. Its primary value remains general manuscript source. The backlog now contains 1 immediate tasks, 1 deferred tasks, and 2 pilot candidates.

## Recommended Rewrite Mode
Burn down structural blockers first, then choose one narrow pilot rewrite.

## Sequencing Notes
- Burn down P0 items before starting any broad rewrite pass.
- Use deferred tasks to shape the second wave after the first structural pass is stable.
- Choose pilot candidates only after their listed prerequisite workstreams are complete.

## Immediate Backlog
### [P0] Formal scaffolding is light relative to the derivation burden
- Workstream: rigor_scaffold
- Objective: Decide which derivation-heavy sections should become formal theorem/proof units and which should remain expository.
- Target files: source_projects/self_authored/gpu-vector-search/gpu_vector_search.tex
- Source finding: source_projects/self_authored/gpu-vector-search/gpu_vector_search.tex:derivation sections [theorem_referee]
- Depends on: None
- Success signal: derivation-heavy sections are clearly split into formal results versus expository narrative.

## Deferred Backlog
### [P3] House-style sample pool is still too noisy
- Workstream: style_curation
- Objective: Curate a smaller but cleaner set of gold-standard passages before wider style transfer.
- Target files: source_projects/self_authored/gpu-vector-search/gpu_vector_search/foundations/01_cuda_mental_model_for_vector_search.tex
- Source finding: source_projects/self_authored/gpu-vector-search/gpu_vector_search/foundations/01_cuda_mental_model_for_vector_search.tex:13-13 [style_guardian]
- Depends on: notation_map
- Success signal: a small, clean set of reusable style samples exists without obvious anti-pattern bleed.

## Pilot Candidates
### source_projects/self_authored/gpu-vector-search/gpu_vector_search.tex
- Why this candidate: Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.
- Pilot mode: after_blockers
- Allowed after: rigor_scaffold

### source_projects/self_authored/gpu-vector-search/gpu_vector_search/indices/03_ivf_flat_ivf_pq_on_gpu.tex
- Why this candidate: Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.
- Pilot mode: after_blockers
- Allowed after: rigor_scaffold
