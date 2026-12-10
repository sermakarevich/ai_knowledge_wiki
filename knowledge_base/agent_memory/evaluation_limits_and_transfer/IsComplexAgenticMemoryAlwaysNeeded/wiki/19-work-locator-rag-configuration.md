[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Work and Locator Reported RAG Configuration
**In one sentence:** Many prior RAG baselines paired overly large chunks or too-low top-k (and no cross-encoder reranking) with matched readers, limiting retrieval specificity or evidence coverage and motivating joint chunk-size, depth, and reranking controls under matched budgets.
## Key points
- Mem0 searched seven chunk sizes (128–8192 tokens) but always used k ∈ {1, 2} with embedding similarity only, retrieving at most two evidence locations (LoCoMo RAG 60.97 with GPT-4o-mini).
- Memobase's public RAG used 500-token chunks with k = 1 by embedding cosine similarity, so evidence split across chunks cannot be combined and no independent RAG score is reported.
- Nemori's RAG-4096 used 4096-token chunks (LoCoMo 30.20 GPT-4o-mini / 32.90 GPT-4.1-mini), bundling many dialogue details and reducing dense-retrieval specificity while spending context on unrelated material.
- RecMem used message-preserving ∼2048-token chunks with k = 3/5 (LoCoMo 49.68/54.42; LongMemEval-S 59.40/67.00 for GPT-4o-mini/GPT-4.1-mini), keeping coarse units and few evidence locations even at matched budgets.
- Memora used 500-token chunks with k = 3 (LoCoMo 63.30 with GPT-4.1-mini; at most 1500 source tokens of evidence), and BEAM/LIGHT returned only five user–assistant pairs per query, limiting coverage of dispersed evidence.
- Several other evaluations already vary granularity/depth (PREMem turn/session, SGMem k = 5/10, MemoryAgent-Bench 512/4096-token units with k ∈ {2, 5, 10}, LoCoMo/LongMemEval/SeCom), leaving cross-encoder reranking over a larger candidate pool as the distinct remaining control.
---
## Reported RAG configurations (Table 34 continued)
**Covers:** Table 34 continued, pp. 47–48 (work + locator → reported RAG configuration and reference score → missing/under-tuned design choice)

| Work and locator | Reported RAG configuration and reference score | Missing or under-tuned design choice |
|---|---|---|
| Mem0 [4], Sec. 3.3; Tab. 2 | LoCoMo RAG (256/2) reaches 60.97 with GPT-4o-mini. Searches seven chunk sizes, 128–8192 tokens, but always uses k ∈ {1, 2} and embedding similarity only. | Top-k too low (k ≤ 2): even small-chunk configurations retrieve at most two evidence locations across the chunk-size search. |
| Memobase [28], LoCoMo evaluation | Public raw-RAG configuration uses 500-token chunks and k = 1, ranked by embedding cosine similarity. No independent RAG score reported; comparison scores for other methods imported from Mem0. | Top-k too low (k = 1): only one 500-token chunk reaches the reader, so evidence distributed across multiple chunks cannot be combined. |
| Nemori [30], Sec. 4 | RAG-4096 uses 4096-token chunks; LoCoMo RAG reference is 30.20 with GPT-4o-mini and 32.90 with GPT-4.1-mini. | Chunk size too large (4096 tokens): each retrieval unit bundles many dialogue details, reducing specificity of dense retrieval and spending context on unrelated material. |
| RecMem [5], App. E.1, E.5 | Message-preserving ∼2048-token chunks; k = 3/5 on LoCoMo/LongMemEval-S. Scores: LoCoMo 49.68/54.42; LongMemEval-S 59.40/67.00 (GPT-4o-mini/GPT-4.1-mini). | Chunk size too large (∼2048 tokens), and top-k too low (k = 3/5). Matched budgets still use coarse retrieval units and restrict evidence to a few locations. |
| Memora [53], Sec. 5.1 | 500-token chunks, k = 3; LoCoMo 63.30 with GPT-4.1-mini. The reported 65.60 LongMemEval result belongs to Full-context and is excluded here. | Top-k too low (k = 3): only three chunks, totaling at most 1500 source tokens, can supply evidence from the conversation. |
| xMemory [12], Secs. 4.1, 5.3 | Top-20 original-message chunks by vector similarity; LoCoMo 27.95 BLEU-1 / 36.48 F1 with Qwen3-8B. | Cross-encoder reranking absent from reported raw baseline. LLMLingua-2 evaluated separately as a pruning control. |
| BEAM / LIGHT [43], Sec. 4.1; App. C.3 | On BEAM, RAG indexes each user–assistant pair and returns the five most similar pairs; BGE-small and BGE-large compared. | Top-k too low (k = 5): only five user–assistant pairs can cover evidence dispersed across a long conversation. |
| PREMem [18], Secs. 4.1, 5.3 | Turn/session retrieval with Stella-400M; context-budget experiments included. | Short-turn retrieval can separate evidence from adjacent context; whole-session retrieval can bundle unrelated material. Structural units vary in token length. |
| LightMem [7], Tab. 1; App. D.1–D.2 | NaiveRAG scores 61.00 on LongMemEval-S with GPT-4o-mini. | Chunk size, final k, and candidate/reranking policy underspecified; an independently tuned raw baseline is not documented. |
| LoCoMo [27], Secs. 5–6; App. C.1 | DRAGON retrieval with GPT-3.5-Turbo-16k; dialogue units, observations, summaries, and retrieval counts compared. | No separate cross-encoder reranker reported for the raw-dialogue baseline. |
| LongMemEval [50], Sec. 5; App. E | Studies session/round units, fact-expanded keys, temporal filtering, budgets, and reading policies. | Extensive retrieval tuning already present; remaining omission is cross-encoder reranking over a larger candidate pool. |
| SeCom [34], Tab. 1; App. A.5 | MPNet turn retrieval: 57.99 GPT4Score on author-generated LoCoMo QA; 54.77 turns occupy 3288 tokens on average under a 4k-token budget. | Turns average only about 60 tokens, so evidence can be separated from adjacent context. A token-window raw alternative could preserve local context within each retrieval unit. |
| SGMem [52], Sec. 4.3; Tab. 1 | Tests turn/round/session units at k = 5, 10. Top-10 turn/session RAG: 54.4/57.6 on LongMemEval; 33.0/40.8 on a 500-question LoCoMo sample. | Turn units can isolate evidence from adjacent context, whereas session units can bundle unrelated details. Retrieved token volume and granularity vary across units at a shared k. |
| MemoryAgent-Bench [11], Secs. 4.1, 4.3; App. E, F | Benchmark evaluates 512- and 4096-token input units, sweeps k ∈ {2, 5, 10}, and reports additional budget analyses. | Chunk-size/top-k tuning already present; missing component is cross-encoder reranking of a broad dense candidate pool. |

## Synthesis (E.3)
**Covers:** Appendix E.3, p. 48

- Concrete bottlenecks: Nemori and RecMem use overly large chunks, while Mem0, Memobase's public RAG configuration, RecMem, Memora, and BEAM restrict retrieval to too few evidence locations.
- Fix requires changing chunk size and retrieval depth alongside ranking; other evaluations already explore granularity and depth more extensively, making reranking a distinct remaining control.
- Diagnoses motivate joint chunk-size and retrieval-depth tuning under matched budgets; quantifying their contribution to published score gaps requires controlled reruns.

> Review Finding
> "Several prior RAG baselines use chunks that are too large or top-k that is too low, limiting retrieval specificity or evidence coverage. Establishing a need for agentic memory systems requires comparison with RAW-RAG that addresses these basic design constraints."

## Trailing context also present in chunk (F–G.1)
**Covers:** Appendix F (limitations, p. 48–49) and G.1 (Qwen3 reranker template, p. 49) as included in chunk text

- F notes task scope (answers from recorded histories vs. operational needs like authoritative state, triggers, erasure), reader dependence of MEME-oracle state reconstruction, TTL demonstration-structure confounds (47.68% to 15.37% drop under atomic-fact extraction reflects volume/format/reader mismatch alongside factual loss), and scalability limits (raw storage growth, fixed candidate/reader budgets, turn-expansion overlap, hosted-model variability).
- G.1 specifies Qwen3-Reranker-4B use via the official chat template with a yes/no query–passage relevance instruction, where `{retrieval_query}` is the Appendix B.2 question and `{passage}` is one candidate window before display-time expansion to complete turns.
