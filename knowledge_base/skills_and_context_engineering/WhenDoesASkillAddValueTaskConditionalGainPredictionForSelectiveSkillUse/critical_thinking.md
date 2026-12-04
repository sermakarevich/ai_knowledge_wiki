> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Critical Analysis: When Does a Skill Add Value? Task-Conditional Gain Prediction for Selective Skill Use

## Claims vs. evidence

- Claim: skills often provide no benefit and can hurt while costing tokens. Supported in the paired profiles (e.g. ToolQA Qwen 265 helpful vs 35 harmful, GLM 177 vs 86, rest ties), but Table 2 shows Always-on beats Always-off on all 15 panels, so the honest claim is heterogeneous gain, not average harm.
- Claim: paired history improves gain-sign ranking in 12/15 panels over skill-only outcomes. Evidence is real but uneven: exceeds both no-outcome and with-skill-only references on only 10/15, and BigCodeBench is the clearest counterexample where lexical relevance beats the paired predictor on all three stacks.
- Claim: +4.3% mean success over rate-matched random activation in all 15 panels. Point estimates are uniformly positive, yet Figure 6 intervals include zero on several panels, and 14/15 success-gain intervals exclude zero only against Always-off, a weak baseline when Always-on wins 12/15 on success (63.12% vs 64.04%).
- Claim: theory links coverage, representation, and noise to error and regret (Theorem 1, Eq. 5–8). The decomposition is correct, but numerically vacuous at the headline setting: minimum noise term is ~1.109 for k=6, r=1 at δ=0.05 while |τ| ≤ 1, so it explains trade-offs without certifying any zero-threshold decision.
- Claim: 20.8% mean token savings vs Always-on. True for execution tokens only; bank construction, target encoding, and retrieval are excluded, so deployment ROI depends entirely on reuse under frozen agent/skill conditions the paper warns require rechecking.
- Strongest evidence is prospective: frozen Qwen-Turbo predictors retain +2% to +20% success gains over Always-off on unseen/shifted tasks, even as natural-shift BigCode AUROC falls to .502 — ranking and decision value separate under shift.
- Overall: direction of each claim holds, but magnitudes rest on Always-off comparisons, fixed-action bootstraps, and execution-only token ledgers; the matched-rate +4.33% is the most honest headline.

## Genuinely new vs. repackaged

- New framing: hold the agent fixed and predict incremental gain τ(t) = μ₁−μ₀ before execution, rather than routing across models or predicting skill-assisted success μ₁ alone. The 80%/80% vs 80%/40% example makes the distinction crisp.
- New protocol for agents: paired with/without-skill executions with repetitions as reusable bank, plus matched-use-rate advantage and its exact within-group (+0.61%) vs between-group (+3.72%) decomposition (Eq. 21).
- Repackaged machinery: cosine-weighted kNN local regression (Kpotufe 2011), two-response / T-learner difference of conditional means (Künzel et al. 2019), uplift and policy-learning regret framing (Shalit, Nie & Wager, Athey), and conformal-style abstention bands.
- The DeepSeek Harness pre-first-step gating plugin is useful engineering but a thin wrapper around Algorithm 1, not a modeling advance.
- Honest novelty test: remove the paired difference D̂ = μ̂₁−μ̂₀ and the matched-rate decomposition and little remains; keep them and the paper beats both skill-only kNN and binary self-judge on 12–15/15 panels.
- Bottom line: problem formulation and evaluation design are the contribution; estimator and theory are competent transfers from heterogeneous-effects literature to skill selection.

## Weaknesses and blind spots

