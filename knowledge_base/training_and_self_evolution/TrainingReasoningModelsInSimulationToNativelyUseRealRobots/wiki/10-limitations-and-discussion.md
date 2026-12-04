[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Limitations and Discussion — Our Model Is Still Slow
**In one sentence:** The model is slow because it reasons at length before every move with no length penalty, depends heavily on detailed prompts due to its small base model, and outputs only single end-effector poses which makes it controller-dependent and round-inefficient.
## Key points
- The model reasons at length before every move because no length penalty is applied during RL and no constraint is placed on chain-of-thought length.
- Inference throughput is high at 747 tokens/s on a single GB300, yet one reasoning round still averages about 4.3 s (Figure 9).
- In a few cases the chain of thought reaches 32k tokens, so a single move takes more than half a minute.
- The base model Qwen3.8-27B is relatively small and often lacks knowledge about the embodiment it controls, so that information must be supplied in the prompt.
- For harder tasks such as those in Figure 7c, the model succeeds only after the embodiment and task are described in detail in the prompt, showing heavy prompt dependence and also detailed-instruction following.
- The model cannot yet plan action chunks reliably, so it outputs only the end-effector's next pose, which inverse kinematics and a controller then move to and stop at.
- Accuracy depends partly on the controller: a poor one can move abruptly and miss the target pose, while an inefficient one consumes the step budget and leaves fewer moves, mainly in simulated evaluation; single-pose rounds also split complex motions across several rounds.
---
## Slowness from unconstrained reasoning
**Covers:** Limitations bullet 1 — reasoning speed (Figure 9)

> "Our model is still slow at carrying out tasks, because it reasons at length before every move. We apply no length penalty during RL and place no constraint on the length of its chain of thought."

| Measure | Value |
|---|---|
| Inference speed | 747 tokens/s on a single GB300 |
| Average reasoning round | about 4.3 s |
| Worst-case chain of thought | 32k tokens |
| Worst-case single move | more than half a minute |

Shortening reasoning without losing success, for example by rewarding shorter chains of thought during RL, is left to future work.

## Small base model and prompt dependence
**Covers:** Limitations bullet 2 — Qwen3.8-27B embodiment knowledge and Figure 7c

> "Our base model, Qwen3.8-27B, is relatively small, and with its limited capabilities it often lacks knowledge about the embodiment it controls, so this information has to be provided in the prompt."

- Success rate can depend considerably on whether the model forms a clear understanding of the embodiment and environment from the prompt.
- Best performance comes when the prompt gives it enough of the information it needs.
- For harder tasks, such as those in Figure 7c, it succeeds only after the embodiment and task are described in detail in the prompt.
- This heavy prompt dependence also demonstrates, to some extent, its ability to follow detailed language instructions.

## Single-pose outputs and controller dependence
**Covers:** Limitations bullet 3 — no action chunks, IK + controller execution

> "Our current model is not yet able to plan action chunks reliably, so it outputs the end-effector's next pose; inverse kinematics and a controller then move the arm to that pose and stop it there."

- A poorly implemented controller can move the arm abruptly at some positions and miss the target pose.
- An inefficient controller consumes the task's step budget and leaves fewer moves, which matters mainly in simulated evaluation.
- Each round moves the arm to a single pose, so a complex motion that could finish in one round with one action chunk must be split into several rounds.
- Future work is hoped to improve this.

## Conclusion fragment in this chunk
**Covers:** Section 6 Conclusion opening (partial, truncated in chunk)

- A general reasoning model can learn to use real robots entirely in simulation the way frontier models learn to use computers.
- It acts through an interface with camera frames as input and end-effector poses as output, trained with RL on robot tasks.
- After training only on LIBERO and RoboDojo in simulation, it succeeds in 60% of trials on a real dual-arm robot, whereas the base model succeeds in none.
- Starting from a rarely-succeeding base, RURL also yields instruction following on untrained instructions, robustness under perturbations, transfer to a new simulator and robot, and retained general capabilities (sentence truncated in chunk).
