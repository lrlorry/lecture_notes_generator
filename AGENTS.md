# AGENTS — Agent 化任务说明

本文件描述本仓库中 agent 化任务的工作范围、顺序和操作规范。

---

## 核心原则

> **先整理旧资产，再做 agent 化生产。**

在任何 agent 开始重写、扩写或生成新内容之前，必须完成：

1. 资产导入与盘点
2. 风格规范确认
3. 模板统一
4. 来源溯源建立

**跳过这些步骤直接生成内容会产生风格不一致、来源混乱的低质量输出。**

---

## 阶段划分

### Phase 0：导入与结构化（已完成）

**目标**：将 6 个现有项目整理进本仓库结构，建立基础元数据。

任务清单：
- [x] 将 `sml` LaTeX 文件复制/链接到 `source_projects/course_driven/sml/derived_latex/`
- [x] 将 `dl` LaTeX 文件复制/链接到 `source_projects/course_driven/dl/derived_latex/`
- [x] 将 4 个自主项目文件整理进 `source_projects/self_authored/`
- [x] 填写每个项目的 `project_meta.yaml`
- [x] 完善 `configs/source_registry.yaml`

### Phase 1：资产盘点（已生成首轮资产）

**目标**：对 6 个项目做结构化分析，填充 `extracted_assets/`。

Agent 任务：
- `inventory_agent`：扫描每个项目的 `.tex` 文件，提取章节大纲 → `extracted_assets/outlines/`
- `notation_agent`：识别每个项目使用的数学符号和宏定义 → `extracted_assets/notation/`
- `style_sampler`：提取高质量段落样本（定理陈述、证明、示例） → `extracted_assets/style_samples/`
- `anti_pattern_detector`：标记不一致或低质量写法 → `extracted_assets/anti_patterns/`

输入：`source_projects/` 下的 `.tex` 文件  
输出：`extracted_assets/` 各子目录下的 `.md` 或 `.yaml` 文件  
配置：`configs/style_rules.yaml`

### Phase 2：模板统一（已完成差异分析，待人工确认统一方案）

**目标**：基于盘点结果，制定统一模板，并对自主项目做首轮改造。

Agent 任务：
- `template_auditor`：对照 `templates/` 检查每个项目的偏差 → `extracted_assets/template_analysis/`
- `preamble_unifier`：生成统一的 `preamble.tex` 提案
- `macro_consolidator`：合并 6 个项目的宏定义，消除冲突

**注意**：课程驱动项目（sml, dl）在此阶段只做分析，不强制改模板，以避免破坏与上游材料的对应关系。

### Phase 3：内容审稿（当前实现为 heuristic preflight）

**目标**：对自主项目做系统性内容审查；当前实现会额外对课程驱动项目做 advisory-only heuristic preflight。

Agent 任务：
- `logic_reviewer`：检查论证链、定义-定理-证明结构
- `notation_consistency_checker`：检查符号使用一致性
- `cross_ref_auditor`：检查交叉引用是否正确

输入：`source_projects/self_authored/` 下的 `.tex` 文件  
输出：`outputs/reviews/` 下的审稿报告

### Phase 4：内容重写与扩写（gate closed）

**目标**：在审稿基础上，对特定章节做重写或扩写。

Agent 任务：
- `section_rewriter`：按照 `reports/house_style.md` 规范重写指定章节
- `example_generator`：为定理和算法生成配套例子
- `exercise_generator`：生成练习题（附解答）

**前置条件**：Phase 1-3 全部完成，且 `reports/house_style.md` 已人工确认。

---

## Agent 操作规范

### 文件操作规则

1. **绝不修改** `raw_sources/` 下的任何文件（上游材料只读）
2. **读取** `source_projects/` 下的文件，**写入** `outputs/` 或 `extracted_assets/`
3. 所有 agent 输出必须附带来源说明（哪个文件、哪一行）
4. 修改 `derived_latex/` 前必须先 git commit 当前状态

### Prompt 管理

当前实现中的 agent prompt 模板存放在 `prompts/` 目录下，采用角色化 `.txt` 命名：

```
prompts/
├── inventory_analyst.txt
├── template_analyst.txt
├── course_sync_analyst.txt
├── phase3_role_reviewer.txt
├── review_triage_analyst.txt
├── rewrite_backlog_analyst.txt
└── pilot_rewrite_selector.txt
```

### 当前自动化实现说明

- `scripts/*pipeline.py` 当前使用 `MockModelClient`
- 这些输出属于 **heuristic preflight / 启发式预检**，不是已达到 Princeton / Stanford / MIT / ETH 级别的权威教授审稿
- 因此：
  - `No merged findings` 只能解释为“本轮启发式规则未命中明显问题”
  - 不能解释为“该项目已达到满分讲义水准”
- Phase 4 的真实重写/扩写仍需要：
  - 人工确认 `reports/house_style.md`
  - Phase 2 模板统一方案确认
  - 行级 provenance 完整可追踪

### 输出格式

- 审稿报告：Markdown，存放在 `outputs/reviews/`
- 重写内容：`.tex` 文件，存放在 `outputs/rewrites/`
- 盘点结果：`.yaml` 或 `.md`，存放在 `extracted_assets/`

---

## 当前状态

- Phase 0：已完成（6 个项目已进入仓库结构，`project_meta.yaml` 与 `source_registry.yaml` 已存在）
- Phase 1：已跑通首轮资产盘点，`extracted_assets/` 已有 outlines / notation / style_samples / anti_patterns
- Phase 2：已完成模板差异分析，统一方案仍待人工确认
- Phase 3：已跑通启发式预检版审稿、triage 与 rewrite backlog
- Phase 4：未启动，生产性重写 gate 仍关闭

下一步行动：
- 用真实审稿引擎替换或补充 heuristic preflight
- 完成模板统一确认与 `house_style` 人工确认
- 在此基础上再开启 Phase 4 的定向重写
