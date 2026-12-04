# rag_and_retrieval -- for AI/ML practitioners and researchers who want to know the modelling ideas, the measured gains and their limits, and the open questions in question-to-chunk matching

## What this means for you

- Question-to-question matching is the core modelling shift: precompute hypothetical questions per chunk at index time and search in question space with no per-query LLM cost. In HyPE's six-dataset evaluation this yields up to 42pp context-precision and 45pp claim-recall gains over Naive RAG and HyDE.
- Four index variants encode the same idea differently: HyPE indexes pure question vectors; QuOTE embeds each question together with its chunk and over-retrieves top-k × M then deduplicates to distinct chunks (SQuAD C@1 67.11% to 77.58%, plateau beyond 10–15 per chunk); atomic-question work splits chunks into sentence or LLM-generated atomic facts with up to 15 synthetic questions per atom (76.3% R@1 on SQuAD and ~53.8% R@1 on fictional BiPaR versus 33.7% chunk baseline); classic docTTTTTquery appends T5-predicted queries to document text for BM25 (MS MARCO first-stage BM25 18.6 to 27.2 MRR@10 at 64ms versus 3500ms for BM25+BERT, neural inference kept at index time).
- Noise control is load-bearing, not optional: unfiltered generators hallucinate unanswerable queries, while relevance-model filtering keeping only the top 30% raises RR@10 by 16% and cuts index size 33% and mean latency 23%. Coverage-aware generation (BERTopic latent topics + KeyBERT document-level keywords, queries in batches of three) beats dominant-theme repetition so 30 coverage-aware queries beat 100 naive Doc2Query queries on FiQA-2018.
- For strong dense encoders, expansion must be isolated: naive appending injects semantic noise, while Dual-Index Fusion with S(d) = (1−α)St(d) + αSq(d) and max-pooled query scores restores dense gains. More than half of atomic questions can be pruned with no recall loss.
- Two training-free retriever-side alternatives close the same query-document gap without a question index: HyDE writes a hypothetical document per query with an instruction-following LM then maps it with an unsupervised Contriever encoder for inner-product search (no relevance labels or training; encoder acts as lossy bottleneck grounding the vector near real documents); ColBERT separately BERT-encodes queries and documents into bags of embeddings then scores by summed MaxSim, keeping document work offline and query encoding amortized once (MS MARCO 34.8% MRR@10 dev / 36.4% local eval re-rank; 36.0% / 36.7% end-to-end at over 170x lower latency and ~14,000x fewer FLOPs than BERT rankers; 96.8% Recall@1000; 9M-passage indexing in about three hours).
- HyDE's measured behaviour matters for generator choice: it substantially outperforms unsupervised Contriever and BM25 and rivals supervised DPR/ANCE/ContrieverFT (e.g. DL19 41.8 MAP / 61.3 nDCG@10 / 88.0 recall@1000 versus Contriever 24.0 / 44.5 / 74.6, plus BEIR low-resource and Mr.TyDi gains); larger instruction-following generators help more (InstructGPT 175B > Cohere 52B > FLAN-T5 11B on DL19/DL20 nDCG@10), and only the strongest generator further lifts an already fine-tuned ContrieverFT. The reference implementation averages Contriever embeddings of the query plus N hypotheses (default n=8) into one (1, 768) vector with eight task-specific templates and OpenAI/Cohere generators with pyserini FAISS search.
- The same multi-probe logic extends when the indexed unit is schema, not prose: CRUSH4SQL hallucinates a minimal query-adequate schema K(x) and uses each table.column probe for nearest-neighbor retrieval, then applies a budget-limited collective objective (entropy-discounted coverage plus same-table/foreign-key connectivity, solved greedily); the bidirectional approach enriches the question by decomposition plus keyword/keyphrase/value extraction then merges complementary table-first-to-columns and column-first-to-tables paths by table union and column aggregation.

## Decisions this informs

