# Provenance Notes

这个目录用于记录“提取出来的资产”到底来自哪里，以及它们可以被怎样复用。

## 目标

这里的 provenance 记录要回答 4 个问题：

1. 这段内容来自哪个项目。
2. 它来自原始上游材料、课程衍生稿，还是完全自主写作。
3. 它是按原意转述、结构借鉴，还是可直接复用的自有内容。
4. 它能不能进入后续的 `house_style`、重写、扩写或例题生成流程。

## 最小记录单位

后续在本目录下新增 provenance 文件时，建议按“一个提取资产一条记录”处理。每条记录至少应包含：

- `asset_id`: 提取资产的稳定标识
- `output_path`: 资产输出位置
- `source_project_id`: 来源项目 id
- `source_class`: `course_upstream` / `course_derived` / `self_authored_original` / `mixed_provenance`
- `source_file`: 原始文件路径
- `source_lines`: 原始行号范围
- `transformation_type`: `quote` / `close_paraphrase` / `structural_rewrite` / `idea_only`
- `reuse_clearance`: `knowledge_only` / `structure_only` / `house_style_candidate` / `needs_manual_review`
- `notes`: 额外说明

示例：

```yaml
asset_id: style_sample_research_craft_vol8_intro_01
output_path: extracted_assets/style_samples/research-craft_intro_01.md
source_project_id: research-craft
source_class: self_authored_original
source_file: source_projects/self_authored/research-craft/problem_framing_and_writing.tex
source_lines: "10-23"
transformation_type: idea_only
reuse_clearance: house_style_candidate
notes: "可用于提炼引言和 framing 的句法节奏，不应逐句复制。"
```

## 如何记录课程驱动项目的来源

对 `sml` 和 `dl`，必须保留两层来源链：

1. `raw_sources/` 中的上游课程材料
2. `derived_latex/` 中的本仓库衍生讲义

如果某个 extracted asset 来自课程驱动项目，不要只写“来自 `derived_latex/...`”，还应尽量补上它最终对应的上游类别，例如：

- `ppt`
- `tutor`
- `labs`
- `ipynb`
- `assignments`

建议记录方式：

- `source_class: course_derived`
- `source_file`: 指向 `derived_latex/...`
- `notes`: 追加真正的上游材料定位，例如 `upstream=ppt/week03_backprop.pdf slide 12-18`

如果上游原件还没导入仓库，就把记录标成 `needs_manual_review`，不要假装 provenance 已经完整。

## 如何避免把课程材料和自主写作混淆

这是本目录最重要的边界。

### 1. 不要把 `course_driven` 默认当成 house style

`sml` 和 `dl` 可以作为：

- `knowledge source`
- `structure source`

但不应默认作为：

- `house style source`

原因是课程驱动项目往往保留了授课节奏、考试复盘语气、slide 导向的强调方式。这些都可能是“好的教学组织”，但不一定是仓库长期统一写作风格。

### 2. 自主项目可以是 house style 候选，但也要分级

`hd-foundations`、`retrieval-systems`、`ai-stack`、`research-craft` 可以进入 `house_style_candidate` 池，但仍要注明它们适合的范围：

- `hd-foundations`: 数学定义、定理、证明节奏
- `retrieval-systems`: 系统诊断、检查清单、appendix 组织
- `ai-stack`: 分卷结构、preface、open problems
- `research-craft`: 引言、framing、过渡、claim discipline

也就是说，“是候选”不等于“任何段落都能抽出来当统一风格”。

### 3. 发现混合来源时，显式标 `mixed_provenance`

以下情况不要硬归类为纯自有内容：

- 自主项目里明显重写了课程材料的说明
- 一段内容融合了外部论文定义和作者自己的解释
- 从 notebook、assignment、slide 和自有讲解共同拼出来的段落

这类内容一律标记：

```yaml
source_class: mixed_provenance
reuse_clearance: needs_manual_review
```

### 4. 风格抽样优先抽“自有表达”，不是“事实本身”

做 `style_samples/` 时，优先提取：

- 开场段如何立题
- 定义前如何给动机
- 证明后如何总结意义
- 章节之间如何过渡

不要把以下内容误判成“风格样本”：

- 课程 PPT 的原句
- 公式本身
- assignment 的解法步骤
- 仅仅因为内容正确就抽出的段落

## 什么时候必须人工复核

出现以下任一情况，就不要让脚本直接把资产推进到重写或 house-style 流程：

- 没有精确到文件和行号
- 课程驱动内容没有补上 upstream 类别
- 一段文字来源明显混合
- 资产带有具体实验数字、课程作业答案或 notebook 输出
- 你无法判断它是在复述来源，还是在做原创综合

此时应把 `reuse_clearance` 设为 `needs_manual_review`。

## 与仓库其他规则的关系

- `reports/course_project_update_policy.md` 约束课程驱动项目如何做上游跟踪
- `reports/house_style.md` 约束最终想沉淀出的统一写作风格
- 本目录负责把二者连接起来：先说清来源，再决定能不能复用
