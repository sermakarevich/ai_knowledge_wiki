> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# More Skills, Worse Agents? Skill Shadowing Degrades Performance When Expanding Skill Libraries — X post
## Post
Interesting read on agent skills from Song and Wei, Databricks researchers: more skills, worse agents, wrong picks.
SkillsBench skills test: 202 skills cut success 21 points, 2/3 wrong picks.
Take: filter per task. 2 models, pooled.
How do you gate skills?
https://arxiv.org/abs/2605.24050v2
## Long version
Interesting read on agent skills from Song and Wei, Databricks researchers: more skills, worse agents, wrong picks.
SkillsBench, a test of agents using skills: a 202-skill library cut success 21 points, two-thirds of it wrong picks.
My take: filter choices per task, not context.
The tell: right-skill use fell 88% to 53% while no-skill answers rose 12% to 39%. The agent quits or grabs a lookalike, as in the coin-counting task where one distractor won all 26 runs.
Caveat: pooled over 2 models from one provider, and Sonnet alone proves nothing. The baseline is an ideal oracle, not a real router, so read 21 points as distance from perfect.
How do you gate new skills in your setup?
https://arxiv.org/abs/2605.24050v2
## Reply
Song and Wei (Databricks), 2026, arXiv:2605.24050.
## Media
Table 2 — trajectory-share distribution across the four invocation patterns (oracle-only 88.0% to 52.6% as the library grows).
## Why this angle
Core idea: growing the skill library degrades success because selection fails (shadowing), not context; carried by the post's line "more skills, worse agents, wrong picks."
Chose it because shadowing is the paper's only significant result (up to 68% of the drop), so the 21-points plus 2/3 evidence carries the take, with the pooled-2-models caveat keeping it honest.
Alternative: the abandonment-vs-misselection split (Haiku quits, Sonnet mis-picks) for a practitioner audience.
