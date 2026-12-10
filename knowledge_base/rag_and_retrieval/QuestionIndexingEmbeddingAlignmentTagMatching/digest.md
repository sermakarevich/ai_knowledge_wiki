> [[index|Research]] | [[overview|Overview]]

# rag_and_retrieval — topic digest

## 1. [[topics/01-question-indexing/digest|Indexing chunks by generated questions (doc2query, HyPE, QuOTE)]]

**In one sentence:** Generating hypothetical questions at index time and matching user queries against them consistently improves retrieval over raw-chunk embeddings, provided generation covers diverse topics, is filtered for answerability, and is fused or deduplicated so expansion noise does not dilute the original signal.

## Key points
- Shifting hypothetical-content generation from query time to index time turns retrieval into question-to-question matching with no per-query LLM cost, yielding up to 42pp context-precision and 45pp claim-recall gains over Naive RAG and HyDE in HyPE's six-dataset evaluation ([[../../../../BridgingTheQuestionAnswerGapInRetrievalAugmentedGenerationHypotheticalPromptEmbeddings/summary|HyPE]]).
- Embedding each question together with its chunk and over-retrieving top-k × M candidates followed by deduplication to distinct chunks raises SQuAD C@1 from 67.11% to 77.58% and MultiHop-RAG Full/Partial Match substantially, with gains plateauing beyond 10–15 questions per chunk ([[../../../../QuoteQuestionOrientedTextEmbeddings/summary|QuOTE]]).
- Classic lexical document expansion by appending T5-predicted queries lifts MS MARCO first-stage BM25 from 18.6 to 27.2 MRR@10 at 64ms versus 3500ms for BM25+BERT, keeping neural inference at index time ([[../../../../DocTTTTTquery/summary|docTTTTTquery]]).
- Unfiltered generators hallucinate unanswerable queries that bloat the index, while relevance-model filtering keeping only the top 30% raises RR@10 by 16% and cuts index size 33% and mean latency 23% ([[../../../../Doc2QueryWhenLessIsMore/summary|Doc2Query--]]).
- Coverage-aware generation that infers per-document latent topics with BERTopic, fuses topic-level and KeyBERT document-level keywords, and generates queries in batches of three beats dominant-theme repetition, so 30 coverage-aware queries beat 100 naive Doc2Query queries on FiQA-2018 ([[../../../../Doc2QueryTopicCoverageBasedDocumentExpansionAndItsApplicationToDenseRetrievalViaDualIndexFusion/summary|Doc2Query++]]).
- Finer granularity helps enterprise QA: splitting chunks into sentence or LLM-generated atomic facts and matching against up to 15 synthetic questions per atom reaches 76.3% R@1 on SQuAD and ~53.8% R@1 on fictional BiPaR versus a 33.7% chunk baseline ([[../../../../QuestionBasedRetrievalUsingAtomicUnitsForEnterpriseRag/summary|Atomic-Q]]).
- Expansion must be isolated for strong encoders: naive appending injects semantic noise into dense embeddings, while Dual-Index Fusion with S(d) = (1−α)St(d) + αSq(d) and max-pooled query scores restores dense gains, and more than half of atomic questions can be pruned with no recall loss ([[../../../../Doc2QueryTopicCoverageBasedDocumentExpansionAndItsApplicationToDenseRetrievalViaDualIndexFusion/summary|Doc2Query++]], [[../../../../QuestionBasedRetrievalUsingAtomicUnitsForEnterpriseRag/summary|Atomic-Q]], [[../../../../QuoteQuestionOrientedTextEmbeddings/summary|QuOTE]]).

## 2. [[topics/02-embedding-alignment/digest|Aligning query and document embeddings (HyDE, late interaction)]]

**In one sentence:** The sources jointly establish two training-free ways to close the query-document gap: HyDE shifts alignment into generation by embedding LLM-written hypothetical documents, while ColBERT preserves fine-grained alignment at retrieval time via late interaction over separately encoded token embeddings.

