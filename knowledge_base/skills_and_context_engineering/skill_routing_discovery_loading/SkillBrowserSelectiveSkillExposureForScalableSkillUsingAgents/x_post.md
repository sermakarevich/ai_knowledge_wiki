> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# SkillBrowser: Selective Skill Exposure for Scalable Skill-Using Agents — X post

## Post

Interesting read on SkillBrowser from Nanjing researchers Ye et al, suggesting pull skills only when stuck, naming the gap mid-task.
Default push harms solved tasks.
Needless loads 100% to 70.9%, solved 93.2% to 97.9%.
Why do models still not ask on logic?
https://arxiv.org/abs/2610.23554v1

## Long version

Interesting read on SkillBrowser from Nanjing researchers Ye et al, suggesting pull skills only when stuck, naming the gap mid-task.
Agent names the gap mid-run, loads top 5, else loads nothing.
Default push harms solved tasks.
Needless loads 100% to 70.9%, solved 93.2% to 97.9%.
Retrieval is hybrid lexical plus dense over a 26,262-skill library, with abstention when nothing fits.
Tool use shows it too: ToolQA, multi-step tool tasks, 43 to 61% vs 17 to 39% static.
Caveat: models still under-ask on logic tasks, online retrieval adds latency on all six benchmarks.
So how do we teach agents to ask for help on tasks that look solvable?
https://arxiv.org/abs/2610.23554v1

## Reply

Ye et al., Nanjing University, 2026

## Media

Figure 1: Motivating Example contrasting progressive disclosure, static retrieval and SkillBrowser

## Why this angle

The paper's core idea is agents should pull skills on recognized need mid-task instead of preloading metadata or retrieving once from the user query, carried by the post's line "pull skills only when stuck, naming the gap mid-task."
I chose the do-no-harm take because the UER cut 100% to 70.9% with solved accuracy up 93.2% to 97.9% is the paper's strongest evidence, with ToolQA 43-61% vs 17-39% static as support.
The under-asking caveat on logic tasks plus added latency is the load-bearing limit from the critical thinking, so the close asks how to teach asking.
