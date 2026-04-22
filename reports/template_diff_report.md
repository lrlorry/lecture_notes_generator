# Template Diff Pipeline Report

## Review Board: phase2_template_unification
- Chief Editor - Global coherence, quality bar, chapter pacing, redundancy removal, final accept/reject judgment.
- Notation Guardian - Symbols, macros, terminology, theorem naming, cross-project consistency.
- Production Editor - Template hygiene, entrypoints, preamble discipline, figures, tables, buildability.
- Style Guardian - House-style candidacy, reusable exposition patterns, anti-pattern detection.

## Shared Patterns
- Common package backbone across multiple projects: ../shared-latex/notes-common, amsmath, amssymb, amsthm, appendix, array, bm, booktabs, cleveref, csquotes, enumitem, fancyhdr.
- sml already centralizes part of its local style in shared files: source_projects/course_driven/sml/derived_latex/sml_style.tex.
- embedding-design already centralizes part of its local style in shared files: source_projects/self_authored/embedding-design/../shared-latex/notes-common.sty.
- embedding-geometry already centralizes part of its local style in shared files: source_projects/self_authored/embedding-geometry/../shared-latex/notes-common.sty.
- ann-index-design already centralizes part of its local style in shared files: source_projects/self_authored/ann-index-design/../shared-latex/notes-common.sty.
- gpu-vector-search already centralizes part of its local style in shared files: source_projects/self_authored/gpu-vector-search/../shared-latex/notes-common.sty.
- vector-database-internals already centralizes part of its local style in shared files: source_projects/self_authored/vector-database-internals/../shared-latex/notes-common.sty.
- modern-retrieval already centralizes part of its local style in shared files: source_projects/self_authored/modern-retrieval/../shared-latex/notes-common.sty.
- sequential-decision already centralizes part of its local style in shared files: source_projects/self_authored/sequential-decision/../shared-latex/notes-common.sty.
- llm-rag-systems already centralizes part of its local style in shared files: source_projects/self_authored/llm-rag-systems/../shared-latex/notes-common.sty.
- research-craft already centralizes part of its local style in shared files: source_projects/self_authored/research-craft/common/preamble.tex.

## Conflicting Macros
- None

## Theorem Environment Differences
- sml: environments=none, numbering=unknown.
- dl: environments=none, numbering=unknown.
- hd-foundations: environments=corollary, definition, example, lemma, proposition, remark, theorem, numbering=\newtheorem{corollary}[theorem]{推论}, \newtheorem{definition}[theorem]{定义}, \newtheorem{example}[theorem]{例}, \newtheorem{lemma}[theorem]{引理}, \newtheorem{proposition}[theorem]{命题}, \newtheorem{remark}[theorem]{注记}, \newtheorem{theorem}{定理}[section].
- retrieval-systems: environments=definition, example, lemma, proposition, remark, numbering=\newtheorem{definition}{Definition}[chapter], \newtheorem{example}[definition]{Example}, \newtheorem{lemma}[definition]{Lemma}, \newtheorem{proposition}[definition]{Proposition}, \newtheorem{remark}[definition]{Remark}.
- embedding-design: environments=definition, example, lemma, proposition, remark, theorem, numbering=\newtheorem{definition}{Definition}[chapter], \newtheorem{example}[definition]{Example}, \newtheorem{lemma}[definition]{Lemma}, \newtheorem{proposition}[definition]{Proposition}, \newtheorem{remark}[definition]{Remark}, \newtheorem{theorem}[definition]{Theorem}.
- embedding-geometry: environments=definition, example, lemma, proposition, remark, theorem, numbering=\newtheorem{definition}{Definition}[chapter], \newtheorem{example}[definition]{Example}, \newtheorem{lemma}[definition]{Lemma}, \newtheorem{proposition}[definition]{Proposition}, \newtheorem{remark}[definition]{Remark}, \newtheorem{theorem}[definition]{Theorem}.
- ann-index-design: environments=definition, example, lemma, proposition, remark, theorem, numbering=\newtheorem{definition}{Definition}[chapter], \newtheorem{example}[definition]{Example}, \newtheorem{lemma}[definition]{Lemma}, \newtheorem{proposition}[definition]{Proposition}, \newtheorem{remark}[definition]{Remark}, \newtheorem{theorem}[definition]{Theorem}.
- gpu-vector-search: environments=definition, example, lemma, proposition, remark, theorem, numbering=\newtheorem{definition}{Definition}[chapter], \newtheorem{example}[definition]{Example}, \newtheorem{lemma}[definition]{Lemma}, \newtheorem{proposition}[definition]{Proposition}, \newtheorem{remark}[definition]{Remark}, \newtheorem{theorem}[definition]{Theorem}.
- vector-database-internals: environments=definition, example, lemma, proposition, remark, theorem, numbering=\newtheorem{definition}{Definition}[chapter], \newtheorem{example}[definition]{Example}, \newtheorem{lemma}[definition]{Lemma}, \newtheorem{proposition}[definition]{Proposition}, \newtheorem{remark}[definition]{Remark}, \newtheorem{theorem}[definition]{Theorem}.
- modern-retrieval: environments=definition, example, lemma, proposition, remark, theorem, numbering=\newtheorem{definition}{Definition}[chapter], \newtheorem{example}[definition]{Example}, \newtheorem{lemma}[definition]{Lemma}, \newtheorem{proposition}[definition]{Proposition}, \newtheorem{remark}[definition]{Remark}, \newtheorem{theorem}[definition]{Theorem}.
- sequential-decision: environments=definition, example, lemma, proposition, remark, theorem, numbering=\newtheorem{definition}{Definition}[chapter], \newtheorem{example}[definition]{Example}, \newtheorem{lemma}[definition]{Lemma}, \newtheorem{proposition}[definition]{Proposition}, \newtheorem{remark}[definition]{Remark}, \newtheorem{theorem}[definition]{Theorem}.
- llm-rag-systems: environments=definition, example, lemma, proposition, remark, theorem, numbering=\newtheorem{definition}{Definition}[chapter], \newtheorem{example}[definition]{Example}, \newtheorem{lemma}[definition]{Lemma}, \newtheorem{proposition}[definition]{Proposition}, \newtheorem{remark}[definition]{Remark}, \newtheorem{theorem}[definition]{Theorem}.
- research-craft: environments=definition, example, lemma, proposition, remark, numbering=\newtheorem{definition}{Definition}[chapter], \newtheorem{example}[definition]{Example}, \newtheorem{lemma}[definition]{Lemma}, \newtheorem{proposition}[definition]{Proposition}, \newtheorem{remark}[definition]{Remark}.

