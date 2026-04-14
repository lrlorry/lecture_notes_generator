# DL Notation Map

Last updated: 2026-04-14

## Scope

This map records the current normalization boundary between course-origin
notation, code-oriented lab material, and the repo-level deep learning
manuscript.

## Current Macro Ownership

- `\E`, `\Var`, `\Cov`, `\argmin`, `\argmax`, and `\dd` follow the local
  course-derived LaTeX style in `derived_latex/main.tex`.
- `\dd` is reserved for the differential symbol `\,\mathrm{d}`.
- Framework-specific naming should stay in prose or code comments rather than
  leaking into symbolic notation.

## Normalization Rules

- When labs or notebooks use implementation-driven names that differ from the
  note text, keep the executable artifact unchanged and normalize only in the
  derived manuscript.
- Record framework or version assumptions whenever a code-linked explanation is
  imported from notebooks or lab files.
- Tutorials are currently documented as a machine-local gap; this should remain
  explicit in sync logs rather than silently assumed away.

## Reuse Boundary

- Use this project as a knowledge and structure source first.
- Do not promote notebook-flavored naming or slide-specific notation into the
  repo-wide house style by default.
