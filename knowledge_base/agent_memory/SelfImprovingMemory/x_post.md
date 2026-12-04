> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]] | [[intermediate|Intermediate]] | [[expert|Expert]]

# Self-Improving Memory: Meta-Optimization and Harness Distillation for Continual Learning Agents | RAM @ Meta AI — X post

## Post

Interesting read on agent memory from RAM @ Meta AI, Meta's agent lab: agents learn own memory notes then train into weights.
My take: search wins, weights keep a third.
56.0 vs 44.6 hand-written, 43.1 vs 37.6 in weights.
Worth it when 37 of 44 fail?
https://facebookresearch.github.io/RAM/blogs/self_improving_memory/

## Long version

Interesting read on agent memory from RAM @ Meta AI, Meta's agent lab: agents learn own memory notes then train into weights.
My take: search wins, weights keep a third.
56.0 vs 44.6 hand-written, 43.1 vs 37.6 in weights.
Worth it when 37 of 44 fail?

One model plays both roles. As meta-agent it rewrites save/load prompts from past failures and keeps winners on a holdout. As student it practices with tuned prompts, then fine-tunes to keep the habit under generic prompts.

The lesson I take: stop hunting one universal memory prompt. Per-task search wins big; indexed reuse (quickstart plus fix registry) beats monolithic notes 55.7 to 34.3 on the code stream. But weights keep a third, on the same 3 streams only, so general memory skill is unproven.

Would you pay that search bill, or keep hand-tuning prompts?
https://facebookresearch.github.io/RAM/blogs/self_improving_memory/

## Reply

RAM @ Meta AI blog post on self-improving memory

## Media

The Codebase before-and-after memory trace (monolithic notes at 34.3 vs indexed registry at 55.7), if the blog figures it; else none

## Why this angle

The source's core idea is that one model discovers its own memory prompts by search and then distills them into weights, carried by the post's opening line about agents learning "own memory notes then train into weights". The take (prompt search wins big, weights keep a third) was chosen over the raw scoreboard because it is the expert verdict's claim and it argues with the paper's framing. The evidence pairs the headline prompt win with the smaller distillation win plus the 37-of-44 failure rate, since that cost fact is what makes the closing question honest.
