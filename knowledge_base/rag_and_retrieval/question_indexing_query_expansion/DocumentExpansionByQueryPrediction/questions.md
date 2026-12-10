---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---
> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Retrieval Practice: Document Expansion by Query Prediction

### Q1. What is doc2query and how does its Figure 1 pipeline expand and retrieve documents?
> [!tip]- Answer
> Doc2query trains a vanilla sequence-to-sequence model on query–relevant-document pairs to predict which queries a document could answer, then concatenates those predictions to the document before indexing. All corpus documents are expanded this way and searched as before with a standard engine, so a query like "foods and supplements to lower blood sugar" matches the cinnamon passage via its appended "does cinnamon lower blood sugar?". See [[wiki/01-document-expansion-by-query-prediction-rodrigo|Document Expansion by Query Prediction]].

### Q2. What vocabulary-mismatch problem motivates document-side enrichment, and what contributions does the paper claim?
> [!tip]- Answer
> Vocabulary mismatch occurs when users phrase queries with terms that differ from those in relevant documents, which pre-neural retrieval mostly addressed with query expansion from an initial retrieval round. The paper instead enriches the document representation before indexing, claiming the first successful neural document expansion, state-of-the-art results on MS MARCO and TREC CAR with re-ranking, superiority over query expansion on those datasets, and easy replication with simple models and open-source toolkits. See [[wiki/01-document-expansion-by-query-prediction-rodrigo|Document Expansion by Query Prediction]].

### Q3. What is the pre-index expansion advantage, and why was document expansion historically less popular than query expansion?
> [!tip]- Answer
> Because enrichment happens prior to indexing, term-based retrieval runs exactly as before with no neural inference at query time, yielding a noticeable gain over a bag-of-words baseline as-is while remaining re-rankable by a neural model. Document expansion was less popular because every technique change requires costly re-indexing whereas query manipulations happen at retrieval time, and prior results were mixed, with Billerbeck and Zobel concluding query expansion is consistently more effective. See [[wiki/02-1-also-presents-another-major-advantage|Pre-Index Expansion Advantage, Related Work, and the Doc2query Method]].

### Q4. How is the doc2query transformer trained and applied, and on what datasets and ranking conditions is it evaluated?
> [!tip]- Answer
> A sequence-to-sequence transformer maps document terms to a query after Moses tokenization plus BPE, truncating documents to 400 tokens and queries to 100 tokens, then 10 queries per document are predicted with top-k random sampling and appended with no special markup for BM25 indexing and optional BERT re-ranking. Evaluation uses MS MARCO with 8.8M passages and MRR@10 and TREC-CAR with Wikipedia title-plus-section queries and MAP, comparing BM25, BM25 plus doc2query, RM3 variants, and BERT re-ranked variants over top-1000 passages via Anserini. See [[wiki/02-1-also-presents-another-major-advantage|Pre-Index Expansion Advantage, Related Work, and the Doc2query Method]].

### Q5. What do the Table 2 predicted-query examples show, and what does the copied-versus-new-word ablation prove?
> [!tip]- Answer
> Table 2 pairs MS MARCO documents with model predictions and real queries, such as the July Washington-DC passage yielding "weather in washington dc" versus "what is the temperature in washington". Excluding stop words, 69% of predicted words are copied key terms that re-weight importance and 31% are new related terms, and BM25 MRR@10 rises from 18.4 on originals to 19.7 copied-only, 18.8 new-only, and 21.5 with both, showing the effects are complementary. See [[wiki/03-3-input-document-july-is-the|Results Analysis with Predicted-Query Examples]].

### Q6. How do recall, RM3, and latency results position BM25 plus doc2query relative to neural re-rankers?
> [!tip]- Answer
> Recall@1000 on MS MARCO dev rises from 85.3 to 89.3 with expansion, giving BERT a richer candidate pool to bring correct answers to the top and lift overall MRR in an orthogonal gain. RM3 query expansion hurts on both precision-oriented datasets with or without expansion, while BM25 plus doc2query costs only 90 ms versus 50 ms for BM25 yet runs about seven times faster than Single Duet v2 at three MRR points higher, making the speed-quality trade-off worthwhile in some regimes. See [[wiki/03-3-input-document-july-is-the|Results Analysis with Predicted-Query Examples]].

### Q7. Should a latency-critical search team deploy BM25 plus doc2query with 10 top-k sampled queries and skip RM3?
> [!tip]- Answer
> Yes: expanded BM25 alone nears neural re-ranker effectiveness for only 40 ms extra latency and supplies higher recall for any later BERT stage, while RM3 degrades both datasets in their precision-oriented setup. It should use top-k random sampling, which beats beam search at all tested sizes, and append 10 queries per document where MRR@10 peaks, since fewer queries lack diversity and more add noise that dilutes the original text. See [[wiki/04-acknowledgments-angela-fan-mike-lewis-and|Acknowledgments, References and Appendices]].
