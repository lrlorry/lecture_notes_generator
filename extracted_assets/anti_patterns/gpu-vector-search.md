# Anti Patterns: gpu-vector-search

Project type: self_authored
Review board: phase1_inventory_core

## Editorial Role
- None

## Extraction Bias
- None

## Items

### 1. source_projects/self_authored/gpu-vector-search/gpu_vector_search/foundations/01_cuda_mental_model_for_vector_search.tex:13-13
- Reason: Potentially good prose, but not distinctive enough for strict house-style curation.
- Excerpt preview: CPU 的设计目标是\textbf{单线程延迟最小化}。为了让一条指令流尽可能快地执行完，CPU 工程师在芯片上投入了大量面积用于：乱序执行（out-of-order execution）、分支预测（branch prediction）、超标量流水线和多级 cache。一块现代 CPU 芯片上，真正做浮点运算的 ...

### 2. source_projects/self_authored/gpu-vector-search/gpu_vector_search/foundations/01_cuda_mental_model_for_vector_search.tex:15-15
- Reason: Potentially good prose, but not distinctive enough for strict house-style curation.
- Excerpt preview: GPU 的设计目标则完全相反：\textbf{吞吐量最大化}。GPU 芯片几乎把全部面积都给了大量简单的 ALU，几乎不做分支预测，不做乱序执行，cache 也远比 CPU 小。GPU 的延迟容忍策略不是硬件猜测，而是”用足够多的 warp 来轮换”——当一个 warp 在等待内存时，SM（Streaming M...

### 3. source_projects/self_authored/gpu-vector-search/gpu_vector_search/indices/05_graph_ann_and_filtered_processing_on_gpu.tex:112-113
- Reason: Potentially good prose, but not distinctive enough for strict house-style curation.
- Excerpt preview: \subsection{负载均衡为什么格外难} 图遍历的另一个典型难题是 workload imbalance。同一批 query 中，有的 query 很快就收敛，有的 query 却会沿着很长路径探索。CPU 上这只是线程负载不均，GPU 上则会直接变成 warp divergence 和 block 闲置。...

### 4. source_projects/self_authored/gpu-vector-search/gpu_vector_search/indices/03_ivf_flat_ivf_pq_on_gpu.tex:12-12
- Reason: Potentially good prose, but not distinctive enough for strict house-style curation.
- Excerpt preview: 更细一点看，GPU 上的 IVF-Flat 往往不是“一个 kernel 做完所有事”，而是一个很清楚的两阶段流水。第一阶段处理 coarse centroids，目标是尽快筛出要访问的 list；第二阶段处理 list 内向量，目标是把大量规则距离计算与候选选择做满硬件。只要工程团队把这两段分开看，很多调优就会...
