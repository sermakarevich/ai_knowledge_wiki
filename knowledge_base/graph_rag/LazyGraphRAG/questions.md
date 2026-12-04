---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: LazyGraphRAG: Setting a new standard for quality and cost - Microsoft ResearchYour Privacy Choices Opt-Out IconYour Privacy Choices Opt-Out Icon

### Q1. What is the difference between local queries and global queries, and which method excels at each before LazyGraphRAG?

> [!tip]- Answer
> Local queries ask who/what/when/where about specific text regions and are the strength of vector RAG, which ranks chunks by query similarity. Global queries address the entire dataset, such as main themes or implications for X, and are the strength of GraphRAG global search, which uses community structure for breadth. See [[wiki/01-microsoft-research-blog|LazyGraphRAG: Setting a new standard for quality and cost]].

### Q2. How does LazyGraphRAG build its index differently from full GraphRAG, and what is the stated indexing-cost result?

> [!tip]- Answer
> Full GraphRAG uses an LLM to extract and describe entities and relationships, summarize every entity and relationship, and then summarize each community, while LazyGraphRAG uses NLP noun-phrase extraction for concepts and co-occurrences plus graph statistics for hierarchy with no LLM summarization. Its stated indexing cost is therefore identical to vector RAG and 0.1% of full GraphRAG. See [[wiki/01-microsoft-research-blog|LazyGraphRAG: Setting a new standard for quality and cost]].

### Q3. How does LazyGraphRAG answer a query by combining best-first search, breadth-first search, and iterative deepening under a relevance test budget?

> [!tip]- Answer
> It first uses an LLM to expand the query into 3–5 subqueries refined with matching concepts, then for each subquery ranks chunks by similarity and communities by top-k chunks (best first) while an LLM sentence-level assessor rates untested chunks in community rank order (breadth first). It recurses into relevant sub-communities after z successive communities yield zero relevant chunks and stops when no relevant communities remain or the relevance test budget per subquery is reached. See [[wiki/01-microsoft-research-blog|LazyGraphRAG: Setting a new standard for quality and cost]].

### Q4. What dataset, queries, metrics, and test conditions were used to evaluate LazyGraphRAG?

> [!tip]- Answer
> The evaluation used 5,590 licensed AP news articles with 100 synthetic queries (50 local, 50 global), scored by head-to-head LLM comparison on comprehensiveness, diversity, and empowerment. LazyGraphRAG was tested at Z100_Lite, Z500, and Z1500 relevance test budgets against eight rivals: C1, C2, C3_Dynamic, LS, DRIFT, SS_8K, SS_64K, and RAPTOR. See [[wiki/01-microsoft-research-blog|LazyGraphRAG: Setting a new standard for quality and cost]].

### Q5. What answer-quality results were reported for LazyGraphRAG at budgets 100, 500, and 1500?

> [!tip]- Answer
> At budget 100 with a low-cost LLM (same cost as SS_8K), LazyGraphRAG significantly outperformed all conditions on local and global queries except GraphRAG global search on global queries, matching it at more than 700 times lower query cost. At budget 500 (4% of C2 query cost) it significantly outperformed all conditions including C2 global search on both query types, and win rates kept rising at budget 1500, showing cost-quality scalability. See [[wiki/01-microsoft-research-blog|LazyGraphRAG: Setting a new standard for quality and cost]].

### Q6. What does the wiki page titled Costs: Premiums, Deductibles, and Out-of-Pocket Maximums actually contain, and what is its only LazyGraphRAG passage?

> [!tip]- Answer
> The page contains mismatched health-insurance text about metal tiers, HDHP thresholds, premiums, provider networks, formularies, and November 2023–January 2024 open-enrollment dates, with no LazyGraphRAG cost facts. Its only LazyGraphRAG content is the trailing Looking forward passage claiming one flexible mechanism beats specialized mechanisms across the local-global spectrum without up-front LLM summarization, plus three reasons not all RAG should be lazy. See [[wiki/02-costs-premiums-deductibles-and-out-of-pocket-max|Costs: Premiums, Deductibles, and Out-of-Pocket Maximums]].

### Q7. For a team running one-off exploratory queries over fast-changing streaming data versus a team that circulates curated GraphRAG community reports, which approach would you recommend in each case and why?

> [!tip]- Answer
> Recommend LazyGraphRAG for the streaming exploratory team because its almost-free indexing needs no up-front summarization and its relevance test budget smoothly trades query cost for quality, ideal for one-off queries and benchmarking. Recommend retaining or hybridizing full GraphRAG for the reports team because the built index has standalone reading and sharing value, and a GraphRAG index combined with lazy-like search or a purpose-built lazy-supporting index is expected to beat LazyGraphRAG alone. See [[wiki/02-costs-premiums-deductibles-and-out-of-pocket-max|Costs: Premiums, Deductibles, and Out-of-Pocket Maximums]].
