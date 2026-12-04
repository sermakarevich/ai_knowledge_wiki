---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---
> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Retrieval Practice: castorini/docTTTTTquery

### Q1. What is the docTTTTTquery document-expansion mechanism and where is the neural cost paid?
> [!tip]- Answer
> A T5 model predicts questions a document might answer, and those predicted queries are appended to the original documents before indexing as before. The name comes from using T5 as the expansion model. Expensive neural inference is thus pushed to indexing time, leaving bag-of-words queries only slightly slower from longer documents while retrieval is much better, with optional neural reranking on top. See [[wiki/01-overview|Overview]].

### Q2. What effectiveness-versus-latency result did docTTTTTquery report on MS MARCO passage ranking, and how many predictions are indexed in the reproduction?
> [!tip]- Answer
> On the November 2019 MS MARCO passage leaderboard it scored 27.2 Eval MRR@10 at 64 ms, far above BM25 at 18.6 and 55 ms, above doc2query at 21.8, and near the best non-BERT system at 27.7. The base model trains on about 500,000 passage-query pairs and ships 80 top-k sampled predictions per passage. The Anserini reproduction keeps only the first 40 per passage because all 80 give only tiny additional MRR@10 gain. See [[wiki/01-overview|Overview]].

### Q3. How does msmarco-v1 augment_corpus.py build its expanded corpus?
> [!tip]- Answer
> It loads expansions from a Hugging Face dataset, fetches each original body via a Pyserini searcher, appends space-joined predicted_queries after a newline to the text field, and writes each result with json.dumps. The num_queries flag controls how many predictions are kept, with -1 meaning all. Documents in the index but missing from the expansion set are still emitted with only a trailing newline and counted as counter_no_exp. See [[wiki/02-msmarco-v1|msmarco-v1]].

### Q4. How does the msmarco-v2 augmentation flow differ in scaling and coverage guarantees?
> [!tip]- Answer
> Unlike v1, it first materializes the whole index into a shared docid2doc dict, then fans out over --num_workers shards that each write a dt5q_aug_psg JSON file via Pool.apply_async. It normalizes newlines in the source text before appending expansions and passes --task as the text key for passage versus document settings. After the pool joins it re-appends any document missing from the expansion set to the last shard and asserts full coverage. See [[wiki/03-msmarco-v2|msmarco-v2]].

### Q5. How does convert_msmarco_passage_to_anserini.py turn passages plus predictions into an indexable collection?
> [!tip]- Answer
> It merges the passage TSV with line-aligned predictions into sharded docsXX.json files, opening a new shard every max_docs_per_file documents. Duplication factors for original versus predicted copies simulate BM25F-style weighting. With --split_predictions it lowercases, strips punctuation, removes NLTK stopwords, and separately weights repeated versus new predicted words by membership in the source word set. See [[wiki/04-top-level-files|top-level-files]].

### Q6. How do the document-side converters prepare T5 inputs and Anserini JSONL?
> [!tip]- Answer
> convert_msmarco_doc_to_t5_format.py sentence-segments each MS MARCO document with a spaCy sentencizer over the first 10000 characters, sliding by stride and taking up to max_length sentences prefixed by the title. convert_msmarco_doc_to_anserini.py then joins full docs with grouped predicted queries into id plus contents JSONL, while convert_msmarco_passages_doc_to_anserini.py emits {doc_id}#{seg_id} segments prefixed by URL and title with optional per-segment predictions. See [[wiki/04-top-level-files|top-level-files]].

### Q7. For a latency-sensitive BM25 service, would you recommend adopting docTTTTTquery expansion, and how should the team set the number of indexed predictions?
> [!tip]- Answer
> Yes, because it lifts MS MARCO MRR@10 from 18.6 to about 27.2 at only 55 ms to 64 ms per 1000 docs, far cheaper than a BERT reranker at 3500 ms, so it is the best first move before adding reranking. Start with the reproduction default of the first 40 top-k predictions per passage since the remaining 40 add little effectiveness for much larger indexes. Revisit the count only with measured MRR, index size, and latency trade-offs on your own corpus. See [[wiki/01-overview|Overview]].
