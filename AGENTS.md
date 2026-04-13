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

### Phase 0：导入与结构化（当前阶段）

**目标**：将 6 个现有项目整理进本仓库结构，建立基础元数据。

任务清单：
- [ ] 将 `sml` LaTeX 文件复制/链接到 `source_projects/course_driven/sml/derived_latex/`
- [ ] 将 `dl` LaTeX 文件复制/链接到 `source_projects/course_driven/dl/derived_latex/`
- [ ] 将 4 个自主项目文件整理进 `source_projects/self_authored/`
- [ ] 填写每个项目的 `project_meta.yaml`
- [ ] 完善 `configs/source_registry.yaml`

### Phase 1：资产盘点

**目标**：对 6 个项目做结构化分析，填充 `extracted_assets/`。

Agent 任务：
- `inventory_agent`：扫描每个项目的 `.tex` 文件，提取章节大纲 → `extracted_assets/outlines/`
- `notation_agent`：识别每个项目使用的数学符号和宏定义 → `extracted_assets/notation/`
- `style_sampler`：提取高质量段落样本（定理陈述、证明、示例） → `extracted_assets/style_samples/`
- `anti_pattern_detector`：标记不一致或低质量写法 → `extracted_assets/anti_patterns/`

输入：`source_projects/` 下的 `.tex` 文件  
输出：`extracted_assets/` 各子目录下的 `.md` 或 `.yaml` 文件  
配置：`configs/style_rules.yaml`

### Phase 2：模板统一

**目标**：基于盘点结果，制定统一模板，并对自主项目做首轮改造。

Agent 任务：
- `template_auditor`：对照 `templates/` 检查每个项目的偏差 → `extracted_assets/template_analysis/`
- `preamble_unifier`：生成统一的 `preamble.tex` 提案
- `macro_consolidator`：合并 6 个项目的宏定义，消除冲突

**注意**：课程驱动项目（sml, dl）在此阶段只做分析，不强制改模板，以避免破坏与上游材料的对应关系。

### Phase 3：内容审稿（agent 化审稿）

**目标**：对自主项目做系统性内容审查。

Agent 任务：
- `logic_reviewer`：检查论证链、定义-定理-证明结构
- `notation_consistency_checker`：检查符号使用一致性
- `cross_ref_auditor`：检查交叉引用是否正确

输入：`source_projects/self_authored/` 下的 `.tex` 文件  
输出：`outputs/reviews/` 下的审稿报告

### Phase 4：内容重写与扩写（agent 化生产）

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

所有 agent 使用的 prompt 模板存放在 `prompts/` 目录下，命名规范：

```
prompts/
├── phase1_inventory.md
├── phase2_template_audit.md
├── phase3_review.md
└── phase4_rewrite.md
```

### 输出格式

- 审稿报告：Markdown，存放在 `outputs/reviews/`
- 重写内容：`.tex` 文件，存放在 `outputs/rewrites/`
- 盘点结果：`.yaml` 或 `.md`，存放在 `extracted_assets/`

---

## 当前状态

- Phase 0：进行中（仓库结构刚建立）
- Phase 1-4：待启动

下一步行动：将现有 6 个项目的文件迁移进本仓库，填写 `project_meta.yaml`。
