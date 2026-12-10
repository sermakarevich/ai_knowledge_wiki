> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# The Router Within: Eliciting Native Skill Routing from a Frozen LLM — X post
## Post
Interesting read on skills from Tsinghua lab (Chen et al): frozen agent knows its skill.
Gavel: glance ranks all, verdict checks few, nothing in context.
Read-out not search: better agent, better routing. 0.6B beats 32B menu.
Qwen-only, holds beyond Qwen?
https://arxiv.org/abs/2609.15982v2
## Long version
Interesting read on skills from Tsinghua lab (Chen et al): frozen agent knows its skill.
Gavel reads it with 2 maps (7.9M params on Qwen3-32B, a 32B agent model), no skills in context.
Glance ranks the full library, verdict rechecks the shortlist by task likelihood plus yes/no.
Read-out not search: better agent, better routing.
Evidence: +13.4 on SRA-Bench, a procedural skill benchmark, over 1.2B-16B pipelines; +8.6 to 21.9 mid-rollout on SkillTraj, 372 noisy multi-turn cases; 0.909 trigger on Skill-Use live tasks vs 0.011 menu; 0.6B Gavel beats 32B menu pick.
Qwen-only so far, gaps use GPT-5.6 judging (86% human agreement). Will it hold beyond Qwen?
https://arxiv.org/abs/2609.15982v2
## Reply
Chen et al, Tsinghua, 2026
## Media
Figure 6, SRA-Bench accuracy climbs with backbone size and generation (0.6B Gavel already beats 32B menu pick)
## Why this angle
The source's core idea is the frozen agent already carries the routing signal, carried by "frozen agent knows its skill".
Chose read-out-not-search plus the 0.6B-beats-32B emblem over the full scoreboard because it carries the verdict (trial for growing libraries, small-agent routing stops being an oxymoron) in one line; kept the Qwen-only plus adjudication caveat since fits and layer search are Qwen/SkillRet-fitted.
