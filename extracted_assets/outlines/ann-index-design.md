# Outline Asset: ann-index-design

Project type: self_authored
Review board: phase1_inventory_core

## Editorial Role
- None

## Strongest For
- None

## Canonical Entrypoints
- source_projects/self_authored/ann-index-design/ann_index_design.tex

## Reusable Sections
- source_projects/self_authored/ann-index-design/ann_index_design/frontier/07_frontier_questions.tex:1-24 - High structural density with 7 sections, 0 theorem-like blocks, and 30 lines.
- source_projects/self_authored/ann-index-design/ann_index_design/appendices/10_toolkit_and_design_patterns.tex:1-38 - High structural density with 5 sections, 0 theorem-like blocks, and 53 lines.
- source_projects/self_authored/ann-index-design/ann_index_design/casebook/09_exercises.tex:1-37 - High structural density with 5 sections, 0 theorem-like blocks, and 53 lines.
- source_projects/self_authored/ann-index-design/ann_index_design/index_families/03_ivf_pq_and_quantization.tex:1-35 - High structural density with 5 sections, 0 theorem-like blocks, and 50 lines.
- source_projects/self_authored/ann-index-design/ann_index_design/index_families/04_graph_based_ann.tex:1-42 - High structural density with 5 sections, 0 theorem-like blocks, and 48 lines.

