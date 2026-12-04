> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Skill-Use: Can LLMs Actually Use Skills in Agentic Harnesses? — X post
## Post
Interesting read on agent skills from Tencent Hunyuan, agent team, saying skills go unused.
79 docs, 177 real tasks, agent sees only name + one-liner: best of 8, GPT-5.5, 0.613 of 1.
Half-used skill hurts, helps only past 0.5. Are your skills findable?
https://arxiv.org/abs/2608.04828v1
## Long version
Interesting read on agent skills from Tencent Hunyuan, agent team, saying skills go unused.
79 docs, 177 real tasks, agent sees only name + one-liner: best of 8, GPT-5.5, 0.613 of 1.
Half-used skill hurts, helps only past 0.5. Are your skills findable?
More evidence for the take:
They split skill use into three checks: does the agent pick the skill, follow the steps, avoid banned actions. The two harnesses, Claude Code and Codex, the coding setups agents run in, shuffle the leaderboard: GPT-5.5 leads in one, Claude Opus 4.8 in the other. Showing the full doc helps weak models pick the skill but barely changes how well they run it, so the name plus one-liner is the real bottleneck. Concrete skills with a named tool or format score best; open planning ones lag.
So I read this as: measure each skill against no skill before rollout, and rewrite names first. Two harnesses only, so re-test on yours. What would your 0.5 gate catch?
https://arxiv.org/abs/2608.04828v1
## Reply
Han et al., Tencent Hunyuan / ECNU / HKUST / Fudan, 2026
## Media
Figure 9 — skills ranked by paired ΔSU, preloaded minus native (abstract-named skills gain most)
## Why this angle
Core idea: agents often fail to pick up and faithfully run skill docs, so adding a skill library can hurt — carried by "Half-used skill hurts, helps only past 0.5."
Chose the 0.5 gate over harness-dependence because it is the actionable number for anyone shipping skills (paired gain over 779 runs turns positive near SU 0.5; best config only 0.613), with recognition, not execution, as the bottleneck (preloading lifts Trigger up to +0.24 while execution sits flat).
Left out category gradients, library-size entry cost, and rescore details as secondary; caveat folded in is two harnesses only, so readers re-test on their own setup.
