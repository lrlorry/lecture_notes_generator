# HD Foundations Notation Map

这份记号表服务于主讲义与详细讲义的同步修订，目标是减少跨章切换时的符号漂移。

## Core Conventions

- 基本对象：
  - `\R` 表示实数域，`\Prob` 和 `\E` 分别表示概率与期望。
  - 高维统计与优化章节中的误差向量默认记为 `\Delta`。
  - 支撑集、结构集等优先用 `S`、`\mathcal S`，但必须在局部首次出现时重新声明含义。
- 线性代数：
  - 设计矩阵、线性算子、随机矩阵优先用大写字母 `X`, `A`, `M`；不要在同一小节里同时让 `X` 表示数据点和设计矩阵。
  - `\rank`, `\tr`, `\diag` 统一使用主文件中的算子定义。
- 优化：
  - `\argmin`、`\argmax` 不在章节里重复定义。
  - 若使用锥条件、RSC、RE、compatibility 常数，第一次出现时必须写出对象和作用域，例如“在误差锥上”。

## Cross-Manuscript Guardrails

- 主讲义 `tex/` 负责对象、主线、直觉与阅读顺序。
- 详细讲义 `detailed_tex/` 负责证明骨架、统一误差模板、条件之间的边界。
- 详细讲义里新增局部记号时，要显式说明它和主讲义中的哪一个对象是同一角色，避免读者误以为换了问题。

## Chapter-Specific Notes

- `05_statistics_detailed.tex`
  - `S` 始终表示真支撑集，`\Delta` 始终表示估计误差。
  - `RE`、`RSC`、`compatibility` 三者必须以“条件名 + 适用对象 + 主要用途”三件套一起出现。
- `06_optimization_detailed.tex`
  - 若区分原问题和凸松弛问题，优先用“结构对象 / 凸代理”的语言解释，而不是只给两个公式。
- `07_information_limits_detailed.tex`
  - packing、testing、KL、TV 距离应各司其职，不要把“难分辨”和“不可恢复”混写成同一层级。
- `08_modern_topics_detailed.tex`
  - modern phenomena 章节优先保持概念角色清晰：信息边界、计算边界、谱现象、鲁棒性、推断是五条不同线。

## Rewrite Rules

- 任何详细章都优先先给“一页地图”，再给条件和证明。
- 若一个条件名只在当前小节局部使用，应在结尾补一句它与整章主线的关系。
- 遇到重复展开段时，优先把相同含义改写成表格、步骤图或对照表，而不是继续堆相邻解释段。
