# Anti Patterns: vector-database-internals

Project type: self_authored
Review board: phase1_inventory_core

## Editorial Role
- None

## Extraction Bias
- None

## Items

### 1. source_projects/self_authored/vector-database-internals/vector_database_internals/serving/05_observability_slos_and_evaluation.tex:15-22
- Reason: Potentially good prose, but not distinctive enough for strict house-style curation.
- Excerpt preview: \section{最小观测面板} 一个能真正支撑运维的 vector DB 面板，至少应同时展示三类信息： \begin{itemize}[leftmargin=2em] \item 服务面：QPS、p95/p99 latency、timeout、fallback rate； \item 质量面：unfilter...

### 2. source_projects/self_authored/vector-database-internals/vector_database_internals/storage/02_storage_layout_and_index_lifecycle.tex:6-7
- Reason: Readable content, but the fragment is not distinctive enough to become a house-style sample.
- Excerpt preview: \section{存储布局决定后面的很多事} 向量数据库的存储布局至少涉及三类对象：向量本体、metadata 列以及索引结构。它们可以更偏 row-oriented，也可以更偏 columnar，或采用对象块与日志混合组织。布局不仅影响吞吐，也影响更新与过滤性能。比如 metadata 若以列式存放，predi...
