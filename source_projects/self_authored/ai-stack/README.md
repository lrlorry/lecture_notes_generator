# AI Stack Knowledge Map

`AI Stack` is organized as four related books, but the internal tree is
deliberately topic-clustered rather than forced into one repeated chapter
template.

The four main PDFs now keep only the core lecture-note arc. Cross-volume
ancillary material such as shared laboratories, oral exam scaffolds, teaching
notes, and project blueprints should stay organized inside the grouped
subdirectories rather than reappearing as extra top-level compile entrypoints.

## Books

- `representation_geometry/`
  Focuses on representation priors, geometric failure modes, and system
  consequences for retrieval.
- `modern_retrieval/`
  Focuses on candidate generation, fusion, interaction, evaluation, and RAG
  evidence flow.
- `sequential_decision/`
  Focuses on feedback mechanisms, dynamic control, and decision-making under
  budgets, drift, and system constraints.
- `llm_rag_systems/`
  Focuses on the inference stack, retrieval interfaces, and agentic control.

## Directory Principle

Within each book, chapters are grouped by knowledge role instead of being left
as a flat `ch01/ch02/...` sequence. The goal is for the filesystem tree to
communicate the learning arc directly:

- early directories establish primitives and problem setup
- middle directories collect failure modes, interfaces, or control logic
- later directories hold system consequences or frontier questions

## Practical Use

- Use the four top-level volume `*.tex` files as the canonical compile
  entrypoints.
- Use the grouped subdirectories when adding new material so chapters extend an
  existing knowledge arc instead of recreating a generic template.
- If a new chapter does not fit a current cluster, prefer creating a new
  thematic subdirectory over forcing every book back into the same shape.
