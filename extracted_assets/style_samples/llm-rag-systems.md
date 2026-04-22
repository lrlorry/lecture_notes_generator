# Style Samples: llm-rag-systems

Project type: self_authored
Review board: phase1_inventory_core

## Editorial Role
- None

## Extraction Bias
- None

## Items

### 1. source_projects/self_authored/llm-rag-systems/llm_rag_systems.tex:2-12
- Reason: Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.
- Excerpt preview: \frontmatter \volumefrontmatter {LLM Systems and RAG Engineering} {LLM 系统与 RAG 工程} {LLM Systems and RAG Engineering} {聚焦推理成本、KV cache、检索接口与 agent control} \t...

### 2. source_projects/self_authored/llm-rag-systems/llm_rag_systems/retrieval_interfaces/04_rag_system_design.tex:62-64
- Reason: Shows motivation-first or contrastive framing.; Demonstrates structured mathematical exposition.; Links abstract content back to system or retrieval context.
- Excerpt preview: \begin{example}[同一个 top-$k$ 为什么会同时过度和不足] 设客服知识库里存在两类 query。第一类是“退款政策第 7 条是什么”这类 easy factual query，正确证据往往集中在极少数 anchor-heavy 文档里；第二类是“这个故障是否可能由索引刷新、权限过滤和缓存过期...

### 3. source_projects/self_authored/llm-rag-systems/llm_rag_systems/inference_stack/03_quantization_and_serving.tex:42-48
- Reason: Demonstrates structured mathematical exposition.; Links abstract content back to system or retrieval context.
- Excerpt preview: \begin{definition}[Length heterogeneity penalty] 设同一批次中请求长度分布为 $\{L_i\}_{i=1}^n$，理想分桶调度下的总处理时间为 $T_{\mathrm{bucket}}$，混合调度的总处理时间为 $T_{\mathrm{mixed}}$，定义长度异质...

### 4. source_projects/self_authored/llm-rag-systems/llm_rag_systems/retrieval_interfaces/05_chunking_context_and_quality.tex:28-35
- Reason: Shows motivation-first or contrastive framing.; Links abstract content back to system or retrieval context.
- Excerpt preview: \begin{examplebox}[固定 token 预算下的两个 packing 策略] 设系统最多只能给 generator 1200 token 证据预算。现在有两种 packing 方式： \begin{itemize}[leftmargin=2em] \item \textbf{策略 A}：塞进 6 ...

### 5. source_projects/self_authored/llm-rag-systems/llm_rag_systems/inference_stack/01_transformer_inference.tex:64-66
- Reason: Demonstrates structured mathematical exposition.; Links abstract content back to system or retrieval context.
- Excerpt preview: \begin{definition}[TTFT-dominated regime] 若用户体验和系统 SLA 主要由 time-to-first-token 决定，而后续输出长度相对较短，我们称该工作负载处于 \emph{TTFT-dominated regime}。在这类场景里，prefill 与 packin...
