> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Input Document: July is the — results analysis with predicted-query examples
**In one sentence:** Doc2query improves retrieval by both re-weighting copied key terms (69% of predicted content words) and adding new related terms (31%), which together raise MRR@10 to 21.5, lift Recall@1000 from 85.3 to 89.3 for the re-ranker, and beat query expansion while adding only 40 ms of latency.
## Key points
- Table 2 shows three MS MARCO examples pairing each input document with a predicted query and the real target query (e.g., July/Washington-DC document → "weather in washington dc" vs. "what is the temperature in washington").
- The model copies key input words such as "Washington DC", "River", and "chromosome", effectively performing term re-weighting by increasing the importance of key terms.
- It also generates words absent from the input such as "weather" and "relationship", characterized as expansion by synonyms and other related terms.
- Excluding stop words (51% of predicted query words), 31% of predicted words are new and 69% are copied, and BM25 MRR@10 is 18.8 with new-only, 19.7 with copied-only, and 21.5 with both, versus 18.4 on original documents.
- Recall@1000 on the MS MARCO development set rises from 85.3 (BM25) to 89.3 (BM25 + Doc2query), giving BERT a better candidate pool to bring correct answers to the top and improve overall MRR.
- RM3 query expansion hurts on both datasets, whether on the unexpanded corpus (BM25 + RM3) or the expanded corpus (BM25 + Doc2query + RM3), attributed to MS MARCO and CAR being precision-oriented and to documents offering more exploitable signals.
- Without a re-ranker, BM25 + Doc2query costs 90 ms versus 50 ms for baseline BM25 but is about seven times faster than the Single Duet v2 neural re-ranker, which scores three MRR@10 points higher, making the speed-quality trade-off worthwhile in some operating scenarios.
---
## Table 2: predicted queries vs. real user queries
**Covers:** Table 2 examples

| Input Document | Predicted Query | Target query |
|---|---|---|
| July is the hottest month in Washington DC with an average temperature of 27C (80F) and the coldest is January at 4C (38F) with the most daily sunshine hours at 9 in July. The wettest month is May with an average of 100mm of rain. | weather in washington dc | what is the temperature in washington |
| The Delaware River flows through Philadelphia into the Delaware Bay. It flows through and aqueduct in the Roundout Reservoir and then flows through Philadelphia and New Jersey before emptying into the Delaware Bay. | what river flows through delaware | where does the delaware river start and end |
| sex chromosome - (genetics) a chromosome that determines the sex of an individual; mammals normally have two sex chromosomes chromosome - a threadlike strand of DNA in the cell nucleus that carries the genes in a linear order; humans have 22 chromosome pairs plus two sex chromosomes. | what is the relationship between genes and chromosomes | which chromosome controls sex characteristics |

Verbatim table caption in chunk: "Table 2: Examples of query predictions on MS MARCO compared to real user queries."

## Where the better scores come from: copy vs. new words
**Covers:** Doc2query vs. re-ranking analysis; copied/new word measurement

- The chunk states the gain "of Doc2query is indeed orthogonal to that from post-indexing re-ranking."
- Copied words (e.g., "Washington DC, River, chromosome") mean the model "can effectively perform term re-weighting (i.e., increasing the importance of key terms)."
- New words (e.g., "weather, relationship") are described as "expansion by synonyms and other related terms."
- Quantification: "Excluding stop words, which corresponds to 51% of the predicted query words, we found that 31% are new while the rest (69%) are copied."
- Ablated expansion with BM25 on MS MARCO development queries, MRR@10:
| Indexing condition | MRR@10 |
|---|---|
| Original documents | 18.4 |
| Expanded with new words only | 18.8 |
| Expanded with copied words only | 19.7 |
| Expanded with both types | 21.5 |
- Chunk conclusion on this: "showing that they are complementary."

## Recall gain for the re-ranker
**Covers:** Recall@1000 and BERT re-ranking effect

- "one source of improvement comes from having more relevant documents for the re-ranker to consider."
- "the Recall@1000 of the MS MARCO development set increased from 85.3 (BM25) to 89.3 (BM25 + Doc2query)."
- "Results show that BERT is indeed able to identify these correct answers from the improved candidate pool and bring them to the top of the ranked list, thus improving the overall MRR."

## Contrast with RM3 query expansion
**Covers:** RM3 contrastive condition on both datasets

- "we find that query expansion with RM3 hurts in both datasets, whether applied to the unexpanded corpus (BM25 + RM3) or the expanded version (BM25 + Doc2query + RM3)."
- Offered explanation: "this can likely be explained by the fact that both MS MARCO and CAR are precision oriented."
- Stated takeaway: "this result shows that document expansion can be more effective than query expansion, most likely because there are more signals to exploit as documents are much longer."

## Latency trade-off and conclusion fragment
**Covers:** Production latency; conclusion and implementation fragment in chunk

- "Our method without a re-ranker (BM25 + Doc2query) adds a small latency increase over baseline BM25 (50 ms vs. 90 ms) but is approximately seven times faster than a neural re-ranker that has a three points higher MRR@10 (Single Duet v2, which is presented as a baseline in MS MARCO by the organizers)."
- "For certain operating scenarios, this trade-off in quality for speed might be worthwhile."
- Conclusion fragment present: "We present the first successful use of document expansion based on neural networks."
- Two stated reasons/promise: "documents are much longer and thus contain richer input signals" and "the general approach allows developers to shift the computational costs of neural network inference from retrieval to indexing."
- Implementation fragment: "based on integrating three open-source toolkits: OpenNMT (Klein et al., 2017), Anserini, and TensorFlow BERT," with "relative simplicity of our approach aids in the reproducibility of our results."

**Covers:** Results analysis with predicted-query examples and effectiveness/latency discussion (chunk 03-3-input-document-july-is-the; Table 2 through conclusion/implementation fragment).
