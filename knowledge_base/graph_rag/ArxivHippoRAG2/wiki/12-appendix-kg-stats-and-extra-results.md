[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Appendix: KG Stats and Extra Results
**In one sentence:** This appendix chunk reports extended QA scores across NQ/PopQA/MuSiQue/2Wiki/HotpotQA, per-dataset knowledge-graph sizes for two OpenIE LLMs, two MuSiQue failure cases, MuSiQue indexing/QA cost versus baselines, and the PPR initialization plus hyperparameters used by HippoRAG 2.
## Key points
- HippoRAG 2 (Llama-3.3-70B-Instruct) achieves the highest average in the extended QA table at 61.1 / 78.2, ahead of NV-Embed-v2 (7B) at 58.9 / 73.4 and GritLM-7B at 57.3 / 72.2.
- On multi-hop sets HippoRAG 2 (Llama-3.3-70B-Instruct) scores 56.1 / 74.7 on MuSiQue, 76.2 / 90.4 on 2Wiki, and 83.5 / 96.3 on HotpotQA, versus HippoRAG (Llama-3.3-70B-Instruct) at 41.2 / 53.2, 71.9 / 90.4, and 60.4 / 77.3.
- On simple QA, HippoRAG (GPT-4o-mini) is weak on NQ at 21.6 / 45.1 while HippoRAG 2 (GPT-4o-mini) reaches 44.4 / 76.4 on NQ and 43.5 / 52.2 on PopQA.
- PPR seeding uses at most 5 phrase nodes ranked by average filtered-triple score plus all passage nodes as seeds; if recognition memory returns an empty triple list, HippoRAG 2 skips graph search and returns top embedding-model passages.
- Reset probabilities are phrase-node ranking scores directly and passage-node embedding-similarity scores multiplied by the Section 6.2 weight factor; final passage ranking uses PageRank scores of passage nodes via python-igraph.
- KG scale (Table 10) is dominated by synonym edges (e.g., MuSiQue Llama-3.3-70B-Instruct: 1,125,951 synonym edges of 1,399,367 total edges; 96,944 total nodes) and GPT-4o-mini extracts more phrase nodes than Llama-3.3-70B-Instruct on every listed corpus.
- On MuSiQue (11,656 passages), HippoRAG 2 indexing uses 9.2M input / 3.0M output tokens and 99.5 min indexing plus 1.2 sec/query and 9.9 GB QA GPU memory, versus GraphRAG at 115.5M (1255.4%) input / 36.1M (1203.3%) output / 277.0 min (278.4%) and LightRAG at 68.5M (744.6%) / 18.3M (610.0%) / 235.0 min (236.2%).
- Tuned hyperparameters (Table 13, on 100 MuSiQue training examples) are synonym threshold 0.8, PPR damping factor 0.5, and temperature 0.0.
---
## Extended QA results: Simple and multi-hop
**Covers:** chunk table header "Simple Multi-hop NQ PopQA MuSiQue 2Wiki HotpotQA Avg"

| Method | NQ | PopQA | MuSiQue | 2Wiki | HotpotQA | Avg |
|---|---|---|---|---|---|---|
| Simple Baselines |||||||
| Contriever (Izacard et al., 2022) | 29.1 / 54.6 | 27.0 / 43.2 | 34.8 / 46.6 | 46.6 / 57.5 | 58.4 / 75.3 | 39.2 / 55.4 |
| BM25 (Robertson & Walker, 1994) | 28.2 / 56.1 | 24.0 / 35.7 | 32.4 / 43.5 | 55.3 / 65.3 | 57.3 / 74.8 | 39.4 / 55.1 |
| GTR (T5-base) (Ni et al., 2022) | 35.0 / 63.4 | 40.1 / 49.4 | 37.4 / 49.1 | 60.2 / 67.9 | 59.3 / 73.9 | 46.4 / 60.7 |
| Large Embedding Models |||||||
| GTE-Qwen2-7B-Instruct (Li et al., 2023) | 44.7 / 74.3 | 47.7 / 50.6 | 48.1 / 63.6 | 66.7 / 74.8 | 75.8 / 89.1 | 56.6 / 70.5 |
| GritLM-7B (Muennighoff et al., 2025) | 46.2 / 76.6 | 44.0 / 50.1 | 49.7 / 65.9 | 67.3 / 76.0 | 79.2 / 92.4 | 57.3 / 72.2 |
| NV-Embed-v2 (7B) (Lee et al., 2025) | 45.3 / 75.4 | 45.3 / 51.0 | 52.7 / 69.7 | 67.1 / 76.5 | 84.1 / 94.5 | 58.9 / 73.4 |
| Structure-augmented RAG |||||||
| RAPTOR (GPT-4o-mini) | 40.5 / 69.4 | 37.2 / 48.1 | 49.1 / 61.0 | 58.4 / 66.0 | 78.6 / 90.2 | 52.8 / 67.0 |
| RAPTOR (Llama-3.3-70B-Instruct) | 40.3 / 68.3 | 40.2 / 48.7 | 47.0 / 57.8 | 58.3 / 66.2 | 76.8 / 86.9 | 52.5 / 65.6 |
| HippoRAG* (Gutiérrez et al., 2024) | − | − | 40.9 / 51.9 | 70.7 / 89.1 | 60.5 / 77.7 | − |
| HippoRAG (GPT-4o-mini) | 21.6 / 45.1 | 36.5 / 52.2 | 41.8 / 52.4 | 68.4 / 87.0 | 60.1 / 78.5 | 45.7 / 63.0 |
| HippoRAG (Llama-3.3-70B-Instruct) | 21.3 / 44.4 | 40.0 / 53.8 | 41.2 / 53.2 | 71.9 / 90.4 | 60.4 / 77.3 | 47.0 / 63.8 |
| HippoRAG 2 (GPT-4o-mini) | 44.4 / 76.4 | 43.5 / 52.2 | 53.5 / 74.2 | 74.6 / 90.2 | 80.5 / 95.7 | 59.3 / 77.7 |
| HippoRAG 2 (Llama-3.3-70B-Instruct) | 45.6 / 78.0 | 43.9 / 51.7 | 56.1 / 74.7 | 76.2 / 90.4 | 83.5 / 96.3 | 61.1 / 78.2 |

## PPR initialization (G.1 HippoRAG 2)
**Covers:** G. Implementation Details and Hyperparameters, G.1 HippoRAG 2

> "We provide a detailed explanation of the PPR initialization process used in HippoRAG 2 here. The key goal is to determine the seed nodes for the PPR search and assign appropriate reset probabilities to ensure an effective retrieval process."

- Seed Node Selection: phrase nodes and passage nodes; "All the scores given by the embedding model below use normalized embedding to calculate."
- Phrase Nodes: "selected from the phrase nodes within the filtered triples, which are obtained through the recognition memory component"; "If recognition memory gives an empty triple list and no phrase node is available, HippoRAG 2 directly returns top passages using the embedding model without any graph search"; "we keep at most 5 phrase nodes as the seed nodes, and the ranking score of each phrase node is computed as the average score of all filtered triples it appears in."
- Passage Nodes: "Each passage node is initially scored using an embedding-based similarity"; "All passage nodes are taken as seed nodes since we find that activating a broader set of potential passages is more effective for uncovering passages along multi-hop reasoning chains compared to focusing only on the top-ranked passages."
- Reset Probability Assignment: "1) Phrase nodes receive reset probabilities directly as their ranking scores. 2) Passage nodes receive reset probabilities proportional to their embedding similarity scores, i.e., to balance the influence of phrase nodes and passage nodes, we apply a weight factor to the passage node scores"; "Specifically, the passage node scores are multiplied by the weight factor discussed in Section 6.2."
- PPR Execution and Passage Ranking: "Once the seed nodes and their reset probabilities are initialized, we run PPR over the constructed graph. The final ranking of passages is determined based on the PageRank scores of the passage nodes. Top-ranked passages are then used as inputs for the downstream QA reading process. We manage our KG and run the PPR algorithm using the python-igraph library."
- Library link given in chunk: `https://python.igraph.org/en/stable/`
- Rationale quote: "By incorporating both phrase nodes and passage nodes into the PPR initialization, our approach ensures a more effective retrieval of relevant passages, especially for multi-hop reasoning tasks."

## Knowledge graph statistics (Table 10)
**Covers:** Table 10. Knowledge graph statistics using different LLMs for OpenIE; nodes and triples counted on unique values

Llama-3.3-70B-Instruct:

|  | NQ | PopQA | MuSiQue | 2Wiki | HotpotQA | LV-Eval | NarrativeQA |
|---|---|---|---|---|---|---|---|
| # of phrase nodes | 68,375 | 76,539 | 85,288 | 44,004 | 81,200 | 175,195 | 9,224 |
| # of passage nodes | 9,633 | 8,676 | 11,656 | 6,119 | 9,811 | 22,849 | 4,111 |
| # of total nodes | 78,008 | 85,215 | 96,944 | 50,123 | 91,011 | 198,044 | 13,335 |
| # of extracted edges | 125,777 | 124,579 | 140,830 | 68,881 | 130,058 | 314,324 | 26,208 |
| # of synonym edges | 899,031 | 845,014 | 1,125,951 | 593,298 | 994,187 | 2,674,833 | 72,494 |
| # of context edges | 126,757 | 118,909 | 132,586 | 64,132 | 122,437 | 375,424 | 33,395 |
| # of total edges | 1,151,565 | 1,088,502 | 1,399,367 | 726,311 | 1,246,682 | 3,364,581 | 132,097 |

GPT-4o-mini:

|  | NQ | PopQA | MuSiQue | 2Wiki | HotpotQA | LV-Eval | NarrativeQA |
|---|---|---|---|---|---|---|---|
| # of phrase nodes | 86,904 | 85,744 | 101,641 | 49,544 | 95,105 | 217,085 | 15,365 |
| # of passage nodes | 9,633 | 8,676 | 11,656 | 6,119 | 9,811 | 22,849 | 4,111 |
| # of total nodes | 96,537 | 94,420 | 113,297 | 55,663 | 104,916 | 239,934 | 19,476 |
| # of extracted edges | 114,900 | 108,989 | 125,903 | 62,626 | 119,630 | 303,491 | 24,373 |
| # of synonym edges | 1,094,651 | 901,528 | 1,304,605 | 715,763 | 1,126,501 | 3,268,084 | 14,075 |
| # of context edges | 142,419 | 127,568 | 146,293 | 68,348 | 133,220 | 404,210 | 38,632 |
| # of total edges | 1,351,970 | 494,082 | 1,576,801 | 846,737 | 1,379,351 | 3,975,785 | 77,080 |

Note: the PopQA GPT-4o-mini total-edges cell reads 494,082 in the chunk even though its listed components sum higher; reproduced verbatim without correction.

## MuSiQue failure examples (Table 11)
**Covers:** Table 11. Two examples from MuSiQue where passage recall@5 is less than 1.0

Example 1:
- Query: "Where is the district that the person who wanted to reform and address Bernhard Lichtenberg's religion preached a sermon on Marian devotion before his death located?"
- Answer: Saxony-Anhalt
- Supporting Passages (Title): 1. Mary, mother of Jesus 2. Reformation 3. Wittenberg (district) 4. Bernhard Lichtenberg
- Retrieved Passages (Title): 1. Bernhard Lichtenberg 2. Mary, mother of Jesus 3. Ambroise-Marie Carré 4. Reformation 5. Henry Scott Holland (Recall@5 is 0.75)
- Query to Triple (Top-5):
  - ("Bernhard Lichtenberg", "was", "Roman Catholic Priest")
  - ("Bernhard Lichtenberg", "beatified by", "Catholic Church")
  - ("Bernhard Lichtenberg", "died on", "5 November 1943")
  - ("Catholic Church", "beatified", "Bernhard Lichtenberg")
  - ("Bernhard Lichtenberg", "was", "Theologian")
  - "All above subjects and objects appear in supporting passages"
- Filtered Triple: Empty

Example 2:
- Query: "Who is the grandmother of Philippe, Duke of Orléans?"
- Answer: Marie de' Medici
- Supporting Passages (Title): 1. Philippe I, Duke of Orléans 2. Leonora Dori
- Retrieved Passages (Title): 1. Philippe I, Duke of Orléans 2. Louise Élisabeth d'Orléans 3. Philip III of Spain 4. Anna of Lorraine 5. Louis Philippe I (Recall@5 is 0.5)
- Query to Triple (Top-5):
  - ("Bank of America", "purchased", "Fleetboston Financial")
  - ("Fleetboston Financial", "was acquired by", "Bank of America")
  - ("Bank of America", "acquired", "Fleetboston Financial")
  - ("Bank of America", "announced purchase of", "Fleetboston Financial")
  - ("Bank of America", "merged with", "Fleetboston Financial")
  - "All above subjects and objects appear in supporting passages"
- Filtered Triple:
  - ("Bank of America", "purchased", "Fleetboston Financial")
  - ("Fleetboston Financial", "was acquired by", "Bank of America")
  - "All above subjects and objects appear in supporting passages"

## Computational cost (Table 12)
**Covers:** Table 12 on MuSiQue corpus (11,656 passages); each metric includes percentage relative to HippoRAG 2 (100%)

|  | NV-Embed-v2 | RAPTOR | LightRAG | GraphRAG | HippoRAG | HippoRAG 2 |
|---|---|---|---|---|---|---|
| Input Tokens | – | 1.7M (18.5%) | 68.5M (744.6%) | 115.5M (1255.4%) | 9.2M (100.0%) | 9.2M (100.0%) |
| Output Tokens | – | 0.2M (6.7%) | 18.3M (610.0%) | 36.1M (1203.3%) | 3.0M (100.0%) | 3.0M (100.0%) |
| Indexing Time (min) | 12.1 (12.3%) | 100.5 (101.0%) | 235.0 (236.2%) | 277.0 (278.4%) | 57.5 (57.7%) | 99.5 (100.0%) |
| QA Time/Query (sec) | 0.3 (25.0%) | 0.6 (50.0%) | 13.3 (1008.3%) | 10.7 (891.7%) | 0.9 (75.0%) | 1.2 (100.0%) |
| QA GPU Memory (GB) | 1.7 (17.2%) | 1.4 (14.1%) | 4.5 (45.5%) | 3.7 (37.4%) | 6.0 (60.6%) | 9.9 (100.0%) |

## Hyperparameters (Table 13)
**Covers:** Hyperparameters tuned on 100 examples from MuSiQue's training data

| Hyperparameter | Value |
|---|---|
| Synonym Threshold | 0.8 |
| Damping Factor of PPR | 0.5 |
| Temperature | 0.0 |

> "Hyperparameters We perform hyperparameter tuning on 100 examples from MuSiQue's training data."
