> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# SkillsBench: Benchmarking How Well Agent Skills Work Across Diverse Tasks — X post
## Post
Interesting read on agent skills from the SkillsBench benchmark, 87 expert tasks: short guides help a lot.
Same task twice on picked tasks: 34% to 51%.
My take: 1-3 short guides with scripts, not manuals.
Long ones add ~1 point. When did one hurt yours?
https://arxiv.org/abs/2602.12670
## Long version
Interesting read on agent skills from the SkillsBench benchmark, 87 expert tasks: short guides help a lot.
Same task twice, with and without: 34% to 51% on average, all 18 setups up.
My take: ship 1-3 short guides with scripts, not long manuals.
OpenHands plus GPT-5.5 scores 67%.
Long full guides add ~1 point; 4 or more drop the gain to +10.
Guides the agent writes itself score 8-11 points below baseline. Same model lands ~8 points apart by tool setup.
Caveat: only 87 of 400 tasks made it in, picked for clear separation, so read 34-to-51 as the ceiling.
Where did a guide hurt your agent?
https://arxiv.org/abs/2602.12670
## Reply
SkillsBench, arXiv 2026.
## Media
Figure 1: resolution rates across 18 model-harness configurations, no-Skills baseline plus curated-Skills lift, bars ordered by with-Skills rate.
## Why this angle
The source's core idea is that short expert-written guides lift agent success a lot, carried by the post's opening line "short guides help a lot" with the 34%-to-51% paired result.
I picked the compact-vs-long evidence (full manuals add ~1 point, 4+ skills drop the gain) over the scoreboard because it gives the author a usable rule, and added the 87-of-400 caveat since the benchmark selects for tasks where guides show separation.
