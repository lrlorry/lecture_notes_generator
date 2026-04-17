# Outline Asset: retrieval-systems

Project type: self_authored
Review board: phase1_inventory_core

## Editorial Role
- systems_knowledge_source
- engineering_casebook_source

## Strongest For
- retrieval_and_ann_system_linkage
- diagnostic_appendix_patterns
- performance_oriented_chapter_scaffolds

## Canonical Entrypoints
- source_projects/self_authored/retrieval-systems/retrieval_systems.tex

## Reusable Sections
- source_projects/self_authored/retrieval-systems/tex/10_retrieval_serving_bridge.tex:1-105 - High structural density with 10 sections, 2 theorem-like blocks, and 113 lines.
- source_projects/self_authored/retrieval-systems/tex/19_cross_engine_atlas.tex:1-104 - High structural density with 10 sections, 0 theorem-like blocks, and 118 lines.
- source_projects/self_authored/retrieval-systems/tex/10_ann_mapping.tex:1-323 - High structural density with 9 sections, 0 theorem-like blocks, and 362 lines.
- source_projects/self_authored/retrieval-systems/tex/10f_workloads_evaluation.tex:1-102 - High structural density with 9 sections, 0 theorem-like blocks, and 110 lines.
- source_projects/self_authored/retrieval-systems/tex/10b_llm_serving.tex:1-89 - High structural density with 9 sections, 0 theorem-like blocks, and 95 lines.

## Detected Heading Skeleton
- [chapter] 如何使用这套讲义 (source_projects/self_authored/retrieval-systems/tex/00_navigation.tex:2)
- [chapter] 如何使用这本书 (source_projects/self_authored/retrieval-systems/tex/00_preface.tex:36)
- [section] 一条可迁移的系统判断 contract (source_projects/self_authored/retrieval-systems/tex/00_preface.tex:50)
- [section] 为什么这本书不按“索引类型目录”来写 (source_projects/self_authored/retrieval-systems/tex/00_preface.tex:81)
- [section] 三条阅读路线 (source_projects/self_authored/retrieval-systems/tex/00_preface.tex:88)
- [section] 本书的评价标准 (source_projects/self_authored/retrieval-systems/tex/00_preface.tex:97)
- [section] 术语与阅读约定 (source_projects/self_authored/retrieval-systems/tex/00_preface.tex:110)
- [section] 正文地图：每一部分到底解决什么问题 (source_projects/self_authored/retrieval-systems/tex/00_preface.tex:129)
- [section] 学习这门课时最容易掉进的三个误区 (source_projects/self_authored/retrieval-systems/tex/00_preface.tex:145)
- [section] 附录怎么用：它不是剩余材料，而是工作台 (source_projects/self_authored/retrieval-systems/tex/00_preface.tex:154)
- [chapter] CPU 计算层 (source_projects/self_authored/retrieval-systems/tex/01_cpu.tex:1)
- [section] SIMD（SSE/AVX2/AVX-512） (source_projects/self_authored/retrieval-systems/tex/01_cpu.tex:3)
- [section] 分支预测 (source_projects/self_authored/retrieval-systems/tex/01_cpu.tex:43)
- [section] 指令流水线与依赖链 (source_projects/self_authored/retrieval-systems/tex/01_cpu.tex:83)
- [section] NUMA 架构 (source_projects/self_authored/retrieval-systems/tex/01_cpu.tex:123)
- [section] 总览：把 ANN 查询拆成一条系统流水线 (source_projects/self_authored/retrieval-systems/tex/01_overview.tex:2)
- [subsection] 从算法描述到系统描述 (source_projects/self_authored/retrieval-systems/tex/01_overview.tex:10)
- [subsection] ANN 的四类成本 (source_projects/self_authored/retrieval-systems/tex/01_overview.tex:25)
- [subsection] ANN 研究里最常见的误判 (source_projects/self_authored/retrieval-systems/tex/01_overview.tex:34)
- [subsection] 一个研究者应该形成的系统习惯 (source_projects/self_authored/retrieval-systems/tex/01_overview.tex:37)
- [section] CPU 计算层：SIMD、分支预测、流水线、NUMA (source_projects/self_authored/retrieval-systems/tex/02_cpu.tex:2)
- [subsection] 为什么 CPU 层决定 ANN 的下限性能 (source_projects/self_authored/retrieval-systems/tex/02_cpu.tex:8)
- [subsection] SIMD：为什么距离计算天然适合向量化 (source_projects/self_authored/retrieval-systems/tex/02_cpu.tex:14)
- [subsubsection] 什么是 SIMD (source_projects/self_authored/retrieval-systems/tex/02_cpu.tex:16)
- [subsubsection] ANN 里哪些核最适合 SIMD (source_projects/self_authored/retrieval-systems/tex/02_cpu.tex:33)
- [subsubsection] 编译器自动向量化与手写 intrinsic (source_projects/self_authored/retrieval-systems/tex/02_cpu.tex:36)
- [subsubsection] 维度与 SIMD 的关系 (source_projects/self_authored/retrieval-systems/tex/02_cpu.tex:43)
- [subsection] 分支预测：为什么频繁 if 会慢 (source_projects/self_authored/retrieval-systems/tex/02_cpu.tex:46)
- [subsubsection] CPU 不喜欢不可预测的控制流 (source_projects/self_authored/retrieval-systems/tex/02_cpu.tex:48)
- [subsubsection] ANN 场景中的常见不可预测分支 (source_projects/self_authored/retrieval-systems/tex/02_cpu.tex:63)
- [subsubsection] 如何减少分支代价 (source_projects/self_authored/retrieval-systems/tex/02_cpu.tex:66)
- [subsection] 指令流水线：为什么打断流水线有代价 (source_projects/self_authored/retrieval-systems/tex/02_cpu.tex:73)
- [subsection] NUMA 架构：多 socket 上的内存亲和性 (source_projects/self_authored/retrieval-systems/tex/02_cpu.tex:78)
- [subsubsection] 什么是 NUMA (source_projects/self_authored/retrieval-systems/tex/02_cpu.tex:80)
- [subsubsection] ANN 为什么容易踩 NUMA 坑 (source_projects/self_authored/retrieval-systems/tex/02_cpu.tex:98)
- [subsubsection] NUMA 上的工程策略 (source_projects/self_authored/retrieval-systems/tex/02_cpu.tex:101)
- [subsection] CPU 层的 profiling 指标怎么读 (source_projects/self_authored/retrieval-systems/tex/02_cpu.tex:104)
- [chapter] 内存层次 (source_projects/self_authored/retrieval-systems/tex/02_memory.tex:1)
- [section] Cache line（通常 64 字节） (source_projects/self_authored/retrieval-systems/tex/02_memory.tex:3)
- [section] L1/L2/L3 cache (source_projects/self_authored/retrieval-systems/tex/02_memory.tex:43)