- Index-time versus query-time generation: move hypothetical-content generation to a one-time index build to keep query latency near naive baseline and far below per-query HyDE rewriting, accepting storage and build cost; keep HyDE-style query-time generation only for zero-shot settings with no index rewrite.
- Lexical append versus separate-vector fusion: append predicted queries to text for BM25 (optimise filtering threshold around top-30% / ~40 kept of 80); for dense retrievers index question embeddings separately with deduplication or Dual-Index Fusion and tune α rather than appending.
- Question-count and granularity budget: 10–15 per chunk for QuOTE-style, 30 coverage-aware per document for topic-conditioned generation, up to 15 per atom with 50–80% prunable for atomic indexes; split to sentence/atom granularity for enterprise QA where chunk baselines are weak.
- Over-retrieve-and-deduplicate versus dual-index scoring: use top-k × M over-retrieval plus dedup to distinct chunks for question-plus-chunk indexes; use S(d) = (1−α)St(d) + αSq(d) with max-pooled query scores when fusing original-text and expansion-text dense scores.
- HyDE zero-shot versus ColBERT supervised late interaction: choose HyDE when no relevance labels or training are available and task variation must be handled via prompts with a frozen encoder; choose ColBERT (shared BERT with [Q]/[D] markers, query [mask] augmentation, linear compression, pairwise softmax loss) when training cost can be traded for per-token late-interaction precision and vector-index efficiency.
- Generator scale for HyDE: larger instruction-following LMs give larger nDCG@10 lifts; expect diminishing returns on top of fine-tuned encoders unless using the strongest generator.
- Schema-subset budget and path: retrieve a small high-recall subset R(x) instead of single-vector lookup or full-schema prompting (full schemas exceed prompts, cost per-token charges, distract the generator); at budget 10 CRUSH recalls 83% gold columns SpiderUnion, 71% BirdUnion, 58% gold tables SocialDB with carry into RESDSQL Exact/Execution Match to about budget 30, while bidirectional variants reach ~91–93% recall at 19–26% FPR and beat full-schema zero-shot execution accuracy by 3–6 points at 6 calls and 10.5k tokens versus 300k+ tokens for CHESS.

## Risks and unknowns

- Expansion noise and cost without controls: redundant generation inflates storage and dilutes the original signal; naive dense appending degrades strong encoders. Open tuning questions are filtering thresholds, coverage-control design, dedup factor M, fusion weight α, and prune fraction.
- Saturation and non-significance: HyPE, Naive, and HyDE converge on short-passage MS MARCO; Doc2Query filtering gains are non-significant on DL 2019/2020; QuOTE shows mixed MultiHop-RAG dense-model results; HyDE fails on fictional BiPaR where atomic-question indexes succeed.
- Scope limits: atomic-question evidence is small-scale SQuAD/BiPaR with closed single-atom query assumptions; Doc2Query++ evidence is five BEIR subsets with sparse/dense plus keyword/topic/quantity/fusion ablations; HyPE reports Wilcoxon/Holm tests over six datasets with distance-metric invariance but short-passage convergence remains.
- Implementation evidence gaps: HyDE repo notebooks are truncated so HyDE-side DL19 numbers are not evidenced there; some ColBERT digest chunks are garbled with only headers surviving for indexing-throughput details.
- Schema-linking failure modes persist: missed explicit columns (37%), name mismatch from formatting/casing (33%), partial-match misses (23%); SocialDB uses table-only gold labels; few-shot and smaller-model behaviour is sensitive; question augmentation quality is ~81–82% aligned on manual review.

## Where to go deeper

- Sub-topics:
  - [[../topics/01-question-indexing/digest|Indexing chunks by generated questions (doc2query, HyPE, QuOTE)]]
  - [[../topics/02-embedding-alignment/digest|Aligning query and document embeddings (HyDE, late interaction)]]
  - [[../topics/03-tag-and-metadata-matching/digest|Matching questions to tags, schemas and metadata]]
- Entries:
  - [[../../../BridgingTheQuestionAnswerGapInRetrievalAugmentedGenerationHypotheticalPromptEmbeddings/summary|HyPE]]
  - [[../../../QuoteQuestionOrientedTextEmbeddings/summary|QuOTE]]
  - [[../../../DocTTTTTquery/summary|docTTTTTquery]]
  - [[../../../Doc2QueryWhenLessIsMore/summary|Doc2Query--]]
  - [[../../../Doc2QueryTopicCoverageBasedDocumentExpansionAndItsApplicationToDenseRetrievalViaDualIndexFusion/summary|Doc2Query++]]
  - [[../../../QuestionBasedRetrievalUsingAtomicUnitsForEnterpriseRag/summary|Atomic-Q]]
  - [[../../../PreciseZeroShotDenseRetrievalWithoutRelevanceLabels/summary|HyDE paper]]
  - [[../../../TexttronHyde/summary|HyDE repo]]
  - [[../../../ColbertEfficientAndEffectivePassageSearchViaContextualizedLateInteractionOverBert/summary|ColBERT]]
  - [[../../../Crush4sqlCollectiveRetrievalUsingSchemaHallucinationForText2sql/summary|CRUSH4SQL]]
  - [[../../../RethinkingSchemaLinkingAContextAwareBidirectionalRetrievalApproachForTextToSql/summary|BiSchemaLink]]
