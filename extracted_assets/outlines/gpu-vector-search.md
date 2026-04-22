# Outline Asset: gpu-vector-search

Project type: self_authored
Review board: phase1_inventory_core

## Editorial Role
- None

## Strongest For
- None

## Canonical Entrypoints
- source_projects/self_authored/gpu-vector-search/gpu_vector_search.tex

## Reusable Sections
- source_projects/self_authored/gpu-vector-search/gpu_vector_search/indices/05_graph_ann_and_filtered_processing_on_gpu.tex:1-261 - High structural density with 12 sections, 0 theorem-like blocks, and 277 lines.
- source_projects/self_authored/gpu-vector-search/gpu_vector_search/indices/03_ivf_flat_ivf_pq_on_gpu.tex:1-53 - High structural density with 9 sections, 0 theorem-like blocks, and 72 lines.
- source_projects/self_authored/gpu-vector-search/gpu_vector_search/frontier/06_frontier_questions.tex:1-52 - High structural density with 9 sections, 0 theorem-like blocks, and 65 lines.
- source_projects/self_authored/gpu-vector-search/gpu_vector_search/foundations/01_cuda_mental_model_for_vector_search.tex:1-133 - High structural density with 8 sections, 0 theorem-like blocks, and 151 lines.
- source_projects/self_authored/gpu-vector-search/gpu_vector_search/systems/04_batching_memory_and_profiling.tex:1-49 - High structural density with 7 sections, 0 theorem-like blocks, and 71 lines.

