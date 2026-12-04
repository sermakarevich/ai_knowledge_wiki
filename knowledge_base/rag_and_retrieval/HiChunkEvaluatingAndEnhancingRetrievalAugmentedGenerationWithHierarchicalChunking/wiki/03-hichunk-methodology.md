[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# HiChunk Methodology: Iterative Inference and Auto-Merge Retrieval
**In one sentence:** Documents exceeding the inference input length L are chunked by iterative local inference merged into global chunk points with residual-line correction for hierarchical drift, and retrieved with the Auto-Merge algorithm that merges child chunks upward into parents under three token-budget conditions.
## Key points
- Iterative inference handles documents exceeding predefined input length L by windowing sentences S[a:b] with b = arg max b̂ (S[a:b̂] < L), inferring local chunk points LCP via HiChunk, merging them into global points GCP, and iterating until a = N.
- Hierarchical drift occurs when a local inference result contains only one level-1 chunk, and is mitigated by constructing residual text lines from known document structures to guide hierarchical judgments.
- Algorithm 1 branches on the local result: if len(LCP1) ≥ 2, the next start a ← LCP1[-1] with res_lines ← None; otherwise a ← b with res_lines ← GetResLines(GCP1:k).
- Auto-Merge retrieval balances semantic richness and completeness by traversing query-ranked chunks C_sorted[1:M], tracking recalled nodes in noderet and used budget tk_cur = Σ len(n).
- Upward merge into parent p requires all three conditions: Cond1 (≥2 children of p in noderet), Cond2 (recalled child length ≥ adaptive threshold θ*), and Cond3 (remaining budget T − tk_cur ≥ len(p)).
- The adaptive threshold θ*(tk_cur, p) = len(p)/3 × (1 + tk_cur/T) rises from len(p)/3 to 2×len(p)/3 as budget is consumed, so higher-ranking chunks merge upward more easily.
- Chunking accuracy is evaluated on Gov-report (words > 5k) and Qasper with F1 L1, F1 L2, and F1 Lall; retrieval and full RAG use Qasper, GutenQA, OHRBench, LongBench (8 subsets, 1,550 QA pairs), and HiCBench with Fact-Cov averaged over 5 runs.
- Experimental settings fix training on Gov-report, Qasper, and Wiki-727 with Qwen3-4B (lr 1e-5, batch 64, train length 8192, inference length 16384, sentence ≤ 100 characters), retrieval with Bge-m3 under a 4096-token context budget, and responses from Llama3.1-8b, Qwen3-8b, and Qwen3-32b.
---
## Iterative inference for long documents
> "For documents that exceed the predefined inference input length L, an iterative inference approach is required. The process begins by initializing the start sentence id of the current iteration as a = 0 and determining the end sentence id b to ensure the constructed input length is less than the maximum predefined length L."
- Window selection: `b = arg max_b̂ (S[a:b̂] < L)`; Algorithm 1 writes the bound as `S[a:b̂] ≤ L`.
- Local step: `LCP1:k ← HiChunk(S[a:b])`, then `GCP1:k ← Merge(GCP1:k, LCP1:k)`.
- Termination: repeat with a new value of a until `a = N`.
- Stated failure mode: "iterative inference suffers from hierarchical drift when there is only one level 1 chunk in the local inference result."
- Stated fix: "we construct residual text lines from known document structures to guide the model making correct hierarchical judgments."
- Algorithm 1 initialization: `S[1:N] ← SentTokenize(D); a ← 1; res_lines ← None; GCP1:k ← []`.
- Algorithm 1 update rule:
  - `if len(LCP1) ≥ 2` (comment: "the last chunk point at first level"): `a ← LCP1[-1]; res_lines ← None`
  - `else`: `a ← b; res_lines ← GetResLines(GCP1:k)`
  - then `b ← argmax_b̂ (S[a:b̂] ≤ L)` and loop `while 1 ≤ a < b ≤ N`.

## Auto-Merge retrieval algorithm
> "To balance the semantic richness and completeness of recalled contexts, we propose Auto-Merge retrieval algorithm. This algorithm uses a series of conditions to control the extent to which child nodes are merged upward into parent nodes."
- Traversal: `C_sorted[1:M] ← Sorted(C[1:M], q)`; `noderet ← [], tk_cur ← 0`.
- Per step i: record `tk_cur = Σ_{n ∈ noderet} len(n)`, add `C_sorted[i]` to noderet, denote its parent by p, then merge upward while Cond1 and Cond2 and Cond3 hold.
- Cond1: `Σ_{n ∈ noderet} 1(n ∈ p.children) ≥ 2` (intersection of children of p with noderet has at least two elements).
- Cond2: `Σ_{n ∈ (noderet ∩ p.children)} len(n) ≥ θ*`, with `θ*(tk_cur, p) = len(p)/3 × (1 + tk_cur/T)`; "As tk_cur increases, θ* gradually increases from len(p)/3 to 2×len(p)/3. This means that higher-ranking chunks are more likely to merge upward."
- Cond3: `T − tk_cur ≥ len(p)` (remaining token budget exceeds the length of p's chunk).
- Algorithm 2 merge step: `noderet ← Merge(noderet, p)` ("add p to noderet and remove nodes covered by p"), rebuild `ctx, tk_cur ← BuildContext(noderet)`, ascend `p ← p.parent`; break if `tk_cur ≥ T`; return `ctx[:T]`.

## Experiments: datasets and metrics
- Chunking accuracy: test subsets of Gov-report and Qasper; Gov-report keeps documents with word count > 5k; metrics are F1 of chunking points with F1 L1 (level 1), F1 L2 (level 2), and F1 Lall (level ignored).
- Retrieval evaluation: Qasper, GutenQA, and OHRBench, which "contain evidence relevant to the question."
- Full RAG pipeline: LongBench, Qasper, GutenQA, OHRBench; LongBench RAG has 8 subsets, 1,550 QA pairs, split into single-document QA and multiple-document QA.
- Qasper: 1,372 QA pairs from 416 documents. GutenQA: 3,000 QA pairs from 100 documents, average 146,506 words per document.
- OHRBench: documents from seven areas; keeps word counts > 4k with original QA pairs as task T0, denoted OHRBench(T0).
- Response quality: F1 score and Rouge; all experiments run in the LongBench code repository.
- HiCBench covers chunking accuracy, evidence recall rate, and RAG response quality; response quality uses Fact-Cov, "repeatedly calculated 5 times to take the average."
- Table 2 dataset statistics:

| Dataset | Qasper | GutenQA | OHRBench(T0) | HiCBench(T1, T2) |
|---|---|---|---|---|
| Numdoc | 416 | 100 | 214 | 130 |
| Sentd | 164 | 5,373 | 886 | 298 |
| Wordd | 4.2k | 146.5k | 26.8k | 8.5k |
| Numqa | 1,372 | 3,000 | 4,702 | (659, 541) |
| Wordq | 8.9 | 16.0 | 22.2 | (31.0, 33.0) |
| Worda | 16.0 | 26.0 | 4.8 | (130.1, 126.4) |
| Worde | 239.4 | 39.3 | 39.1 | (561.5, 560.5) |
| Sente | 10.5 | 1.7 | 1.7 | (20.5, 20.4) |

## Comparison methods and experimental settings
- FC200: fixed rule-based chunking after sentence splitting, fixed size 200.
- SC: semantic chunker using embedding similarity between adjacent paragraphs with bge-large-en-v1.5.
- LC: LumberChunker predicting chunk positions with Deepseek-r1-0528, sampling temperature 0.1.
- HC200: proposed hierarchical chunker, further fixed-chunked at size 200. HC200+AM adds Auto-Merge retrieval on HC200.
- Training data: Gov-report, Qasper, and Wiki-727 (explicit document structure); base model Qwen3-4B with learning rate 1e-5 and batch size 64.
- Lengths: maximum training length 8192 and inference length 16384 tokens; each sentence limited to within 100 characters.
- Retrieval: context length limited by tokens (4096 tokens max) rather than chunk count; embedding model Bge-m3 throughout RAG evaluation.
- Response models: Llama3.1-8b, Qwen3-8b, and Qwen3-32b.

**Covers:** Iterative inference through Experimental Settings (§5.1–5.3, Algorithms 1–2, Table 2)
