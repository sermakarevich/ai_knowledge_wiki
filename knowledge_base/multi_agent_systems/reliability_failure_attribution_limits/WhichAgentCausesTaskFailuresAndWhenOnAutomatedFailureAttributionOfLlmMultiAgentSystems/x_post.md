> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Which Agent Causes Task Failures and When? On Automated Failure Attribution of LLM Multi-Agent Systems — X post

## Post
Interesting read on debugging agent teams from Zhang et al. at Penn State, who study AI agents, saying blame is one agent plus one step.
Full log finds who at 53.5%, stepwise finds when at 14.2%. My take: triage yes, pinpoint no.
Trust auto-blame?
https://arxiv.org/abs/2505.00212

## Long version
Interesting read on debugging agent teams from Zhang et al. at Penn State, who study AI agents, saying blame is one agent plus one step.
They built Who&When, logs from 127 teams with 184 blamed failures, testing 3 judges.
Full log finds who at 53.5%, stepwise finds when at 14.2%.
Forcing reasons in the prompt helped more than swapping in o1 or R1. My take: triage yes, pinpoint no - use counts of worst offenders, not single-step blame. Labels themselves were 15-30% uncertain after 23-31 hours each.
How do you debug your agent team today?
https://arxiv.org/abs/2505.00212

## Reply
Zhang, Yin et al., Penn State, ICML 2025.

## Media
Figure 4, agent- and step-level accuracy across failure-log Length Levels 1-5, showing collapse toward zero on long logs.

## Why this angle
The source's core idea is automated blame as one agent plus one decisive step, carried by the post's line "saying blame is one agent plus one step". The take (triage yes, pinpoint no) was chosen over hybrid-cost or tolerance details because the verdict and the 53.5% vs 14.2% gap directly support it, and the annotation-cost caveat (23-31 hours, 15-30% uncertain) is what stops exact-step blame being production-ready.
