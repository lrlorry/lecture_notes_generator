# Style Samples: ann-index-design

Project type: self_authored
Review board: phase1_inventory_core

## Editorial Role
- None

## Extraction Bias
- None

## Items

### 1. source_projects/self_authored/ann-index-design/ann_index_design/foundations/01_problem_setting_and_workload_contract.tex:6-11
- Reason: Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.
- Excerpt preview: \section{ANN 到底在近似什么} 给定 query 向量 $q$ 与数据库 $\mathcal D=\{x_i\}_{i=1}^N$，exact nearest neighbor search 直接返回 \[ \operatorname*{arg\,topk}_{x\in \mathcal D} s(q...

### 2. source_projects/self_authored/ann-index-design/ann_index_design/foundations/02_exact_baselines_and_candidate_pruning.tex:6-7
- Reason: Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.
- Excerpt preview: \section{Exact 不等于天真} 朴素 exact kNN 的计算量看起来是 $O(Nd)$，但这并不意味着 exact 一定不可用。现代 CPU 上，向量化、cache-friendly blocking、预取与批量化常常能把 exact scan 的吞吐做到相当高；在 GPU 上，大 batch 的...

### 3. source_projects/self_authored/ann-index-design/ann_index_design/index_families/05_filtered_search_updates_and_special_cases.tex:6-7
- Reason: Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.
- Excerpt preview: \section{为什么过滤会让 ANN 突然变难} 一个 unfiltered query 在标准索引上可能很容易，但只要再加一个 predicate，问题就会变成另一种搜索。原因不只是候选变少，而是搜索结构的有效路径也可能被打断。对 IVF 来说，合法候选可能散落到更多 list 中；对图索引来说，原本通向目...

### 4. source_projects/self_authored/ann-index-design/ann_index_design/index_families/03_ivf_pq_and_quantization.tex:33-33
- Reason: Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.
- Excerpt preview: 它的失败边界也同样清楚。若数据分布高度非均匀、过滤条件很强、更新频繁或目标 top-$k$ 极小且需要高精度，量化误差和 list 漏访会更容易放大。特别是在 filtered ANN 中，coarse partition 可能把合法候选切碎到很多小 list 里，使得原本在 unfiltered 场景下很好用的...

### 5. source_projects/self_authored/ann-index-design/ann_index_design/evaluation/06_recall_latency_tuning_and_runbooks.tex:33-36
- Reason: Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.
- Excerpt preview: \retrievallocalrecap \keytakeaways{ ANN 调参最重要的不是记住一串参数，而是先建立完整评测面板，再按结构化顺序扫曲线，并对最坏分组负责。真正稳定的 ANN 系统，一定同时具备 oracle baseline、worst-group 视角和上线 runbook。} \resea...

### 6. source_projects/self_authored/ann-index-design/ann_index_design/foundations/02_exact_baselines_and_candidate_pruning.tex:40-43
- Reason: Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.
- Excerpt preview: \retrievallocalrecap \keytakeaways{ exact baseline 是 ANN 设计的起点，不是礼貌性附录。你必须先知道 exact ceiling 多高，再谈 ANN gap；也必须分清 deterministic candidate pruning 和真正引入近似的算法边界。...

### 7. source_projects/self_authored/ann-index-design/ann_index_design/frontier/07_frontier_questions.tex:27-30
- Reason: Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.
- Excerpt preview: \retrievallocalrecap \keytakeaways{ ANN 的真正前沿问题，不只是让索引再快一点，而是把 filtered difficulty、query budget heterogeneity、hardware affinity 与生命周期管理系统化。未来强工作往往发生在索引、表示和数据...
