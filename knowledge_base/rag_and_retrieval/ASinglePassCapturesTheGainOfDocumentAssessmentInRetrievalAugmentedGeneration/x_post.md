> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]] | [[intermediate|Intermediate]] | [[expert|Expert]]

# A Single Pass Captures the Gain of Document Assessment in Retrieval-Augmented Generation — X post

## Post

Interesting read on RAG, Q&A over docs, from Lee et al., Korean team, suggesting one scoring pass is enough.
One 0-5 score, keep top few.
Make extra passes prove they change answers.
+7.6 at 3 docs, +1.3 at 10 on CONFLICTS.
Did re-judging ever pay for you?
https://arxiv.org/abs/2611.37839

## Long version

Interesting read on RAG, Q&A over docs, from Lee et al., Korean team, suggesting one scoring pass is enough.

One 0-5 score per doc, keep top few. Repeats and extra checker roles cost 2-3x calls, with no reliable gain.

Make extra passes prove they change answers.

Mistral-7B on conflicting-evidence QA (CONFLICTS): 56.1% unfiltered vs 63.7% one pass at 3 docs (+7.6), only +1.3 at 10 docs where almost all pools fit. Selection under tight context, not ordering, is the gain.

Caveat: per-model gaps often miss significance; pooled over 5 models it holds. Short answers, fixed pools only.

So when did re-judging ever pay for you?
https://arxiv.org/abs/2611.37839

## Reply

Lee et al., Korean universities, 2026 — arXiv:2611.37839

## Media

none

## Why this angle

The source's core idea in one sentence: with retriever and generator fixed, one greedy 0-5 relevance pass per document captures almost all the assessment gain, and 2-3x-cost repeats, roles and voting add nothing reliable — carried by the post's line "Make extra passes prove they change answers."
The take was chosen because the expert verdict backs single-pass as the cheap default plus an evaluation discipline (NF-controlled, paired, tight budgets first), not a capability jump; the evidence uses Mistral-7B CONFLICTS +7.6 at k=3 vs +1.3 at k=10 because it shows the mechanism (selection under tight context) in one paired comparison instead of a scoreboard, and the caveat (thin per-model cells, short-answer fixed pools) is kept to the long version since the short post has no room.