## Key points
- HyDE decomposes zero-shot retrieval into generation plus document-similarity search: an instruction-following LM writes a hypothetical document for the query, then an unsupervised Contriever encoder maps it into a dense vector for inner-product search, with no relevance labels or model training ([[../../../../PreciseZeroShotDenseRetrievalWithoutRelevanceLabels/summary|HyDE paper]], [[../../../../TexttronHyde/summary|HyDE repo]]).
- The HyDE encoder acts as a lossy bottleneck that filters false details in the generated text and grounds the hypothetical vector to the neighborhood of real corpus documents, so the draft need only capture relevance patterns ([[../../../../PreciseZeroShotDenseRetrievalWithoutRelevanceLabels/summary|HyDE paper]]).
- HyDE substantially outperforms unsupervised Contriever and BM25 and rivals supervised fine-tuned retrievers (DPR, ANCE, ContrieverFT), e.g. DL19 41.8 MAP / 61.3 nDCG@10 / 88.0 recall@1000 versus Contriever 24.0 / 44.5 / 74.6, plus gains on BEIR low-resource tasks and multilingual Mr.TyDi ([[../../../../PreciseZeroShotDenseRetrievalWithoutRelevanceLabels/summary|HyDE paper]]).
- The reference implementation averages Contriever embeddings of the query plus N hypothesis documents (default n=8) into one HyDE vector of shape (1, 768), driven by eight task-specific prompt templates and OpenAI/Cohere generators with pyserini FAISS search ([[../../../../TexttronHyde/summary|HyDE repo]]).
- Larger instruction-following generators help HyDE more (InstructGPT 175B > Cohere 52B > FLAN-T5 11B on DL19/DL20 nDCG@10), and only the strongest generator further lifts an already fine-tuned ContrieverFT encoder ([[../../../../PreciseZeroShotDenseRetrievalWithoutRelevanceLabels/summary|HyDE paper]]).
- ColBERT aligns queries and documents with contextualized late interaction: query and document are separately BERT-encoded into bags of embeddings, then scored by summed MaxSim (each query embedding takes its maximum cosine/L2 similarity over document embeddings), keeping document work offline and query encoding amortized once ([[../../../../ColbertEfficientAndEffectivePassageSearchViaContextualizedLateInteractionOverBert/summary|ColBERT]]).
- ColBERT matches BERT-base ranking quality (34.8% MRR@10 dev / 36.4% local eval on MS MARCO re-rank; 36.0% / 36.7% end-to-end) at over 170x lower latency and ~14,000x fewer FLOPs than BERT rankers, with full-collection retrieval improving recall (96.8% Recall@1000) and 9M-passage indexing in about three hours ([[../../../../ColbertEfficientAndEffectivePassageSearchViaContextualizedLateInteractionOverBert/summary|ColBERT]]).

## 3. [[topics/03-tag-and-metadata-matching/digest|Matching questions to tags, schemas and metadata]]

**In one sentence:** Both sources show that matching a question to schema via collective or bidirectional retrieval of a small high-recall subset beats single-vector lookup and full-schema prompting, lifting downstream SQL accuracy.

## Key points
- Schema subsetting is framed as retrieving a small subset R(x) that covers the gold elements, because full thousand-table schemas do not fit prompts, cost per-token charges, and distract the generator ([[../../../../Crush4sqlCollectiveRetrievalUsingSchemaHallucinationForText2sql/summary|CRUSH4SQL]])
- CRUSH4SQL hallucinates a minimal query-adequate schema K(x) with a few-shot LLM and uses each hallucinated table.column probe for nearest-neighbor candidate retrieval, bridging lexical gaps such as Cameroon to Country ([[../../../../Crush4sqlCollectiveRetrievalUsingSchemaHallucinationForText2sql/summary|CRUSH4SQL]])
- Candidates are filtered by a budget-limited collective objective combining entropy-discounted coverage of every probe with same-table and foreign-key connectivity, solved greedily ([[../../../../Crush4sqlCollectiveRetrievalUsingSchemaHallucinationForText2sql/summary|CRUSH4SQL]])
- At budget 10 CRUSH recalls 83% of gold columns on SpiderUnion, 71% on BirdUnion, and 58% of gold tables on SocialDB, beating Single DPR and ColBERT, with gains carrying into RESDSQL Exact and Execution Match up to about budget 30 ([[../../../../Crush4sqlCollectiveRetrievalUsingSchemaHallucinationForText2sql/summary|CRUSH4SQL]])
- The bidirectional approach enriches the question by decomposition plus keyword, keyphrase, and value extraction, then runs complementary table-first-to-columns and column-first-to-tables paths merged by table union and column aggregation ([[../../../../RethinkingSchemaLinkingAContextAwareBidirectionalRetrievalApproachForTextToSql/summary|BiSchemaLink]])
- On BIRD the bidirectional variants reach roughly 91-93% recall at 19-26% false-positive rate and beat full-schema zero-shot execution accuracy by 3-6 points, closing about half the full-to-perfect gap without query refinement, at 6 calls and 10.5k tokens versus 300k+ tokens for CHESS ([[../../../../RethinkingSchemaLinkingAContextAwareBidirectionalRetrievalApproachForTextToSql/summary|BiSchemaLink]])
- Failures concentrate in missed explicit columns (37%), name mismatch from formatting and casing (33%), and partial-match misses (23%), with distinct sample column values and minimal zero-shot prompts used to isolate the linking contribution ([[../../../../RethinkingSchemaLinkingAContextAwareBidirectionalRetrievalApproachForTextToSql/summary|BiSchemaLink]])

## The picture in five moves
1. User questions mismatch indexed prose, so first-stage retrieval fails before any generator or reranker can help.
2. Precomputing hypothetical questions per chunk moves the match into question-to-question space with no per-query LLM cost.
3. Unfiltered expansion adds noise, so filtering, coverage control, deduplication, and separate-score fusion keep the gains.
4. Where generation stays at query time or token granularity is kept, HyDE-style hypothetical documents and ColBERT-style late interaction close the same gap from the retriever side.
5. When the indexed unit is tags, columns, or schema elements rather than prose, the same logic applies via multiple probes or bidirectional paths that retrieve a small high-recall subset instead of a single vector or a full schema dump.