## Detected Heading Skeleton
- [chapter] CUDA 工具链与实验手册 (source_projects/self_authored/gpu-vector-search/gpu_vector_search/appendices/09_cuda_toolkit_and_lab_protocol.tex:1)
- [section] 最小工具链 (source_projects/self_authored/gpu-vector-search/gpu_vector_search/appendices/09_cuda_toolkit_and_lab_protocol.tex:6)
- [section] 实验顺序 (source_projects/self_authored/gpu-vector-search/gpu_vector_search/appendices/09_cuda_toolkit_and_lab_protocol.tex:14)
- [section] 常见反模式 (source_projects/self_authored/gpu-vector-search/gpu_vector_search/appendices/09_cuda_toolkit_and_lab_protocol.tex:22)
- [section] 最小 profiling 记录模板 (source_projects/self_authored/gpu-vector-search/gpu_vector_search/appendices/09_cuda_toolkit_and_lab_protocol.tex:30)
- [section] 一个建议的实验报告骨架 (source_projects/self_authored/gpu-vector-search/gpu_vector_search/appendices/09_cuda_toolkit_and_lab_protocol.tex:40)
- [chapter] 案例册 (source_projects/self_authored/gpu-vector-search/gpu_vector_search/casebook/07_casebook.tex:1)
- [section] 案例一：离线回填 (source_projects/self_authored/gpu-vector-search/gpu_vector_search/casebook/07_casebook.tex:6)
- [section] 案例二：在线低延迟语义搜索 (source_projects/self_authored/gpu-vector-search/gpu_vector_search/casebook/07_casebook.tex:11)
- [section] 案例三：强过滤企业检索 (source_projects/self_authored/gpu-vector-search/gpu_vector_search/casebook/07_casebook.tex:16)
- [section] 案例四：多阶段检索服务 (source_projects/self_authored/gpu-vector-search/gpu_vector_search/casebook/07_casebook.tex:19)
- [section] 案例五：单卡 GPU 做 billion-scale (source_projects/self_authored/gpu-vector-search/gpu_vector_search/casebook/07_casebook.tex:22)
- [chapter] 习题 (source_projects/self_authored/gpu-vector-search/gpu_vector_search/casebook/08_exercises.tex:1)
- [section] CUDA 基础 (source_projects/self_authored/gpu-vector-search/gpu_vector_search/casebook/08_exercises.tex:6)
- [section] Kernel 设计 (source_projects/self_authored/gpu-vector-search/gpu_vector_search/casebook/08_exercises.tex:12)
- [section] Profiling (source_projects/self_authored/gpu-vector-search/gpu_vector_search/casebook/08_exercises.tex:18)
- [section] 系统选型 (source_projects/self_authored/gpu-vector-search/gpu_vector_search/casebook/08_exercises.tex:24)
- [section] 论文阅读题 (source_projects/self_authored/gpu-vector-search/gpu_vector_search/casebook/08_exercises.tex:30)
- [section] 研究设计题 (source_projects/self_authored/gpu-vector-search/gpu_vector_search/casebook/08_exercises.tex:37)
- [chapter] 向量检索的 CUDA 心智模型 (source_projects/self_authored/gpu-vector-search/gpu_vector_search/foundations/01_cuda_mental_model_for_vector_search.tex:1)
- [section] CPU 与 GPU 的执行哲学为什么不同 (source_projects/self_authored/gpu-vector-search/gpu_vector_search/foundations/01_cuda_mental_model_for_vector_search.tex:6)
- [subsection] 两种硬件哲学的根源 (source_projects/self_authored/gpu-vector-search/gpu_vector_search/foundations/01_cuda_mental_model_for_vector_search.tex:9)
- [subsection] 硬件规格差异与实际含义 (source_projects/self_authored/gpu-vector-search/gpu_vector_search/foundations/01_cuda_mental_model_for_vector_search.tex:25)
- [subsection] SIMD 与 SIMT：两种并行模型的实质差异 (source_projects/self_authored/gpu-vector-search/gpu_vector_search/foundations/01_cuda_mental_model_for_vector_search.tex:38)
- [subsection] 内存带宽是 GPU 的真正瓶颈 (source_projects/self_authored/gpu-vector-search/gpu_vector_search/foundations/01_cuda_mental_model_for_vector_search.tex:54)
- [subsection] 把差异翻译成 ANN 选择 (source_projects/self_authored/gpu-vector-search/gpu_vector_search/foundations/01_cuda_mental_model_for_vector_search.tex:68)
- [section] 线程映射比公式更重要 (source_projects/self_authored/gpu-vector-search/gpu_vector_search/foundations/01_cuda_mental_model_for_vector_search.tex:89)
- [section] Warp 是最自然的协作边界 (source_projects/self_authored/gpu-vector-search/gpu_vector_search/foundations/01_cuda_mental_model_for_vector_search.tex:94)
- [section] 内存层次决定大半性能 (source_projects/self_authored/gpu-vector-search/gpu_vector_search/foundations/01_cuda_mental_model_for_vector_search.tex:106)
- [section] Occupancy 不该被神化 (source_projects/self_authored/gpu-vector-search/gpu_vector_search/foundations/01_cuda_mental_model_for_vector_search.tex:111)
- [section] 向量检索里的典型并行模式 (source_projects/self_authored/gpu-vector-search/gpu_vector_search/foundations/01_cuda_mental_model_for_vector_search.tex:116)
- [section] 什么样的 ANN 更适合 GPU (source_projects/self_authored/gpu-vector-search/gpu_vector_search/foundations/01_cuda_mental_model_for_vector_search.tex:130)
- [section] 为什么课程项目总是从 baseline 开始 (source_projects/self_authored/gpu-vector-search/gpu_vector_search/foundations/01_cuda_mental_model_for_vector_search.tex:133)
- [chapter] 前沿问题 (source_projects/self_authored/gpu-vector-search/gpu_vector_search/frontier/06_frontier_questions.tex:1)
- [section] Multi-GPU 与分布式向量检索 (source_projects/self_authored/gpu-vector-search/gpu_vector_search/frontier/06_frontier_questions.tex:6)
- [section] Adaptive batching 与 runtime control (source_projects/self_authored/gpu-vector-search/gpu_vector_search/frontier/06_frontier_questions.tex:9)
- [section] 低精度与近似的叠加 (source_projects/self_authored/gpu-vector-search/gpu_vector_search/frontier/06_frontier_questions.tex:12)
- [section] Filter-aware kernels (source_projects/self_authored/gpu-vector-search/gpu_vector_search/frontier/06_frontier_questions.tex:15)
- [section] 数据布局与内存层次协同 (source_projects/self_authored/gpu-vector-search/gpu_vector_search/frontier/06_frontier_questions.tex:18)
- [section] Benchmark 与复现实验仍不成熟 (source_projects/self_authored/gpu-vector-search/gpu_vector_search/frontier/06_frontier_questions.tex:21)
