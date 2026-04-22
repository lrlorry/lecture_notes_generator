# Style Samples: gpu-vector-search

Project type: self_authored
Review board: phase1_inventory_core

## Editorial Role
- None

## Extraction Bias
- None

## Items

### 1. source_projects/self_authored/gpu-vector-search/gpu_vector_search.tex:2-41
- Reason: Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.
- Excerpt preview: \frontmatter \volumefrontmatter {GPU Vector Search and CUDA Acceleration} {GPU 向量检索与 CUDA 加速} {GPU Vector Search and CUDA Acceleration} {从 CUDA 心智模型到 IVF-PQ、...

### 2. source_projects/self_authored/gpu-vector-search/gpu_vector_search/indices/03_ivf_flat_ivf_pq_on_gpu.tex:50-51
- Reason: Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.
- Excerpt preview: \section{用 Faiss / cuVS 读懂这条路线} 现成系统里，Faiss GPU 和 RAPIDS cuVS 都能帮助你形成这条结构直觉。真正该学的不是“调用哪个接口”，而是看它们内部怎样把问题拆成 coarse assignment、candidate gather、distance comput...

### 3. source_projects/self_authored/gpu-vector-search/gpu_vector_search/indices/05_graph_ann_and_filtered_processing_on_gpu.tex:274-277
- Reason: Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.
- Excerpt preview: \systemslocalrecap \keytakeaways{ GPU 图索引不是把 CPU 图搜索翻译成 CUDA，而是要把图结构、frontier 表达、visited 去重和搜索节奏一起改写成 GPU 更规则的工作形态。真正成熟的设计通常从图和构图阶段就开始考虑 GPU，而在 filtered work...

### 4. source_projects/self_authored/gpu-vector-search/gpu_vector_search/frontier/06_frontier_questions.tex:15-16
- Reason: Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.
- Excerpt preview: \section{Filter-aware kernels} GPU ANN 的一个明显空白，是大量系统仍把 filter 视为 host 侧条件，而不是 device 侧一等公民。真正困难的地方不只是“再加一个 if”，而是 filter 会改变候选密度、访问局部性和 top-$k$ 压力。未来值得做的，是把 ...
