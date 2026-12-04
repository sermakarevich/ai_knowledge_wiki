> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# An Empirical Study of Agent Skills' Downstream Utility — X post

## Post

Interesting read on agent skills from a SkillsBench study (87 tasks), suggesting topic match picks the wrong skill.
Rerank by steps covered, first picks gain 4.35-5.80 points.
My take: rerank relevance by coverage. 3 runs, in-sample.
Do you check coverage?
https://arxiv.org/abs/2610.08875v2

## Long version

Interesting read on agent skills from a SkillsBench study (87 tasks), suggesting topic match picks the wrong skill.

They retrieve 5 candidates per task by relevance, then rerank by which required steps each skill covers. Top relevance pick loses to a lower pick in 16 of 69 groups (23%), best pick is never M1. Coverage rerank lifts first-choice pass 4.35-5.80 points; on the weakest setup it turns a loss (14.49 vs 17.39 no-skill) into a gain (20.29).

My take: rerank relevance by coverage before expensive runs. Caveat: 3 runs per case and rerank is in-sample, needs independent replication.

How do you check coverage before adding a skill?
https://arxiv.org/abs/2610.08875v2

## Reply

An Empirical Study of Agent Skills' Downstream Utility (arXiv, 2026)

## Media

Table 3: Benchmark-Skill vs No-Skill pass rates across the nine configurations

## Why this angle

Core idea: topical relevance does not equal downstream utility, carried by "topic match picks the wrong skill".
Chose the coverage-rerank take (+4.35-5.80 points, loss-to-gain on the weakest setup) over fit-dependence sign flips and DAG organization because it is the cheapest actionable step with a direct number.
Left the 17 practices out because the critical thinking reads them as hypotheses needing controlled validation, not proven levers.
