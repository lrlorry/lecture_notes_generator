# Research Craft Notation Map

Last updated: 2026-04-14

## Scope

This project is prose-heavy, so notation discipline matters less for theorem
chains than for keeping evaluation, evidence, and framing terms stable across
both canonical volumes.

## Canonical Symbol Ownership

- `\Evidence`, `\Claim`, `\Question`, `\Hypothesis`, `\Risk` are owned by `common/preamble.tex`.
- These symbols name conceptual roles in the research workflow; they are not
  intended to override math-heavy manuscript notation in other projects.
- When a chapter needs probability or linear-algebra notation, prefer repo-wide
  macros from the active project template instead of inventing Research-Craft
  specific aliases.

## Language Stability Rules

- Keep “claim”, “evidence”, “question”, and “risk” aligned with the macro names
  above when the text switches between prose and schematic displays.
- Do not introduce theorem-style notation unless the chapter truly benefits from
  formal scaffolding; this project is primarily a framing and writing source.
- When importing paper examples, label the paper or venue explicitly instead of
  implying that the example is original to this manuscript.

## Reuse Boundary

- Reuse this project for openings, transitions, reviewer framing, and argument
  discipline.
- Do not treat this notation sheet as the authority for math-heavy manuscripts;
  `hd-foundations` remains the stronger notation anchor there.
