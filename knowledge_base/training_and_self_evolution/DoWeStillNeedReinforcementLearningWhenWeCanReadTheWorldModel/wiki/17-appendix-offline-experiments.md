[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Appendix: Offline Experiments (Table 21) and Policy Construction Case Studies
**In one sentence:** Table 21 reports PS-RWM mean token usage and cost per offline scenario, and three case studies show how choices about which recorded behavior to imitate, which validation errors govern selection, and how a fitted dynamics model guides control lead to very different frozen-policy results.
## Key points
- Table 21 reports per-scenario means: e.g. AntMaze (6 scenarios) used 5.7849M input / 5.4517M cached input / 0.0924M output tokens at $13.40, while BabyAI (6 scenarios) used only 0.9553M / 0.9010M / 0.0329M at $3.09.
- Hopper Run A (sustained behavior: 48,000 references from segments ≥400 steps with mean reward ≥2.5, plus distance-kernel fallback) scored 45.81 vs Run B (6,000 uniform + 18,000 short-continuation references) at 12.52 on the same 100 seeds.
- Run A averaged 465.88 steps per episode vs Run B at 190.39 steps, showing the sustained-behavior definition better supported continued control.
- Walker2d selection used action MSE on high-return states (100-step continuation score ≥75th percentile) plus 0.1× overall MSE + 0.1× near-rest MSE, selecting a 25% Gaussian-kernel / 75% local-affine blend.
- The selected Walker2d blend cut high-return development MSE from 0.0858 to 0.0727 but raised overall error (0.1649 to 0.1723) and failed worse on a separate near-rest audit (0.3227 to 0.3763).
- The selected Walker2d controller scored only 3.72 (mean length 186.45), with negative displacement bound in 67/100 episodes proving backward net movement, exposing the gap between imitating recorded actions and controlling.
- Maze2D analysis found stored rewards match the current position on the same row while environment rewards are computed after the action, so recorded labels were kept for analysis but predicted next positions were used to score candidates; a least-squares velocity model on 3,931,717 free-space transitions predicted braking from 5 to 0.25 units/s takes ~20 steps / 0.48 units, motivating braking before turns and goals.
---
## C.3 Offline Experiments — Table 21: Mean token usage and inference cost per offline scenario
**Covers:** C.3 Offline Experiments, Table 21

Table 21 reports PS-RWM's per-scenario means for the main offline experiments.

| Benchmark | Scenarios | Tokens (M) Input | Cached input | Output | Cost (USD) |
|---|---|---|---|---|---|
| Maze2D | 3 | 2.4874 | 2.3934 | 0.0590 | 6.28 |
| AntMaze | 6 | 5.7849 | 5.4517 | 0.0924 | 13.40 |
| HalfCheetah | 3 | 3.0942 | 2.9751 | 0.0509 | 6.71 |
| Hopper | 3 | 3.1428 | 3.0474 | 0.0495 | 6.48 |
| Walker2d | 3 | 4.5862 | 4.4482 | 0.0559 | 8.62 |
| Adroit | 6 | 4.1655 | 4.0546 | 0.0634 | 8.33 |
| Kitchen | 2 | 3.5028 | 3.3638 | 0.0523 | 7.37 |
| BabyAI | 6 | 0.9553 | 0.9010 | 0.0329 | 3.09 |

## D Policy Construction Case Studies — overview
**Covers:** D Policy Construction Case Studies

> "The first three cases examine three decisions in offline policy construction: which recorded behaviors should support action prediction, which validation errors should govern selection, and how a dynamics model can guide controller design. Each case connects offline evidence to a design judgment, its implementation, and the subsequent checks and limitations. The LLM specifies the procedure, numerical routines fit the non-neural models, and the frozen program executes the resulting rules."

> "The FourRooms and Kitchen cases expand the online and offline examples in Section 6.2, showing how environment rules enter map inference and the organization of demonstrations."

## D.1 Hopper: Defining the Behavior to Learn
**Covers:** D.1 Hopper — hopper-medium-replay-v2, Run A (v3) vs Run B (v2)

> "Case 1. Same task, different construction choices — User (task summary). Construct a non-neural Hopper policy from the fixed offline data, without environment testing during construction. LLM, Run A (decision summary). Longer source segments with higher mean reward improved grouped action fitting. Limit local extrapolation far from the references with a distance-based kernel fallback. Policy A. Local regression based on sustained recorded behavior, with a fallback outside well-supported states. LLM, Run B (decision summary). High immediate reward can accompany poor subsequent behavior. Use recorded continuation quality to guide reference sampling and model selection, while retaining posture and velocity information. Policy B. Local regression supported by uniform references and favorable short continuations."

- Run A drew 48,000 references from source segments lasting at least 400 steps with mean reward at least 2.5.
- Run B combined 6,000 uniform references with 18,000 references sampled using rewards over at most 100 recorded steps.
- Run A's final revision added a distance-dependent kernel fallback to local affine regression; in Run B, continuation quality affected sampling and selection but its final local regression did not apply an additional quality weight at execution.
- Frozen evaluation on the same 100 seeds, same recorded environment versions, 1,000-step limit:

| Metric | Run A (v3) | Run B (v2) |
|---|---|---|
| D4RL normalized score | 45.81 | 12.52 |
| Mean episode length | 465.88 | 190.39 |

- Chunk conclusion: "The case describes two independently constructed policies, and locates a concrete LLM contribution in defining the behavioral evidence used for action prediction; neither definition guarantees sustained control under the policy's own actions."

## D.2 Walker2d: Choosing Which Errors Govern Selection
**Covers:** D.2 Walker2d — walker2d-medium-replay-v2 final internal revision

> "Case 2. From a failure example to a selection rule — User (task summary). Construct a non-neural Walker2d policy using the fixed replay data. LLM, analysis (decision summary). Immediate reward can remain high just before termination. Use recorded 100-step continuations to assess behavioral quality. LLM, selection (decision summary). Prioritize action-prediction accuracy on states with high recorded continuation returns, while retaining smaller overall and near-rest error terms in the development score. Resulting policy. A blend of 25% Gaussian-kernel and 75% local affine regression, emphasizing imitation of actions followed by favorable continuations."

- High-return states defined using a recorded 100-step continuation score at or above the fitting set's 75th percentile.
- Selection score was action MSE on these development states plus 0.1 times overall MSE and 0.1 times near-rest MSE.
- Action prediction errors (recorded actions, not environment returns):

| Action MSE | Baseline | Selected |
|---|---|---|
| High-return states, development | 0.0858 | 0.0727 |
| All states, development | 0.1649 | 0.1723 |
| Near-rest states, development | 0.2595 | 0.2578 |
| Near-rest states, separate audit | 0.3227 | 0.3763 |

- Audit limits: "Near-rest states were a proxy for startup conditions, not certified environment resets. The separate audit found worse action-prediction error on this subset, and no parameters were revised afterward. Its records had already been used for descriptive analysis, so it was not a fully blind test."
- Frozen evaluation: D4RL normalized score 3.72, mean episode length 186.45 across 100 episodes.
- Displacement diagnostic: with unnormalized return R, length T, step duration Δt, and six controls bounded by [−1, 1], net displacement satisfies `xT − x0 ≤ Δt R − T + 0.006T`. This bound was negative in 67 episodes, establishing backward net displacement in those episodes.
- Chunk conclusion: "The result exposes a gap between improved action imitation on high-return states and actual control. It does not identify a single cause or establish that the unweighted baseline would have achieved a better environment score."

## D.3 Maze2D: Using Dynamics to Guide Controller Selection (partial in chunk)
**Covers:** D.3 Maze2D — second maze2d-large-v1 construction (controller excerpted in Listing 2; chunk cuts off at p.35)

> "Case 3. From transition analysis to model-based selection — User (task summary). Construct a non-neural Maze2D policy from fixed offline data and readable environment rules, without executing the environment. LLM, analysis (decision summary). Recorded rewards align with the current position, while environment rewards are computed after the action. Preserve the recorded labels for data analysis and use predicted next positions to score candidate motions. Estimate how far the point travels while braking. LLM, selection (decision summary). Compare controllers from historical starting states in the fitted model. Account for late arrival and wall proximity, and check whether performance persists when the assumed action gain changes. Resulting policy. Graph-based navigation with initial braking, turn-speed feedback, and goal holding; the selected program executes these rules without running model rollouts at deployment."

- Scripts scanned 3,999,692 records; construction dialogue displayed 52 distinct records; 16,726 fragments sharing boundary observations were conservatively treated as one continuous source, not independent episodes.
- Stored rewards matched the position on the same row, whereas the environment computes reward at the position reached after an action; original labels retained for trajectory analysis, predicted next positions used to compute rewards in its own model.
- Linear velocity update fitted by least squares on 3,931,717 free-space transitions with successors in the same fragment, excluding anomalous fragment-initial rows; model combines velocity decay and action gain with a position update, no neural network, no original environment execution.
- In this model, reducing an axis velocity from 5 to 0.25 units per second took about 20 steps and covered 0.48 units — motivating braking before turns and the goal, plus an initial braking phase after model failures from high-speed initial states; controller follows geometric waypoints with position/velocity feedback to settle near the goal center.