## Compile Entry Differences
- sml: entrypoints=1, documentclasses=ctexart[11pt,a4paper,fontset=fandol], shared_style_files=1.
- dl: entrypoints=1, documentclasses=ctexart[11pt,a4paper,fontset=fandol], shared_style_files=0.
- hd-foundations: entrypoints=2, documentclasses=ctexart[12pt,a4paper,fontset=fandol], shared_style_files=0.
- retrieval-systems: entrypoints=1, documentclasses=ctexbook[11pt,a4paper,openany,fontset=fandol], shared_style_files=0.
- embedding-design: entrypoints=1, documentclasses=ctexbook[11pt,openany,oneside,fontset=fandol], shared_style_files=1.
- embedding-geometry: entrypoints=1, documentclasses=ctexbook[11pt,openany,oneside,fontset=fandol], shared_style_files=1.
- ann-index-design: entrypoints=1, documentclasses=ctexbook[11pt,openany,oneside,fontset=fandol], shared_style_files=1.
- gpu-vector-search: entrypoints=1, documentclasses=ctexbook[11pt,openany,oneside,fontset=fandol], shared_style_files=1.
- vector-database-internals: entrypoints=1, documentclasses=ctexbook[11pt,openany,oneside,fontset=fandol], shared_style_files=1.
- modern-retrieval: entrypoints=1, documentclasses=ctexbook[11pt,openany,oneside,fontset=fandol], shared_style_files=1.
- sequential-decision: entrypoints=1, documentclasses=ctexbook[11pt,openany,oneside,fontset=fandol], shared_style_files=1.
- llm-rag-systems: entrypoints=1, documentclasses=ctexbook[11pt,openany,oneside,fontset=fandol], shared_style_files=1.
- research-craft: entrypoints=2, documentclasses=ctexbook[UTF8,oneside,11pt,fontset=fandol], shared_style_files=1.

## Unification Recommendations
- Start unification from shared package layout because macro conflicts are currently limited.
- Separate transferable house-style primitives from project-specific rhetorical box vocabularies.
- Prefer shared preamble fragments plus local extensions over monolithic project main files.
- Preserve both article-like and book-like entrypoints; unify shared preamble fragments instead of forcing one documentclass.
- Keep course-driven projects on a lighter-touch path: align macros and theorem names, but do not erase course-specific structure.
