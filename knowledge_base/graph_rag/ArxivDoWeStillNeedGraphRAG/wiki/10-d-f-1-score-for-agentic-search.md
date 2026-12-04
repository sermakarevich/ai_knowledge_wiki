[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# D F-1 Score for Agentic Search
**In one sentence:** Table 7 F-1 results show both agentic systems narrow the GraphRAG versus dense RAG performance gap in multi-hop QA while dense RAG remains a competitive retrieval backend in general QA.
## Key points
- The chunk reports the F-1 score of different agentic systems in Section D, with Table 7 as the evidence.
- Verbatim claim: "As Table 7 indicates, both agentic systems can narrow the performance gap between GraphRAG and dense RAG in multi-hop QA settings."
- Verbatim claim: "For general QA settings, dense-RAG is still a competitive retrieve backend."
- Single-shot Qwen-2.5-7B-Dense scores 39.3 (NQ), 61.12 (TriviaQA), 20.12 (HotpotQA), 29.08 (Musique), while Qwen-2.5-7B-GraphRAG scores 27.92 (↓ 11.38), 49.25 (↓ 11.87), 33.72 (↑ 13.60), 41.13 (↑ 12.05).
- Search-o1-7B-Dense scores 36.53, 59.73, 39.08, 17.46, while Search-o1-7B-GraphRAG scores 36.62 (↑ 0.09), 58.18 (↓ 1.55), 41.57 (↑ 2.49), 37.01 (↑ 19.55).
- GraphSearch-7B-Dense scores 8.70, 13.12, 6.02, 2.36, while GraphSearch-7B-GraphRAG scores 4.61 (↓ 4.09), 14.18 (↑ 1.06), 5.48 (↓ 0.54), 4.21 (↑ 1.85).
- RL-based Search-R1-7B scores 47.26, 59.21, 37.13, 16.02, while Graph-R1-7B scores 44.21 (↓ 3.05), 62.10 (↑ 2.89), 43.25 (↑ 5.12), 35.12 (↑ 19.10).
- The same chunk fragment also carries the headers and tables for Section E Efficiency of GraphRAGs (Table 8 construction/inference cost), Section F Case Study (Table 9 Laleli Mosque vs Esma Sultan Mansion, golden answer "No"), and Section G Templates (G.1–G.4 Search-o1 / Reason-in-Documents / Open-Domain QA / Additional Notes, plus Search-R1 and Graph-R1 instructions).
---
## D F-1 Score for Agentic Search Systems
**Covers:** Section D body plus Table 7

"In this section, we report the F-1 score of different agentic systems."

"As Table 7 indicates, both agentic systems can narrow the performance gap between GraphRAG and dense RAG in multi-hop QA settings. For general QA settings, dense-RAG is still a competitive retrieve backend."

Table 7: Overall F-1 of different systems:

| System | Methods | NQ (General QA) | TriviaQA (General QA) | HotpotQA (Multi-Hop QA) | Musique (Multi-Hop QA) |
|---|---|---:|---:|---:|---:|
| Single-shot | Qwen-2.5-7B-Dense | 39.3 | 61.12 | 20.12 | 29.08 |
| Single-shot | Qwen-2.5-7B-GraphRAG | 27.92 (↓ 11.38) | 49.25 (↓ 11.87) | 33.72 (↑ 13.60) | 41.13 (↑ 12.05) |
| Training-free | Search-o1-7B-Dense | 36.53 | 59.73 | 39.08 | 17.46 |
| Training-free | Search-o1-7B-GraphRAG | 36.62 (↑ 0.09) | 58.18 (↓ 1.55) | 41.57 (↑ 2.49) | 37.01 (↑ 19.55) |
| Training-free | GraphSearch-7B-Dense | 8.70 | 13.12 | 6.02 | 2.36 |
| Training-free | GraphSearch-7B-GraphRAG | 4.61 (↓ 4.09) | 14.18 (↑ 1.06) | 5.48 (↓ 0.54) | 4.21 (↑ 1.85) |
| RL-based | Search-R1-7B | 47.26 | 59.21 | 37.13 | 16.02 |
| RL-based | Graph-R1-7B | 44.21 (↓ 3.05) | 62.10 (↑ 2.89) | 43.25 (↑ 5.12) | 35.12 (↑ 19.10) |

## E Efficiency of GraphRAGs
**Covers:** Section E header plus Table 8

"We report the knowledge construction cost and offline inference time of different graph-based retriever."

Table 8: "Comparison on cost of GraphRAGs of NQ. TM indicates construction time per 1M token; CM is the cost per 1M token, RT is the average retrieval time and CT is the average context length."

| Method | TM | CM | RT/s | CT/token |
|---|---:|---:|---:|---:|
| HypergraphRAG | 1.37h | 3.93$ | 0.77 | 1680 |
| HippoRAG2 | 1.19h | 2.85$ | 1.00 | 3229 |
| LinearRAG | 0.68h | 0$ | 1.18 | 4600 |
| RAPTOR | 1.70h | 6.38$ | 8.4 | 814 |
| GraphRAG | 1.72h | 13.19$ | 1.16 | 22160 |

## F Case Study
**Covers:** Section F header plus Table 9

"In this section, we displays the difference between different GraphRAGs."

Table 9: "Case study of different agentic systems."

- Question: "Are the Laleli Mosque and Esma Sultan Mansion located in the same neighborhood?"
- Golden Answer: "No"
- Compared columns: qwen2.5-7B-Ins, Search-o1-Dense, Search-R1, Graph-R1-HippoRAG2
- The generation traces reason about Laleli Mosque in Laleli, Fatih, Istanbul and Esma Sultan Mansion in Ortakoy neighborhood, concluding they are not in the same neighborhood with answer "No".

## G Templates
**Covers:** Section G headers plus Search-o1 instruction fragment

- G Templates
- G.1 Instructions for Search-o1
- G.1.1 Instruction for Search-o1.
- G.1.2 Instruction for Reason-in-Documents.
- G.1.3 Instruction for Open-Domain QA Tasks.
- G.1.4 Additional Notes.
- G.3 Search-R1 Instruction
- G.4 Graph-R1 Instruction
- Verbatim instruction fragment: "You are a reasoning assistant with the ability to perform web searches to help you answer the user's question accurately."
- Verbatim tool rule: "To perform a search: write <|begin_search_query|> your query here <|end_search_query|>."
- Verbatim limit note: "You can repeat the search process multiple times if necessary. The maximum number of search attempts is limited to {MAX_SEARCH_LIMIT}."
- Verbatim reminder: "Use <|begin_search_query|> to request a web search and end with <|end_search_query|>." and "When done searching, continue your reasoning."

**Covers:** Section D F-1 Score for Agentic Search Systems with Table 7; Section E header with Table 8; Section F header with Table 9; Section G template headers with Search-o1 instruction fragment
