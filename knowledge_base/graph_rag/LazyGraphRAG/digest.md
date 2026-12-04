> [[index|Wiki]] | [[summary|Summary]]
# LazyGraphRAG: Setting a new standard for quality and cost - Microsoft ResearchYour Privacy Choices Opt-Out IconYour Privacy Choices Opt-Out Icon — Digest

## 1. [[wiki/01-microsoft-research-blog|LazyGraphRAG: Setting a new standard for quality and cost]]
**In one sentence:** LazyGraphRAG replaces GraphRAG's up-front LLM summarization with a cheap NLP concept graph plus deferred LLM use at query time, matching or beating GraphRAG, DRIFT, RAPTOR, and vector RAG on local and global queries at a fraction of indexing and query cost.
## Key points
- LazyGraphRAG requires no prior summarization of source data, avoiding the up-front indexing costs of full GraphRAG; its indexing costs are identical to vector RAG and 0.1% of full GraphRAG costs.
- GraphRAG's advantage over vector RAG is answering global queries over the whole dataset (e.g., main themes, implications for X), while vector RAG excels at local who/what/when/where queries found in specific text regions.
- LazyGraphRAG blends best-first search (vector RAG ranking chunks by query similarity) with breadth-first search (GraphRAG global search over community structure) in an iterative-deepening manner, scaled by a single main parameter: the relevance test budget.
- For comparable query cost to vector RAG, LazyGraphRAG outperforms all competing methods on local queries, including long-context vector RAG, GraphRAG DRIFT search, and GraphRAG local search.
- The same LazyGraphRAG configuration shows comparable answer quality to GraphRAG Global Search on global queries at more than 700 times lower query cost.
- For 4% of the query cost of GraphRAG global search (relevance test budget 500), LazyGraphRAG significantly outperforms all competing methods on both local and global query types, including GraphRAG global search at C2 level.
- Evaluation used 5,590 AP news articles with 100 synthetic queries (50 local, 50 global), scored on comprehensiveness, diversity, and empowerment via head-to-head LLM comparison; Z100_Lite matches SS_8K cost, Z500 uses 4% of C2 query cost, and win rates keep rising at Z1500.

## 2. [[wiki/02-costs-premiums-deductibles-and-out-of-pocket-max|Costs: Premiums, Deductibles, and Out-of-Pocket Maximums]]
**In one sentence:** This chunk does not contain LazyGraphRAG cost/quality content — it is garbled/mismatched health-insurance text about premiums, deductibles, out-of-pocket maximums, plan types, enrollment dates, and assistance, plus a short trailing LazyGraphRAG "Looking forward" passage.
## Key points
- Marketplace metal tiers trade premiums against out-of-pocket costs: bronze plans generally have lower premiums but higher out-of-pocket costs, while platinum plans have higher premiums but lower out-of-pocket costs.
- Low-cost marketplace plans often carry high deductibles requiring patients to pay thousands of dollars before most coverage starts, with annual out-of-pocket maximums that can exceed $9,000 for individuals and $18,000 for families.
- High-Deductible Health Plans (HDHPs) are defined as deductibles of at least $1,600 individual / $3,200 family, with out-of-pocket maximums of no more than $8,050 individual / $16,100 family, usually with lower premiums and sometimes employer HSA contributions.
- Premiums rose notably by 7% for both family and single plans in 2023, partly due to inflation.
- Incomes below 250% of the federal poverty level may qualify for cost-sharing reductions if enrolled in a silver plan, lowering deductibles and out-of-pocket maximums; lower incomes may also qualify for income-based premium tax credits requiring accurate income estimation.
- EPOs/HMOs restrict care to a network and require a primary-care doctor to direct care, are cheaper but lack out-of-network flexibility, while PPOs allow out-of-network services at higher cost.
- Open enrollment dates stated are: marketplace plans November 1, 2023 through mid-December in most states ending January 16, 2024, and Medicare October 15, 2023 to December 7, 2023, with special enrollment (e.g., Medicaid removal through July 2024 cited).

## The argument in five moves
1. GraphRAG expands answerable questions to global queries over whole datasets but pays prohibitive up-front LLM indexing costs, while vector RAG indexes cheaply and excels at local queries but lacks dataset breadth.
2. LazyGraphRAG replaces up-front LLM extraction/summarization with cheap NLP noun-phrase concept graph plus hierarchy, deferring all LLM use until query time via query refinement, best-first chunk ranking crossed with breadth-first community traversal, iterative deepening, and a relevance test budget.
3. At vector-RAG-comparable query cost LazyGraphRAG beats all rivals on local queries and matches GraphRAG Global Search on global queries at 700x lower query cost; at 4% of C2 query cost it significantly beats all methods on both query types, with quality still rising with budget.
4. The results rest on 5,590 AP articles and 100 synthetic local/global queries scored head-to-head by LLM on comprehensiveness, diversity, and empowerment across Z100_Lite/Z500/Z1500 versus C1/C2/C3_Dynamic/LS/DRIFT/SS_8K/SS_64K/RAPTOR.
5. A mismatched health-insurance chunk interrupts the source with premiums/deductibles/out-of-pocket maximums, plan types, and enrollment dates carrying no LazyGraphRAG content.
6. The source closes by claiming a single flexible mechanism can beat specialized mechanisms across the local-global spectrum without up-front summarization, ideal for one-off/exploratory/streaming and for benchmarking, while denying all RAG should be lazy because GraphRAG indexes have report value, hybrid GraphRAG index plus lazy search should do better, and a purpose-built lazy-supporting index should do best.
