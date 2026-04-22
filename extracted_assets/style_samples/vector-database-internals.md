# Style Samples: vector-database-internals

Project type: self_authored
Review board: phase1_inventory_core

## Editorial Role
- None

## Extraction Bias
- None

## Items

### 1. source_projects/self_authored/vector-database-internals/vector_database_internals.tex:2-41
- Reason: Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.
- Excerpt preview: \frontmatter \volumefrontmatter {Vector Database Internals and Hybrid Query Processing} {向量数据库内核与混合查询处理} {Vector Database Internals and Hybrid Query Processi...

### 2. source_projects/self_authored/vector-database-internals/vector_database_internals/foundations/01_system_contract_and_data_model.tex:6-7
- Reason: Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.
- Excerpt preview: \section{Vector DB 不只是一个索引} 一个裸 ANN 库主要回答“如何高效近似 top-$k$”。而 vector database 还必须回答：向量与 metadata 如何共同建模、数据如何更新、查询如何计划、租户如何隔离、结果如何观测与回滚。换句话说，vector DB 负责的是一个长期运...

### 3. source_projects/self_authored/vector-database-internals/vector_database_internals/query_processing/03_hybrid_query_planning_and_filtering.tex:23-31
- Reason: Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.
- Excerpt preview: 系统先按 vector-first 跑了一轮 ANN，发现前 200 个候选里只有 2 个满足权限过滤。 此时如果业务要求至少返回 20 个可用候选，planner 可以选择： \begin{itemize}[leftmargin=2em] \item 继续扩大向量搜索预算； \item 切回 filter-fi...

### 4. source_projects/self_authored/vector-database-internals/vector_database_internals/frontier/06_frontier_questions.tex:27-30
- Reason: Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.
- Excerpt preview: \systemslocalrecap \keytakeaways{ 向量数据库真正的前沿问题，多半不是再加一个索引，而是把 planner、lifecycle、multitenancy、recovery 和 observability 做成成熟数据库能力。} \researchprompt{如果你想让自己的工作更...

### 5. source_projects/self_authored/vector-database-internals/vector_database_internals/query_processing/03_hybrid_query_planning_and_filtering.tex:51-54
- Reason: Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.
- Excerpt preview: \systemslocalrecap \keytakeaways{ 混合查询计划的核心不是选一个固定策略，而是理解合法候选集合与向量索引之间的关系。只用 selectivity 做 planner 特征通常太粗；真正成熟的系统必须支持动态切换和 regret-aware 评测。} \researchprompt{...

### 6. source_projects/self_authored/vector-database-internals/vector_database_internals/foundations/01_system_contract_and_data_model.tex:31-34
- Reason: Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.
- Excerpt preview: \systemslocalrecap \keytakeaways{ vector DB 管理的不是孤立 embedding，而是“向量 + 标量约束 + 生命周期 + 服务契约”。真正的数据库视角从数据模型和查询 contract 开始，而不是从某个 ANN 索引名字开始。} \researchprompt{如果...
