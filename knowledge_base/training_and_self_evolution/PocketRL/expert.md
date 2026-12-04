> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]] | [[intermediate|Intermediate]]
# Expert Analysis: PocketRL: Training a 7B Language Model with Reinforcement Learning on One RTX 5090
## Claims vs. evidence
- Core memory claim is well-evidenced: 113 GiB to 18 GiB persistent for 7B.
  Optimizer state falls 56.74 GiB to 0.61 GiB; 28.37 GiB FP32 master
  is replaced by a 3.04 GiB rounding remainder, plus a shared 14.19 GiB
  16-bit inference copy reused for training.
- Gradient-retention claim is strong and mechanistically tested.
  At rank 128 ActGRA keeps 45.5% of squared norm vs 7.3% for LoGRA,
  close to the 7.35% Proposition 1 prediction for random projections.
  LoGRA needs rank 512 to match ActGRA at rank 32.
- Causality for the fitted basis is isolated cleanly. Swapping only Q
  for a random basis drops 1.5B MATH-500 avg@8 from 68.2% to 55.4% at update 500.
- Remainder claim is equally clean. Removing the 4-bit remainder drops
  MATH-500 from 69.05% to 60.9% at step 500, while 4-bit equals 8-bit/FP32.
  So 4-bit sufficiency is demonstrated, not assumed.
- Accuracy parity is supported but narrow.
  7B six-set mean: 43.0% ActGRA vs 41.8% LoGRA vs 40.1% Dense;
  MATH-500 79.9% vs 77.6% vs 76.1%.
  1.5B: 32.9% vs 32.5% vs 30.3%.
  27B ActGRA lifts base 47.87% to 64.7% mean, MATH-500 80.85% to 94.3%.
- Cost claim is measured but method-dependent.
  Full 7B run costs $4.71 in 7.3 h on 1x5090; 100 steps cost $1.40,
  78% below Oat at $6.42; 27B costs $23.59 per 100 steps,
  77% below LoGRA at $102.82.
  Workload is fixed (16 prompts x 8 answers x 3,000 tokens),
  cheapest of 5090/H100 configs, scaled from ten timed steps.
- Released-model comparison (Figure 1: $4.71 vs $54 RePO-Zero
  to $1,077 PRIME-Zero at similar MATH-500) mixes measured cost
  against author-disclosed totals, Table 5 rate multiplication,
  and profile-and-extrapolate where runtime is missing.
  Directionally persuasive, not apples-to-apples.
- "Dense performs worse than ActGRA" at both 1.5B and 7B is reported
  honestly but weakly explained. The noise-regularization hypothesis
  (low-rank restriction reduces fitting to sampled-reward noise)
  is plausible but untested against optimizer or hardware confounds.
## Genuinely new vs. repackaged
- Genuinely new combination: activation-fitted QR basis
  (Z = (1/sqrt(N)) Omega X_fit, Z^T = QR) plus shared BF16
  train/inference weights plus 4-bit stochastic rounding remainder
  plus compressed RowAdam-style update (S = GQ, scale c = k/r,
  refit every 8 steps with M Q_old^T Q_new).
- ActGRA fitting logic is a real advance over LoGRA.
  Random +/-1/sqrt(r) discards most norm by construction
  (E[rho] = r/k), while ActGRA exploits G = Gamma^T X
  lying in activation span, with bound
  rho >= 1 - (||Gamma||_op^2 ||X - XQQ^T||_F^2 / ||G||_F^2)
  and exact recovery rho = 1 when rank(X) <= r.
- Theory scaffolding (Props. 1-3, Halko tail factor
  (r-1)/(r-q-1), isotropic-gradient Prop. 3, invariance
  UO(QO)^T = UQ^T) is solid but largely imported
  randomized-algebra applied to G = sum_t g_t x_t^T.
- Remainder is an engineering refinement, not a new principle.
  Prior work stochastically rounds weights directly; FlashOptim rounds
  correction to 8/16 bits; Bonin uses error diffusion for binary weights.
  PocketRL's delta is applying sround to the quantized remainder count.
- System savings (no offload; 22.5 GiB peak 7B on 1x5090 vs 2-4 GPUs
  for others; 27B on 4x5090 where others OOM on 8; 61% faster than TRL,
  1.8 h vs 4.6 h per 100 steps on 1xH100) come from weight
  sharing and rank-128 compression — known levers, composed well.
- Algorithmic base is borrowed: Dr. GRPO, Flora-style momentum carry,
  LoGRA RowAdam per-row second moment. Positioning against LoRA/QLoRA,
  GaLore, Flora, and Oat/verl/OpenRLHF/TRL is fair and well scoped.
- Provenance tempers novelty claims: agent-built codebase from the
  Autonomous Research Program, human-reproduced with more models
  and seeds. Credible, but suggests search-discovered consolidation
  rather than first-principles derivation.
## Weaknesses and blind spots
- Evaluation breadth is the largest gap by the authors' own admission:
  six math sets, one family (Qwen2.5-Math 1.5B/7B, Qwen3.8-27B),
  8,552 level 3-5 MATH training problems, avg@8 at temperature 1.
  No code, tool use, chat, multilingual, or safety behavior.
