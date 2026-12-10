[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# AutoRL Framework and Task–Monitoring Loop
**In one sentence:** AutoRL splits an expert RL researcher's job into four monitoring Perceptors, three deliberating Proposers (Tuner, Innovator, Reviewer), and an Orchestrator that applies approved changes via HOT online updates or COLD checkpoint resumption, formalized as research decisions `a_k = F(E_k, H_k)`, and this loop yields stronger Qwen3-4B models across nine benchmarks plus recovery from 11 failures in a 14.7-day run while remaining limited to local recipe refinements rather than fundamental breakthroughs.
## Key points
- Four Perceptors maintain complementary views of the running experiment from generated trajectories and evaluation results while tracking execution health, and their anomaly or stalled-progress signals start research by three Proposers.
- Each Proposer first develops an independent diagnosis before reviewing others' proposals: the Tuner adjusts the current recipe, the Innovator investigates alternative mechanisms, and the Reviewer checks implementation correctness and challenges unsupported assumptions.
- Proposers challenge one another's causal explanations with training records and code evidence, run CPU-only checks to resolve concrete uncertainties, then revise, merge, or withdraw candidates before selecting a recommendation.
- The Orchestrator reviews the recommendation against the current state and applies it through a HOT online update when supported, otherwise coordinates a COLD resumption from a compatible checkpoint, which also repairs and recovers failed runs; confirming runtime activation establishes which recipe governs subsequent observations.
- The task loop couples RL training (rollout generation, reward computation, policy updates, periodic evaluation and checkpointing) with alongside supervision, where intervention records inform later perception and deliberation and Perceptors keep observing after each change.
- On Qwen3-4B, AutoRL beats static RL recipes and the native general agent across all nine benchmarks (math through general knowledge and coding); in the coding-agent run, SWE-related pass@1 rises from 52.29% to 65.13% over 14.7 days with continued training after 11 runtime failures via checkpoint-based recovery.
- Compared with the general agent, AutoRL investigates more broadly, reverts fewer interventions, and preserves more training progress when applying or withdrawing a modification so later research builds on accumulated learning; in the GPT-driven Qwen3-4B run, 131 initial candidates yield 20 deployed plans, all refining the existing recipe, while 3 learning-rule redesign attempts never reach deployment.
---
## What AutoRL is
**Covers:** chunk opening ("To address these challenges, we propose AutoRL…") and contributions

AutoRL organizes the responsibilities of an expert RL researcher into specialized agent roles as shown in Figure 2. This division keeps monitoring active during research and carries research conclusions into training as it progresses, with RL-specific tools supporting operations and persistent memory plus shared records retaining the evidence behind earlier decisions.

Quoted contributions:

> • We present a pioneering study of process-level autonomous RL as a crucial component of future RSI, analyzing the challenges of sustaining supervision and research within an ongoing RL experiment.
> • We introduce AutoRL, a multi-agent framework in which Perceptors monitor training and signal the need for research. Proposers discuss diagnoses and refine interventions using shared evidence. The Orchestrator reviews and applies their recommendations, while Perceptors observe the effects to inform subsequent research and adjustment.
> • Experiments show that AutoRL sustains unattended RL monitoring and research, delivering continued gains over static recipes and a general agent. Behavioral analysis reveals that current agents can monitor training and dynamically adjust recipes, but are limited in delivering fundamental methodological breakthroughs in our experiments.

The authors add they believe AutoRL "is not the only framework or organizing form for autonomous RL, but we hope it can become a pioneering agentic behavior research for developing future RSI."

## Task and monitoring loop (Section 2 / 2.1)
**Covers:** Section 2 AutoRL through 2.1 Task and Monitoring Loop, including Equation (1) and Figure 2

Given an initial model, training data, objectives, a resource budget, and authorized tools specified by the researcher, AutoRL automates training supervision and investigates improvements within this task. It aims to reduce the need for continuous human monitoring and intervention while improving the model under a fixed evaluation protocol.

| Training core (Autonomous RL) | Agent supervision alongside it |
|---|---|
| Rollout generation (TRAIN trajectories), reward computation (training rewards), policy update (optimize the policy), periodic evaluation / checkpointing | Four Perceptors monitor optimization (& stability), rollouts (rewards & behavior), evaluation (performance & failures), efficiency (progress & resources); three Proposers diagnose and refine; Orchestrator controls execution |

Loop order stated in the chunk:

1. Orchestrator launches the main training run.
2. Four Perceptors monitor optimization, rollouts, evaluation, and efficiency.
3. Signals of anomalies, degradation, or stagnation trigger three Proposers to independently diagnose, challenge candidate interventions, and refine proposals.
4. Orchestrator evaluates the recommendation and applies approved changes through an online hot update or checkpoint-based cold resumption, then confirms runtime activation.
5. Intervention records inform subsequent perception and deliberation, which continue alongside training; stopping or resumption occurs when needed for an approved change or failure recovery.

Research decisions adapt the active training run using current evidence and prior interventions. The k-th decision is denoted:

> a_k = F(E_k, H_k), (1)

where E_k contains the training observations and evidence used in the decision, H_k denotes retrievable training and intervention history, and a_k is the action taken after the Orchestrator's review. The procedure F is implemented by the specialized roles, evidence-based deliberation, and execution controls; the index k counts research decisions, while (r, s) identifies a training position by its run r and discrete step s.

Figure 2 (as captioned in the chunk): "Four Perceptors monitor training and diagnose problems. Three specialized Proposers discuss candidates, review evidence, and perform CPU-only checks to guide revision and selection. The Orchestrator reviews the recommendation, authorizes a HOT update or COLD checkpoint-based resumption, and confirms runtime activation. Shared records retain evidence, interventions, and checkpoint lineage." Shared records and memory list role histories, observations and research context, signals / patches / CPU check receipts, changes and actual activation, and parent checkpoints plus resumed runs.

## Evaluation highlights stated in this chunk
**Covers:** evaluation paragraph (Qwen3 / LongCat-Flash-Lite, nine benchmarks, 14.7-day run, candidate counts)

- Tasks and models: mathematical reasoning and agentic coding tasks with Qwen3 [Yang et al., 2025a] and LongCat-Flash-Lite [Liu et al., 2026].
- Qwen3-4B result: stronger trained models than static RL recipes and supervision by the native general agent, holding across all nine benchmarks and extending beyond mathematics to general knowledge and coding.
- Mechanisms named for the gains: repairing a flawed recipe and investigating a plateau lead to renewed gains (training records show this).
- Long run: during the 14.7-day coding-agent run, checkpoint-based recovery allows training to continue after 11 runtime failures; on SWE-related tasks, pass@1 rises from 52.29% to 65.13%.
- Scope and limitation: in the GPT-driven Qwen3-4B run, 131 initial candidates yield 20 deployed plans, all refining the existing recipe; three candidates attempt to redesign the learning rule, yet none reaches deployment — agents can monitor the training process and its evolving state, conducting local refinements and dynamically adjusting the recipe, but struggle to produce fundamental methodological breakthroughs in these experiments.

**Covers:** chunk "02-to-address-these-challenges-we-propose" (AutoRL proposal, contributions, Sec. 2 through start of Sec. 2.2); planned page 02-framework-task-loop.md
