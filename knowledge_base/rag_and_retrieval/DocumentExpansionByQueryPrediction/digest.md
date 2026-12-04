> [[index|Wiki]] | [[summary|Summary]]

# Document Expansion by Query Prediction — Digest

## 1. [[wiki/01-document-expansion-by-query-prediction-rodrigo|Document Expansion by Query Prediction]]

**In one sentence:** The paper proposes doc2query — predicting which queries a document could answer with a vanilla sequence-to-sequence model trained on query–relevant-document pairs and appending those predictions to the document before indexing — so that retrieval alone approaches the effectiveness of expensive neural re-rankers while remaining much faster, achieving state of the art on MS MARCO and TREC CAR when combined with re-ranking.

- The method predicts queries for a given document with a vanilla sequence-to-sequence model trained on datasets of query and relevant-document pairs, then expands the document with those predictions prior to indexing.
- All documents in the corpus are expanded, indexed, and searched as before: the predicted query is concatenated to the original document text (e.g., cinnamon document + "does cinnamon lower blood sugar?") and retrieved with a standard search engine.
- From a question-answering perspective, expansion terms are questions the document can potentially answer, directly targeting the "vocabulary mismatch" problem where user query terms differ from terms in relevant documents.
- The approach enriches the document representation before indexing, as an alternative to query expansion (which enriches the query representation while holding the document representation static) and to exact term-match initial retrieval.
- Combined with a highly-effective re-ranking component, the method achieves state of the art on two retrieval tasks: competitive with the best results on the MS MARCO leaderboard (Bajaj et al., 2016) and best-known results on TREC CAR (Dietz et al., 2017).
- In a latency-critical regime, retrieval results alone (without re-ranking) approach the effectiveness of more computationally expensive neural re-rankers but are much faster.
- The authors claim this is the first successful application of document expansion using neural networks they are aware of, built with relatively simple models and existing open-source toolkits, with code at https://github.com/nyu-dl/dl4ir-doc2query.

## 2. [[wiki/02-1-also-presents-another-major-advantage|Pre-Index Expansion Advantage, Related Work, and the Doc2query Method]]

**In one sentence:** Document expansion performed before indexing improves term-based retrieval without neural inference at query time, and the paper implements this as Doc2query — a transformer that predicts 10 queries per document to append before BM25 indexing and optional BERT re-ranking.

- Expansion is performed prior to indexing, so retrieved output can be returned as-is with noticeable improvement over a "bag of words" baseline without expensive, slow neural inference at retrieval time, or further re-ranked with a neural model.
- The approach keeps "term-based retrieval then happens exactly as before": neural networks augment document representations before indexing, and the already-good term-based output can still be re-ranked by a state-of-the-art neural model.
- Pre-neural retrieval was mostly limited to keyword ("one-hot") matching, with latent semantic indexing and successors never gaining significant traction, while vocabulary-mismatch fixes such as relevance feedback, query expansion, and statistical-translation term modeling focused on enhancing query representations.
- Document-side enrichment was less popular because the corpus must be re-indexed every time the expansion technique changes, whereas query manipulations happen at retrieval time; its success was mixed, with Billerbeck and Zobel (2005) concluding query expansion is consistently more effective.
- Modern neural rankers use continuous representations and highly non-linear relevance models, but because inference over every document per query is impractical, nearly all implementations deploy them as re-rankers over BM25 initial candidates from inverted indexes.
- Doc2query trains a sequence-to-sequence transformer on (query, relevant document) pairs to map document terms to a query, using Moses tokenizer plus BPE, truncating documents to 400 tokens and queries to 100 tokens.
- After training, 10 queries per document are predicted with top-k random sampling (Fan et al., 2018) and appended with no special markup distinguishing original text from predicted queries; expanded documents are indexed and retrieved with BM25, optionally re-ranked with BERT as in Nogueira and Cho (2019).
- Evaluation uses MS MARCO (8.8M passages from Bing top-10 for 1M queries; ~500k training pairs, ~6,900 dev/test queries, labels public only for dev; metric MRR@10) and TREC-CAR (query is Wikipedia title + section title, ground truth is paragraphs in that section; all English Wikipedia paragraphs except abstracts; first four of five folds as training ~3M queries, remaining as validation ~700k, test ~2,250 queries from TREC-CAR 2017; metric MAP), with BM25 via Anserini over top-1000 passages and RM3 / BERT comparison conditions.

