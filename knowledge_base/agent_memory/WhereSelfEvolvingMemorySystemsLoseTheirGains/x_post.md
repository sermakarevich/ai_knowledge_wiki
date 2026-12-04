> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]] | [[intermediate|Intermediate]] | [[expert|Expert]]

# Where Self-Evolving Memory Systems Lose Their Gains: Failure Modes of the Evolution Loop — X post

## Post

Interesting read on self-improving memory from Fang et al., LLM agent researchers: loops stall by mistaking noise for progress. 50-96% of gains sit inside re-eval noise. Accept on repairs minus regressions, not the average. Do you track regressions?
https://arxiv.org/abs/2611.39847

## Long version

Interesting read on improving memory from Fang et al., LLM agent researchers: loops stall by mistaking noise for progress. 50-96% of gains sit inside re-eval noise, so accept on repairs minus regressions, not the average. The fix buys steadiness more than size. Cheap to retrofit.

Agents that rewrite their own memory to answer past conversations climb fast, then flatline. Re-running an unchanged version flips about 3% of answers in F1-scored loops and about 10% in judge-scored ones, enough to fake most small gains. Targeted fixes repair more but break other questions at the same rate, and late rounds break as many questions as they repair in 16 of 18 setups. Keeping only recurring failures and accepting on stable repairs minus regressions lifted dev accuracy 86.7 to 92.3 and cut the held-out spread to 0.29 from 2.00. Honest caveat: held-out gains stayed about 3-4 points either way. Do you gate your tuning loops on regressions per question?
https://arxiv.org/abs/2611.39847

## Reply

Fang et al., arXiv Dec 2026

## Media

none

## Why this angle

The source's core idea is that self-evolution stalls on measurement and retention failures, carried by the post's line "loops stall by mistaking noise for progress". I chose the 50-96%-within-noise finding because the expert review calls evaluation instability the strongest leg of the paper, and the repairs-minus-regressions take because paired acceptance is the cheapest fix to adopt. I left stage-alignment detail out of the short post for length and kept the 16-of-18 retention stat and the honest held-out caveat for the long version.
