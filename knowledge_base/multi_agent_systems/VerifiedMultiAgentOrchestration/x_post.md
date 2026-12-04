> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Verified Multi-Agent Orchestration: A Plan-Execute-Verify-Replan Framework for Complex Query Resolution — X post

## Post
Interesting read on agents from AWS + HSBC teams, suggesting verify-replan beats solo on hard queries.
DAG, parallel runs, verifier replans gaps.
Take: define done, enforce it.
4.2 vs 3.1 complete, 850K vs 100K tokens. n=25, same judge.
Pay 8.5x for that?
https://arxiv.org/abs/2603.11445

## Long version
Interesting read on agents from AWS + HSBC teams, suggesting verify-replan beats solo on hard queries.
DAG, parallel runs, verifier checks coverage and replans gaps.
Take: define done, enforce it. Trial the verifier, not the full stack.
Gains cluster on open-ended synthesis work.
4.2 vs 3.1 completeness and 4.1 vs 2.6 source quality (1-5), but 850K vs 100K tokens and 900s vs 165s. Most replans are retries. n=25, same Claude family judge, no ablations.
Where would you gate this loop — only the hardest 10-20%?
https://arxiv.org/abs/2603.11445

## Reply
Zhang et al., AWS Generative AI Innovation Center + HSBC, 2026

## Media
none

## Why this angle
The source says verify-then-replan over a DAG lifts coverage on hard synthesis at high cost; the post carries it as "Take: define done, enforce it".
Chose the completeness 4.2 vs 3.1 with the 850K vs 100K cost in the same line because the verdict is trial-narrowly, and the n=25 same-family caveat decides how much to trust it.
Skipped DAG schema, MCP tooling and stop-condition details — good engineering, not the claim worth arguing about.
