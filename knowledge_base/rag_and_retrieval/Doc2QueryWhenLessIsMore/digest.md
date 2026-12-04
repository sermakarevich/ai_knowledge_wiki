> [[index|Wiki]] | [[summary|Summary]]
# Doc2Query--: When Less is More — Digest

## 1. [[wiki/01-doc2query-when-less-is-more-mitko|Doc2Query--: When Less is More — Intro, Hallucination, and Filtering Motivation]]
**In one sentence:** Doc2Query expands documents with T5-predicted queries to improve first-stage lexical retrieval, but the generator hallucinates queries the source passage cannot answer, so the authors propose Doc2Query--, which adds a relevance-model filtering phase that keeps only the top-p proportion of generated queries before indexing.
- Doc2Query trains a sequence-to-sequence model (e.g., T5) to predict queries relevant to a text, then appends n generated queries to each document at index time so simple lexical models like BM25 retrieve it more effectively.
- Sequence-to-sequence models hallucinate content not present in the source text, and the authors argue existing Doc2Query models are no exception, which harms retrieval effectiveness and inflates index size.
- The paper's headline result is that relevance-model filtering improves Doc2Query retrieval effectiveness by up to 16%, while reducing mean query execution time by 23% and cutting index size by 33%.
- Doc2Query-- is defined as generation followed by filtering: generate n queries per document, score each (query, document) pair with a relevance model s: Q × D → R, and retain only the most relevant p proportion over the entire corpus before concatenating to documents.
- Because hallucinated queries contain details not present in the original text by definition, the authors argue they are less useful for retrieval than non-hallucinated ones and should be eliminated prior to indexing.
- Filtering also lowers storage and query-time compute costs, and the authors report the same retrieval effectiveness can be achieved with only about a third of the indexing computational cost, improving environmental cost.
- The authors release code, data/indices, filtering scores, and a live demonstration (https://github.com/terrierteam/pyterrier_doc2query) to support reproduction.

## 2. [[wiki/02-relevance-the-relevance-scoring-function-is|Relevance Scoring Function, Experimental Setup, and Results]]
**In one sentence:** Doc2Query-- keeps only generated queries with relevance score s(q,d) ≥ t (e.g. top 30%, t = 3.215 for ELECTRA on MS MARCO), and this filtering significantly improves retrieval effectiveness while reducing index size and query latency even after accounting for extra GPU filtering cost.
- Filtering rule is `D0 = Concat d, q | q ∈ e(d) ∧ s(q, d) ≥ t | d ∈ D` (Eq. 1): only expansion queries meeting threshold t are concatenated to each document.
- Threshold t depends on the scoring function and is set from the score distribution or operational criteria; at p = 0.3 only the top 30% are kept, which is t = 3.215 for the ELECTRA scoring model on MS MARCO.
- Tests use MS MARCO v1 passage corpus with five collections: Dev small (6,980 queries, 1.1 qrels/query), Dev2 (4,281, 1.1 qrels/query), Eval (6,837 queries, held-out leaderboard), TREC DL'19/DL'20 (43/54 queries, 215/211 qrels/query), evaluated with RR@10 (Dev/Dev2/Eval) and nDCG@10 (DL'19/'20), tuned on Dev.
- Expansion uses the T5 Doc2Query model from Nogueira and Lin with 80 inferred queries per passage; three neural filters are tested — ELECTRA and MonoT5 (cross-encoders) plus TCT-ColBERT (bi-encoder) — while generation-probability filters were ineffective and omitted.
- All filters significantly improve Dev/Dev2 at n = 40 and n = 80 (paired t-test, p < 0.05); e.g. at n = 80 Dev rises from 0.279 to 0.323 with ELECTRA 30% (a 16% gain), with a large Eval boost (0.325), while DL'19/DL'20 gains (e.g. 0.627 to 0.670) are not statistically significant.
- Best setting (n = 80 with ELECTRA 30%) cuts index size 33% (1.41 GB down to 0.95 GB) and mean response time 23% (30 ms down to 23 ms).
- Filtering adds indexing GPU cost (up to 78% extra at n = 10), but at equal GPU budgets filtered runs beat unfiltered runs by 4% (34 hrs) up to 12% (216 hrs), and unfiltered Doc2Query needs 2.9× GPU hours to match filtered effectiveness.

## 3. [[wiki/03-this-work-demonstrated-that-there-are|Untapped Advantages in Generating Natural Language for Document Expansion]]
**In one sentence:** Doc2Query-- filters out the least relevant generated queries to simultaneously improve retrieval effectiveness by 16% while reducing index size by 33% and mean query execution time by 23%.
- Doc2Query-- is a new approach that improves both the effectiveness and efficiency of the Doc2Query model by filtering out the least relevant generated queries.
- Filtering yields a 16% improvement in retrieval effectiveness compared to unfiltered document expansion.
- Filtering reduces the index size by 33%, showing that less expansion text can be more effective.
- Filtering reduces mean query execution time by 23%, linking a smaller index to faster retrieval.
- Relevance-score filtering of language-model-generated text is positioned as ripe for future work beyond Doc2Query--.
- The same relevance-filtering idea could potentially apply to generation of alternative query forms [38], training data [2], or natural-language responses to queries [5], all potentially affected by hallucinated content.
- Future work could explore relevance filtering over masked language modelling expansion [19], rather than sequence-to-sequence expansion.

## The argument in five moves
1. Doc2Query improves first-stage lexical retrieval by appending T5-predicted queries to each document, but the generator hallucinates queries the source passage cannot answer.
2. Doc2Query-- answers this with a second filtering phase: score each generated (query, document) pair with a relevance model s: Q × D → R and keep only the top-p proportion corpus-wide before indexing.
3. The filter is operationalised as a threshold rule s(q,d) ≥ t (e.g. top 30%, t = 3.215 for ELECTRA on MS MARCO) and tested on MS MARCO with 80 queries per passage using ELECTRA, MonoT5, and TCT-ColBERT filters.
4. Filtered expansion significantly improves Dev/Dev2/Eval effectiveness (up to +16% at n = 80 with ELECTRA 30%) while cutting index size 33% and mean response time 23%, with DL gains considerable but not significant.
5. Even after counting the extra GPU filtering cost, filtered runs beat unfiltered runs at equal compute budgets and unfiltered Doc2Query needs ~2.9× GPU hours to match, so less expansion text is both more effective and more efficient.
6. The authors conclude there are untapped advantages in generating natural language for document expansion and position relevance-score filtering as ripe for future work on other generated targets and MLM expansion.
