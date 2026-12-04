[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# LazyGraphRAG: Setting a new standard for quality and cost
**In one sentence:** LazyGraphRAG replaces GraphRAG's up-front LLM summarization with a cheap NLP concept graph plus deferred LLM use at query time, matching or beating GraphRAG, DRIFT, RAPTOR, and vector RAG on local and global queries at a fraction of indexing and query cost.
## Key points
- LazyGraphRAG requires no prior summarization of source data, avoiding the up-front indexing costs of full GraphRAG; its indexing costs are identical to vector RAG and 0.1% of full GraphRAG costs.
- GraphRAG's advantage over vector RAG is answering global queries over the whole dataset (e.g., main themes, implications for X), while vector RAG excels at local who/what/when/where queries found in specific text regions.
- LazyGraphRAG blends best-first search (vector RAG ranking chunks by query similarity) with breadth-first search (GraphRAG global search over community structure) in an iterative-deepening manner, scaled by a single main parameter: the relevance test budget.
- For comparable query cost to vector RAG, LazyGraphRAG outperforms all competing methods on local queries, including long-context vector RAG, GraphRAG DRIFT search, and GraphRAG local search.
- The same LazyGraphRAG configuration shows comparable answer quality to GraphRAG Global Search on global queries at more than 700 times lower query cost.
- For 4% of the query cost of GraphRAG global search (relevance test budget 500), LazyGraphRAG significantly outperforms all competing methods on both local and global query types, including GraphRAG global search at C2 level.
- Evaluation used 5,590 AP news articles with 100 synthetic queries (50 local, 50 global), scored on comprehensiveness, diversity, and empowerment via head-to-head LLM comparison; Z100_Lite matches SS_8K cost, Z500 uses 4% of C2 query cost, and win rates keep rising at Z1500.
---
## Affordable GraphRAG for every use case
**Covers:** Blog header through cost-quality spectrum claims (chunk lines 1–59)

The GraphRAG project "aims to expand the class of questions that AI systems can answer over private datasets by leveraging the implicit relationships within unstructured text."

> "A key advantage of GraphRAG over conventional vector RAG (or "semantic search") is its ability to answer global queries that address the entire dataset, such as "what are the main themes in the data?", or "what are the most important implications for X?"."

> "In this blog post, we introduce a radically different approach to graph-enabled RAG that requires no prior summarization of the source data, avoiding the up-front indexing costs that may be prohibitive for some users and use cases. We call this approach "LazyGraphRAG"."

Cost-quality claims stated verbatim in structure:
- "LazyGraphRAG data indexing costs are identical to vector RAG and 0.1% of the costs of full GraphRAG."
- Local queries at vector-RAG-comparable query cost: "LazyGraphRAG outperforms all competing methods on local queries, including long-context vector RAG and GraphRAG DRIFT search ... as well as GraphRAG local search."
- Global queries: "comparable answer quality to GraphRAG Global Search for global queries, but more than 700 times lower query cost."
- At higher budget: "For 4% of the query cost of GraphRAG global search, LazyGraphRAG significantly outperforms all competing methods on both local and global query types, including GraphRAG global search at the C2 level (the third level of the community hierarchy recommended for most applications)."

Context note from chunk: Editor's note dated June 6, 2025 states LazyGraphRAG was integrated into Microsoft Discovery and into Azure Local services as part of a public preview.

## Blending vector RAG and Graph RAG with deferred LLM use
**Covers:** Mechanism section and GraphRAG vs LazyGraphRAG comparison table (chunk lines 61–100)

Core framing:
- "Vector RAG is a form of best-first search that uses the similarity with the query to select the best-matching source text chunks. However, it has no sense of the breadth of the dataset to consider for global queries."
- "GraphRAG global search is a form of breadth-first search that uses the community structure of source text entities to ensure that queries are answered considering the full breadth of the dataset. However, it has no sense of the best communities to consider for local queries."
- "LazyGraphRAG combines best-first and breadth-first search dynamics in an iterative deepening manner (Table 1). Compared to the global search mechanism of full GraphRAG, this approach is "lazy" in ways that defer LLM use and dramatically increase the efficiency of answer generation."

| Stage | GraphRAG | LazyGraphRAG |
|---|---|---|
| Build index | Uses an LLM to extract and describe entities and relationships; uses an LLM to summarize all observations of each entity and relationship; uses graph statistics to optimize the entity graph and extract hierarchical community structure | Uses NLP noun phrase extraction to extract concepts and co-occurrences; uses graph statistics to optimize the concept graph and extract hierarchical community structure |
| Summarize index | Uses an LLM to summarize entities and relationships in each community | None — defers all LLM use until query time |
| Refine query | None — original query used throughout | Uses an LLM to (a) identify relevant subqueries and recombine into a single expanded query, (b) refine subqueries with matching concepts from the concept graph |
| Match query | None — all queries answered using all community summaries (breadth first) | For each of q subqueries [3–5]: rank chunks by query similarity then rank communities by top-k chunks (best first); LLM sentence-level relevance assessor rates top-k untested chunks in community rank order (breadth first); recurses into relevant sub-communities after z successive communities yield zero relevant chunks (iterative deepening); terminates when no relevant communities remain or relevance test budget / q is reached |
| Map answers | Uses an LLM to answer original query over random batches of community summaries in parallel | For each of q subqueries [3–5]: builds subgraph of concepts from relevant chunks; groups related chunks by concept community assignments; uses LLM to extract subquery-relevant claims; ranks and filters claims to fit pre-defined context window |
| Reduce answers | Uses an LLM to answer original query using mapped answers | Uses an LLM to answer expanded query using extracted map claims |

## LazyGraphRAG answer quality is state-of-the-art
**Covers:** Evaluation setup, conditions Table 2, and win-rate results (chunk lines 105–165; example answer truncated in chunk)

Setup:
- Dataset: 5,590 AP news articles (used with license).
- Queries: 100 synthetic queries (50 local and 50 global), generated using a new method to be described in a future blog post.
- Metrics: Comprehensiveness, Diversity, Empowerment (LLM used to compare pairs of answers head-to-head on each metric).
- Conditions: LazyGraphRAG at three relevance test budgets plus eight competing conditions from GraphRAG and literature.

| Condition | Description |
|---|---|
| Z100_Lite | LazyGraphRAG, relevance test budget 100, low-cost LLM at all steps |
| Z500 | LazyGraphRAG, relevance test budget 500, low-cost LLM for relevance tests + more advanced (higher cost) LLM for query refinement and map/reduce |
| Z1500 | LazyGraphRAG, relevance test budget 1500, low-cost LLM for relevance tests + more advanced LLM for refinement and map/reduce |
| C1 | GraphRAG Global Search at community level 1 |
| C2 | GraphRAG Global Search at community level 2 |
| C3_Dynamic | GraphRAG Global Search at community level 3 using dynamic community selection |
| LS | GraphRAG Local Search |
| DRIFT | GraphRAG DRIFT Search |
| SS_8K | Semantic search / vector RAG retrieving 8k tokens |
| SS_64K | Semantic search / vector RAG retrieving 64k tokens (long-context test) |
| RAPTOR | Hierarchical clustering-based RAG approach sharing some features with LazyGraphRAG |

Results as stated in chunk:
- At budget 100 with low-cost LLM (same cost as SS_8K), LazyGraphRAG "significantly outperforms all conditions on local and global queries, except for GraphRAG global search conditions for global queries."
- At budget 500 with more advanced LLM (4% of query cost of C2), LazyGraphRAG "significantly outperforms all conditions on both local and global queries."
- Win rates continue to increase at budget 1,500, "demonstrating its scalability in terms of cost vs. quality."

Note: the chunk ends mid-example (Table 3 health-insurance query comparing Vector RAG 64K vs LazyGraphRAG, cut off at "Coverage and Networks" paragraph); no further results text is present in this chunk.
