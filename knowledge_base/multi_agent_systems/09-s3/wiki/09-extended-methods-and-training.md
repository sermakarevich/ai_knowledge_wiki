> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Extended methods: models and training
**In one sentence:** Appendix A fixes the full training setup — Qwen3-0.6B for aggregation and Qwen3-1.7B for exploration with 200 RL updates, scripted-demo warm starts, solo/no-communication/supervised baselines, a frozen 32-problem eval protocol, and an additive score-centering correction for off-policy drift.
## Key points
- Information aggregation uses Qwen3-0.6B with thinking on, 8,192 work tokens plus 1,024 for the final answer per agent; decentralized exploration uses Qwen3-1.7B with thinking on, all reasoning retained in history, and 8,192 work tokens plus one final token per agent.
- Both tasks run 200 RL updates: aggregation uses 32 problems × eight four-agent teams (256 teams per update); exploration uses 16 problems × eight teams (128 teams); the matched solo learner uses 32 single-agent episodes per problem for the same 512 agent trajectories per update.
- Collection is asynchronous off-policy with up to 196 teams or 784 solo episodes in flight and rollouts lagging the trained policy by up to four updates; learning rates are 5 × 10−7 (aggregation) and 2.5 × 10−7 (exploration).
- Exploration RL starts from scripted-demo fine-tuning: four scripted explorers run depth-first search in depth-2 trees (121 rooms), announce branches, report exhausted branches, read messages, and back out of teammate-reported empty branches; fine-tuning runs 50 updates, then RL uses harder depth-3 trees.
- Baselines are solo-trained best-of-N (same problems, same trajectory count, per-agent allowance, success if any of N copies reaches the exit), a no-communication team-reward control, and online supervised fine-tuning on successful teams for aggregation (imitates all actions in successful teams including redundant messages, zero weight to failed teams).
- Evaluation freezes a held-out set of 32 problems per task disjoint from training, tests team sizes N ∈ {1, 2, 4, 6, 8, 12, 16} with six seeds, fresh names per episode, and training allowance per agent, reporting mean ± standard error across seed means plus token efficiency SR · N L/T̄.
- Off-policy mismatch from mixed precision/quantization plus update lag is handled with IcePop masking (tokens with importance ratios outside [0.2, 5.0]) plus additive score-centering correction with K = 32 sampler draws; the cheaper aggregation model skips mixed precision in inference and disables SC.
---
## Models and training config
**Covers:** Appendix A, Models and training paragraph

| Setting | Information aggregation | Decentralized exploration |
|---|---|---|
| Model | Qwen3-0.6B, thinking on | Qwen3-1.7B, thinking on, all reasoning retained in history |
| Per-agent allowance | 8,192 work tokens + 1,024 final-answer tokens | 8,192 work tokens + one final token |
| RL updates | 200 | 200 |
| Problems × teams per update | 32 problems × eight four-agent teams = 256 teams | 16 problems × eight teams = 128 teams |
| Learning rate | 5 × 10−7 | 2.5 × 10−7 |
| In-flight cap (exploration) | — | 196 teams or 784 solo episodes |
| Max rollout lag | — | 4 updates, "as in asynchronous off-policy RL for LLMs" |

Solo-learner matching: "32 single-agent episodes per problem, for the same 512 agent trajectories per update as an exploration team learner." Appendix I lists settings and numerical precision.

## Demonstrations for decentralized exploration
**Covers:** Appendix A, Demonstrations paragraph

- Purpose: "So that RL starts from a policy that uses the search tree and message tools validly, we first fine-tune on scripted demonstrations."
- Scripted team: four explorers run depth-first search in a depth-2 search tree (121 rooms), "announce which branch they are taking at each junction, report exhausted branches, read messages, and back out of branches a teammate reported as empty (Appendix L)."
- Planner constraint: "communicates verified dead ends and uses only what each agent could have observed or read."
- Solo matched demos: "the same search trees and random seeds, with four explorers that do not communicate."
- Schedule: "Each fine-tuning stage runs for 50 updates. RL then uses harder depth-3 search trees."
- Initialization: "The no-communication and individual-reward exploration controls start from the same fine-tuned team policy; separate social and solo runs start from the base model."

## Baselines
**Covers:** Appendix A, Baselines paragraph (Table 1 conditions)

