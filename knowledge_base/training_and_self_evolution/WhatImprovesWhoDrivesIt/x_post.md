> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]] | [[intermediate|Intermediate]] | [[expert|Expert]]

# What Improves, Who Drives It: A Roadmap Towards Reliable Recursive Self-Improvement — X post

## Post

Interesting read on self-improvers from Jilin-led survey team: split target from feedback.
Weights, tools, env, improver; tests, AI judges.
Stronger agent is no proof of stronger improver.
MetaRSI test 7.2 vs 4.9 with meta-update.
Require matched budgets?
https://arxiv.org/pdf/2611.37168

## Long version

Interesting read on self-improving AI from a Jilin University-led survey team: split what changes from what feedback guides it.
An agent is model, tools and memory plus environment; each loop picks one persistent target, gathers task feedback, and an improver applies the changes.
Feedback runs human labels, executable tests, AI judges, then critics that themselves evolve.
My take: a stronger agent is no proof of a stronger improver — trial it, retain more, auto-accept less.
MetaRSI-v1 benchmark gains 7.2 vs 4.9 points with meta-update, 26.2 vs 20.7 over five terms with fading marginals; AIDE2 study ties 0.780 vs 0.782.
So demand common starts, held-out continuation tasks, matched budgets, reported build cost.
Should matched-budget continuations be required for every self-evolving claim?
https://arxiv.org/pdf/2611.37168

## Reply

Liu et al., Jilin University and partners, 2026 survey.

## Media

Figure 1, the two-axis map of What Improves vs Who Drives Improve with methods like Reflexion, DPO, Voyager and Promptbreeder.

## Why this angle

The source's core idea is that reliable self-improvement needs separate tracking of what changes and what feedback guides it, carried by the post's line "split target from feedback".
Chose the stronger-agent vs stronger-improver take with the MetaRSI win plus AIDE2 tie because it is the verdict's bar-raiser and the only controlled improver comparison, over the long method catalog which does not fit a post.
