# Course Project Update Policy — 课程驱动项目更新策略

适用项目：`sml`、`dl`

---

## 核心原则

1. **上游材料只读**：`raw_sources/` 下的所有文件只作存档，不在其上修改
2. **衍生文件有依据**：`derived_latex/` 中每处内容应能追溯到具体的上游来源
3. **更新有记录**：每次同步上游材料后，必须记录 diff 和影响范围
4. **课程节奏优先**：同步更新应跟随课程实际进度，而非强行超前

---

## 目录约定

```
source_projects/course_driven/<project>/
├── raw_sources/
│   ├── ppt/              # 课程 PPT（按 week 或 topic 命名）
│   ├── tutor/            # Tutor/tutorial 材料
│   ├── labs/             # Lab 材料
│   ├── ipynb/            # Jupyter Notebooks
│   └── assignments/      # 作业题目和解答
├── derived_latex/        # 自己撰写的 LaTeX 讲义
├── notes/                # 迁移笔记、同步 diff 记录
└── project_meta.yaml
```

### 命名规范

上游材料文件名建议：
- PPT：`week01_linear_regression.pdf`、`week01_linear_regression_v2.pdf`
- Tutor：`tut01_calculus_review.pdf`
- Lab：`lab01_numpy_basics.ipynb`（保留原始 ipynb）
- Assignment：`a1_questions.pdf`、`a1_solutions.pdf`

---

## SML 项目更新流程

### 触发条件
以下任一情况触发同步：
- 课程发布新的 PPT 或修订旧 PPT
- 新 Tutor 材料发布
- 新 Lab 或 Assignment 发布
- 课程大纲发生变更

### 同步步骤

```
Step 1: 获取上游材料
  - 从课程平台下载最新材料
  - 检查与现有文件的差异（文件名/内容）

Step 2: 存入 raw_sources/
  - 新材料直接放入对应子目录
  - 如有更新版本，保留旧版本（重命名为 _v1, _v2 等）
  - 不删除任何历史版本

Step 3: 记录 diff
  在 notes/sync_log.md 中追加：
    - 日期
    - 新增/修改的材料列表
    - 对应的课程 week/topic

Step 4: 评估对 derived_latex/ 的影响
  - 对照新材料，检查哪些章节需要更新
  - 在 notes/sync_log.md 中记录影响范围

Step 5: 更新 derived_latex/
  - 按需修改或新增内容
  - 在修改处用注释标注来源：
    % SOURCE: ppt/week03_svd.pdf, slide 12-15
  - git commit（消息格式：sync: sml week03 SVD materials）

Step 6: 更新 project_meta.yaml
  - 更新 last_synced 字段
  - 更新 coverage 字段
```

### SML 特定注意事项

- SML 涉及大量概率论和统计符号，同步时注意与 `templates/macros.tex` 的符号一致性
- 如果课程 PPT 使用了不同的符号约定，在 `notes/` 中记录对应关系，不要直接照搬课程符号
- Assignment 的解题过程不直接复制进 `derived_latex/`，只整理为例题

---

## DL 项目更新流程

### 触发条件
同 SML，另加：
- 课程使用的框架版本更新（如 PyTorch 新版本影响代码示例）
- Notebook 代码发生变化

### 同步步骤

基本与 SML 相同，额外注意：

```
Step 2b: 处理 Jupyter Notebooks
  - 原始 .ipynb 存入 raw_sources/ipynb/（保留原始格式）
  - 如需在 derived_latex/ 中展示代码，手动从 notebook 提取关键片段
  - 不使用 nbconvert 自动转换（转换结果质量不稳定）

Step 4b: 代码示例评估
  - 检查 derived_latex/ 中的代码示例是否仍能在最新框架版本下运行
  - 在 project_meta.yaml 中记录当前代码示例对应的框架版本
```

### DL 特定注意事项

- DL 理论部分（反向传播推导等）与课程 PPT 的符号可能不同，优先使用本仓库统一符号
- 代码示例优先使用 PyTorch，版本在 `project_meta.yaml` 中明确记录
- 实验结果（准确率、损失曲线等）不写死数字，改为原理性描述

---

## notes/sync_log.md 格式

每次同步后追加以下格式：

```markdown
## 2026-04-14 — Week X: <topic>

### 新增材料
- raw_sources/ppt/weekXX_<topic>.pdf
- raw_sources/tutor/tutXX_<topic>.pdf

### 修改材料
- raw_sources/ppt/weekYY_<old_topic>.pdf → v2（更新了第 5-8 页）

### 对 derived_latex/ 的影响
- chapter/ch_XX.tex：需新增 <概念> 的讨论（PPT slide 12 有新内容）
- chapter/ch_YY.tex：符号更正（PPT v2 将 $\phi$ 改为 $\psi$）

### 已完成更新
- [x] ch_XX.tex 已更新
- [ ] ch_YY.tex 待处理
```

---

## 来源标注规范

在 `derived_latex/` 的 `.tex` 文件中，每段有来源的内容附近加注释：

```latex
% SOURCE: ppt/week02_mle.pdf, slide 8-10
\begin{theorem}[Maximum Likelihood Estimation]
  ...
\end{theorem}

% SOURCE: tutor/tut03_gradient_descent.pdf, p.4
% NOTE: 符号已改为本仓库约定（原文用 \alpha 表示学习率，本文用 \eta）
```

---

## 当上游材料与本仓库约定冲突时

按以下优先级处理：

1. **符号冲突**：使用本仓库 `macros.tex` 中的符号，在注释中记录原始符号
2. **内容顺序冲突**：以本仓库的逻辑顺序为准，在 `notes/` 中记录与课程顺序的映射
3. **定义措辞冲突**：保留更精确的版本，在 `remark` 环境中说明课程的用法
4. **有错误的材料**：修正错误，在注释中记录原始版本和修正原因
