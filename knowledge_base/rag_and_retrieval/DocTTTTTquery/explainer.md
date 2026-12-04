> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# castorini/docTTTTTquery — In Plain Language

## What is this about?

Search engines often miss good answers because people phrase questions
differently from how documents phrase the same facts. This is called the
vocabulary mismatch problem.

docTTTTTquery fixes that with a simple trick: before indexing, it asks a
language model to guess which questions each document could answer, and then
it pastes those guesses onto the end of the document.

The model takes an input document and generates questions the document might
answer — or more broadly, queries for which it might be relevant. Those
predicted questions are appended to the original documents, which are then
indexed as before.

The name looks like a joke, but it is literal: this is the doc2query family
of document-expansion models, with T5 as the expansion model. Hence
doc-T5-query, written with extra T's.

It was introduced in November 2019 on the MS MARCO passage ranking task, a
large public benchmark with about 8.8 million passages and roughly 500,000
training passage-query pairs.

## Why does it matter?

Plain keyword search (BM25) is fast but weak: on the MS MARCO leaderboard it
scored only 18.6 MRR@10 at about 55 ms per query. A big BERT reranker scored
36.8 but took around 3500 ms — far too slow for a first search step.

docTTTTTquery landed in the sweet spot: 27.2 MRR@10 at about 64 ms. That is
much better than plain BM25 and the older doc2query (21.8), and almost as good
as the best non-BERT model of the time (27.7), with barely any extra delay.

The reason is architectural: expensive neural work is pushed to indexing time.
Searching the longer, expanded documents with a normal bag-of-words index is
only slightly slower, but retrieval is much better.

A practical bonus: the expanded index is still a normal index. You can keep
your existing search stack and optionally add a neural reranker on top in a
multi-stage setup.

## How does it work?

There are five moves, done once up front and then reused for every query.

1. Train a question-guesser. A T5 model learns from roughly 500,000 MS MARCO
   passage-query pairs to predict a plausible query from a passage. Both a
   base and a large checkpoint were tried; the large one was not found to be
   any better.

2. Generate many guesses per document. For each passage, the model samples
   about 80 predicted queries with top-k sampling. The standard recipe keeps
   only the first 40, because all 80 give only a tiny extra gain.

3. Prepare documents for prediction and indexing. Long MS MARCO documents are
   split into sentence chunks (usually up to 10 sentences, stepping by 5,
   using a spaCy sentence splitter, over the first 10,000 characters). Titles
   and URLs are kept and prefixed to each chunk. Line-aligned prediction files
   are grouped back by document id.

4. Glue guesses onto documents. Augmentation scripts join the predicted
   queries with spaces and append them after a newline (or after the URL,
   title, and text). A `num_queries` knob controls how many guesses to keep;
   `-1` means keep all. Documents with no predictions are still emitted so
   nothing is lost, and the scripts count them separately.

5. Index the expanded collection once. The result is sharded JSONL such as
   `docs.jsonl` or `docsXX.json` with fields like `id` and `contents`. It is
   indexed with the Anserini toolkit and searched with plain BM25. One
   variant even duplicates original and predicted text different numbers of
   times to simulate weighted fields.

Two ready-made paths do step 4 for the standard corpora. The v1 script reads
original texts from a Pyserini index and expansions from a Hugging Face
dataset, for passages, segmented documents, or full documents. The v2 script
does the same but loads the whole index into memory first and fans the work
across multiple worker processes writing separate shard files.

## Where can this be used?

Anywhere you start with keyword search and suffer from wording mismatch:

- Passage ranking over millions of short texts, the original MS MARCO use.
- Full-document ranking, by expanding whole documents or their segments.
- Segmented-document search, where long pages are split into overlapping
  `{doc_id}#{segment_id}` chunks before expansion.
- Multi-stage pipelines: use the expanded BM25 index as a fast, high-recall
  first stage, then rerank the top 1,000 hits with a heavier neural model.
- Retrieval for question answering and RAG: better first-stage recall means
  the generator sees the right passages more often, with no extra cost at
  query time.
- Any Anserini, Lucene, or Pyserini keyword stack that can index longer
  `contents` fields without other changes.

## Conclusions & takeaways

The core lesson is about when to pay for intelligence. Instead of running a
neural network on every query, run it once per document and store the result
as extra words. Keyword search then finds matches it would otherwise miss.

It is cheap, compatible, and proven: a small latency increase buys a large
effectiveness jump, with no change to the query path. The trade-off is longer
documents, bigger indexes, and an offline prediction bill — but that bill is
paid once.

Think of it as giving every document a list of likely exam questions on its
cover page, so a simple word-matching librarian can still hand you the right
book.

## Jargon decoder

| Term | What it means in plain language |
|---|---|
| Document expansion | Adding extra words to a document before indexing so search can find it more easily. |
| T5 | A text-to-text neural model; here, it reads a passage and writes out likely questions. |
| Top-k sampling | Asking the model to produce varied guesses by sampling among the k most likely next words. |
| BM25 | The classic fast keyword-ranking formula based on word overlap. |
| MRR@10 | A search-quality score: how high the first good answer ranks, looking only at the top 10. |
| Inverted index | The lookup structure behind keyword search, mapping each word to the documents containing it. |
| Anserini / Pyserini | Open-source search toolkits (Java and Python) used here to build indexes and run BM25. |
| Multi-stage ranking | Retrieve many candidates cheaply first, then re-sort the best ones with a stronger model. |
| MS MARCO | A large public benchmark of real search queries, passages, documents, and relevance labels. |
| Stopwords | Common words like "the" or "and" that are often ignored when comparing texts. |
