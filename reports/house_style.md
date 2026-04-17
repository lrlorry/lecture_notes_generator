# House Style — 风格手册

**版本**：v0.1（初稿，待通过项目盘点后完善）  
**确认状态**：未人工确认  
**适用范围**：所有自主主体系项目；课程驱动项目参考执行

---

## 1. 文档结构规范

### 1.1 章节层级

```
\chapter{...}           % 顶层，仅用于多章节讲义
\section{...}           % 主节
\subsection{...}        % 子节
\subsubsection{...}     % 仅在必要时使用，不超过 3 层
```

- 每个 `\section` 应有 1-3 段引言，说明本节目标和与上文的关联
- 禁止使用 `\subsubsubsection` 或更深层级

### 1.2 段落结构

每个概念段落遵循：**动机 → 定义/定理 → 直觉解释 → 例子 → 意义**

不要直接抛出定义，先给出动机。

---

## 2. 数学排版规范

### 2.1 符号约定（草案，待与各项目对齐）

| 类别 | 约定 | LaTeX |
|------|------|-------|
| 标量 | 小写斜体 | `$x$`, `$\lambda$` |
| 向量 | 小写粗体 | `$\mathbf{x}$` |
| 矩阵 | 大写粗体 | `$\mathbf{A}$` |
| 集合 | 花体大写 | `$\mathcal{X}$` |
| 随机变量 | 大写斜体 | `$X$` |
| 期望 | | `$\mathbb{E}[\cdot]$` |
| 概率 | | `$\mathbb{P}(\cdot)$` |
| 实数集 | | `$\mathbb{R}$` |
| 范数 | | `$\|\mathbf{x}\|_2$`（不用单竖线） |

### 2.2 定理环境

使用统一的定理环境（定义见 `templates/preamble.tex`）：

```latex
\begin{definition}[名称]
  ...
\end{definition}

\begin{theorem}[名称]
  ...
\end{theorem}

\begin{proof}
  ...
\end{proof}

\begin{example}
  ...
\end{example}

\begin{remark}
  ...
\end{remark}
```

- `definition` 用于首次引入的概念，必须精确
- `theorem`/`lemma`/`proposition` 区分：定理是主要结果，引理是辅助，命题是次要结论
- 所有定理必须有证明或明确注明"证明略"及参考文献
- `example` 中必须有具体数值或具体对象，不允许纯抽象的"例子"

### 2.3 公式规范

- 单行重要公式用 `equation` 环境（自动编号）
- 推导步骤用 `align` 环境
- 不重要的行内引用用 `$...$`
- 禁止使用 `$$...$$`（改用 `\[...\]` 或 `equation`）
- 公式后的标点：公式是句子一部分时，标点写在公式结束后

---

## 3. 图表规范

### 3.1 图

- 图题在图下方：`\caption{...}`
- 所有图必须有 `\label{fig:xxx}` 并在正文中 `\ref` 引用
- 向量图优先（`.pdf` 或 `.eps`），位图使用 `.png`（分辨率 ≥ 150 dpi）
- 图宽度默认 `0.8\linewidth`，双图并排用 `0.45\linewidth`

### 3.2 表

- 表题在表上方
- 使用 `booktabs` 包（`\toprule`、`\midrule`、`\bottomrule`）
- 禁止使用竖线分隔列

### 3.3 算法

使用 `algorithm2e` 包，统一格式见 `templates/macros.tex`。

---

## 4. 参考文献规范

- 使用 BibTeX，`.bib` 文件与主文件同目录
- 引用格式：`\cite{author2020keyword}`（作者小写 + 年份 + 关键词）
- 课程驱动项目：必须引用对应的课程 PPT 或 lecture notes
- 自主项目：优先引用原始论文，教材作为辅助

---

## 5. 中英文混排规范

- 标题、定理名称：英文
- 正文解释：可以中文，但数学表达式保持英文/标准符号
- 注释（`\remark`、边注）：中英文均可
- 代码注释：英文

---

## 6. 待完善项目

以下条目需要在 Phase 1 盘点完成后补充：

- [ ] 与各项目现有符号对齐后的完整符号表
- [ ] 各项目现有风格的差异分析（见 `extracted_assets/template_analysis/`）
- [ ] 反例收集（见 `extracted_assets/anti_patterns/`）
- [ ] 代码块风格规范（目前各项目不一致）