- Finer task selection is mostly absent: within-group mean is 0.61% [0.37, 0.93], only ToolQA is reliable (3-agent mean 4.41%), BigCodeBench ranges −1.67% to −0.25%, and 10/15 within-group point estimates are non-positive or intervals include zero.
- Representation assumption fails its own test: TF–IDF beats text-embedding-3-small on 3/5 Qwen benchmarks, BigCodeBench 0.527→0.582 with identical paired history, confirming semantic similarity need not preserve benefit similarity and ε_φ is load-bearing.
- Sparse support undermines the headline method: BigCodeBench has 575 bundles, 86 focal groups with median size 3 including 29 singletons where the within-group term is exactly zero; group membership does not even fix the injected bundle.
- Retrospective bias: common k=6 rule harmonized after trajectory collection, LOTO evaluation excludes configuration selection, and all bootstrap intervals fix scores/actions, excluding refitting and new execution noise.
- Single-execution noise: Qwen/GLM headline panels use r=1, so D ∈ {−1,0,1}; observed-label AUROC then differs from expected-gain ranking by construction (¼ mass on ±1 when τ=0), inflating apparent ranking noise.
- Baselines flatter the result: self-judge enables >91% of tasks in 14/15 panels and adds 2.6–98.2% tokens including its routing call, making it close to Always-on; Ridge controls use separate embeddings and splits and are hard to compare.
- Threshold analysis is retrospective: Figure 3 triangles mark best success found after the sweep, so η tuning overstates deployable gains without a held-out validation split.
- Missing cost model: no latency, bank-refresh, or failure-mode analysis; single SpreadsheetBench panel (Qwen gain interval [−0.8, 5.5]) shows the method can be indistinguishable from skipping where base success is low (15.5% off).
- Scope is narrow: three closed stacks at temperature zero, five benchmarks, no unseen skills tested, agent or skill change invalidates the bank, and safety-critical trade-offs are explicitly out of scope.

## Applicability

- Use as a cheap skill router when skill tokens are large and tasks repeat within stable families; do not use as a per-task oracle where groups are tiny or bundles are heterogeneous.
- Prefer family-level gating first (the 3.72% allocation term), add kNN within-group selection only where ToolQA-like density exists (≥20–40 examples per skill with repeated pairs).
- Log paired outcomes (Y₀,Y₁), embeddings, weights, and τ̂ with every decision; reuse the bank amortizes the 2× collection cost the paper omits from savings.
- **Relevance to my work**
  - AI/ML engineering: adopt the paired-gain ledger pattern (condition records, frozen embeddings, LOTO audit, matched-rate advantage) for any prompt/skill/retrieval ablation; require TF–IDF and family-mean controls before claiming embedding-based routing wins.
  - Agentic systems: gate expensive skills (code-gen bundles, spreadsheet agents, calculator workflows) behind a pre-execution kNN gain score with η threshold sweeps; fall back to Always-on where success dominates cost and to Always-off where AUROC ≈ 0.5.
  - Elisity data platform: task families map to connector/query types; build a paired bank per agent+skill version, monitor coverage radius ρ_w and n_eff per request, abstain or default to family policy when support is singleton or weights collapse, and re-validate on every model or skill-text change.

## What this changes

- Stop asking "does the skill help on average" or "can the model judge itself"; ask "what is the predicted incremental gain for this task, and does it clear η given history".
- Always-on remains the success-maximizing default (−0.92% mean gap); selective use is a cost play, with k=3 saving more tokens (26.9% vs 20.8%) at lower success than k=6.
- Between-group allocation is the reliable win; invest in discovering stable groups with divergent mean gains before tuning per-task similarity.
- Representation deserves the next effort: benefit-aware embeddings or learned residual models, not off-the-shelf question vectors, plus repetitions (r=3 cuts minimum noise 1.109→0.640) where decisions are near-threshold.
- Report matched-use-rate advantage and within/between decomposition alongside AUROC, success, and full-cost tokens; otherwise routing claims are uninterpretable.
- Concretely: replicate on one internal skill with ≥100 paired tasks per family, compare SkillDelta vs family-mean vs TF–IDF kNN, and ship only if between-group allocation persists prospectively.

## Verdict

- Selective skill use is justified where tokens dominate and history is dense; it is not justified as a universal default while Always-on leads on success.

- The paper earns its core point that paired gains beat outcomes-alone for selective use, but the win is coarse allocation, theoretically honest yet numerically loose, and fragile to representation, sparsity, and shift.
- Practical path is a low-risk gate on repeated workloads with dense history, not a general skill oracle.
- **trial**
