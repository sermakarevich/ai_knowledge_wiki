> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# WildGraphBench: Benchmarking GraphRAG with Wild-Source Corpora — X post
## Post:
Interesting read on GraphRAG from Wang et al., USTC team, suggesting graphs win joins only.
WildGraphBench, 1197 Qs on wild pages: graph 47.6 vs 35.1 plain on joins, loses summaries.
Graphs for joins, plain search for breadth. When do you pay graph cost?
https://arxiv.org/abs/2602.02053
## Long version:
Interesting read on GraphRAG from Wang et al., USTC team, suggesting graphs win joins only.
WildGraphBench, a benchmark of 1,197 Qs on wild cited pages, tests lookup, joins and summaries.
It pairs Wikipedia statements with long raw cited pages (news, PDFs, reports) for real joins.
Microsoft GraphRAG, global graph aggregation, hits 47.6 on multi-fact vs 35.1 for NaiveRAG, plain search plus reader; NaiveRAG keeps summary recall 13.5 and F1 15.8 while all summaries score low.
My take: pay graph cost only for join-heavy work, default to plain search for lookup and breadth. Scores are LLM-judged and Wikipedia-only, so read as design hint, not leaderboard.
Where in your stack would you still pay graph cost?
https://arxiv.org/abs/2602.02053
## Reply:
WildGraphBench — Wang et al. (USTC / Metastone), Feb 2026
## Media:
Table 2 — overall QA accuracy and summary recall/precision/F1 by method (graph leads multi-fact, flat leads summaries)
## Why this angle:
Core idea: on messy multi-page evidence, graph aggregation wins joins while plain retrieval wins breadth; the post carries it as "Graphs for joins, plain search for breadth."
Chose the 47.6 vs 35.1 multi-fact gap because it is the strongest jointly-required evidence (Table 2) and skipped single-fact micro-gaps and hub-degree stats that don't change the build decision.
Caveat (LLM-judged, Wikipedia-only) is in the long version; the short keeps the better-evidenced relative split the critical thinking endorses.
