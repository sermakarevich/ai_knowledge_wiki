> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Critical Analysis: From RAG to Memory: Non-Parametric Continual Learning for Large Language Models
## Claims vs. evidence
- Central claim: HippoRAG 2 beats standard RAG on all three memory axes
- (factual, sense-making, associative) with ~7% associative gain.
- QA evidence (Llama-3.3-70B-Instruct reader): HippoRAG 2 avg 48.0/59.8 EM/F1
- vs NV-Embed-v2 45.9/57.0, GritLM-7B 44.9/56.1, HippoRAG 42.8/53.1.
- Multi-hop concentration: +9.5% F1 on 2Wiki and +3.1% F1 on LV-Eval over NV-Embed-v2.
- Retrieval evidence: Recall@5 +5.0% on MuSiQue and +13.9% on 2Wiki vs NV-Embed-v2;
- highest recall on most datasets, per Table 3.
- "No deterioration" claim on factual/sense-making vs prior structure-augmented methods.
- Supporting numbers: extended QA avg 61.1/78.2 vs NV-Embed-v2 58.9/73.4;
- NQ 45.6/78.0 on par or better, NarrativeQA 8.9/25.9 vs dense 8.9/25.7.
- Caveat: NQ/PopQA margins are thin (+0–1.4 F1), so parity is real but not a win.
- Robustness claim across retrievers and readers.
- Table 7 MuSiQue subset: GTE-Qwen2 63.6→68.8, GritLM 66.0→71.6, NV-Embed-v2 69.7→74.7.
- GPT-4o-mini reader follows the Llama trend (avg 44.3/58.1, leads MuSiQue/2Wiki).
- Continual-learning claim: consistent delta over NV-Embed-v2 as knowledge grows (Fig. 3).
- But this is static-corpus growth simulation, not streaming ingestion with updates or deletes.
## Genuinely new vs. repackaged
- New (1): dense–sparse integration via passage nodes plus "contains" context edges.
- PPR now diffuses over concepts and contexts jointly, replacing phrase-only graph plus score ensemble.
- New (2): query-to-triple linking — full query matched to triples, not NER entities to nodes.
- Triples preserve relational context that concept-centric NER discards.
- New (3): recognition-memory filter — retrieve top-5 triples, LLM-filter to T′ ⊆ T.
- Prompt tuned with DSPy MIPROv2; explicit empty-set fallback to dense retrieval.
- New (4): joint PPR seeding — ≤5 phrase nodes by mean filtered-triple rank
- plus all passage nodes seeded with similarity×weight factor; rank by passage PageRank.
- Repackaged: OpenIE schema-less KG, synonym edges (threshold 0.8), PPR damping 0.5 from HippoRAG.
- Repackaged: neurobiological mapping (neocortex/hippocampus/parahippocampal) is framing, untested.
- Repackaged: RAG-as-continual-learning taxonomy (vs forgetting, vs localized editing) follows Shi et al. 2024.
- Repackaged: sense-making/associativity definitions borrowed (Klein 2006, Suzuki 2005, Koli 2024).
- Repackaged: protocol (recall@5, token F1, 1,000-query Wikipedia subsets) reuses HippoRAG/MuSiQue.
## Weaknesses and blind spots
- Triple filter is the bottleneck: 7% no supporting-phrase match before filtering,
- 26% no match after filtering, 8% degraded by filtering, 18% left with zero triples.
- Graph search fails independently: in 50% of failure samples ≥half of linked nodes
- are in supporting docs yet top-5 retrieval still misses (Philippe/Duke of Orléans case).
- Sense-making evidence is narrow: NarrativeQA is 10 novels and 293 queries;
- LV-Eval is 124 queries — small, high-variance samples for a broad discourse claim.
- Hyperparameters tuned on 100 MuSiQue examples (synonym 0.8, damping 0.5, temp 0.0),
- then reported across seven datasets — overfitting risk to MuSiQue-style Wikipedia QA.
- Cost well above dense RAG on MuSiQue 11k passages: 9.2M in / 3.0M out tokens,
- 99.5 min indexing, 1.2 s/query, 9.9 GB QA memory vs NV-Embed-v2 12.1 min / 0.3 s / 1.7 GB.
- Cheaper than GraphRAG (115.5M tokens, 277 min) and LightRAG (68.5M, 235 min), but not drop-in.
- Graph is synonym-edge dominated (MuSiQue Llama: 1,125,951 of 1,399,367 edges; 96,944 nodes),
- implying O(n²) linking cost and noise sensitivity at production corpus scale.
- Baseline anomaly: LightRAG collapses (avg 4.2/6.6) under default 1,200-token chunks,
- suggesting misconfiguration rather than a fair comparison.
- No streaming, contradiction, deletion, or forgetting metric — "continual" means index growth.
## Applicability
- Best fit: entity-dense multi-hop QA over slowly changing corpora (wikis, docs, tickets),
- where +5–14% recall justifies ~4× latency and ~6× memory over dense retrieval.
- Poor fit: high-churn streams, strict low-latency serving, or narrative synthesis alone —
- NarrativeQA gains are parity while OpenIE indexing cost recurs on every refresh.
- Requires 70B-class LLM for OpenIE plus per-query filtering (or accept GPT-4o-mini tradeoff);
- 7B embedder remains mandatory underneath.
- **Relevance to my work**
  - AI/ML engineering: trial query-to-triple plus LLM filter as a rerank stage over the current dense retriever; cheap to A/B.
  - Agentic systems: use PPR ranking for multi-step research agents needing bridge entities (Erik Hort→Montebello→Rockland County); cache filtered triples per sub-query.
  - Elisity data platform: OpenIE plus synonym graph fits device/policy corpora, but edge explosion and 99.5 min/11k-passage cost demand incremental updates first.
## What this changes
- Refutes the assumed tradeoff that structure-augmented RAG must lose single-hop accuracy;
- passage nodes plus filtering close the factual gap while keeping multi-hop wins.
- Shifts the lever from corpus expansion (GraphRAG/LightRAG summarization noise)
- to retrieval guidance (KG aids search) at far lower token cost.
- Makes the filter, not the graph, the frontier: recognition precision and reset-weight
- calibration explain more variance than KG size; future work should target learned filtering.
## Verdict
- Solid, well-ablated engineering advance on HippoRAG with honest error and cost accounting.
- Oversold as "continual learning" and "human long-term memory" on static QA benchmarks
- with a thin single-dataset discourse evaluation and no lifelong-memory metrics.
- Adopt the two portable ideas (query-to-triple, filter-then-PPR with passage seeds) piecemeal;
- defer full-graph commitment until incremental indexing and filter precision improve.
- **trial**
