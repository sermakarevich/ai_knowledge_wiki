[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Doc2Query--: When Less is More — Intro, Hallucination, and Filtering Motivation
**In one sentence:** Doc2Query expands documents with T5-predicted queries to improve first-stage lexical retrieval, but the generator hallucinates queries the source passage cannot answer, so the authors propose Doc2Query--, which adds a relevance-model filtering phase that keeps only the top-p proportion of generated queries before indexing.
## Key points
- Doc2Query trains a sequence-to-sequence model (e.g., T5) to predict queries relevant to a text, then appends n generated queries to each document at index time so simple lexical models like BM25 retrieve it more effectively.
- Sequence-to-sequence models hallucinate content not present in the source text, and the authors argue existing Doc2Query models are no exception, which harms retrieval effectiveness and inflates index size.
- The paper's headline result is that relevance-model filtering improves Doc2Query retrieval effectiveness by up to 16%, while reducing mean query execution time by 23% and cutting index size by 33%.
- Doc2Query-- is defined as generation followed by filtering: generate n queries per document, score each (query, document) pair with a relevance model s: Q × D → R, and retain only the most relevant p proportion over the entire corpus before concatenating to documents.
- Because hallucinated queries contain details not present in the original text by definition, the authors argue they are less useful for retrieval than non-hallucinated ones and should be eliminated prior to indexing.
- Filtering also lowers storage and query-time compute costs, and the authors report the same retrieval effectiveness can be achieved with only about a third of the indexing computational cost, improving environmental cost.
- The authors release code, data/indices, filtering scores, and a live demonstration (https://github.com/terrierteam/pyterrier_doc2query) to support reproduction.
---
## Abstract
**Covers:** Abstract (arXiv:2301.03266v3 [cs.IR] 27 Feb 2023)

> "Doc2Query — the process of expanding the content of a document before indexing using a sequence-to-sequence model — has emerged as a prominent technique for improving the first-stage retrieval effectiveness of search engines. However, sequence-to-sequence models are known to be prone to 'hallucinating' content that is not present in the source text. We argue that Doc2Query is indeed prone to hallucination, which ultimately harms retrieval effectiveness and inflates the index size."

Claimed gains from filtering out poor-quality queries with a relevance model:

| Metric | Reported change |
|---|---|
| Retrieval effectiveness | up to +16% |
| Mean query execution time | −23% |
| Index size | −33% |

## 1 Introduction
**Covers:** Section 1 — Introduction

- Neural models based on contextualised language models improve search effectiveness; some approaches re-rank first-stage results, while others improve the first stage itself — Doc2Query [29] is one of the latter.
- Doc2Query mechanism: train seq2seq (e.g., T5 [33]) to predict queries relevant to a text; at indexing, generate a collection of queries and append them to the document; though computationally expensive at index time [34], it is effective even with BM25 [28] and produces a high-quality pool for subsequent ranking stages [19,20,23,40].
- Hallucination evidence (Figure 1): example MS MARCO passage on barley ("Barley (Hordeum vulgare L.), a member of the grass family, is a major cereal grain...") with T5 Doc2Query [28] outputs such as "where does barley originate from", "what is the name of the cereal grain used in tibetan cooking?", "what is barley used for", "what is bare wheat", "what family of organisms is barley in", scored by the authors 0–3 on the TREC Deep Learning passage relevance criteria; many score ≤ 1, i.e. cannot actually be answered by the source passage.
- Hypothesis: retrieval performance would improve if hallucinated queries were removed; the new filtering phase gives Doc2Query-- (Doc2Query-minus-minus).
- No new model is trained for filtering; instead existing neural relevance models are reused because "they estimate how relevant a passage is to a query."
- Experiments on MS MARCO: "less can indeed be more"; filtering reduces index size, lowering storage and query-time costs; index-time overheads of filtering are more than made up for by generating more queries; "the same retrieval effectiveness can be achieved with only about a third of the computational cost when indexing."

## 2 Related Work
**Covers:** Section 2 — Related Work

- Classical lexical mismatch: documents lacking query terms may not be retrieved; addressed by query reformulation (stemming, Rocchio, Bo1 [1], RM3 [12]) and document expansion [9,30,35].
- Query expansion was classically popular because it avoids per-document processing costs of document expansion, but "may result in reduced performance [11], as queries are typically short and the necessary evidence to understand the context of the user is limited."
- Latent representations (e.g., latent semantic indexing [8]) avoid direct lexical matching; transformer LMs (e.g., BERT [6]) give contextualised representations; dense retrieval embeds queries/documents [14,37] with ANN structures [13], yet "retrieval can still be inefficient or insufficiently effective [15]."
- Doc2Query [29] maps a document to queries it might answer; appended queries make BM25 retrieval more likely.
- Alternative expansion via Masked Language Modelling (MLM) (MacAvaney et al. [19]; used in [10,39,40]) generates individual bag-of-words tokens rather than sequences; although also hallucination-prone (e.g., SPLADE [10] top-20 expansion terms for the Figure 1 passage include "reed, herb, and troy"), single tokens "may not have sufficient context to apply filtering effectively," so the paper focuses only on sequence-style expansion.

## 3 Doc2Query-- (definition, part 1)
**Covers:** Section 3, first half — two-phase definition and formalisation

> "Doc2Query-- consists of two phases: a generation phrase [phase] and a filtering phase."

- Generation phase: a Doc2Query model generates a set of n queries each document might answer; per Figure 1, not all are relevant.
- Filtering phase: eliminates the least relevant generated queries to the source document, retaining only the most relevant p proportion over the entire corpus; retained queries are concatenated to their documents prior to indexing, as in Doc2Query.
- Formalisation: expansion function e: D → Q^n; Doc2Query forms D' = {Concat(d, e(d)) | d ∈ D}, indexed by a retrieval system; Doc2Query-- adds a relevance model s: Q × D → R with larger values indicating higher relevance (chunk truncates here).

**Covers:** Abstract + Sections 1–3 (first half: generation/filtering definition); Figure 1 barley example; arXiv:2301.03266v3, authors Mitko Gospodinov, Sean MacAvaney, Craig Macdonald, University of Glasgow.
