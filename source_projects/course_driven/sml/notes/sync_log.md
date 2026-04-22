# SML Sync Log

## 2026-04-14 - Initial raw-source archive seed

- Seeded `raw_sources/ppt/` from the current machine-local week slide drops.
- Seeded `raw_sources/tutor/` and `raw_sources/ipynb/` from the local tutorial repository.
- Seeded `raw_sources/assignments/` from the local assignment repository mirror.
- Recorded `raw_sources/labs/README.md` because no separate machine-local lab drop has been identified yet.
- Added `notes/notation_map.md` so course notation normalization can now be tracked explicitly.

## 2026-04-23 - Week 7 mixture models and EM sync

### 新增材料

- `raw_sources/ppt/w7/Week07 - 2026 week07 - mixture-models.pdf`

### 修改材料

- None.

### 对 derived_latex/ 的影响

- `derived_latex/main.tex`: 课程地图补入 Week 7，并接入两章新的 week7 内容。
- `derived_latex/00a_sml_compact_master_review.tex`: 开头精简版补入 week7 的 Mixture Models / EM 压缩回顾，并将“前六周”更新为“前七周”。
- `derived_latex/16_density_estimation_and_gaussian_mixture_models.tex`: 新增 density estimation、mixture models 与 GMM 的主线整理。
- `derived_latex/17_expectation_maximization_for_gaussian_mixture_models.tex`: 新增 EM、responsibility、K-means 极限与 lower-bound 视角整理，并补入一个三点最小 worked example 展示 soft assignment 到 weighted update 的过渡。
- `derived_latex/figs/week07/slide_*.jpg`: 从 week7 PDF 抽取本轮正文使用的图页。
- `notes/notation_map.md`: 补入 week7 新引入的 mixture / EM 记号规范。

### 已完成更新

- [x] Week 7 slide deck 已归档到 repo-local `raw_sources/ppt/w7/`
- [x] Week 7 的两章 derived LaTeX 已接入主稿
- [x] 开头精简版已补入 week7 压缩回顾
- [x] 开头精简版已补入更明确的 week7 过渡语与局部回收
- [x] `main.tex` 已更新课程地图与章节输入顺序
- [x] EM 章节已补入一个最小 worked example，连接 responsibility、加权更新与 K-means 极限
- [x] week7 的 mixture / EM 关键记号已记入 `notation_map.md`

## Next sync actions

- Add chapter-level SOURCE comments in `derived_latex/` for the highest-reuse sections.
- Record week-to-chapter mapping deltas whenever a new slide deck or tutorial notebook lands.
