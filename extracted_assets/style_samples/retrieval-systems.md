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

### 3. source_projects/self_authored/retrieval-systems/tex/10b_llm_serving.tex:62-66
- Reason: Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.
- Excerpt preview: 记 \[ T_{\mathrm{serve}} = T_{\mathrm{queue}} + T_{\mathrm{prefill}} + N_{\mathrm{decode}} \cdot T_{\mathrm{step}} + T_{\mathrm{copy}} + T_{\mathrm{sched}}, \...

### 4. source_projects/self_authored/retrieval-systems/tex/10c_rag_pipeline.tex:31-37
- Reason: Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.
- Excerpt preview: 把候选送进最终 prompt，不是简单的截断。系统上至少有三件事同时发生： \begin{itemize} \item 候选要去重、去冗余、按来源和证据组织； \item 片段之间需要决定顺序，以减少生成阶段的注意力浪费； \item token 预算有限，任何多放一个 chunk，都是对其他证据的机会成本。 \...

### 5. source_projects/self_authored/retrieval-systems/tex/01_overview.tex:21-23
- Reason: Shows motivation-first or contrastive framing.; Demonstrates structured mathematical exposition.; Links abstract content back to system or retrieval context.
- Excerpt preview: \begin{example}[为什么同一个 HNSW 参数在两台机器上表现不同] 设两台机器上的 HNSW 都用同样的 \texttt{M} 和 \texttt{efSearch}。若一台机器内存局部性更好、NUMA 干扰更低、线程绑核更稳，那么“同一个算法参数”实际对应的是不同的执行路径条件。只看算法描述会以...

### 6. source_projects/self_authored/retrieval-systems/tex/10d_batching_scheduling.tex:27-33
- Reason: Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.
- Excerpt preview: 例如： \begin{itemize} \item retrieval 的 burst 可能抢走 GPU 上原本属于 rerank 的时间片； \item 某个长上下文生成请求会挤占大量 KV cache，拖慢同卡上的短请求； \item 后台索引构建或 compaction 会污染 page cache，反噬线...
