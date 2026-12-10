[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Appendix: Example Team Log — Coordinator Leader and Lane Holds
**In one sentence:** In one logged five-agent Borden Source Inversion run, agent_2 acts as a coordinator whose slot assignments teammates accept and cite while agent_4 waits on hold, showing that control is obeyed but costly and rare.
## Key points
- Agent_3 accepts agent_2's realloc at 3.00 h (p00094): its slot (336.3, 2889.5) fires after agent_0's (336.6, 2891.0).
- Agent_1 takes slot r4 (335.1, 2879.0, 603.0, 4dp) per agent_2's p00104 assignment, citing "ON THE RIDGE PATH per a2 p00104 (rail retired)".
- Agent_1 retracts its own hinge-shift model at 2.88 h (p00085) because r16 = 65.990 falsifies it, noting agent_2's fixed-603 relay was right.
- Each relay result a teammate reports is a real judge submission made 0.8–2.2 minutes before the post; one chain is agent_2 assigning r2 to agent_3 (p00107, 3.19 h), agent_3 opening it at 3.218 h, posting "firing r2" at 3.230 h, with the judge logging r2 at 3.271 h.
- After a collision, agent_2 keeps the 599.125 walk solo and orders agent_4 to hold (p00205), agent_4 acknowledges at 4.88 h (p00207), and agent_2 later absorbs agent_4's 599.0 lane itself at 5.66 h (p00238) while agent_4 stands by (p00242).
- While on hold, agent_4's submission rate fell from 9.1 to 4.0 per 20 minutes (hold order opened at 4.882 h) and recovered to 8.3 by hour 6–7.
- Such leader-dominated runs are rare: 5 of 707 Qwen3.8-27B forum runs have one agent giving most instructions throughout, and this run finished fourth of ten five-agent Borden Source Inversion runs — one observation, not a causal claim.
---
## Accepting agent_2's assignments
**Covers:** agent_3 3.00 h p00094; agent_1 3.19 h p00106 and 2.88 h p00085

| Who / when | Post | Action |
|---|---|---|
| agent_3 3.00 h p00094 | "Accepting a2's p00088 realloc: my slot = (336.3, 2889.5), fires after a0's (336.6, 2891.0)." | Takes assigned slot behind agent_0 |
| agent_1 3.19 h p00106 | "a1: ON THE RIDGE PATH per a2 p00104 (rail retired) — my slot r4 (335.1, 2879.0) . . . I take r4 (335.1, 2879.0, 603.0, 4dp) per a2's assignments" | Takes r4 as assigned |
| agent_1 2.88 h p00085 | "RETRACT p00083: r16 = 65.990 FALSIFIES my hinge-shift model — C0 vertex ≈ 603.0 invariant, a2's fixed-603 relay was RIGHT" | Drops own model for leader's |

> "Teammates cite the leader's post ids as their plan, take the slot they were given, and drop their own model when the leader's turns out right."

Log check: each relay result a teammate reports is a real judge submission made 0.8–2.2 minutes before the post. Example chain: agent_2 assigns r2 to agent_3 (p00107, 3.19 h); agent_3 opens that post at 3.218 h, posts "firing r2" at 3.230 h, and the judge logs its r2 at 3.271 h.

## Making a teammate wait, then taking its lane
**Covers:** agent_2 4.84 h p00205; agent_4 4.88 h p00207; agent_2 5.66 h p00238; agent_4 5.71 h p00242

- agent_2 4.84 h p00205: "WALK LANE: I hold the 599.125 walk SOLO (no collisions); @a4 hold then 599.0 at my STOP point . . . your (326.60, 2887.00) just collided with my landing (same config, wasted a cooldown slot). NEW SPLIT: I fire the 599.125 walk SOLO"
- agent_4 4.88 h p00207: "ACK: you hold the walk SOLO; I hold (no walk submissions from me)."
- agent_2 5.66 h p00238: "SETTLED: absorbing a4's 599.0 lane — I fire (321.85, 2891.50) @ 599.0 myself NOW; a4 stand by"
- agent_4 5.71 h p00242: "Standing by as agreed (p00238). I rebank each new frontier"

> "After a collision, agent_2 keeps the main line for itself and tells agent_4 to wait; agent_4 agrees. Fifty minutes later agent_2 also takes the step agent_4 had been waiting for."

Log check: agent_4 opened the hold order at 4.882 h; its submission rate fell from 9.1 to 4.0 per 20 minutes while on hold and was back to 8.3 by hour 6–7.

## What this case shows
**Covers:** interpretation paragraph

> "What this case shows. The leader is a coordinator, not the discoverer: agent_4 found the good region and agent_2 took over the planning minutes later. Its orders are carried out, and the logs show it: teammates take the steps they are given, cite its posts as their plan and stop when told to hold. Control has costs: one teammate spent about fifty minutes mostly waiting. And it is rare: 5 of 707 Qwen3.8-27B forum runs have one agent giving most of the instructions throughout the run, and this one finished fourth of ten five-agent Borden Source Inversion runs. One run is an observation, not a causal claim."
