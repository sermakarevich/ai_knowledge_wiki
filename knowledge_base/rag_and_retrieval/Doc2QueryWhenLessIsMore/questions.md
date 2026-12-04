---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---
> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Retrieval Practice: Doc2Query--: When Less is More

### Q1. How does Doc2Query improve first-stage lexical retrieval, and where does its index-time cost pay off?
> [!tip]- Answer
> It trains a sequence-to-sequence model such as T5 to predict queries a document might answer, then appends n generated queries to each document before indexing so lexical models like BM25 match it more often. The index-time generation cost pays off through higher first-stage effectiveness and a better candidate pool for later re-ranking stages. See [[wiki/01-doc2query-when-less-is-more-mitko|Intro, Hallucination, and Filtering Motivation]].

### Q2. What hallucination evidence motivates Doc2Query--, and why do hallucinated queries harm retrieval?
> [!tip]- Answer
> The paper shows an MS MARCO barley passage whose T5-predicted queries include ones the passage cannot answer, many scoring 1 or below on TREC Deep Learning relevance criteria. By definition such queries add details absent from the source text, so they misdirect lexical matching while inflating the index with useless terms. See [[wiki/01-doc2query-when-less-is-more-mitko|Intro, Hallucination, and Filtering Motivation]].

### Q3. What are the two phases of Doc2Query--, stated with its expansion and scoring functions?
> [!tip]- Answer
> Doc2Query-- first generates n queries per document with an expansion function e: D → Q^n, then filters them with a relevance model s: Q × D → R that scores each generated (query, document) pair. Only the most relevant p proportion corpus-wide is concatenated to documents before indexing, reusing existing relevance models with no new filter training. See [[wiki/01-doc2query-when-less-is-more-mitko|Intro, Hallucination, and Filtering Motivation]].

### Q4. What is the Doc2Query-- filtering rule in Eq. 1, and how is the threshold t chosen?
> [!tip]- Answer
> Retained documents are D0 = Concat(d, q | q ∈ e(d) ∧ s(q,d) ≥ t | d ∈ D), keeping only expansion queries whose relevance score meets threshold t. The threshold depends on the scorer and is set from the score distribution or operational criteria such as target index size, e.g. top 30% (p = 0.3), which is t = 3.215 for ELECTRA on MS MARCO. See [[wiki/02-relevance-the-relevance-scoring-function-is|Relevance Scoring Function and Experimental Setup]].

### Q5. What experimental setup and headline effectiveness, efficiency, and compute-tradeoff results support Doc2Query--?
> [!tip]- Answer
> Tests use MS MARCO v1 passages with Dev, Dev2, Eval (RR@10) plus TREC DL'19/DL'20 (nDCG@10), 80 T5 queries per passage, and ELECTRA, MonoT5, and TCT-ColBERT filters. At n = 80 with ELECTRA 30%, Dev RR@10 rises 0.279 to 0.323 (+16%) with significance on Dev/Dev2 but not DL sets, index size falls 1.41 GB to 0.95 GB (−33%), latency falls 30 ms to 23 ms (−23%), and filtered runs beat equal-GPU unfiltered runs by 4–12% while unfiltered needs ~2.9× GPU hours to match. See [[wiki/02-relevance-the-relevance-scoring-function-is|Relevance Scoring Function and Experimental Setup]].

### Q6. What does the conclusion mean by untapped advantages in generating natural language for document expansion?
> [!tip]- Answer
> It means generating many natural-language queries per document then relevance-filtering the weakest ones yields simultaneous effectiveness and efficiency wins (+16% effectiveness, −33% index size, −23% query time). Hence less retained expansion text is more effective, and the authors present relevance-score filtering of generated text as ripe for future work. See [[wiki/03-this-work-demonstrated-that-there-are|Untapped Advantages and Future Work]].

### Q7. Should a search team with a fixed indexing GPU budget adopt relevance filtering of generated expansions, and which future extension is most worth trying first?
> [!tip]- Answer
> Yes: at equal GPU budgets filtered Doc2Query-- consistently beats unfiltered Doc2Query and also cuts storage and query latency, so filtering dominates simply generating more queries. The most worth-trying extension is relevance filtering over masked-language-model token expansions, since it tests whether the same hallucination-removal benefit transfers beyond sequence-style Doc2Query to the other major expansion family. See [[wiki/03-this-work-demonstrated-that-there-are|Untapped Advantages and Future Work]].
