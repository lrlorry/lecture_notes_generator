# AI Stack Notation Map

这份记号表不是替代章节定义，而是给跨卷重写、审稿和后续模板统一提供一个稳定底线。

## Core Conventions

- 空间与随机量：
  - `\R` 表示实数域；不要在同一章里混用 `\mathbb{R}` 和 `\R`。
  - `\E`、`\Prob`、`\Var` 分别表示期望、概率和方差。
- 优化与排序：
  - `\argmin`、`\argmax` 使用 `common/notes-common.sty` 中的定义，不在章节里重复定义。
  - 排序风险优先写成显式目标，例如 `\mathcal R_{\text{rank}}(\theta)`，避免只说“loss”而不给对象。
- 向量与矩阵：
  - 一般向量优先写成语义化对象，如 `f_\theta(q)`、`f_\theta(x)`、`s`、`a`，而不是把所有量都机械加粗。
  - 当确实需要统一向量记号时，优先用 `\vect{}`。
- 决策与控制：
  - `s`、`a`、`r`、`\gamma` 在 `sequential_decision/` 中固定表示状态、动作、奖励、折扣。
  - `V^\pi`、`Q^\pi`、`V^\star`、`Q^\star` 只在决策卷承担值函数含义，不要在其他卷复用为别的核心对象。

## Chapter-Level Guardrails

- `representation_geometry/`
  - `u(q,x)` 是潜在效用，`s_\theta(q,x)` 是模型相似度，二者不要互换口径。
  - `\mathcal N_k(q)` 固定表示真 top-`k` 邻域。
- `modern_retrieval/`
  - `recall`, `NDCG`, `latency`, `budget` 优先显式写英文指标名，避免换成多个临时缩写。
- `sequential_decision/`
  - 一旦进入 MDP 语言，就用 `( \mathcal S, \mathcal A, P, r, \gamma )` 这套骨架，不再与 bandit 记号混写。
- `llm_rag_systems/`
  - `context window`, `KV cache`, `tool call` 等系统对象优先保持工程含义，不强行套入不必要的抽象符号。

## Rewrite Rules

- 每章第一次出现核心符号时，要说明它扮演的对象角色，而不只给数学形式。
- 同一章里，不要让同一个字母同时承担“数据对象”和“评价指标”两种主角色。
- 若某章需要临时引入本地记号，优先在该节结尾加一行 recap，说明这些符号如何映回全卷主线。
