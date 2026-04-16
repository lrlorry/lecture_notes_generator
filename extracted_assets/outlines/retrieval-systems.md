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
- source_projects/self_authored/retrieval-systems/tex/10_retrieval_serving_bridge.tex - High structural density with 10 sections, 2 theorem-like blocks, and 113 lines.
- source_projects/self_authored/retrieval-systems/tex/19_cross_engine_atlas.tex - High structural density with 10 sections, 0 theorem-like blocks, and 118 lines.
- source_projects/self_authored/retrieval-systems/tex/10_ann_mapping.tex - High structural density with 9 sections, 0 theorem-like blocks, and 362 lines.
- source_projects/self_authored/retrieval-systems/tex/10f_workloads_evaluation.tex - High structural density with 9 sections, 0 theorem-like blocks, and 110 lines.
- source_projects/self_authored/retrieval-systems/tex/10b_llm_serving.tex - High structural density with 9 sections, 0 theorem-like blocks, and 95 lines.

## Detected Heading Skeleton
- [chapter] 如何使用这套讲义
- [chapter] 如何使用这本书
- [section] 一条可迁移的系统判断 contract
- [section] 为什么这本书不按“索引类型目录”来写
- [section] 三条阅读路线
- [section] 本书的评价标准
- [section] 术语与阅读约定
- [section] 正文地图：每一部分到底解决什么问题
- [section] 学习这门课时最容易掉进的三个误区
- [section] 附录怎么用：它不是剩余材料，而是工作台
- [chapter] CPU 计算层
- [section] SIMD（SSE/AVX2/AVX-512）
- [section] 分支预测
- [section] 指令流水线与依赖链
- [section] NUMA 架构
- [section] 总览：把 ANN 查询拆成一条系统流水线
- [subsection] 从算法描述到系统描述
- [subsection] ANN 的四类成本
- [subsection] ANN 研究里最常见的误判
- [subsection] 一个研究者应该形成的系统习惯
- [section] CPU 计算层：SIMD、分支预测、流水线、NUMA
- [subsection] 为什么 CPU 层决定 ANN 的下限性能
- [subsection] SIMD：为什么距离计算天然适合向量化
- [subsubsection] 什么是 SIMD
- [subsubsection] ANN 里哪些核最适合 SIMD
- [subsubsection] 编译器自动向量化与手写 intrinsic
- [subsubsection] 维度与 SIMD 的关系
- [subsection] 分支预测：为什么频繁 if 会慢
- [subsubsection] CPU 不喜欢不可预测的控制流
- [subsubsection] ANN 场景中的常见不可预测分支
- [subsubsection] 如何减少分支代价
- [subsection] 指令流水线：为什么打断流水线有代价
- [subsection] NUMA 架构：多 socket 上的内存亲和性
- [subsubsection] 什么是 NUMA
- [subsubsection] ANN 为什么容易踩 NUMA 坑
- [subsubsection] NUMA 上的工程策略
- [subsection] CPU 层的 profiling 指标怎么读
- [chapter] 内存层次
- [section] Cache line（通常 64 字节）
- [section] L1/L2/L3 cache
