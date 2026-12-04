# Open questions — rag_and_retrieval (2026-10-17)

Focus: How to improve the match between a user question and the indexed unit in retrieval-augmented generation, for an ML engineer building RAG over a small corpus and over OpenMetadata-style tag sets.

Each question below is unanswered by the current digests. Each names its sub-topic and why it matters for the focus.

## 1. Question-indexing (doc2query / HyPE / QuOTE line)

### Q1. What is the cost-correct number of generated questions per chunk on a small corpus?
**Sub-topic:** 01-question-indexing
**Why it matters:** Digests report sweet spots (10–15 per chunk for QuOTE, 30 coverage-aware per document for Doc2Query++, ~40 kept of 80 for BM25, up to 15 per atom) but all on large public benchmarks (SQuAD, MultiHop-RAG, MS MARCO, FiQA-2018). An ML engineer with a small corpus needs to know whether gains plateau at the same point, whether a small corpus needs more questions per chunk to compensate for sparse coverage, and what the indexing LLM bill and storage multiplier are at each setting. No source answers this for the small-corpus regime.

### Q2. Which generator size is good enough for index-time question generation, and what breaks with a cheap generator?
**Sub-topic:** 01-question-indexing
**Why it matters:** The focus requires measured costs, but digests mention cheap-generator comparisons (QuOTE) only in passing and generator-scale ablations only for query-time HyDE (175B > 52B > 11B). There is no measured quality-vs-cost curve for index-time generation (e.g. small local model vs frontier LLM), nor a list of cheap-generator failure modes (generic, unanswerable, or off-topic questions). This decides whether a small team can build the index locally.

### Q3. When should the index store question-only vectors (HyPE) versus question-plus-chunk vectors (QuOTE)?
**Sub-topic:** 01-question-indexing
**Why it matters:** HyPE indexes pure question vectors; QuOTE embeds each question together with its chunk. Digests describe both but give no head-to-head on the same encoder and dataset, so it is unknown when concatenation grounds the question and when it reintroduces the passage noise that question-indexing was meant to remove. The choice changes the index design directly.

### Q4. Do Doc2Query-- filtering thresholds (keep top 30%) transfer to dense retrievers and to small corpora?
**Sub-topic:** 01-question-indexing
**Why it matters:** The 30%-kept / +16% RR@10 / −33% index / −23% latency result is BM25-centric with non-significant DL 2019/2020 dense-adjacent gains. It is unknown whether the same relevance-model filter and threshold hold for dense question indexes, or whether on a small corpus aggressive filtering deletes the only paraphrase covering a rare user phrasing. This governs whether to filter at all.

### Q5. How should coverage control (topics, keywords, batch generation) be set so generation does not collapse to the dominant theme?
**Sub-topic:** 01-question-indexing
**Why it matters:** Doc2Query++ shows 30 coverage-aware queries beating 100 naive ones on FiQA-2018 via BERTopic + KeyBERT + batches of three, but gives no reusable recipe: how many topics per chunk, which keyword fuser, what batch size, and how to detect repetition on a new corpus. Without this, an engineer re-runs the naive redundant generation the sources warn against.

### Q6. What do the LangChain / LlamaIndex hypothetical-question index implementations actually gain over naive RAG, at what latency and storage cost?
**Sub-topic:** 01-question-indexing
**Why it matters:** The focus explicitly names hypothetical questions in LangChain and LlamaIndex, but no digest evaluates a framework implementation — only standalone papers and the docTTTTTquery repo. An engineer building on those frameworks needs measured gains, defaults (questions per node, dedup, fusion), and failure modes of the off-the-shelf path, not just paper prototypes.

### Q7. How do atomic (sentence / fact-level) question indexes behave on questions needing cross-atom reasoning?
**Sub-topic:** 01-question-indexing
**Why it matters:** Atomic-Q reaches 76.3% R@1 on SQuAD and ~53.8% on fictional BiPaR versus a 33.7% chunk baseline under a closed single-atom query assumption. It is unanswered whether fine granularity harms multi-hop questions whose answer spans atoms, how to reassemble atoms into answerable chunks at retrieve time, and whether the 50–80% prunability claim holds outside SQuAD/BiPaR. This decides chunking strategy.

## 2. Closing the question-versus-passage gap inside the retriever

### Q8. What do asymmetric query/passage instructions contribute over symmetric embeddings, with numbers?
**Sub-topic:** 02-embedding-alignment
**Why it matters:** The focus names asymmetric instructions as a core lever, but digests cover only HyDE prompts and ColBERT [Q]/[D] markers — no embedder with distinct query-side vs passage-side instruction prefixes and no ablation of symmetric vs asymmetric variants. The engineer cannot tell whether instruction asymmetry alone closes part of the gap without any retraining.

### Q9. How much synthetic question-chunk data is needed to fine-tune an embedder, and what are the costs and regressions?
**Sub-topic:** 02-embedding-alignment
**Why it matters:** Fine-tuning embedders on synthetic pairs is in the focus but absent from all digests (HyDE is training-free; ColBERT is supervised on MS MARCO/TREC CAR, not on synthetic pairs). Open: training-set size, hard-negative design, epochs, GPU cost, and whether tuning on synthetic questions hurts general or out-of-domain retrieval. This is the main alternative to index-time question generation and needs a direct comparison.

