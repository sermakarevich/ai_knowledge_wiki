[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Case Study: BipedalWalker Policies
**In one sentence:** PS-RWM's initial BipedalWalker policy fell early for 66.86 points, and after diagnosing that the torso moved ahead of the support foot, it raised the support-knee target faster at lower speeds to sustain walking for 265.07 points.
## Key points
- Initial BipedalWalker policy scored 66.86 and ended with the torso contacting the ground (early fall).
- Diagnosis was: "The torso moves ahead of the support foot before the next step."
- Revision rule was: "Increase the support-knee target angle faster at lower speeds" and "Lower the speed threshold so the legs switch earlier."
- Code change lowered the speed cutoff from `s[2] > 0.29` to `s[2] > 0.22` in both phase-0 knee accumulation and the phase-2 switch condition `s[2] > 1.2 * threshold`.
- Revised policy alternated support legs from Step 819 to Step 849, reached the time limit, and scored 265.07.
- Same chunk shows offline refinement in maze2d-umaze-v1: from the same recorded state (upward speed 2.70), returns rose from 134 to 202 and steps-to-goal fell from 167 to 99.
- In Table 7, readable-world-model access improved BipedalWalker from 236.03 ± 79.24 (without RWM) to 295.62 ± 7.63 (with RWM), and Hardcore from −28.22 ± 28.59 to −13.38 ± 19.17.
---
## Initial policy — early fall
**Covers:** Figure 8 panels 1–3 (Initial pose on standard terrain, Initial policy, Early fall)

The initial policy uses phased leg logic:

- Phase 0 (single-leg support) accumulates a support-knee target:
```
if phase == 0: # Single-leg support
    # Raise knee target faster above cutoff
    support_knee = min(
        0.1, support_knee + 0.03
        + (0.03 if s[2] > 0.29 else 0.0))
```
- Phase 2 (push-off) switches on knee extension or speed:
```
if s[sb + 2] > 0.88 or s[2] > 1.2 * 0.29:
    phase = 0
    moving = support
```

Outcome: torso contacts the ground, Score 66.86.

## Diagnosis and revision
**Covers:** Figure 8 panels 4–5 (PS-RWM analyzes the rollout, Revised policy)

Verbatim diagnosis:

> "The torso moves ahead of the support foot before the next step."

Verbatim revisions:

> "Increase the support-knee target angle faster at lower speeds."
> "Lower the speed threshold so the legs switch earlier."

Code changes:

- Phase 0 cutoff lowered 0.29 → 0.22:
```
support_knee = min(
    0.1, support_knee + 0.03
    + (0.03 if s[2] > 0.22 else 0.0))
```
- Phase 2 switch lowered correspondingly:
```
if s[sb + 2] > 0.88 or s[2] > 1.2 * 0.22:
    phase = 0
    moving = support
```

## Revised policy — sustained walking
**Covers:** Figure 8 panel 6 (Sustained walking, Step 819 to Step 849)

- Behavior label: "Alternate support legs."
- Snapshots at Step 819 and Step 849 show continued walking.
- Outcome: "Reaches the time limit", Score 265.07.
- Chunk summary line: decision-making behaviors "can be traced to explicit policy rules" and rule evolution "reveals how PS-RWM incorporates feedback from online rollouts or offline trajectories to refine its policies."

## Offline parallel in same chunk: Maze2D U-Maze turn
**Covers:** Offline paragraph and Figure 9 (panels 1–3)

Same recorded state at the upper-right corner, moving upward with vertical velocity 2.70:

| Policy | Action | Logic |
|---|---|---|
| Initial | vertical braking (ay = −1.00), delays turning until vertical speed < 1.10 | Brake and wait before turning |
| Revised | leftward command (ax = −1.00) while continuing vertical braking (ay = −1.00), based on whether agent reached the turn and estimated stopping interval stays within corridor | Brake and turn left together |

Evaluation from this state:

| Metric | Initial | Revised |
|---|---|---|
| Steps to goal | 167 | 99 |
| Return | 134 | 202 |

## Readable-world-model effect on BipedalWalker (Table 7 rows)
**Covers:** Section 6.1 "With vs. Without Readable World Models" (Online), Table 7 Box2D rows

Conditions used the same model, reasoning effort, task instructions, environment versions, observation/action interfaces, and Section 4.1 evaluation protocol; with-RWM could inspect environment implementation, without-RWM relied on task descriptions and public interface documentation.

| Scenario | Model-Free RL | PS-RWM Without RWM | PS-RWM With RWM |
|---|---|---|---|
| BipedalWalker | 208.81 ± 62.35 | 236.03 ± 79.24 | 295.62 ± 7.63 |
| BipedalWalker Hardcore | −95.94 ± 5.13 | −28.22 ± 28.59 | −13.38 ± 19.17 |

Chunk states access improves performance on both BipedalWalker variants, with the largest online difference on BipedalWalker-v3, and that the without-access condition exhibits greater variation across development sessions.
