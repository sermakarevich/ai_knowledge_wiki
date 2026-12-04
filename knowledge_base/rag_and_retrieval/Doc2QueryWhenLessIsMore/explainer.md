> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Doc2Query--: When Less is More — In Plain Language

Imagine a library where every book gets a set of sticky notes on its cover
guessing what questions it might answer. A searcher who only matches words
then finds the right book much more easily. This paper is about making those
sticky notes better by throwing most of them away.

## What is this about?

Search engines often miss good documents simply because the document uses
different words than the query. Doc2Query fixes this with document expansion:
a T5 sequence-to-sequence model predicts questions each passage might answer,
and those predicted queries are appended to the document before indexing.

The catch is that these generator models hallucinate. They invent queries
the source passage cannot actually answer — for example, asking about Tibetan
cooking or wheat varieties for a short passage that only describes barley
as a cereal grain from the grass family.

Doc2Query-- (pronounced "Doc2Query minus minus") adds one extra step:
generate plenty of candidate queries, then filter them with a relevance model
and keep only the best ones. In the headline setup, 80 queries are generated
per passage and only the top 30% are kept.

The result reported is striking: up to 16% better retrieval effectiveness,
33% smaller index, and 23% faster average query time — all at once.

## Why does it matter?

Three reasons make this worth knowing, even if you never build a search engine.

First, more generated text is not always better. Bad guesses actively hurt:
they add misleading words to the index, so the wrong documents surface and
the index gets bigger and slower for no benefit.

Second, quality beats quantity in a measurable way. Keeping only the top 30%
of generated queries (scored by an ELECTRA relevance model) raised the Dev
score from 0.279 to 0.323 at 80 queries per passage. The index shrank from
1.41 GB to 0.95 GB, and mean response time fell from 30 ms to 23 ms.

Third, filtering pays for itself in compute. Scoring every candidate query
adds GPU work at indexing time — up to 78% extra in one small setup. But at
equal total GPU budgets, filtered runs still win by 4% to 12%, and plain
Doc2Query needs about 2.9 times more GPU hours to reach the same quality.
In other words, generating more and filtering hard beats generating just
enough and keeping everything.

For anyone running retrieval for RAG, assistants, or enterprise search, that
means better answers, cheaper storage, and faster queries from one change.

## How does it work?

Think of it as a two-pass kitchen: cook a big batch, then taste and keep
only the best dishes.

Step 1 — Generate. For each document, a trained T5 Doc2Query model writes
n candidate queries the document might answer. The paper uses up to n = 80
per passage from the MS MARCO collection.

Step 2 — Score. A separate relevance model looks at each (query, document)
pair and gives it a score: how well does this passage actually answer this
query? Three scorers are tested: ELECTRA and MonoT5 (careful readers that
examine query and passage together) and TCT-ColBERT (a faster separate-reader
design). Trying to filter by the generator's own confidence did not work and
was dropped.

Step 3 — Filter by threshold. Keep only pairs scoring above a threshold t,
written as: keep query q for document d only if s(q, d) >= t. In practice t
is picked from the score distribution — for example, "keep the top 30% across
the whole corpus," which was t = 3.215 for ELECTRA on MS MARCO.

Step 4 — Index and search as usual. The surviving queries are concatenated
to their documents and indexed with a standard lexical engine (BM25 via the
PISA index). No new model is trained for filtering; existing relevance models
are simply reused, because that is exactly what they are good at estimating.

Tuning is done on one query set (MS MARCO Dev small, 6,980 queries) and then
checked on held-out sets: Dev2, Eval, and the deeply judged TREC DL 2019 and
2020 sets. Gains on Dev, Dev2, and Eval are significant; gains on the small
DL sets look large (for instance 0.627 to 0.670) but are not statistically
significant there.

## Where can this be used?

Anywhere a plain word-matching first stage feeds a smarter downstream stage:

- Web and passage search: make BM25 first-stage retrieval stronger so the
  later neural re-ranker has a better candidate pool to choose from.
- RAG pipelines: cleaner expansion means the retriever returns fewer
  off-topic chunks, so the generator grounds its answer in better context.
- Enterprise and help-center search: short FAQ passages gain the phrasing
  variants users actually type, without the misleading invented ones.
- Cost-sensitive indexing: when storage or latency budgets are tight, the
  smaller filtered index gives the same or better quality for less.
- Other generation tasks: the authors suggest the same "generate, then
  relevance-filter" trick could help alternative query forms, synthetic
  training data, natural-language answers, or token-level masked-LM expansion.

## Conclusions & takeaways

Less can indeed be more. Generating 80 queries per passage and keeping only
the best 30% beats keeping all 80 — on quality, index size, and speed.

Hallucination is not just a chatbot problem. Even short expansion queries
invent details the source cannot support, and those inventions measurably
drag search down. An independent relevance check catches many of them.

The practical recipe is simple: over-generate, score independently, keep the
top slice. The extra scoring cost at index time is real, but the paper's
equal-budget comparisons show it is worth it — the gap even widens as the
compute budget grows.

Looking ahead, the authors frame relevance-filtering of model-generated text
as ripe for future work, well beyond this one expansion method.

## Jargon decoder

| Term | What it means in plain language |
|---|---|
| Document expansion | Adding extra words to a document before indexing so it matches more user queries. |
| Doc2Query | A method that expands documents by attaching model-predicted questions each document might answer. |
| Doc2Query-- | This paper's version: Doc2Query plus a filtering step that discards low-scoring predicted queries. |
| Hallucination | When the model invents content — here, a query the source passage cannot actually answer. |
| Relevance model | A second model that scores how well a passage answers a given query; used here as the quality judge. |
| Threshold (t) / top-p | The cutoff score; only queries scoring above it (e.g. the top 30%) survive filtering. |
| BM25 | A classic word-matching ranking formula; the simple searcher that benefits from expansion. |
| Index size | How much disk the search index uses; fewer expansion words means a smaller, faster index. |
| Mean response time | Average time to answer one query; smaller indexes are typically quicker to search. |
| MS MARCO | A large public passage-search test collection used to train and evaluate these methods. |
