> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Representation Affects Retrieval: A Case Study of Skill Discovery and Routing in a Multimodal Agent Harness — X post

## Post

Interesting read on agent skills from the Tinycloud team (video agent builders): halfway listings misroute more than all or nothing.
1 of 6 tasks misrouted; full listing fixed it.
One-liners are search indices. n=6, so check yours. Autoload them all?
https://arxiv.org/abs/2608.20389v1

## Long version

Interesting read on agent skills from the Tinycloud team (video agent builders): halfway listings misroute more than all or nothing.
They kept 7 tool-skills in full with 5 workflow-skills as one-liners, and 1 of 6 tasks (ad analysis) still matched the wrong fully-described tool.
Showing all 13 skills fixed it, while hiding everything cost about 1.8x the time.
My take: one-line listings are search indices, not docs - write each to stand apart from its neighbors. n=6 on one model, so a failure mode to recheck, not a benchmark win.
I will run the same 3-regime check on my own skills. Would you autoload them all under 50 skills?
https://arxiv.org/abs/2608.20389v1

## Reply

Tinycloud team case study, 2026 (skills at tinycloud.sh).

## Media

Table 3 - the 18-cell selection ablation (6 tasks x 3 exposure regimes).

## Why this angle

The source's core idea is that how a skill is represented in the prompt matters as much as which skills exist, carried by the post's line "halfway listings misroute more than all or nothing".
The take (one-liners are search indices, write them to discriminate) and the evidence (1 of 6 misrouted, fixed by full listing, n=6 caveat) were chosen over token-budget numbers and the cost tail because the routing failure is the reusable lesson and the small-n caution decides how much weight a reader should give it.