- Baselines use uneven hardware: Dense 7B runs on 2xH100 while
  ActGRA/LoGRA run on 1x5090. The surprising Dense deficit
  (40.1% vs 43.0%) cannot be separated from optimizer, precision,
  and system differences.
- Sample size is thin for a cost-accuracy headline: three seeds
  (42, 7, 101), 500 updates at 7B, 700 at 1.5B, 100 at 27B.
  Standard errors (~0.2-0.7%) leave 0.4-1.2% ActGRA-vs-LoGRA gaps
  meaningful but not overwhelming; AIME subsplits carry multi-point noise.
- Hyperparameter fragility is underplayed. Rank is robust
  (68.2% at 128 vs 67.7% at 32) but learning rate is not
  (68.8% at 4e-6, collapse to 51.7% at 1e-5).
  Predicted-KL controller underperforms default (65.9% vs 68.2%);
  LoRA crashes at 2e-4. The operating window is narrow.
- Cost accounting is volatile: equal-weighted mean of Vast.ai, RunPod,
  AutoDL, Lambda quotes from 25 Nov 2026; 5090 mean $0.645/hr
  vs H100 SXM $3.282/hr. A 44% time penalty (7.6 to 10.9 h)
  traded for a 72% cost cut ($24.79 to $7.01) flips quickly
  if 5090 scarcity or datacenter pricing shifts.
- Missing systems breakdown: QR refit every 8 steps, sketch overhead,
  and shared-weight inference throughput effects are folded into
  step times but not isolated. Table 1 covers persistent memory only,
  not transient activation peaks under 4,096 context / 3,000-token rollouts.
- Behavioral side effect noted but unexplored: all methods shorten answers
  vs ~1,100-token base (7B MATH-500: 593 ActGRA vs 625 LoGRA/Dense;
  1.5B: 648 vs 672/673). Shorter may mean efficiency or reward-hacked
  brevity — not tested.
## Applicability
- Direct fit: RLVR/GRPO post-training on math or verifiable-reward tasks
  with 1-4 consumer GPUs. Recipe (rank-128 ActGRA on attention+MLP,
  BF16 + 4-bit remainder, shared weights, lr 1e-6, refit every 8)
  is copy-pasteable from Algorithm 1 and Table 4.
- Indirect fit: memory-constrained fine-tuning broadly — optimizer-state
  compression via activation span plus sub-byte error compensation
  generalizes beyond RL to SFT/DPO where updates are small
  relative to BF16 gaps.
- Not fit: large-scale frontier runs where H100 throughput, multi-node
  bandwidth, or non-math generalization dominate. 27B still needs 4x5090
  at 27.6 GiB/GPU and 9.1 h per 100 steps; beyond 27B is untested.
- **Relevance to my work**
  - AI/ML engineering: trial the two memory patterns separately —
  activation-fitted projection (dr + d + kr vs 2dk per matrix)
  and 4-bit remainder instead of FP32 master (2.5 bytes/weight) —
  on an existing 7B RLVR or SFT loop before adopting full PocketRL.
  - Agentic systems: closest transfer is verifiable-reward RL on tool-use
  or multi-step math/code subskills; do not assume transfer to open-ended
  dialogue, browsing, or long-horizon credit assignment where reward noise
  differs from MATH boxed-answer grading.
  - Elisity data platform: reuse the cost methodology — cheapest feasible
  GPU config per workload, ten-step profile scaled to full run,
  multi-provider rate averaging — for internal training and batch-inference
  cost benchmarking under fluctuating spot prices.
  - Elisity data platform: 1x5090-class training ($1.40 per 100 RL steps,
  $4.71 full 7B run) makes nightly retraining or per-customer specialization
  affordable, but only after validating on non-math enterprise data —
  current evidence does not cover that shift.
## What this changes
- It resets the floor for credible RLVR: 7B math RL no longer needs
  2-16 datacenter GPUs with offload. One 32 GB consumer card
  at 22.5 GiB peak suffices with no observed accuracy loss.
- It shifts the bottleneck narrative from "bigger clusters" to
  "better-suited subspaces": 45.5% vs 7.3% retention at equal rank
  shows random sketching left most signal on the table.
- It makes sub-byte training state respectable: 4-bit remainder matching
  FP32 master (vs 69.05% to 60.9% collapse without it) suggests FP32
  masters are overkill for small-update regimes, with implications
  for optimizer and checkpoint design.
- It does not change algorithm choice: Dr. GRPO, avg@8 eval, and 16x8
  rollouts are held fixed, so gains are orthogonal to — and composable
  with — reward-design advances from SimpleRL-Zoo, DAPO, and peers.
## Verdict
- Well-executed systems paper: real compression insight, unusually clean
  ablations for both innovations, honest limitations. Weakest link is
  external validity — math-only, single family, rental-price-sensitive
  costs, hardware-mismatched Dense baseline.
- For resource-constrained math/reasoning RLVR, evidence justifies
  replication now; for general post-training, treat ActGRA and remainder
  as proven components awaiting out-of-domain confirmation.
- **trial**
