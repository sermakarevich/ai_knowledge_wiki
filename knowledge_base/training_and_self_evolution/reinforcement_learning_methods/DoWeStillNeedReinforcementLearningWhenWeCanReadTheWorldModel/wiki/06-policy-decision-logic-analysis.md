[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Policy Decision Logic Analysis
**In one sentence:** PS-RWM's synthesized policies achieve their performance through inspectable coordinated behaviors — kiting and focus fire in SMAC and momentum-opposing control in maze2d-large — rather than opaque aggregate scores.
## Key points
- Aggregate metrics give limited insight into decisions, so the chunk examines representative online (multi-agent coordination) and offline (use of dynamics) behaviors.
- On four SMAC scenarios, PS-RWM averages 34.80% allied death rate vs 84.45% for QMIX, and 20.08% average zero-death episode rate vs 3.42% for QMIX.
- The largest gap is on 3s_vs_5z: 74.67% of PS-RWM episodes end with zero allied deaths vs 13.67% for QMIX.
- On 3s5z_vs_3s6z, PS-RWM shows kiting (Stalkers retreat between attacks) and focus fire (all five Zealots attack enemy Stalker E8 during steps 16-25, then switch together to E7).
- Stalker retreat rule: retreat when nearest visible enemy Zealot is within 2.8 map units, rising to 5.7 units for fewer than four steps after the last recorded attack; escape direction weights closer enemies more.
- Zealot rule: prioritize visible enemy Stalkers by distance, health, and shields; attack when in range else move toward target, so independent choices converge as focus fire.
- In maze2d-large goal-region states where the agent moves away from center, PS-RWM opposes current velocity in 99.87% of states vs 28.64% of recorded dataset actions, keeping it inside the rewarding region.
---
## Decision-behavior overview
**Covers:** pp. 9-11, behavior analysis intro through Section 5.2

> "While the preceding results demonstrate the effectiveness of PS-RWM, aggregate performance metrics provide limited insight into how the synthesized policies make decisions."

The analysis focuses on coordination among agents in multi-agent tasks and use of environment dynamics in continuous control.

## Online coordination: PS-RWM vs QMIX
**Covers:** online SMAC comparison, Table 6, Figures 5-6

| Scenario | Allied Death Rate QMIX (↓) | Allied Death Rate PS-RWM (↓) |
|---|---|---|
| 3s_vs_5z | 51.78 | 8.56 |
| 8m_vs_9m | 86.29 | 53.83 |
| 3s5z_vs_3s6z | 99.79 | 39.08 |
| corridor | 99.94 | 37.72 |
| Average | 84.45 | 34.80 |

| Scenario | Zero-Death Episode Rate QMIX (↑) | Zero-Death Episode Rate PS-RWM (↑) |
|---|---|---|
| 3s_vs_5z | 13.67 | 74.67 |
| 8m_vs_9m | 0.00 | 1.67 |
| 3s5z_vs_3s6z | 0.00 | 0.67 |
| corridor | 0.00 | 3.33 |
| Average | 3.42 | 20.08 |

Figure 5 compares joint action traces on 3s5z_vs_3s6z: rows are allied units, columns are environment steps; retreat means movement away from the nearest living enemy. Figure 6 illustrates step 16 (three Stalkers retreat) and step 22 (all five Zealots A3–A7 focus fire on enemy Stalker E8). QMIX in the illustrated episode shows limited retreating and more dispersed target selection.

## Offline dynamics use: maze2d-large
**Covers:** offline continuous-control analysis

A point mass is controlled through acceleration and rewarded for remaining inside a goal region; the episode continues after reaching the goal, so excess momentum can carry it out. Evaluated on recorded observations inside the goal region but moving away from its center, PS-RWM selects velocity-opposing actions in 99.87% of these states, compared with 28.64% in the dataset actions.

## Interpretability of synthesized policies (Sec. 5.2)
**Covers:** Section 5.2 intro, Listing 1 description, Listing 2 opening

> "Unlike neural policies, the executable policies synthesized by PS-RWM expose explicit decision rules that can be directly inspected."

Online (Listing 1, 3s5z_vs_3s6z, abridged with full policy in Appendix E.2): each unit acts from local observation, legal-action mask, and previous action. Stalkers alternate attack/retreat by proximity and recent actions, resuming attack when a target is in range and retreat is no longer needed. Zealots' shared targeting rule produces the focus fire in Figure 5(a).

Offline (Listing 2, maze2d-large): the controller first computes a desired velocity toward the goal center from displacement (dx, dy); the chunk text cuts off at this point.

## Offline data-efficiency fragment in chunk
**Covers:** Table 5 / Figure 4 fragment on halfcheetah-medium-v2

| Method | 1% | 10% | 30% | 100% |
|---|---|---|---|---|
| BC | 25.5 | 42.1 | 42.5 | 42.5 |
| TD3+BC | 24.9 | 47.9 | 48.3 | 48.4 |
| IQL | 25.3 | 46.1 | 47.0 | 47.4 |
| CQL | 40.9 | 46.7 | 48.8 | 49.1 |
| BEAR | 18.7 | 42.6 | 42.9 | 42.8 |
| DT | 37.1 | 41.6 | 42.1 | 42.3 |
| PS-RWM | 41.0 | 42.5 | 41.9 | 42.7 |
