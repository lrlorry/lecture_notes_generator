# Template Unification Plan — 模板统一计划

**版本**：v0.1  
**状态**：待资产盘点后执行

---

## 背景

6 个现有项目各自独立开发，模板和宏定义存在不同程度的分歧。本计划描述如何逐步统一到 `templates/` 下的标准模板。

---

## 统一目标

最终达到：
- 所有项目的 `preamble.tex` 可以直接使用 `templates/preamble.tex`（或以其为基础作最小扩展）
- 所有项目共享 `templates/macros.tex` 中的核心宏
- 章节结构遵循 `templates/chapter_template.tex` 的骨架

---

## 差异分类

根据经验预判，现有项目的差异主要来自以下几类：

### 类型 A：包引用差异
不同项目可能引入了相同功能的不同包（例如 `amsmath` vs `mathtools`，或不同的定理包）。

**处理方法**：在 `preamble.tex` 中选定标准包，移除冗余。

### 类型 B：宏名称冲突
不同项目可能对相同概念定义了不同的宏名（例如 `\norm` vs `\normTwo`）。

**处理方法**：
1. Phase 1 中用 `notation_agent` 提取所有宏定义到 `extracted_assets/notation/`
2. 制作冲突列表
3. 确定标准命名，更新 `macros.tex`
4. 为旧项目生成迁移补丁

### 类型 C：定理环境差异
不同项目可能使用了不同的定理环境包（`amsthm` vs `ntheorem` vs `thmtools`）或不同的环境名称。

**处理方法**：统一使用 `amsthm` + `thmtools`，标准环境在 `preamble.tex` 中定义。

### 类型 D：页面设置差异
字体、页边距、行距等排版参数可能不同。

**处理方法**：`preamble.tex` 中统一设定，允许项目级覆盖（通过 `project_meta.yaml` 中的标志位）。

---

## 执行步骤

### Step 1：盘点现有模板（Phase 1）

对每个项目运行 `template_auditor` agent：
- 提取 `\usepackage` 列表
- 提取 `\newcommand` / `\renewcommand` 列表
- 提取定理环境定义
- 输出到 `extracted_assets/template_analysis/<project_name>_audit.yaml`

### Step 2：制定统一方案（Phase 2 前）

基于盘点结果：
1. 起草 `templates/preamble.tex`（v1）
2. 起草 `templates/macros.tex`（v1）
3. 制作差异对照表（人工审核）
4. 确认后更新 `reports/house_style.md`

### Step 3：自主项目迁移（Phase 2）

优先处理 4 个自主项目：

```
优先级顺序：
1. hd-foundations（最基础，其他项目可能引用）
2. retrieval-systems（与 hd-foundations 关联紧密）
3. ai-stack
4. research-craft
```

每个项目的迁移流程：
1. `git checkout -b template-unify/<project_name>`
2. 替换 preamble，解决编译错误
3. 运行 `notation_consistency_checker` 确认宏替换正确
4. 视觉对比 PDF（前后对比）
5. 合并

### Step 4：课程驱动项目（推迟）

SML 和 DL 的模板统一推迟到以下条件满足后：
- 课程材料已完成当前学期同步
- 不处于活跃写作期

课程驱动项目只做**最小化对齐**：
- 宏名称对齐（避免复制粘贴到其他项目时符号错乱）
- `raw_sources/` 不变
- `derived_latex/` 的 preamble 尽量向标准靠近，但允许保留课程特有的包

---

## 风险与缓解

| 风险 | 可能性 | 缓解措施 |
|------|-------|---------|
| 宏冲突导致编译失败 | 高 | 每个项目迁移前单独测试 |
| 视觉效果变化不可接受 | 中 | PDF 前后对比，保留原始版本 |
| 课程项目迁移破坏与上游材料的对应 | 中 | 课程项目只做最小化对齐 |
| 迁移期间项目处于活跃写作状态 | 低 | 用 feature branch，不阻塞主干 |

---

## 成功标准

- [ ] 6 个项目均可使用 `templates/preamble.tex` 编译（允许 `project_local.tex` 扩展）
- [ ] `templates/macros.tex` 覆盖所有项目共用的数学宏
- [ ] 任意两个项目之间的符号不冲突
- [ ] `extracted_assets/template_analysis/` 有每个项目的审计报告
