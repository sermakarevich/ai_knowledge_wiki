> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Doc2Query++: Topic-Coverage based Document Expansion and its Application to Dense Retrieval via Dual-Index Fusion — In Plain Language

## What is this about?

Search engines often miss good documents because people phrase questions
differently from how documents are written. This is called the vocabulary mismatch problem.

One fix is document expansion: before indexing, you attach extra guessed
search queries to each document, so more wordings can match it later.

Doc2Query++ is a smarter way to do that. Instead of guessing queries freely,
it first figures out which topics a document covers, picks good keywords,
and then asks a language model to write queries that cover every topic.
For modern vector search, it keeps the original text and the new queries
in two separate indexes and combines their scores.

## Why does it matter?

Older query-guessing methods have three weaknesses.

First, they repeat themselves. Given a long document about student loans,
debts, and selling shares, they may produce three queries all about
student loans and ignore the rest.

Second, models trained on one collection often fail on new domains such
as medicine, finance, or science.

Third, naively gluing new queries onto a document can actually hurt
dense (vector-based) search, because the extra words blur the meaning
of the original embedding.

Doc2Query++ tackles all three: it enforces coverage of every topic,
works without a hand-made taxonomy for each domain, and keeps vector
search clean through a fusion trick.

## How does it work?

Think of it as a four-step recipe run once per document.

Step 1 — find the topics. Each document is split into sentences and
clustered with an unsupervised tool called BERTopic. No fixed list of
topics is needed, so it works across domains. A language model then
turns each cluster into a short readable label.

Step 2 — pick keywords from two sources. Topic-level keywords add fresh,
related words the document did not literally use. Document-level keywords,
extracted with KeyBERT, anchor the process in words actually present.
A language model merges both pools and keeps the best 10.

Step 3 — write covering queries. The model receives the passage, its
topic labels, and the 10 keywords, and writes 3 queries at a time until
it reaches 30 per document. Writing several queries in one pass helps
each batch spread across topics instead of repeating the main theme.

Step 4 — index differently for sparse and dense search. For classic
word matching (BM25), the queries are appended to the document text.
For vector search, the original text and the generated queries get
separate indexes, and each document's final score is a weighted mix:

S(d) = (1 - alpha) x text score + alpha x query score.

Setting alpha to 0 means text only; alpha near 0.3–0.6 worked best in
the experiments, balancing precision and recall.

A concrete example: on a UK student-loan document with three themes,
older methods wrote only student-loan questions, while Doc2Query++
also asked about dividend payments versus debt repayment and when to
sell losing shares — the hidden facets.

## Where can this be used?

Any search system where users and documents speak different dialects:

- Enterprise and intranet search over mixed reports, tickets, and wikis.
- Biomedical and scientific literature search, where synonyms abound.
- Financial question answering over news and analyst reports.
- Argument and fact-check retrieval, such as finding counterarguments or evidence.
- Retrieval-augmented generation (RAG) pipelines, where better recall
  means the language model sees more complete context.

The key requirement is an offline indexing step: you pay extra compute
once to generate topics, keywords, and queries, and then every later
search benefits.

## Conclusions & takeaways

Adding keywords alone helps; adding topics on top helps more. Ablations
show steady gains from plain few-shot prompting to keyword-guided to
full topic-guided generation on all five tested collections.

Quality beats quantity. With only 30 coverage-aware queries per document,
the method beat an older approach at its best point of about 100 queries
on a finance collection (nDCG@10 0.2972 vs 0.2902, Recall@100 0.6197 vs 0.5981).

Coverage helps vector search most. Queries that span more topics improve
dense retrieval strongly, because new related words blend smoothly into
vectors; word-match search benefits less and can even be diluted by too
much novelty.

Keep expansion signals apart in vector search. The two-index fusion beat
simple appending for every tested method, turning expansion from harmful
into helpful for strong encoders.

## Jargon decoder

| Term | Plain meaning |
|---|---|
| Vocabulary mismatch | User words differ from document words, so matches are missed. |
| Document expansion | Attaching extra predicted queries or terms to a document before indexing. |
| Sparse retrieval (BM25) | Classic word-overlap search using an inverted index. |
| Dense retrieval | Vector-embedding search where meaning similarity is computed numerically. |
| BERTopic | Unsupervised tool that groups sentences into latent topics. |
| KeyBERT | Tool that pulls salient phrases from a document using embeddings. |
| Hybrid keywords | Mix of fresh topic words plus in-document phrases, filtered to 10. |
| Topic recall | Share of a document's true topics covered by its generated queries. |
| Dual-Index Fusion | Separate indexes for text and queries, scores combined with a weight. |
| Fusion weight (alpha) | Dial controlling how much the query index counts versus the text index. |
| BEIR | A multi-domain benchmark for testing search outside its training domain. |
