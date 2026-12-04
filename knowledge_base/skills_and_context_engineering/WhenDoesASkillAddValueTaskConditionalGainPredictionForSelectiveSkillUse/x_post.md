> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# When Does a Skill Add Value? Task-Conditional Gain Prediction for Selective Skill Use — X post

## Post

Interesting read on AI skills from Xu et al., Peking team: predict if skill helps before running.
SKILL DELTA checks 6 similar tasks with/without it, runs it only if positive.
Cost play: +4.3% vs random, still 63.1% vs 64.0% always-on.
Gate pricey skills?
https://arxiv.org/abs/2609.32274v1

## Long version

Interesting read on AI skills from Xu et al., Peking team: predict if skill helps before running.
SKILL DELTA checks 6 similar tasks with/without it, runs it only if positive.
Cost play: +4.3% vs random, still 63.1% vs 64.0% always-on.
Win is group-level picks, not single tasks.
Paired with/without history beats skill-only scores in 12 of 15 setups, and saves 20.8% tokens vs always-on. Plain word overlap beats embeddings on code tasks (0.582 vs 0.527), so representations need work. Savings skip bank build cost.
Which pricey skills would you gate first?
https://arxiv.org/abs/2609.32274v1

## Reply

Xu et al., Peking University team, arXiv Sep 2026

## Media

Figure 3 success–token trade-off sweeps with default (eta=0) stars and best-found triangles

## Why this angle

Core idea: skill value is incremental gain predicted pre-execution from paired with/without history, carried by the post line "predict if skill helps before running".
Chose the cost-play take over a quality-win because Always-on still leads on success (63.1% vs 64.0%) and the +4.3% edge is mostly between-group allocation (3.72%) not within-group (0.61%); paired evidence (12/15) plus the Always-on comparison keeps the claim honest in one line.
