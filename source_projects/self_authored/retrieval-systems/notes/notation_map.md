# Retrieval Systems Notation Map

Last updated: 2026-04-14

## Scope

This project is a systems-facing manuscript. Its notation map exists to keep
performance, latency, and throughput language stable while avoiding accidental
collision with the more math-heavy notation used in `hd-foundations`.

## Canonical Symbol Ownership

- `\AI`, `\IPC`, `\QPS`, `\lat`, `\bw` are owned by `retrieval_systems.tex`.
- These macros represent systems metrics or hardware-facing quantities, not
  abstract theorem objects.
- Keep ANN / retrieval terminology in plain language unless a formula truly
  needs a macro-level symbol.

## Stability Rules

- Use `QPS`, latency, bandwidth, and IPC consistently when comparing system
  bottlenecks across chapters.
- Reserve symbol-heavy notation for places where it clarifies a mechanism;
  otherwise prefer explicit systems language.
- When a chapter borrows math notation for recall, ranking, or score functions,
  align to repo-level macros instead of inventing new retrieval-only aliases.

## Reuse Boundary

- Reuse this project for systems diagnostics, casebooks, and engineering
  scaffolds.
- Do not let its profiling shorthand become the default notation source for
  unrelated theoretical projects.