- Main exploration comparison is solo-trained best-of-N: "It sees the same problems and the same number of agent trajectories per update as the team learner, but each trajectory is a single agent rewarded for its own success, grouped with the other 31 attempts at the same problem."
- At evaluation: "we run N copies independently with the same per-agent allowance as the team, and count a success if any copy reaches the exit."
- No-communication control: "keeps the team reward but removes messaging, which separates the value of talking from the value of the team objective."
- Aggregation control: "performs online supervised fine-tuning on successful teams, a training signal related to rejection sampling, expert iteration, and recent multi-agent self-improvement." It "imitates all generated actions in successful teams, including redundant messages, and gives failed teams zero weight."
- "Information aggregation has no no-communication or solo baseline, since no agent can succeed alone."

## Evaluation protocol
**Covers:** Appendix A, Evaluation paragraph

- "We evaluate starting policies and final policies after 200 updates on a frozen held-out evaluation dataset of 32 problems per task, disjoint from training (Appendix H)."
- Grid: "For each policy and team size N ∈ {1, 2, 4, 6, 8, 12, 16}, we use six evaluation seeds with one team or population attempt per problem per seed, fresh names in every episode, and the training allowance per agent."
- Reporting: "We report the mean and standard error across the six seed means."
- Token efficiency: "solve rate divided by the fraction of the team's allowance spent, SR · N L/T̄, where T̄ is the mean number of tokens generated by the entire population, failures included."
- Traces: "Training traces track reward, success, token use, and communication over the course of training."
- Message graphs: "From every episode we build the directed message graph and measure outgoing-delivery concentration, reciprocity, and room overlap."
- Statistics: "Tests are paired, two-sided t tests on the six seed means, and dz is the standardized paired effect. Bonferroni correction is applied within pre-specified families that group contrasts by analysis, task, metric, team size, and comparison type; tests at different team sizes are pointwise. Table 9 lists the main comparisons and each family's size."

## A.1 Score centering and off-policy training
**Covers:** Appendix A.1 (Eqs. 6–8)

- Engines differ: "Inference and training use separate engines and numerical precisions."
- Exploration inference: "model weights use blockwise FP8 quantization and the KV cache uses FP8 E4M3 with computed scales; activations use BF16."
- Training: "BF16 forward and backward computation with FP32 optimization parameters, AdamW states, and gradient reduction."
- Aggregation inference: "uses BF16 model weights and activations, with FP32 optimization and gradient reduction during training."
- Async: "we run training and inference asynchronously with in-flight updates: inference continues collecting episodes while the trainer updates, with a maximum accepted lag of four updates."
- Mismatch: "These numerical differences and the lag between collection and training cause the sampling distribution µ to differ from the trained policy πθ."
- Fix: "To account for this mismatch, we use IcePop, which masks tokens with extreme importance ratios. However, masking introduces bias that leads to compounding drift during training. To remove this drift from the policy-gradient signal, we apply additive score-centering (SC) correction."
- Masked weight (Eq. 6): `wθ(a,c) = 1[0.2 ≤ πθ(a|c)/µ(a|c) ≤ 5.0] · πθ(a|c)/µ(a|c)`.
- SC gradient (Eq. 7): `g_t^SC = A_t [wθ(a_t,c_t) sθ(a_t,c_t) − bθ(c_t)]` where `sθ(a,c) = ∇θ log πθ(a|c)` and `bθ(c_t) = E_{u∼µ(·|c_t)}[wθ(u,c_t) sθ(u,c_t)]`.
- Estimator (Eq. 8): `bθ(c_t) = (1/K) Σ_{k=1}^{K} wθ(u_{t,k},c_t) sθ(u_{t,k},c_t)` with "independent token draws u_{t,k} ∼ µ(·|c_t)".
- "We use K = 32 in the decentralized exploration experiments. The draws and their sampler log probabilities are recorded during inference. The correction uses detached importance weights multiplying the score gradients."
- "Since the smaller information aggregation model is inexpensive to run, we do not use mixed precision in the inference engine and disable SC. Algorithm 1 in Appendix C gives the shared collection and team-weighting procedure."

## B Additional related work (fragment in chunk)
**Covers:** Appendix B opening paragraphs present in chunk

- "Decentralized partially observable Markov decision processes formalize cooperative decision-making with separate agent observations and decentralized policies; multi-agent reinforcement learning studies how such policies can be learned from shared experience and rewards."
- Chunk notes the paper's difference: agents "act from separate histories, but their actions include language-model tool calls and voluntary messages, and their shared policy must also work at team sizes not seen in training."
- "Classical multi-agent RL learns communication through differentiable channels, discrete referential games, targeted messages, learned gates that decide when to speak, and rewards for influencing others."
- "Credit assignment under a shared reward has been studied through difference rewards, counterfactual baselines, value factorization, and centralized critics, while independent PPO with…" (chunk cuts off here).
