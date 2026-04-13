# Master Inventory — 资产总览

**最后更新**：2026-04-14  
**状态**：Phase 0（文件尚未迁移，元数据待填充）

---

## 项目概览

| # | 项目 | 类型 | 状态 | LaTeX 文件数 | 预计页数 | 优先级 |
|---|------|------|------|------------|---------|-------|
| 1 | sml | course_driven | 待迁移 | — | — | 高 |
| 2 | dl | course_driven | 待迁移 | — | — | 高 |
| 3 | hd-foundations | self_authored | 待迁移 | — | — | 中 |
| 4 | retrieval-systems | self_authored | 待迁移 | — | — | 中 |
| 5 | ai-stack | self_authored | 待迁移 | — | — | 中 |
| 6 | research-craft | self_authored | 待迁移 | — | — | 低 |

> 迁移完成后，本表需更新实际数字。

---

## A. 课程驱动项目详情

### 1. SML（Statistical Machine Learning）

**路径**：`source_projects/course_driven/sml/`  
**上游来源**：待确认（大学课程材料）

| 资产类型 | 已有 | 质量评估 | 备注 |
|---------|------|---------|------|
| 课程 PPT | — | — | 存放目标：`raw_sources/ppt/` |
| Tutor Materials | — | — | 存放目标：`raw_sources/tutor/` |
| Lab 材料 | — | — | 存放目标：`raw_sources/labs/` |
| Jupyter Notebooks | — | — | 存放目标：`raw_sources/ipynb/` |
| Assignments | — | — | 存放目标：`raw_sources/assignments/` |
| 衍生 LaTeX 讲义 | — | — | 存放目标：`derived_latex/` |

**章节大纲**（待填充）：
- [ ] 待从 `derived_latex/` 提取

**已知问题**：
- （待记录）

---

### 2. DL（Deep Learning）

**路径**：`source_projects/course_driven/dl/`  
**上游来源**：待确认（大学课程材料）

| 资产类型 | 已有 | 质量评估 | 备注 |
|---------|------|---------|------|
| 课程 PPT | — | — | 存放目标：`raw_sources/ppt/` |
| Tutor Materials | — | — | 存放目标：`raw_sources/tutor/` |
| Lab 材料 | — | — | 存放目标：`raw_sources/labs/` |
| Jupyter Notebooks | — | — | 存放目标：`raw_sources/ipynb/` |
| Assignments | — | — | 存放目标：`raw_sources/assignments/` |
| 衍生 LaTeX 讲义 | — | — | 存放目标：`derived_latex/` |

**章节大纲**（待填充）：
- [ ] 待从 `derived_latex/` 提取

---

## B. 自主主体系项目详情

### 3. hd-foundations

**路径**：`source_projects/self_authored/hd-foundations/`  
**定位**：高维数据基础理论（维度灾难、Johnson-Lindenstrauss、随机投影等）

| 资产 | 状态 | 备注 |
|------|------|------|
| 章节大纲 | 待提取 | — |
| 符号约定 | 待提取 | — |
| 风格样本 | 待提取 | — |

---

### 4. retrieval-systems

**路径**：`source_projects/self_authored/retrieval-systems/`  
**定位**：检索系统原理（向量检索、HNSW、倒排索引、混合检索等）

| 资产 | 状态 | 备注 |
|------|------|------|
| 章节大纲 | 待提取 | — |
| 符号约定 | 待提取 | — |
| 与 hd-foundations 的引用关系 | 待分析 | — |

---

### 5. ai-stack

**路径**：`source_projects/self_authored/ai-stack/`  
**定位**：AI 工程栈（工具链、部署、MLOps、推理优化等）

| 资产 | 状态 | 备注 |
|------|------|------|
| 章节大纲 | 待提取 | — |
| 代码示例风格 | 待分析 | — |

---

### 6. research-craft

**路径**：`source_projects/self_authored/research-craft/`  
**定位**：研究方法论与学术写作

| 资产 | 状态 | 备注 |
|------|------|------|
| 章节大纲 | 待提取 | — |

---

## 横向分析（待填充）

### 符号冲突情况

（Phase 1 完成后填写）

### 模板偏差情况

（Phase 2 完成后填写）

### 可复用段落候选

（Phase 1 完成后填写）

---

## 里程碑

- [ ] **M0**：6 个项目全部迁移完成，`project_meta.yaml` 填写完毕
- [ ] **M1**：`extracted_assets/outlines/` 填充完毕（6 个大纲）
- [ ] **M2**：`extracted_assets/notation/` 填充完毕，冲突列表生成
- [ ] **M3**：`templates/` 统一版本确认
- [ ] **M4**：自主项目首轮审稿完成
