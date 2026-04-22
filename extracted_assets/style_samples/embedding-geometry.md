# Style Samples: embedding-geometry

Project type: self_authored
Review board: phase1_inventory_core

## Editorial Role
- None

## Extraction Bias
- None

## Items

### 1. source_projects/self_authored/embedding-geometry/embedding_geometry/primitives/02_contrastive_objectives.tex:62-64
- Reason: Shows motivation-first or contrastive framing.; Demonstrates structured mathematical exposition.; Links abstract content back to system or retrieval context.
- Excerpt preview: \begin{example}[批内更容易，不代表全库更容易] 设训练时每个 batch 都由同一产品域的 query 组成，hard negatives 主要来自措辞相近但答案不同的文档，因此模型很快学会在这一小块分布上把细粒度语义拉开。上线后，query 却要在跨产品、跨版本、跨文档粒度的全库里检索。此时 e...

### 2. source_projects/self_authored/embedding-geometry/embedding_geometry/primitives/01_representation_priors.tex:30-49
- Reason: Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.
- Excerpt preview: 设查询为 $q$，文档为 $x$，编码器为 $f_\theta(\cdot)$，相似度为 \[ s_\theta(q,x)=\langle f_\theta(q),f_\theta(x)\rangle \quad\text{或}\quad -\|f_\theta(q)-f_\theta(x)\|_2^2. \] ...

### 3. source_projects/self_authored/embedding-geometry/embedding_geometry/failure_geometry/05_filtering_and_metric_mismatch.tex:14-26
- Reason: Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.
- Excerpt preview: 设过滤条件对应的可行集合为 \[ \mathcal D_f(q)=\{x\in \mathcal D:\, g(x,q)=1\}, \] 则 filtered retrieval 的目标变为 \[ \argmax_{x\in \mathcal D_f(q)} s_\theta(q,x). \] 真正的困难在于：即...

### 4. source_projects/self_authored/embedding-geometry/embedding_geometry/failure_geometry/05_filtering_and_metric_mismatch.tex:30-44
- Reason: Demonstrates structured mathematical exposition.; Links abstract content back to system or retrieval context.
- Excerpt preview: \begin{definition}[Feasible-neighbor retention] 给定 query $q$、过滤条件 $f$、无条件候选深度 $m$ 以及 filtered oracle top-$k$ 集合 $\mathcal G_k(q,f)$，定义可行近邻保留率为 \[ \mathrm{FNR...

### 5. source_projects/self_authored/embedding-geometry/embedding_geometry/primitives/01_representation_priors.tex:16-26
- Reason: Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.
- Excerpt preview: \begin{examplebox}[一个三文档玩具例子] 设查询 $q$ 有三个候选文档 $d_1,d_2,d_3$。真实效用满足 \[ u(q,d_1)=3,\qquad u(q,d_2)=2,\qquad u(q,d_3)=0, \] 因此理想排序是 $d_1 \succ d_2 \succ d_3$。若表...
