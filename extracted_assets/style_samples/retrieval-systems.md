# Style Samples: retrieval-systems

Project type: self_authored
Review board: phase1_inventory_core

## Editorial Role
- systems_knowledge_source
- engineering_casebook_source

## Extraction Bias
- systems_explanation_sections
- execution_casebooks

## Items

### 1. source_projects/self_authored/retrieval-systems/tex/00_preface.tex:77-79
- Reason: Shows motivation-first or contrastive framing.; Demonstrates structured mathematical exposition.; Links abstract content back to system or retrieval context.
- Excerpt preview: \begin{example}[为什么 rerank 提速经常没有传导到端到端] 设一个检索系统把 rerank 阶段从 24ms 降到 15ms，但 upstream candidate generation 仍经常卡在 35ms 的随机访问和 queueing 上，同时 packing 阶段又新增了 8ms ...

### 2. source_projects/self_authored/retrieval-systems/tex/10_retrieval_serving_bridge.tex:13-15
- Reason: Shows motivation-first or contrastive framing.; Demonstrates structured mathematical exposition.; Links abstract content back to system or retrieval context.
- Excerpt preview: \begin{definition}[Cross-stage budget] 若一个系统把同一份端到端目标同时分配给 retrieval、rerank、packing、generation 与 coordination 等多个阶段，并要求任何局部优化都必须在这份共享预算下解释自己的价值，我们称它遵守 \emph{...

### 3. source_projects/self_authored/retrieval-systems/tex/10_ann_mapping.tex:182-182
- Reason: Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.
- Excerpt preview: 因此它比图索引更容易吃到 SIMD、batching、LUT 复用、prefetch 和 GPU coalescing 的好处，但 nprobe 拉高后也会迅速进入带宽受限区。 很多时候，这些成本并不会直接显示在高层 API 里。应用层看到的只是总延迟或者吞吐下降，而真正的代价可能藏在多级 cache、bad s...

### 4. source_projects/self_authored/retrieval-systems/tex/01_cpu.tex:250-250
- Reason: Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.
- Excerpt preview: ANN 索引常常很大，构建、加载、查询线程又可能由调度器自由迁移。如果数据落在 socket A，线程跑在 socket B，remote DRAM 比例就会直接拉高。 很多时候，这些成本并不会直接显示在高层 API 里。应用层看到的只是总延迟或者吞吐下降，而真正的代价可能藏在多级 cache、bad specu...

### 5. source_projects/self_authored/retrieval-systems/tex/05_storage.tex:386-386
- Reason: Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.
- Excerpt preview: ANN 的磁盘访问若想真正榨出 NVMe，必须理解 queue depth、submission/completion queue、block size 和请求合并。 很多时候，这些成本并不会直接显示在高层 API 里。应用层看到的只是总延迟或者吞吐下降，而真正的代价可能藏在多级 cache、bad specul...

### 6. source_projects/self_authored/retrieval-systems/tex/09_perf_models.tex:182-182
- Reason: Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.
- Excerpt preview: 在 ANN 中，它可能提升 SIMD/GPU 利用率、改善预取、共享 centroid/LUT/graph hot nodes，但也可能拉高单 query 延迟。 很多时候，这些成本并不会直接显示在高层 API 里。应用层看到的只是总延迟或者吞吐下降，而真正的代价可能藏在多级 cache、bad speculat...
