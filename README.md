# Lecture Factory

**总控仓库 — 讲义工厂**

统一管理 6 个 LaTeX 讲义项目的资产整理、模板统一和后续 agent 化生产。

---

## 仓库目标（第一阶段）

本仓库第一阶段 **不是** 从零生成新讲义，而是：

1. 导入并整理已有 6 个 LaTeX 项目
2. 区分两类项目，制定差异化管理策略
3. 盘点现有资产（大纲、符号、样式、可复用段落）
4. 统一 LaTeX 模板和风格规范
5. 建立课程驱动项目的上游来源跟踪机制
6. 为后续 agent 化审稿、重写、内容生成打好基础

---

## 项目分类

### A. 课程驱动项目 (`source_projects/course_driven/`)

| 项目 | 对应课程 | 上游材料 |
|------|---------|---------|
| `sml` | Statistical Machine Learning | PPT、Tutor Materials、Lab、Notebook、Assignment |
| `dl`  | Deep Learning               | PPT、Tutor Materials、Lab、Notebook、Assignment |

这两个项目的 LaTeX 讲义是从课程材料衍生而来，**不是完全自主创作**。核心特点：

- 内容跟随课程进度演化
- 必须保留对原始材料的溯源引用
- 需要定期同步上游更新（新 PPT、修订的 Lab 等）
- LaTeX 文稿放在 `derived_latex/`，原始材料放在 `raw_sources/`
- 更新策略见 [`reports/course_project_update_policy.md`](reports/course_project_update_policy.md)

### B. 自主主体系项目 (`source_projects/self_authored/`)

| 项目 | 定位 |
|------|------|
| `hd-foundations` | 高维数据基础理论 |
| `retrieval-systems` | 检索系统原理与实现 |
| `ai-stack` | AI 工程栈（工具链、部署、MLOps） |
| `research-craft` | 研究方法论与写作 |

这四个项目是**完全自主创作**的主体系资产，特点：

- 内容结构由作者完全掌控
- 可以作为高质量样本，沉淀风格规范
- 后续可发展为互相引用的体系
- 是模板统一和 agent 化重写的优先对象

---

## 目录结构

```
lecture-factory/
├── source_projects/
│   ├── course_driven/          # 课程驱动项目（sml, dl）
│   │   ├── sml/
│   │   │   ├── raw_sources/    # 上游材料原件（只读，不修改）
│   │   │   ├── derived_latex/  # 衍生的 LaTeX 讲义
│   │   │   ├── notes/          # 整理笔记、diff 记录
│   │   │   └── project_meta.yaml
│   │   └── dl/  (同上结构)
│   └── self_authored/          # 自主主体系项目
│       ├── hd-foundations/
│       ├── retrieval-systems/
│       ├── ai-stack/
│       └── research-craft/
├── extracted_assets/           # 从各项目提取的可复用资产
│   ├── outlines/               # 章节大纲
│   ├── notation/               # 符号约定
│   ├── style_samples/          # 风格样本（好的示例段落）
│   ├── reusable_sections/      # 可直接复用的段落/定理
│   ├── anti_patterns/          # 反例（需要避免的写法）
│   ├── template_analysis/      # 模板分析报告
│   └── provenance/             # 来源溯源记录
├── configs/
│   ├── source_registry.yaml    # 6个项目的来源注册表
│   └── style_rules.yaml        # 风格规范配置
├── prompts/                    # agent 化任务的 prompt 模板
├── templates/                  # 统一 LaTeX 模板
│   ├── main.tex
│   ├── preamble.tex
│   ├── macros.tex
│   └── chapter_template.tex
├── scripts/                    # 自动化脚本
├── outputs/                    # agent 生成的输出
├── reports/                    # 分析报告
│   ├── master_inventory.md     # 资产总览
│   ├── house_style.md          # 风格手册
│   ├── template_unification_plan.md
│   └── course_project_update_policy.md
└── AGENTS.md                   # agent 化任务说明
```

---

## 快速入门

1. **了解现有资产**：先读 [`reports/master_inventory.md`](reports/master_inventory.md)
2. **了解风格规范**：读 [`reports/house_style.md`](reports/house_style.md)
3. **了解 agent 工作流**：读 [`AGENTS.md`](AGENTS.md)
4. **查看项目注册表**：看 [`configs/source_registry.yaml`](configs/source_registry.yaml)

---

## 技术环境

- Conda 环境：`marigold`
- LaTeX 编译：`latexmk` + `pdflatex` / `xelatex`
- Python：3.10+（用于 agent 脚本）
- 主要依赖：见 `scripts/requirements.txt`（待创建）
