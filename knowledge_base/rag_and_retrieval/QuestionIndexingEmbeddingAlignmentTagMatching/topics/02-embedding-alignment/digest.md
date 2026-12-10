> [[../../index|Research]] | [[../../overview|Overview]] | [[../../digest|Digest]]

# Aligning query and document embeddings (HyDE, late interaction)

**In one sentence:** The sources jointly establish two training-free ways to close the query-document gap: HyDE shifts alignment into generation by embedding LLM-written hypothetical documents, while ColBERT preserves fine-grained alignment at retrieval time via late interaction over separately encoded token embeddings.

## Key points
- HyDE decomposes zero-shot retrieval into generation plus document-similarity search: an instruction-following LM writes a hypothetical document for the query, then an unsupervised Contriever encoder maps it into a dense vector for inner-product search, with no relevance labels or model training ([[../../../../PreciseZeroShotDenseRetrievalWithoutRelevanceLabels/summary|HyDE paper]], [[../../../../TexttronHyde/summary|HyDE repo]]).
- The HyDE encoder acts as a lossy bottleneck that filters false details in the generated text and grounds the hypothetical vector to the neighborhood of real corpus documents, so the draft need only capture relevance patterns ([[../../../../PreciseZeroShotDenseRetrievalWithoutRelevanceLabels/summary|HyDE paper]]).
- HyDE substantially outperforms unsupervised Contriever and BM25 and rivals supervised fine-tuned retrievers (DPR, ANCE, ContrieverFT), e.g. DL19 41.8 MAP / 61.3 nDCG@10 / 88.0 recall@1000 versus Contriever 24.0 / 44.5 / 74.6, plus gains on BEIR low-resource tasks and multilingual Mr.TyDi ([[../../../../PreciseZeroShotDenseRetrievalWithoutRelevanceLabels/summary|HyDE paper]]).
- The reference implementation averages Contriever embeddings of the query plus N hypothesis documents (default n=8) into one HyDE vector of shape (1, 768), driven by eight task-specific prompt templates and OpenAI/Cohere generators with pyserini FAISS search ([[../../../../TexttronHyde/summary|HyDE repo]]).
- Larger instruction-following generators help HyDE more (InstructGPT 175B > Cohere 52B > FLAN-T5 11B on DL19/DL20 nDCG@10), and only the strongest generator further lifts an already fine-tuned ContrieverFT encoder ([[../../../../PreciseZeroShotDenseRetrievalWithoutRelevanceLabels/summary|HyDE paper]]).
- ColBERT aligns queries and documents with contextualized late interaction: query and document are separately BERT-encoded into bags of embeddings, then scored by summed MaxSim (each query embedding takes its maximum cosine/L2 similarity over document embeddings), keeping document work offline and query encoding amortized once ([[../../../../ColbertEfficientAndEffectivePassageSearchViaContextualizedLateInteractionOverBert/summary|ColBERT]]).
- ColBERT matches BERT-base ranking quality (34.8% MRR@10 dev / 36.4% local eval on MS MARCO re-rank; 36.0% / 36.7% end-to-end) at over 170x lower latency and ~14,000x fewer FLOPs than BERT rankers, with full-collection retrieval improving recall (96.8% Recall@1000) and 9M-passage indexing in about three hours ([[../../../../ColbertEfficientAndEffectivePassageSearchViaContextualizedLateInteractionOverBert/summary|ColBERT]]).

---
## What the sources agree on
Short queries alone are weak proxies for relevant passages, so alignment should preserve richer matching signals: HyDE by expanding the query into document-like text before a single-vector search, ColBERT by keeping per-token embeddings on both sides until a cheap late scoring step.

## Where they differ
HyDE is fully zero-shot and training-free, handling task differences purely through natural-language generation prompts with a frozen encoder, whereas ColBERT is a supervised, fine-tuned ranker (shared BERT with [Q]/[D] markers, query [mask] augmentation, linear compression, pairwise softmax loss) that trades training cost for per-tokenlate-interaction precision and vector-index efficiency.

## Evidence quality
The HyDE paper reports controlled gains across web search (DL19/DL20), six BEIR low-resource tasks, and multilingual Mr.TyDi with generator-scale ablations; the repo corroborates the mechanism and wiring but its notebooks are truncated so HyDE-side DL19 numbers are not evidenced there. ColBERT evidence is strong on MS MARCO and TREC CAR effectiveness-latency-FLOPs tradeoffs with ablations (single-vector vs MaxSim vs average similarity, query augmentation), though some digest chunks are garbled and only headers survive for indexing-throughput details.

## Sources in this sub-topic
| source | kind | what it contributes |
|---|---|---|
| [[../../../../TexttronHyde/summary\|HyDE repo]] | repo | Reference implementation: promptor, generators, mean-pooled encode, FAISS search wiring and demo/DL19 notebooks |
| [[../../../../PreciseZeroShotDenseRetrievalWithoutRelevanceLabels/summary\|HyDE paper]] | paper | HyDE method, zero-shot framing, and evaluation against Contriever, BM25, and fine-tuned retrievers plus generator ablations |
| [[../../../../ColbertEfficientAndEffectivePassageSearchViaContextualizedLateInteractionOverBert/summary\|ColBERT]] | paper | Late-interaction paradigm, MaxSim scoring, encoder design, and efficiency-effectiveness results on MS MARCO and TREC CAR |
