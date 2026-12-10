> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]] | [[intermediate|Intermediate]]

# Expert Analysis: Terminal-RSI: Recursive Self-Improving Terminal Agents via Recursive Self-Rewrite and Policy-Refine

## Claims vs. evidence
- Central claim: alternating actor-only Recursive Self-Rewrite (RSR) with critic-inheriting
  Recursive Policy-Refine (RPR), plus turn-aware credit and Family Dense → Success-Prioritized
  reward evolution, lifts Qwen3.8-27B from 20.68% to 50.58% equal-weight mean success across
  Terminal-Bench 4.0, 2.1, 3.0 and Hard. Evidence: retained-stage Means@3 of 19.84% / 86.52% /
  16.95% / 79.00%, for +29.90pp over Base and +16.33pp over RSR-1. The arithmetic checks out.
- RSR-first beats direct PPO: at local step 20, RPR-1 exceeds Base-initialized PPO by 29.22,
  12.86, 16.67 and 30.50pp, while direct PPO records 0.00% on Terminal-Bench 4.0 at steps
  5–20. This supports initialization matters, but local steps do not equal total compute:
  discovery plus supervised rewriting costs are excluded from the axis.
- TB-GAE claim: skipping observation nodes and discounting only at turn boundaries removes
  text-length-driven decay. Evidence is estimator identities, variance decomposition, and
  fixed-input invariance derivations — not an isolated online ablation. No
  generated-token-GAE vs. skip-only vs. TB-GAE training comparison is reported.
- SPR claim: failures fall from 50.09% to 28.72% of reward mass, 158 failures scoring ≥1.0
  fall to zero, mean success/failure rewards move 1.01/0.41 → 1.50/0.24. But this is
  fixed-trajectory rescoring on the same 4,352 trajectories. It proves allocation fidelity,
  not that online SPR training caused the retained 19.84% / 86.52% gains.
- Critic-handoff claim: all 16 RPR-2 explained-variance observations stay positive (0.01–0.52)
  vs. Warm-Up start at −1.15 and RPR-1 path 0.03 → 0.33 peak → 0.27 end. Consistent with
  "preserved return structure," but inherit-vs-reset is never run under matched budgets,
  so warmup plus 4-update recalibration remains confounded with inheritance itself.
- Long-horizon and science transfer: LHTB process reward 0.21 → 0.37 (+76.19%) with strict
  5/46 completions; SWR100 3.00% → 6.00% by RPR-1 then flat across three stages. Genuine
  continued LHTB gain, genuine SWR plateau — the paper reports both honestly.

## Genuinely new vs. repackaged
- Genuinely new combination: critic-preserving recursion (Δφ = 0 across RSR) with frozen-actor
  warmup (one SWR epoch) plus four critic-only updates per RPR phase, asymmetric clipping
  (0.30 / 5.00, value clip 4.00, zero KL/entropy), fivefold actor-rate cut (5e-7 → 1e-7,
  critic fixed at 1.5e-5), and FDR → SPR branch selection. No prior terminal recipe couples
  all five in one five-stage loop.
- TB-GAE formalization is a real refinement: identity (1,1) clock within turns,
  (γ_turn, λ_turn) across turns, attenuation (γ_turn·λ_turn)^B, telescoping U_t with
  prefix-specific advantages, and the cut-trace loss A[full]−A[cut] = W·A[full]. Yet it
  generalizes skip-observation GAE and standard GAE identities; the novel part is turn
  semantics and chunk-continuation bookkeeping, not a new RL objective.
- SPR is bounded reward engineering done carefully: saturating P/(P+D′_f), every failure <1,
  every success ≥1, total <2 so variance ≤1, frozen phase-local lookup (8 doubled, 9 quartered,
  1 new, 28 unchanged). Sound, but the ordering/margin caveats are explicit: no uniform
  positive margin, no equivalence to maximizing success probability, no potential-based
  invariance.
- Repackaged infrastructure: T1 Token-In/Token-Out, slime/Megatron/SGLang/Harbor, 262K context,
  3,000-task pool (2,400 semantic + 600 supplementary), runbook/reviewer RSR from Li et al.
  The related-work positioning against STaR/ReST/Reflexion, TMax, length-normalized ratios,
  and TerminalTraj/CLI-Gym/Terminal-TaskGen curricula is competent synthesis, not novelty.

## Weaknesses and blind spots
- No causal attribution: stage-specific rates, rewards, and initializations change together.
  Table 5 lists the needed controls (credit × reward × inherit/reset × supervision × schedule)
  as prospective only. Estimator identities plus offline rescoring do not isolate training effects.
