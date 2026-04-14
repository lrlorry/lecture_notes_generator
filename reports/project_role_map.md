# Project Role Map

This note records what each project should contribute to the repository during
Phase 1-3. The goal is to stop later agents from treating every manuscript as a
generic template source.

## Core Rule

- `sml` and `dl` are course-driven projects: reuse them for knowledge and
  structure after sync, not as default house-style authorities.
- `hd-foundations` is the rigor anchor: learn theorem skeletons and derivation
  discipline from it, but do not promote repetitive expanded sections into
  style samples by default.
- `retrieval-systems` is the systems anchor: learn ANN, retrieval, diagnostic,
  and appendix patterns from it, but sample its domain-specific prose
  selectively.
- `ai-stack` is the learning-oriented knowledge-map project: learn chapter
  scaffolding and multi-volume sequencing from it, but do not mistake its
  current structure quality for content completeness.
- `research-craft` is the prose-and-framing anchor: learn introductions,
  transitions, and claim discipline from it, but do not treat it as the default
  template for dense technical exposition.

## By Project

### sml

- Best for: statistical ML knowledge coverage and course-aligned topic order.
- Reuse bias: knowledge source and structure source after upstream mapping is
  recorded.
- Avoid by default: house-style extraction before raw sources and sync history
  are in place.

### dl

- Best for: deep learning concept coverage and concept-to-lab ordering.
- Reuse bias: knowledge source and structure source after code and lab mapping
  is recorded.
- Avoid by default: house-style extraction before notebook and lab drift are
  understood.

### hd-foundations

- Best for: definitions, theorem scaffolds, derivations, and notation
  discipline.
- Reuse bias: pull high-signal sections from the compact edition first.
- Avoid by default: using later repeated expansions as representative house
  style.

### retrieval-systems

- Best for: retrieval/ANN systems explanation, casebooks, and diagnostic
  appendices.
- Reuse bias: treat it as the engineering complement to `hd-foundations`.
- Avoid by default: promoting highly domain-shaped profiling prose into global
  style rules.

### ai-stack

- Best for: multi-volume organization, chapter openings, and learning-oriented
  topic maps.
- Reuse bias: treat it as a structure source and knowledge-map source.
- Avoid by default: assuming current chapters are fully developed exemplars of
  content density or example design.

### research-craft

- Best for: framing, transitions, chapter openings, and rhetorical discipline.
- Reuse bias: extract prose samples, not notation or deep technical standards.
- Avoid by default: using it alone to define the repository's technical house
  style.

## Editorial Consequences

- When extracting `style_samples`, bias toward `research-craft` for prose,
  `hd-foundations` for rigor, and selective passages from `ai-stack` for
  chapter framing.
- When extracting `anti_patterns`, flag repetitive expanded exposition in
  `hd-foundations` and underdeveloped skeletal sections in `ai-stack` and
  `research-craft`.
- When planning Phase 4 rewrites, use `ai-stack` and `research-craft` as
  structure references only after confirming the target chapter also has enough
  technical payload from `hd-foundations`, `retrieval-systems`, or synced
  course projects.
