# SML Notation Map

Last updated: 2026-04-23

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

## Week 7 Additions

- `\pi_k` denotes the `k`-th mixing coefficient in a mixture model and must
  satisfy `\pi_k \ge 0` and `\sum_k \pi_k = 1`.
- `z_n` or its one-hot expansion `z_{nk}` denotes the hidden component
  assignment for sample `x_n`; in prose we describe it as the latent assignment
  variable rather than a visible class label.
- `r_{nk}` denotes the responsibility
  `p(z_n = k \mid x_n, \theta)` and should be described as a posterior soft
  assignment, not as a prior mixing weight.
- `N_k = \sum_n r_{nk}` denotes the effective sample count assigned to
  component `k` during the EM re-estimation step.
- `(\mu_k, \Sigma_k)` remain the mean and covariance of the `k`-th Gaussian
  component; week 7 does not introduce a new notation override for these
  objects, but it does require keeping component indices explicit.

## Reuse Boundary

- Treat this notation map as a derivative-project compatibility layer.
- Do not export course-specific symbol choices into repo-wide house style
  without an explicit cross-project decision.
