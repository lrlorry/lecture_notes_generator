# SML Notation Map

Last updated: 2026-04-14

## Scope

This map records the current normalization boundary between course-origin
notation and repo-level notation for the Statistical Machine Learning project.

## Current Macro Ownership

- `\E`, `\Var`, `\Cov`, `\Bernoulli`, `\argmin`, `\argmax`, and `\dd` follow
  the local course-derived style files in `derived_latex/`.
- `\dd` is treated as the differential symbol `\,\mathrm{d}`, not as a
  derivative-taking macro.

## Normalization Rules

- When raw course slides use alternate symbols, keep the raw asset unchanged and
  normalize only in `derived_latex/`.
- Record symbol mismatches in sync notes when a newly imported PPT or notebook
  uses notation that diverges from the repo manuscript.
- Tutorials and notebooks are part of the practical source stream; “labs” is
  currently a documented gap, not an implicitly missing archive class.

## Reuse Boundary

- Treat this notation map as a derivative-project compatibility layer.
- Do not export course-specific symbol choices into repo-wide house style
  without an explicit cross-project decision.