### Q10. How do learned-sparse (SPLADE) and late-interaction (ColBERT) compare to question-expansion on the same corpus?
**Sub-topic:** 02-embedding-alignment
**Why it matters:** Digests give SPLADE no coverage and ColBERT only against BERT rankers on MS MARCO (34.8–36.7% MRR@10, 170× lower latency, 14,000× fewer FLOPs, 96.8% Recall@1000). There is no measured comparison of SPLADE or ColBERT versus doc2query/QuOTE/HyPE expansion, nor anyhn storage/latency table (ColBERT per-token vectors vs expanded single-vector index) relevant to a small-corpus operator choosing one path.

### Q11. HyDE versus query2doc: which query-time expansion wins, at what per-query LLM cost and failure rate?
**Sub-topic:** 02-embedding-alignment
**Why it matters:** Digests quantify HyDE over Contriever (DL19 41.8 MAP / 61.3 nDCG@10 / 88.0 R@1000 vs 24.0/44.5/74.6) with N=8 hypotheses averaged into one 768-d vector, but query2doc is never evaluated. Unknown: head-to-head effectiveness, per-query token/latency bill (HyDE N=8 vs query2doc few-shot), sensitivity to generator strength on already-fine-tuned encoders, and hallucination failure modes (HyDE fails on fictional BiPaR per the Q1 digest; query2doc behavior there is unmeasured). This decides whether any query-time LLM is worth it versus pure index-time work.

### Q12. What are the measured gains and tuning rules for hybrid dense+sparse fusion and cross-encoder reranking on question-shifted indexes?
**Sub-topic:** 02-embedding-alignment
**Why it matters:** The focus asks for hybrid and reranking numbers, but digests give only Dual-Index Fusion S(d) = (1−α)St(d)+αSq(d) with max-pooled scores and no α-sensitivity curve, no BM25+dense hybrid on question indexes, and no reranker-stage recall-to-precision lift (recall@k → nDCG/accuracy) with latency cost. An engineer needs the fusion-weight recipe and the rerank cutoff for a small corpus where every millisecond and every LLM call counts.

## 3. Retrieval when the indexed unit is tags, labels, or metadata fields

### Q13. How should a tag set (table/column tags + description) be verbalised for retrieval — sentence, keyword list, or synthetic questions?
**Sub-topic:** 03-tag-and-metadata-matching
**Why it matters:** Digests cover schema subsetting via hallucinated table.column probes (CRUSH) and bidirectional table-first/column-first retrieval (BiSchemaLink) but never index a tag set itself, and never test verbalisation templates. Unknown: whether to embed raw tag strings, a templated sentence ("Table X has tags A, B…"), a description-augmented paragraph, or QuOTE-style synthetic questions per table/column — and which template each retriever (BM25, dense, ColBERT) prefers. This is the exact OpenMetadata unit and has zero direct evidence.

### Q14. Do label-embedding / extreme multi-label retrieval methods beat bi-encoder question-to-tag matching on tag vocabularies?
**Sub-topic:** 03-tag-and-metadata-matching
**Why it matters:** The focus names label embedding and extreme multi-label retrieval, but digests evaluate only dense DPR-style nearest-neighbor probes and ColBERT as a baseline (CRUSH budget-10: 83% SpiderUnion columns, 71% BirdUnion, 58% SocialDB tables). No source tests label-space or partition-based XML methods that are designed for large tag vocabularies with rare tags — precisely the long-tail tag problem in a data catalog. The engineer cannot choose the retrieval paradigm.

### Q15. How do dataset/table-discovery and column-matching benchmarks transfer to OpenMetadata-style tag search?
**Sub-topic:** 03-tag-and-metadata-matching
**Why it matters:** Digests report only SpiderUnion/BirdUnion/SocialDB and BIRD/Spider text-to-SQL recall (91–93% recall at 19–26% FPR; +3–6 execution-accuracy points; failure split 37% missed explicit columns / 33% name mismatch / 23% partial match). There is no evidence on dataset-discovery or column-matching suites, and no mapping from those recall numbers to a catalog task where the query is a natural question and the gold unit is a tagged table/column rather than SQL elements. Transferability is unmeasured.

### Q16. How is tag-set retrieval evaluated when there are no SQL gold labels — what is the protocol for a small catalog?
**Sub-topic:** 03-tag-and-metadata-matching
**Why it matters:** Both digests rely on Spider/BIRD gold columns/tables (SocialDB table-only; augmentation quality ~81–82% aligned). A small OpenMetadata catalog has no such gold sets, and full-schema prompting (300k+ tokens for CHESS vs 10.5k for BiSchemaLink) is not the metric of interest. Unanswered: how to build a cheap gold set (manual, LLM-judged, click logs), which metric (recall@k at which budget, FPR, downstream task success) predicts user-visible quality, and what budget (10? 30?) is right when the catalog fits in a prompt but distracts the generator.

### Q17. How should field weights (table name, column name, description, tags, sample values) be combined for a tag-bearing unit?
**Sub-topic:** 03-tag-and-metadata-matching
**Why it matters:** CRUSH combines coverage with same-table/foreign-key connectivity under a greedy budget; BiSchemaLink merges two paths by table union + column aggregation and uses distinct sample values with minimal prompts to isolate linking. Neither ablates per-field contribution (are tags worth more than descriptions? do sample values help tag queries?), so an engineer indexing OpenMetadata assets has no weighting or fusion recipe and no cost/latency table for the multi-path (6 calls, 10.5k tokens) versus single-probe design on catalog scale.
