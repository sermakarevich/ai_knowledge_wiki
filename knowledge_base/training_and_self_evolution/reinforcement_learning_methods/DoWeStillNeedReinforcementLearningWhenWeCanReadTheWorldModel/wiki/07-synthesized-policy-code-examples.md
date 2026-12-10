[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Synthesized Policy Code Examples
**In one sentence:** PS-RWM synthesizes interpretable executable decision rules — Stalker kiting, Zealot focus-fire targeting, and maze velocity feedback — that can be directly traced to code and revised via feedback (e.g. BipedalWalker speed threshold 0.29 to 0.22).
## Key points
- Listing 1 gives local decision rules for Stalker kiting and Zealot focus fire in `3s5z_vs_3s6z`, structured as `make_policy(agent_id)` returning `act(context)` reading `observation` and `avail_actions`.
- Stalker kiting triggers when local observation size is 136: melee enemies are those with `r[6] > .5`, `danger = min(r[1]*9)` defaulting to 9.0, and `kite = danger < 2.8 or (tick-last_shot < 4 and danger < 5.7)`.
- When kiting, the Stalker steers away with inverse-square weighting `w = 1/max(.1, r[1]*9)**2` on offsets `r[2]*9, r[3]*9`, returning `move(vx, vy - (.35 if tick < 25 else 0), True)`.
- Allied Zealots (size 136, not stalker) filter enemy Stalkers via `r[7] > .5`, rank them by `e[1][4]*.2+e[1][5]*.1+e[1][1]*2` (health fraction, shield fraction, distance), attack with `6+enemy[0]` if available else approach via `move(enemy[1][2]*9, enemy[1][3]*9)`.
- Generic fallback scores other legal targets with `target_score`, attacks `6+target` (updating Stalker `last_shot = tick` when `tick-last_shot >= 4`), else moves toward nearest.
- Listing 2 gives final-waypoint velocity feedback in `maze2d-large`: `speed = min(max_speed, goal_position_gain * d)`, desired velocity `vd = (dx*s, dy*s)`, action `clip(gain*(vd[j]-v[j]) + drag_compensation*v[j])`, which brakes when overshooting because desired velocity reverses.
- Section 5.3 introduces policy evolution through feedback: in BipedalWalker-v3 PS-RWM lowers the forward-speed threshold `s[2]` from 0.29 to 0.22 in two decision rules, enabling faster support-knee increase and earlier leg switch so the walker stays upright to the 1,600-step limit.
---
## Listing 1 — Stalker kiting and Zealot focus fire (3s5z_vs_3s6z)
**Covers:** Listing 1 code block, lines 3–36 of chunk

| Element | Exact value from chunk |
|---|---|
| Map | 3s5z_vs_3s6z |
| Entry | `def make_policy(agent_id): # ... Initialize this unit's memory.` / `def act(context):` with `obs = context['observation']`, `avail = context['avail_actions']` |
| Local observation size check | `size == 136` for both Stalker and allied Zealot branches |
| Zealot detection | `melee = [r for _,r in enemies if r[6] > .5]` |
| Danger | `danger = min((r[1]*9 for r in melee), default=9.)` |
| Kite condition | `kite = danger < 2.8 or (tick-last_shot < 4 and danger < 5.7)` |
| Kite steering | `w = 1./max(.1, r[1]*9)**2`, `vx -= r[2]*9*w`, `vy -= r[3]*9*w`, `return move(vx, vy - (.35 if tick < 25 else 0), True)` |
| Stalker detection (Zealot branch) | `ranged = [(i,r) for i,r in enemies if r[7] > .5]` |
| Target ranking | `min(ranged, key=lambda e:e[1][4]*.2+e[1][5]*.1+e[1][1]*2)` ranked by health fraction, shield fraction, and distance |
| Attack / approach | `if avail[6+enemy[0]]:return 6+enemy[0]`, else `return move(enemy[1][2]*9, enemy[1][3]*9)` |
| Fallback | `target = min(targets,key=target_score)[0]`; if stalker and `tick-last_shot >= 4`: `last_shot = tick`; `return 6+target`; else `return move(nearest[2],nearest[3])` |

Verbatim framing: "Listing 1 Local decision rules for Stalker kiting and Zealot focus fire in 3s5z_vs_3s6z."

## Listing 2 — Velocity feedback at the final waypoint (maze2d-large)
**Covers:** Listing 2 code block, lines 38–47 of chunk

```python
speed = min(cfg["max_speed"], cfg["goal_position_gain"] * d)
s = speed / max(d, 1e-12)
vd = (dx * s, dy * s)
gain = cfg["velocity_gain"]
actions = [clip(gain * (vd[j] - v[j]) + cfg["drag_compensation"] * v[j]) for j in range(2)]
```

Verbatim mechanism: "determines a bounded action based on the difference between this desired velocity and the current velocity v. When the agent overshoots the goal center, the desired velocity reverses direction, causing the controller to brake rather than continue moving away. This feedback mechanism explains the goal-region behavior observed in Section 5.1."

## Interpretability claim
**Covers:** synthesis summary, lines 48–50 of chunk

Verbatim: "These examples show that PS-RWM synthesizes interpretable decision rules rather than opaque action mappings. The resulting policies exhibit distinct mechanisms for multi-agent coordination and continuous control, which can be directly traced to their executable implementations."

## Policy Evolution through Feedback (Section 5.3 opening, online BipedalWalker-v3)
**Covers:** Section 5.3 intro and BipedalWalker revision, lines 52–62 and 152–156 of chunk

- Focus: "how PS-RWM uses feedback during development to revise the decision rules of synthesized policies" by comparing initial and revised versions in online and offline tasks.
- Online case: BipedalWalker-v3, "a two-legged robot controls its hip and knee joints to walk forward without falling"; Figure 8 shows feedback from early failures leads to revised control rules.
- Failure mode: "the torso moves ahead of the support foot before the next step, eventually causing the robot to fall."
- Fix: "PS-RWM reduces the forward-speed threshold (s[2]) from 0.29 to 0.22 in two decision rules"; during single-leg support this lets "the support-knee target angle to increase more rapidly at lower speeds" and during push-off "permits an earlier leg switch when the transition is triggered by forward speed."
- Outcome: "the walker alternates support legs and remains upright until the 1,600-step time limit in the illustrated rollout."
- Figure 7 context (lines 66–148, 154–156): "Policy development across 16 online scenarios" over SMAC, MPE, MiniGrid, Box2D with three development sessions per scenario; horizontal axis is policy version, vertical axis is mean evaluation performance; "Filled markers connected by lines indicate evaluations over 100 episodes, while hollow markers represent smaller or partial tests conducted during development."

**Covers:** Listing 1–Listing 2 code examples, interpretability statement, and Section 5.3 opening (BipedalWalker threshold revision + Figure 7 description) from chunk 07-listing-1-local-decision-rules-for.
