[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Framework / Environment Optimization Targets Closed-Loop
**In one sentence:** The chunk's comparison table classifies prior frameworks by which targets they optimize (weights vs harness/skills vs text memory) and which closed-loop controls they have, showing only GUARD combines harness-plus-memory optimization with paired regret ranking (Δhurt,t + Δgap,t) and a non-regression gate while updating zero model weights.
## Key points
- The table's optimization-target columns are Weight Updates, Harness & Skills, Text Memory, Regret Ranking, Annealed Budget, and Non-Regr. Gate, with GUARD marked ✗, ✓, ✓, ✓, ✗, ✓ respectively.
- Only weight-optimizing rows are MLGym / PostTrainBench [29, 34], Absolute Zero / R-Zero / Agent0 [60, 13, 46], and Context Language Models (CLM) [36]; GUARD updates zero model weights per footnote g.
- GUARD's row lists scalability as 𝑂(𝑇𝑀𝑄)/𝑂(𝑇𝑄); 𝑂(1) ctx. and mechanism as "Non-parametric regret-guided RSI: Δhurt,𝑡 + Δgap,𝑡 priority, [iff] guards, 𝑚+/𝑚− pool, Soft-HURT gate".
- RRSI [45] is the only other row with both Regret Ranking ✓ and Annealed Budget ✓, with an "Annealed edit budget, critic & pruner, score-band gate (within 𝛿band of the best score)" and 𝑂(𝑇𝑄)/𝑂(𝑇𝑄); 𝑂(1) ctx.
- GEPA †f [1] uses "Reflective prompt evolution with per-instance Pareto archive (no [iff])" and maintains "an instance-Pareto archive without an incumbent non-regression promotion gate" per footnote f.
- Under pure claude-opus-5-5 with 𝑀=2 prior-free, GUARD ranks first on overall Task (0.870 vs. 0.866 RRSI, 0.861 Hermes+, 0.861 Meta-Harness, 0.858 GEPA, 0.347 𝑊0; +0.523 lift), Recall (0.871), and Evolve (0.458 vs. 0.431–0.454), with sole-lowest memory pollution (0.167) and 0.000 procedural pollution.
- Under pure gemini-3.8-flash, GUARD lifts Task from 0.371 (𝑊0) to 0.852 with Mechanism 0.840, ties lowest memory pollution (0.167), and leads PC03 latent rule induction (0.748 vs. 0.653 RRSI, 0.645 Meta-Harness, 0.510 GEPA; +9.5 to +23.8pp).
- On hosted EvoHarnessBench and Drift Gauntlet (single-model Gemini 4 for every role), RRSI does single-candidate recursive self-critic diagnosis without paired priority ranking or Soft-HURT gating, while GEPA (𝐾=2, 4,200-char prompt cap on Drift Gauntlet) and Meta-Harness (𝐾=2) evaluate candidates on each stage/block's visible adaptation tasks.
---
## Framework comparison table
**Covers:** framework rows Reflexion through GUARD with optimization-target flags, scalability, and update mechanisms

| Framework / Environment | Weight Updates | Harness & Skills | Text Memory | Regret Ranking | Annealed Budget | Non-Regr. Gate | Scalability (Work / Depth; T-Ctx.) | System Design & Update Mechanism |
|---|---|---|---|---|---|---|---|---|
| Reflexion / ExpeL / AWM [38, 59, 43] | ✗ | ✗ | ✓ | ✗ | ✗ | ✗ | 𝑂(𝑇𝑄)/𝑂(𝑇𝑄); 𝑂(𝑇) mem. | Episodic verbal buffers, insight extraction, & workflow memory |
| Voyager / MemGPT / WikiSkill [42, 31, 40] | ✗ | ✓ | ✓ | ✗ | ✗ | ✗ | 𝑂(𝑇𝑄)/𝑂(𝑇𝑄); 𝑂(𝑇) lib. | Skill libraries & append-only wikis; skill edits gated on validation score |
| Dynamic Cheatsheet / ACE / ReasoningBank [39, 56, 30] | ✗ | ✗ | ✓ | ✗ | ✗ | ✗ | 𝑂(𝑇𝑄)/𝑂(𝑇𝑄); 𝑂(𝑇) ctx. | Test-time cheatsheets, incremental context updates, & trace memory |
| DSPy / TextGrad / EvoPrompt [18, 53, 11] | ✗ | ✗ | ✓ | ✗ | ✗ | ✗ | 𝑂(𝑇𝐾𝑄)/𝑂(𝑇𝑄); 𝑂(1) ctx. | Scalar-objective, textual-gradient, or evolutionary prompt search |
| TextReg [10] | ✗ | ✗ | ✓ | ✗ | ✗ | ✗ | 𝑂(𝑇𝑄)/𝑂(𝑇𝑄); 𝑂(𝑇) bank | Regularized text updates filtering low-recurrence patches & length (requires GT) |
| GEPA †f [1] | ✗ | ✗ | ✓ | ✗ | ✗ | ✗ | 𝑂(𝑇𝐾𝑄)/𝑂(𝑇𝑄); 𝑂(𝑇𝐾𝑄) front. | Reflective prompt evolution with per-instance Pareto archive (no [iff]) |
| Hermes+ (PAST-Bench) [50] † | ✗ | ✓ | ✓ | ✗ | ✗ | ✗ | 𝑂(𝑇𝑄)/𝑂(𝑇𝑄); 𝑂(𝑇) mem. | Cross-session personal-agent memory & skill persistence |
| MemToolAgent (EvoHarnessBench) [17] † | ✗ | ✓ | ✓ | ✗ | ✗ | ✗ | 𝑂(𝑇𝑄)/𝑂(𝑇𝑄); 𝑂(𝑇) skills | Continual skill & tool-memory accumulation across evolving stages |
| MLGym / PostTrainBench a [29, 34] | ✓ | ✗ | ✗ | ✗ | ✗ | ✗ | GPU train; 𝑂(𝑇) | Containerized ML workspaces & autonomous post-training |
| Absolute Zero / R-Zero / Agent0 d [60, 13, 46] | ✓ | ✗ | ✗ | ✓ | ✗ | ✗ | RL grads; 𝑂(𝑇) | Zero-data RL self-play via code-executor or majority-vote rewards |
| Context Language Models (CLM) [36] | ✓ | ✗ | ✓ | ✗ | ✗ | ✗ | RL grads; 𝑂(1) ctx. | RL-trained intra-episode context-file editing with efficiency gating |
| ADAS / AFlow / DGMe [12, 55, 58] | ✗ | ✓ | ✗ | ✗ | ✗ | ✗ | 𝑂(𝑇𝐾𝑄)/𝑂(𝑇𝑄) GT; 𝑂(𝑇) | Archive / MCTS agent-code evolution scored on validation ground truth |
| AutoHarness b / Self-Harness [22, 57] | ✗ | ✓ | ✗ | ✗ | ✗ | ✓ | 𝑂(𝑇𝐾𝑄)/𝑂(𝑇𝑄); 𝑂(𝑇) tests | Code-harness synthesis; regression-test gating in Self-Harness |
| Meta-Harness [20] † | ✗ | ✓ | ✓ | ✗ | ✗ | ✗ | 𝑂(𝑇𝐾𝑄)/𝑂(𝑇𝑄); 𝑂(𝑇𝑄𝐻) log | Agentic search over harness code & memory using prior traces |
| RSIBench-Data / RSIGym c [25, 26] | ✓ | ✓ | ✗ | ✗ | ✗ | ✗ | Shared-$ budget | Everything-as-a-Service (EaaS) under a shared dollar budget |
| RRSI † [45] | ✗ | ✓ | ✓ | ✗ | ✓ | ✗ | 𝑂(𝑇𝑄)/𝑂(𝑇𝑄); 𝑂(1) ctx. | Annealed edit budget, critic & pruner, score-band gate (within 𝛿band of the best score) |
| Harness2 [49] | ✗ | ✓ | ✓ | ✗ | ✗ | ✗ | 𝑂(𝐾𝑄) probe; 𝑂(𝑄) lib. | Per-task online Propose–Probe–Compose from 𝑊0 + continual improver library |
| GUARD (Ours) g | ✗ | ✓ | ✓ | ✓ | ✗ | ✓ | 𝑂(𝑇𝑀𝑄)/𝑂(𝑇𝑄); 𝑂(1) ctx. | Non-parametric regret-guided RSI: Δhurt,𝑡 + Δgap,𝑡 priority, [iff] guards, 𝑚+/𝑚− pool, Soft-HURT gate |

Footnotes verbatim from chunk:
- "a Optimizes model weights/hyperparameters under fixed agent code. b Synthesizes action-blocking code harnesses around frozen weights; Self-Harness [57] gates on regression tests. c Exposes training, rollout, evaluation, and sandboxes under a shared budget. d Also Self-Challenging Agents [62]; curriculum RL targets solver uncertainty or code-verified tasks instead of per-criterion Δhurt across playbooks. e Mutates Python agent workflows or coding-agent repositories (SWE-bench/Polyglot in DGM) against ground-truth validation scores. f GEPA maintains an instance-Pareto archive without an incumbent non-regression promotion gate. g GUARD updates zero model weights (though its abstract interface accommodates adapter/data engines); every reported run uses reference-free checklist self-review, paired criterion regret ranking Δhurt,𝑡 + Δgap,𝑡, fixed un-annealed budgets, and Soft-HURT gating."

## Model-identical control suites
**Covers:** two complete 12-family, six-arm model-identical suites plus hosted-bench configurations

- Purpose stated in chunk: "To confirm that GUARD's gains on PAST-Bench do not rely on a stronger teacher optimizer (claude-opus-5-5 distilling for a gemini-3.8-flash solver), we also executed two complete 12-family, six-arm model-identical suites in which solver, distiller, critic, and grader all use the exact same model."
- Competitor configurations named in chunk: "single-trajectory sessions without a validation split", "GEPA [1] evolves instructions via 𝐾 = 2 reflective candidates with per-episode Pareto tracking", and "Meta-Harness [20] proposes 𝐾 = 2 candidate rewrites of both files from accumulated trajectories and keeps the higher self-scored state."
- Pure claude-opus-5-5: "GUARD (𝑀=2 prior-free) ranks first on overall Task (0.870 vs. 0.866 RRSI, 0.861 Hermes+, 0.861 Meta-Harness, 0.858 GEPA, and 0.347 𝑊0; +0.523 lift over 𝑊0), Recall (0.871), and Evolve (0.458 vs. 0.431–0.454), and achieves the sole lowest memory pollution among all persistent arms (0.167 vs. 0.208 on Hermes+/GEPA and 0.250 on RRSI/Meta-Harness; 0.000 procedural pollution)".
- Pure gemini-3.8-flash: "GUARD lifts Task from 0.371 (𝑊0) to 0.852 (with Mechanism 0.840 vs. 0.829–0.835 on Meta-Harness/GEPA/RRSI), ties for the lowest memory pollution (0.167 vs. 0.194 on RRSI; 0.000 procedural pollution), and leads multi-session latent rule induction (PC03: 0.748 vs. 0.653 RRSI, 0.645 Meta-Harness, and 0.510 GEPA; +9.5 to +23.8pp)."
- Hosted benches: "On hosted EvoHarnessBench and Drift Gauntlet (both under single-model Gemini 4 for every role), RRSI performs single-candidate recursive self-critic diagnosis (Failure Mode Diagnosis) and rewrites the harness at each stage or continual block without paired priority ranking or Soft-HURT gating, while GEPA (𝐾 = 2, 4,200-char prompt cap on Drift Gauntlet) and Meta-Harness (𝐾 = 2) evaluate candidates on each stage/block's visible adaptation tasks."
- Chunk closes with: "Table B.2 | Per-arm adaptation configuration across the unified six-arm suite. All evolving arms share identical solver and optimizer/reviewer models within each benchmark (§5). Final hosted chars report the Stage-v3 playbook/memory length on hosted EvoHarnessBench."