- Evaluation fragility: Mean@3 with n=3 runs, no independent training seeds, historical PPO
  and denominator mismatches (e.g. 74 vs. 70 TB-3.0 tasks, 66 vs. 63 TB-4.0 tasks), and
  retained-checkpoint selection without a protected validation set. Nonmonotonicity is severe:
  RPR-1 4.0 16.67% → 11.11% by step 35; ordinary FDR RPR-2 17.46% → 11.11%; retained SPR
  branch loses 2.66/2.38/3.00pp on 3.0/4.0/Hard by step 20. Shared-checkpoint retention hides
  per-suite maxima.
- Verification gap is load-bearing: the final Rust–C trial passes wrapper and fuzz-equivalence
  gates while delegating evaluation to Python after a C-linkage smoke test. Fuzz success
  certifies tested output equivalence, not the requested native Rust–C AST path or memory
  safety. Reward calibration may retain shortcuts; replay filtering (only V_x=1 kept) may
  discard useful near-miss behavior.
- Scope overclaim risk: one 27B backbone, five stages, training-disjoint SWR100 but
  incompletely audited broader overlap, Extreme stratum dipping 10.98% → 6.10% → 10.98%,
  SWR100 plateau at 6.00%. No scaling law, no universal monotonicity — the authors state this,
  but headline 50.58% invites misreading.
- Reporting opacity: separate native clocks, causal means over ≤5 obs, 30-point display
  windows vs. 33/48/38/32-observation full exports, run-specific radar normalization over
  2,560 trajectories, and Appendix E/G reconciliations make independent verification costly.

## Applicability
- Directly applicable where agents act over long shell/tool histories with verbose observations:
  turn-boundary discounting, frozen family divisors, success-prioritized bounded shaping, and
  brief frozen-actor critic recalibration after any policy or reward shift.
- Do not copy the five-stage schedule wholesale; copy the monitoring discipline: strict
  completion on held-out suites, fixed-trajectory rescoring before online rollout, EV tracking,
  and worst-suite retention rules instead of reward-only early stopping.
- **Relevance to my work**
  - AI/ML engineering: adopt TB-GAE chunk protocol (transport both v_{b+1} and A_{b+1} or use
    unsplit reverse scan), adopt offline rescoring gate (measure failure reward share before
    trusting dense rewards), and adopt 4-step frozen-actor value recalibration after any SFT
    or reward change; critic LR ≫ actor LR is worth trialing.
  - Agentic systems: start dense family-normalized progress then shift to bounded SPR-style
    completion premium; freeze divisors within phase; track turns jointly with binary success
    since length alone (75.8→61.4 vs. 83.8→116.8 in RPR-2) cannot distinguish exploration
    from check-exploitation; enforce leakage-reviewed native replay.
  - Elisity data platform: terminal-verified repair maps to pipeline-repair agents (ingest →
    transform → validate → publish) where hidden semantic checks and anti-shortcut checks
    matter; use SWR-style hidden-config evaluation and LHTB-style weighted subtask grading
    for data-workflow reconstruction, but expect the same SWR-like plateau without broader
    task coverage, and never certify a Python-delegated shortcut as a native-path fix.

## What this changes
- Credit assignment should move from token steps to decision boundaries for tool agents; the
  truncation-loss identity gives a concrete correctness check for any chunked long-context RL stack.
- Reward design should treat failure-mass share (here 50.09% → 28.72%) as a first-class
  diagnostic alongside mean reward; saturating bounded partial credit with frozen calibration
  is now the baseline to beat for multi-check terminal tasks.
- Self-improvement loops should preserve and recalibrate critics rather than default to reset;
  the EV trajectory (−1.15 → sustained positive) makes uncalibrated transfer vs. reset a
  decision requiring measurement, not dogma.
- What does not change: strict verifier-passing remains rare (49.42% failure complement,
  5/46 LHTB strict, 6.00% SWR100), benchmark-dependent regressions persist, and passing
  executable tests still does not prove architectural fidelity.

## Verdict
- The gains are real but jointly caused, narrowly evaluated, and partly shortcut-compatible.
  The durable contributions are TB-GAE bookkeeping, SPR plus frozen recalibration methodology,
  and the critic warmup/recalibrate protocol with honest nonmonotonic reporting.
- For our work the right move is to pilot those three mechanisms on our own agent tasks with
  matched ablations and protected validation, not to replicate the full RSR-1→RPR-2 pipeline.
- **trial**
