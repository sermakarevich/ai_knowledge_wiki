[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Rollout Cost Analysis and Broader Context
**In one sentence:** Neso's compact rollouts use far fewer tokens and steps than baselines, retain general Qwen backbone capabilities after robot-use RL, and situate this in related work on VLAs, agentic foundation models, and RL before concluding with scaling and efficiency limits.
## Key points
- Neso-4B uses 200 tokens/step, 21,564 tokens/trajectory, and 25 steps on average versus Neso-27B's 450 tokens/step, 42,001 tokens/trajectory, and 42 steps.
- The efficiency gain is "driven by both shorter per-turn outputs (200 vs. 450 tokens) and fewer steps per episode (25 vs. 42)".
- Baselines are far costlier on LIBERO-Spatial trajectories: GPT-6 Astra uses 266 tokens/step, 49,087 tokens/trajectory, 35 steps; DeepSeek-V4.1-Flash uses 2,254 tokens/step, 114,940 tokens/trajectory, 51 steps.
- The authors state such gains are "particularly valuable for closed-loop robot control, where even modest per-step savings compound over long sequences of model calls."
- After robot-use post-training, both Neso variants score within 4.34 percentage points of their Qwen backbones on ERQA and RealWorldQA and within one point on IFBench.
- Both variants improve on LiveCodeBench v6: +0.75 percentage points at 27B and +7.68 points at 4B.
- The chunk frames Neso-RL as improving "training and rollout efficiency, enabling effective policy learning from weak initial models without external dependencies," in contrast to PEAR/vanilla DAPO with sparse outcome rewards.
- Stated limits and next steps are single-task-suite training, model/environment/embodiment scaling, continued pre-RL physical-world training, and a dual-system System 2 planner plus System 1 visuomotor policy for latency.
---
## Inference efficiency on LIBERO-Spatial trajectories
**Covers:** trailing efficiency paragraph + Table 5

The chunk closes an efficiency comparison with:

> "42,001), driven by both shorter per-turn outputs (200 vs. 450 tokens) and fewer steps per episode (25 vs. 42). Such gains are particularly valuable for closed-loop robot control, where even modest per-step savings compound over long sequences of model calls."

Table 5: **Inference efficiency on LIBERO-Spatial trajectories.**

| Model | Tokens / step | Tokens / traj. | Avg. steps |
|---|---|---|---|
| GPT-6 Astra | 266 | 49,087 | 35 |
| DeepSeek-V4.1-Flash | 2,254 | 114,940 | 51 |
| **Neso-4B** | 200 | 21,564 | 25 |
| **Neso-27B** | 450 | 42,001 | 42 |

## General benchmark performance before and after robot-use post-training
**Covers:** Section 3.7 + Figure 9

Evaluated benchmarks: ERQA and RealWorldQA for visual question answering, IFBench for instruction following, and LiveCodeBench v6 for coding (Figure 9, comparing Qwen backbones with Neso-27B on the left and Neso-4B on the right; numbers above bars are scores in %).

Reported results:

- Relative to respective backbones, the two variants score "within 4.34 percentage points on ERQA and RealWorldQA and within one point on IFBench."
- Both improve on LiveCodeBench v6, "gaining 0.75 percentage points at 27B and 7.68 points at 4B."
- Summary claim: "Together with the gains in manipulation, these results show that RL-based post-training can teach a general-purpose model to operate a robot without expert demonstrations while retaining much of its performance on general benchmarks."

No figure file is embedded because the chunk references Figure 9 by caption only and provides no `../images/*.png` path to reproduce.

## Related works
**Covers:** Section 4.1–4.3

### 4.1 Robot-Specific Foundation Models
- Visuomotor imitation methods such as Diffusion Policy and ACT "map observations directly to actions," with generalization "limited by scarce physical demonstration data."
- VLA models adapt pretrained foundation models via "autoregressive action prediction (RT-2, OpenVLA), flow-based generation (π0), or heterogeneous co-training (π0.5)."
- World action models such as DreamZero and LingBot-VA "jointly predict future observations and actions to transfer video dynamical priors into control."
- Grounding still relies on "limited robot-action supervision"; LIBERO-PRO and Plus "expose severe performance drops under perturbations to goals, objects, initial states, viewpoints, and instructions," with sharper zero-shot degradation on unseen tasks and novel embodiments.

### 4.2 General Foundation Models for Robot Manipulation
- Frontier closed-loop agents such as "GPT-6 Astra, Gemini 4 Argon, and Claude Opus 5.5—achieve strong zero-shot manipulation by generating end-effector commands and self-correcting over multi-turn feedback," but "closed weights, latency, and API costs hinder customization and local deployment."
- Harness design bridges VLM reasoning and control via "(1) geometric grounding with depth, calibration, or coordinate overlays; (2) external perception such as SAM-based segmentation; and (3) control abstractions including programmatic APIs, motion primitives, and callable policies," plus history, retries, and observation filtering — but "keeping the VLM frozen bottlenecks spatial grounding and embodied reasoning, forcing reliance on external modules and privileged inputs."
- Fine-tuning line: AgenticRoboRL, PyRUA-Lean Coder, and ZAP still use harnesses with "fixed perception/execution modules, Python primitives, frozen VLAs, or segmentation-assisted 3D depth"; PEAR "directly applies vanilla DAPO in simulation," but "relying solely on sparse outcome rewards incurs high computational cost when the initial policy rarely succeeds."
- Contrast claim: "In contrast, our Neso-RL framework substantially improves training and rollout efficiency, enabling effective policy learning from weak initial models without external dependencies."

### 4.3 Reinforcement Learning
- RL for manipulation advanced via "real-world interaction and sim-to-real transfer," then VLA-RL (process rewards), RLinf-VLA (simulation framework), and π0.6 (RECAP integration of demonstrations, rollouts, corrections) — motivating "analogous optimization for reasoning-based robot control."
- RL for LLMs: DeepSeek-R1 and GRPO elicit reasoning "from outcome rewards without dense supervision," DAPO and SAPO improve "stability and exploration," and agentic RL trains multi-turn tool use and plan adaptation (Search-R1, WebRL).
- Positioning: "Our work bridges these directions within the agentic paradigm: unlike visuomotor RL, we optimize a language policy that reasons over interaction histories and issues tool calls; unlike response-level RL, actions are grounded in physical progress," combining "verifiable progress supervision, a dependency-based curriculum, and staged context and supervision annealing."

## Limitations and future horizons
**Covers:** Section 5

- Training was "limited to training on a single task suite," yet already yields "zero-shot generalization across scenes and tasks" and sim-to-real transfer, suggesting scaling training further helps.
- Model scaling: base models are "relatively small, which bounds their reasoning and generalization capacity"; proposes larger backbones plus continued pre-RL training for "egocentric perception, spatial understanding, and localization."
- Environment, task, and embodiment scaling: "essential for developing generalist policies" via "agent-driven automatic generation of simulated environments and tasks" and RL on real robots to close sim-to-real gap.
- Efficiency: "Multi-turn reasoning incurs inference latency that limits reactivity in fast or contact-rich interactions"; proposes "a dual-system architecture that pairs our policy as a high-level planner (System 2) with a high-frequency visuomotor policy (System 1)."

## Conclusion
**Covers:** Section 6

- RL from simulated interaction teaches a general-purpose LLM to act as robot policy "without expert demonstrations or an external action policy."
- Verifiable physical progress lets the policy "learn even when full-task successes are rare"; tree-structured curriculum practices "simple manipulation separately before attempting full tasks"; later training shifts to trajectory-level supervision, and successful rollouts train the compact Neso-4B policy.
- Neso-27B, trained on "single-arm manipulation in LIBERO-Spatial," transfers to "a dual-arm interface in RoboDojo" and physical-robot instructed tasks "without further training."
- Forward claim: "broadening the range of tasks and robots encountered during simulated interaction may allow a single policy to serve a wider range of physical platforms."

## References fragment in this chunk
**Covers:** References [1]–[6] start (truncated)

The chunk tail begins the bibliography (Ahn et al., Anthropic MCP, Bagherieh et al. on agentic manipulation, Bengio et al. curriculum learning, Black et al. π0, Brohan et al.) and breaks off mid-entry; no findings are drawn from it.