## 3. [[wiki/03-3-input-document-july-is-the|Input Document: July is the — results analysis with predicted-query examples]]

**In one sentence:** Doc2query improves retrieval by both re-weighting copied key terms (69% of predicted content words) and adding new related terms (31%), which together raise MRR@10 to 21.5, lift Recall@1000 from 85.3 to 89.3 for the re-ranker, and beat query expansion while adding only 40 ms of latency.

- Table 2 shows three MS MARCO examples pairing each input document with a predicted query and the real target query (e.g., July/Washington-DC document → "weather in washington dc" vs. "what is the temperature in washington").
- The model copies key input words such as "Washington DC", "River", and "chromosome", effectively performing term re-weighting by increasing the importance of key terms.
- It also generates words absent from the input such as "weather" and "relationship", characterized as expansion by synonyms and other related terms.
- Excluding stop words (51% of predicted query words), 31% of predicted words are new and 69% are copied, and BM25 MRR@10 is 18.8 with new-only, 19.7 with copied-only, and 21.5 with both, versus 18.4 on original documents.
- Recall@1000 on the MS MARCO development set rises from 85.3 (BM25) to 89.3 (BM25 + Doc2query), giving BERT a better candidate pool to bring correct answers to the top and improve overall MRR.
- RM3 query expansion hurts on both datasets, whether on the unexpanded corpus (BM25 + RM3) or the expanded corpus (BM25 + Doc2query + RM3), attributed to MS MARCO and CAR being precision-oriented and to documents offering more exploitable signals.
- Without a re-ranker, BM25 + Doc2query costs 90 ms versus 50 ms for baseline BM25 but is about seven times faster than the Single Duet v2 neural re-ranker, which scores three MRR@10 points higher, making the speed-quality trade-off worthwhile in some operating scenarios.

## 4. [[wiki/04-acknowledgments-angela-fan-mike-lewis-and|Appendices: Transformer Training and Decoding (with References and Acknowledgments)]]

**In one sentence:** This chunk details the Appendix A transformer training configuration and the Appendix B comparison of query-decoding schemes with a peak at 10 appended queries, plus the bibliography and acknowledgments.

- The query-prediction transformer is identical to the base model in Vaswani et al. (2017): 6 encoder and 6 decoder layers, 512 hidden units per layer, 8 attention heads, and 2048 hidden units in the feed-forward layers.
- Training uses batch size 4096 tokens for a maximum of 30 epochs, Adam (Kingma and Ba, 2014) with learning rate 10−3, β1 = 0.9, β2 = 0.998, L2 weight decay 0.01, warmup over the first 8,000 steps plus linear decay, and dropout probability 0.1 in all layers.
- Implementation uses the OpenNMT framework (Klein et al., 2017), runs on four V100 GPUs, and stops training when the train–development BLEU-score difference exceeds four points to avoid overfitting.
- Appendix B compares beam search versus top-k random sampling across beam sizes (number of generated hypotheses / queries appended: 1, 5, 10, 20), finding top-k random sampling "slightly better than beam search across all beam sizes."
- Retrieval effectiveness (MRR@10 on the MS MARCO development set, Figure 2, y-axis roughly 20.5–22) peaks when 10 predicted queries are appended to each document.
- The authors conjecture the peak occurs because "too few queries yield insufficient diversity (fewer semantic matches) while too many queries introduce noise and reduce the contributions of the original text to the document representation."
- KC was supported by NVIDIA and CIFAR and partly by Samsung Advanced Institute of Technology and Samsung Electronics, while JL was supported by NSERC of Canada.

## The argument in five moves

1. Vocabulary mismatch limits term-based initial retrieval, so the paper enriches the document side before indexing by predicting questions each document could answer.
2. This pre-index expansion keeps BM25 retrieval unchanged at query time — fast as-is, yet still re-rankable — unlike prior work that focused on query-side fixes or costly per-query neural inference.
3. Doc2query implements this with a vanilla transformer trained on query–relevant-document pairs, appending 10 top-k sampled queries per document for BM25 indexing with optional BERT re-ranking on MS MARCO and TREC-CAR.
4. Gains come from complementary copy (term re-weighting, 69%) and new-word (synonym/related expansion, 31%) effects that raise MRR and Recall@1000, while RM3 query expansion hurts on these precision-oriented tasks.
5. With only 40 ms added latency, expanded BM25 alone nears neural re-ranker quality and, combined with BERT, reaches state of the art, peaking at 10 queries per the decoding appendix.
