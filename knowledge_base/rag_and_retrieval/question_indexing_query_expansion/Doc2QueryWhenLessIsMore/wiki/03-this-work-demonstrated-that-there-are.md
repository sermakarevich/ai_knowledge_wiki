[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Untapped Advantages in Generating Natural Language for Document Expansion
**In one sentence:** Doc2Query-- filters out the least relevant generated queries to simultaneously improve retrieval effectiveness by 16% while reducing index size by 33% and mean query execution time by 23%.
## Key points
- Doc2Query-- is a new approach that improves both the effectiveness and efficiency of the Doc2Query model by filtering out the least relevant generated queries.
- Filtering yields a 16% improvement in retrieval effectiveness compared to unfiltered document expansion.
- Filtering reduces the index size by 33%, showing that less expansion text can be more effective.
- Filtering reduces mean query execution time by 23%, linking a smaller index to faster retrieval.
- Relevance-score filtering of language-model-generated text is positioned as ripe for future work beyond Doc2Query--.
- The same relevance-filtering idea could potentially apply to generation of alternative query forms [38], training data [2], or natural-language responses to queries [5], all potentially affected by hallucinated content.
- Future work could explore relevance filtering over masked language modelling expansion [19], rather than sequence-to-sequence expansion.
---
## Conclusion
**Covers:** Conclusion — findings on Doc2Query-- effectiveness, efficiency, and index size

> "This work demonstrated that there are untapped advantages in generating natural-language for document expansion."

Specifically, the chunk presents Doc2Query-- as a new approach for improving the effectiveness and efficiency of the Doc2Query model by filtering out the least relevant queries.

| Metric | Reported change |
|---|---|
| Retrieval effectiveness | +16% improvement |
| Index size | −33% reduction |
| Mean query execution time | −23% reduction |

## Future work
**Covers:** Future-work directions for relevance filtering and expansion types

> "The technique of filtering text generated from language models using relevance scoring is ripe for future work."

- Relevance filtering could potentially apply to approaches that generate alternative forms of queries [38], training data [2], or natural language responses to queries [5].
- Those three generation targets are all described as potentially affected by hallucinated content.
- Future work could explore relevance filtering over masked language modelling expansion [19], rather than sequence-to-sequence expansion.

## Acknowledgements
**Covers:** Acknowledgements

- Sean MacAvaney and Craig Macdonald acknowledge EPSRC grant EP/R018634/1: Closed-Loop Data Science for Complex, Computationally- & Data-Intensive Analytics.

**Covers:** Conclusion and future-work section on harmful-query filtering, effectiveness (+16%), index size (−33%), query time (−23%), and references [2], [5], [19], [38]