## Detected Heading Skeleton
- [chapter] 速查表与设计模式 (source_projects/self_authored/ann-index-design/ann_index_design/appendices/10_toolkit_and_design_patterns.tex:1)
- [section] 索引选择速查表 (source_projects/self_authored/ann-index-design/ann_index_design/appendices/10_toolkit_and_design_patterns.tex:6)
- [section] 调参顺序 (source_projects/self_authored/ann-index-design/ann_index_design/appendices/10_toolkit_and_design_patterns.tex:14)
- [section] 常用设计模式 (source_projects/self_authored/ann-index-design/ann_index_design/appendices/10_toolkit_and_design_patterns.tex:22)
- [section] 失败信号到排查方向 (source_projects/self_authored/ann-index-design/ann_index_design/appendices/10_toolkit_and_design_patterns.tex:30)
- [section] 常见反模式 (source_projects/self_authored/ann-index-design/ann_index_design/appendices/10_toolkit_and_design_patterns.tex:38)
- [chapter] 案例册 (source_projects/self_authored/ann-index-design/ann_index_design/casebook/08_casebook.tex:1)
- [section] 案例一：离线推荐大批量打分 (source_projects/self_authored/ann-index-design/ann_index_design/casebook/08_casebook.tex:6)
- [section] 案例二：企业知识库在线检索 (source_projects/self_authored/ann-index-design/ann_index_design/casebook/08_casebook.tex:11)
- [section] 案例三：合规搜索与时间窗 (source_projects/self_authored/ann-index-design/ann_index_design/casebook/08_casebook.tex:16)
- [section] 案例四：高频更新的内容流 (source_projects/self_authored/ann-index-design/ann_index_design/casebook/08_casebook.tex:19)
- [chapter] 习题 (source_projects/self_authored/ann-index-design/ann_index_design/casebook/09_exercises.tex:1)
- [section] 概念题 (source_projects/self_authored/ann-index-design/ann_index_design/casebook/09_exercises.tex:6)
- [section] 设计题 (source_projects/self_authored/ann-index-design/ann_index_design/casebook/09_exercises.tex:14)
- [section] 实验题 (source_projects/self_authored/ann-index-design/ann_index_design/casebook/09_exercises.tex:22)
- [section] 开放题 (source_projects/self_authored/ann-index-design/ann_index_design/casebook/09_exercises.tex:30)
- [section] 作答要求 (source_projects/self_authored/ann-index-design/ann_index_design/casebook/09_exercises.tex:37)
- [chapter] Recall、Latency、调参与 Runbook (source_projects/self_authored/ann-index-design/ann_index_design/evaluation/06_recall_latency_tuning_and_runbooks.tex:1)
- [section] 最小评测面板 (source_projects/self_authored/ann-index-design/ann_index_design/evaluation/06_recall_latency_tuning_and_runbooks.tex:6)
- [section] 按索引家族调参 (source_projects/self_authored/ann-index-design/ann_index_design/evaluation/06_recall_latency_tuning_and_runbooks.tex:11)
- [section] Worst-group 比平均值更有用 (source_projects/self_authored/ann-index-design/ann_index_design/evaluation/06_recall_latency_tuning_and_runbooks.tex:16)
- [section] 上线 runbook (source_projects/self_authored/ann-index-design/ann_index_design/evaluation/06_recall_latency_tuning_and_runbooks.tex:28)
- [chapter] 问题设定与 Workload Contract (source_projects/self_authored/ann-index-design/ann_index_design/foundations/01_problem_setting_and_workload_contract.tex:1)
- [section] ANN 到底在近似什么 (source_projects/self_authored/ann-index-design/ann_index_design/foundations/01_problem_setting_and_workload_contract.tex:6)
- [section] 写清 workload contract (source_projects/self_authored/ann-index-design/ann_index_design/foundations/01_problem_setting_and_workload_contract.tex:15)
- [section] ANN 家族的三种主思路 (source_projects/self_authored/ann-index-design/ann_index_design/foundations/01_problem_setting_and_workload_contract.tex:37)
- [section] 为什么 ANN 课一定先讲 exact baseline (source_projects/self_authored/ann-index-design/ann_index_design/foundations/01_problem_setting_and_workload_contract.tex:42)
- [chapter] Exact Baseline 与候选裁剪 (source_projects/self_authored/ann-index-design/ann_index_design/foundations/02_exact_baselines_and_candidate_pruning.tex:1)
- [section] Exact 不等于天真 (source_projects/self_authored/ann-index-design/ann_index_design/foundations/02_exact_baselines_and_candidate_pruning.tex:6)
- [section] 不改变排序的裁剪 (source_projects/self_authored/ann-index-design/ann_index_design/foundations/02_exact_baselines_and_candidate_pruning.tex:11)
- [section] 从 exact ceiling 到 ANN gap (source_projects/self_authored/ann-index-design/ann_index_design/foundations/02_exact_baselines_and_candidate_pruning.tex:16)
- [section] 为什么 coarse pruning 常常比 fancy ANN 更值钱 (source_projects/self_authored/ann-index-design/ann_index_design/foundations/02_exact_baselines_and_candidate_pruning.tex:35)
- [chapter] 前沿问题 (source_projects/self_authored/ann-index-design/ann_index_design/frontier/07_frontier_questions.tex:1)
- [section] Filtered ANN 仍然是大缺口 (source_projects/self_authored/ann-index-design/ann_index_design/frontier/07_frontier_questions.tex:6)
- [section] Dynamic Budget 与 Hard Query (source_projects/self_authored/ann-index-design/ann_index_design/frontier/07_frontier_questions.tex:9)
- [section] ANN 与硬件协同 (source_projects/self_authored/ann-index-design/ann_index_design/frontier/07_frontier_questions.tex:12)
- [section] 学习型索引与自适应布局 (source_projects/self_authored/ann-index-design/ann_index_design/frontier/07_frontier_questions.tex:15)
- [section] 可诊断性比 leaderboard 更重要 (source_projects/self_authored/ann-index-design/ann_index_design/frontier/07_frontier_questions.tex:18)
- [section] Benchmark 也需要升级 (source_projects/self_authored/ann-index-design/ann_index_design/frontier/07_frontier_questions.tex:21)
- [section] 从索引论文走向系统论文 (source_projects/self_authored/ann-index-design/ann_index_design/frontier/07_frontier_questions.tex:24)
