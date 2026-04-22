# Style Samples: modern-retrieval

Project type: self_authored
Review board: phase1_inventory_core

## Editorial Role
- None

## Extraction Bias
- None

## Items

### 1. source_projects/self_authored/modern-retrieval/modern_retrieval.tex:2-12
- Reason: Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.
- Excerpt preview: \frontmatter \volumefrontmatter {Modern Retrieval Systems} {现代检索系统：从经典 IR 到 RAG} {Modern Retrieval Systems: From Classical IR to RAG} {覆盖候选生成、混合检索、重排、评测与证据组装...

### 2. source_projects/self_authored/modern-retrieval/modern_retrieval/retrieval_primitives/01_lexical_retrieval.tex:47-49
- Reason: Shows motivation-first or contrastive framing.; Demonstrates structured mathematical exposition.; Links abstract content back to system or retrieval context.
- Excerpt preview: \begin{example}[Lexical anchor 决定 rerank 的起跑线] 设企业知识库里同时存在 \texttt{index-backfill-v2} 与 \texttt{index-backfill-v3} 两套运维文档，而 query 是“v3 backfill 卡在 compaction...

### 3. source_projects/self_authored/modern-retrieval/modern_retrieval/evaluation_and_rag/06_rag_evidence_pipeline.tex:29-35
- Reason: Shows motivation-first or contrastive framing.; Demonstrates structured mathematical exposition.; Links abstract content back to system or retrieval context.
- Excerpt preview: \begin{definition}[Evidence coverage] 给定 query $q$ 和最小支持证据集合 $\mathcal E^\star(q)$，若检索与 packing 后进入上下文的证据集合为 $\widehat{\mathcal E}(q)$，则我们把 \[ \mathrm{Covera...

### 4. source_projects/self_authored/modern-retrieval/modern_retrieval/frontier/08_frontier_questions.tex:32-34
- Reason: Shows motivation-first or contrastive framing.; Demonstrates structured mathematical exposition.; Links abstract content back to system or retrieval context.
- Excerpt preview: \begin{definition}[Evidence-centric utility] 如果我们把 retrieval 成功定义为“最终答案所需证据是否以正确粒度和正确组织方式进入上下文，并被模型有效利用”，而不只定义为“排序分数是否更高”，这种目标就可以称为 \emph{evidence-centric ut...

### 5. source_projects/self_authored/modern-retrieval/modern_retrieval/evaluation_and_rag/06_rag_evidence_pipeline.tex:37-39
- Reason: Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.
- Excerpt preview: \begin{examplebox}[两种 chunking 策略如何改写同一个问题] 设一个企业知识库问题需要三段证据：产品版本、权限前提和回滚条件。若按固定 512 token 切块，三段证据可能分散在两个大 chunk 里，文档级 recall 看起来很好，但 packing 时只保留了版本和权限，回滚条件...
