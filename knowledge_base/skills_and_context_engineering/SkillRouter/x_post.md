> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# SkillRouter: Skill Routing for LLM Agents at Scale — X post

## Post

Interesting read on skill routing from the SkillRouter paper, a study on agent helpers: read full docs, not titles.
A 1.2B finder over 80K skills beats a 16B base, 74 vs 68 top-1, 5.8x faster.
Show the router the body. Only 75 queries - would you trust it?
https://arxiv.org/abs/2603.22455v5

## Long version

Interesting read on skill routing from the SkillRouter paper, a study on agent helpers: read full docs, not titles.
A tuned 1.2B pair over 80K skills beats a 16B base, 74 vs 68 top-1, 5.8x faster.
Hiding the body costs 37-44 points: 21-word descriptions over 700-word skill docs.
My take: show the router the full body, keep the agent lean - rewritten descriptions still trail by 5-12 points.
Caveat: only 75 core queries, and end-to-end agent wins are small (+1.8 points), so read the gap as direction.
Still, the dedup filter and listwise rerank are worth copying - how lean are your skill descriptions?

## Reply

SkillRouter paper, arXiv 2026 (2603.22455v5)

## Media

Figure 4, Recall@K candidate coverage with the K=20 operating point marked

## Why this angle

The source's core idea is that skill routers must read full skill bodies, not just names and descriptions - carried by the post's line "Show the router the body." This take was chosen because the body-gap diagnosis (37-44 point drop, surviving Oracle-description controls) is the best-supported claim, and the compact-beats-big evidence (74 vs 68 top-1, 5.8x faster) makes it concrete; the 75-query caveat is in the post because each query is worth ~1.3 points, so the headline gap is about five queries.
