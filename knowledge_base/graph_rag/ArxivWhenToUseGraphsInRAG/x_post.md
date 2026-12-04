> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# When to use Graphs in RAG: A Comprehensive Analysis for Graph Retrieval-Augmented Generation — X post

## Post
Interesting read on GraphRAG from Xiamen + HK PolyU team, suggesting plain search wins lookups, graphs win joining scattered clues.

4076 Qs, guidelines + novels: 53.4 vs 42.9 reasoning, 331k vs 879 tokens. I route by query.

When do you pay for graphs?
https://arxiv.org/abs/2506.05690

## Long version
Interesting read on GraphRAG from Xiamen + HK PolyU team, suggesting plain search wins lookups, graphs win joining scattered clues.

They built GraphRAG-Bench: 4,076 questions over NCCN medical guidelines and old Gutenberg novels, from fact lookups to faithful creative writing.

Plain reranked RAG matches graphs on facts (60.9 vs 60.1 on novels). Graphs pull ahead on reasoning (HippoRAG2 53.4 vs 42.9), summaries (~64 vs 51.3) and faithful generation (71.5 vs 49.2). Cost: MS-GraphRAG global pulls 331k prompt tokens vs 879 for plain RAG; compact HippoRAG2 stays near 1k.

My take: route by query. Plain RAG default, compact dense graphs only for deep synthesis. Light structure plus good retrieval beats a big graph.

Where would you still pay the graph cost?
https://arxiv.org/abs/2506.05690

## Reply
Xiang et al., Xiamen Univ + HK PolyU, ICLR 2026

## Media
Figure 1: naive RAG vs GraphRAG diagram with explicit multi-hop reasoning paths

## Why this angle
The source's core idea is plain RAG matches GraphRAG on simple fact lookup while graphs win reasoning, summarization and faithful generation, carried by the post's line "plain search wins lookups, graphs win joining scattered clues". I chose the router take ("route by query", light compact graphs over big ones) and the 53.4-vs-42.9 plus 331k-vs-879 evidence because critical_thinking.md makes those the actionable verdict and the sharpest gain-vs-cost contrast, skipping rotating variant wins and density correlations that lack ablations.
