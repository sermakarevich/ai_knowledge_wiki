> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Critical Analysis: Not All Skills Help: Measuring and Repairing Agent Knowledge
## Claims vs. evidence
- Judgment-generates, measurement-curates: uncurated ACE regresses GPT-5.1
  on AppWorld challenge 52.5% to 49.9%, ASSAY recovers to 66.4%.
  Reverse-masking loses 4.7 pp, so direction matters, not context length.
- Heterogeneity at >90% (H > 0.40 on 15x103 GPT-5.1 matrix, similar on six
  other models) is descriptive, backed by six outcome tests: 96% selective
  masks with Jaccard 0.30, drop-keep gap 0.147 at p < 1e-98, 7/13 splits
  diverge with >= 0.05 daughter separation.
- Dominant repair is per-task masking (+7.5 pp) over restructuring (+2.0 pp)
  and templates (+6.0 pp) on GPT-5.1 test_normal; L3 recovers 43.1 to 71.3.
  Ablation is additive and single-model, so ordering is suggestive not proven.
- SOTA without weights (DeepSeek-V3 69.3%, +47.4% relative; GPT-4.1 tau-bench
  68.0% to 73.9%) beats stated baselines, but leaderboard best Qwen3-14B
  is unpublished and three models compare only to bare ReAct.
- Statistical honesty is rare: per-cell power at K=12 is 38.5% for +/-0.30,
  H >= 0.40 null FPR ~100%, strict 95% CI confirms 4.2% of masks.
  Authors rely on 97.2% bootstrap-median stability via k=8 averaging
  (sigma 0.29 to 0.10) plus fallback on 21.1% of challenge tasks.
- Boundaries admitted: two tau-bench nulls (GPT-5.1, Sonnet 4.5 at 0.0 pp),
  read-only saturation near 100%, gains concentrate on return/cancel
  and L2/L3. Real where procedure matters, negligible where priors suffice.
## Genuinely new vs. repackaged
- New framing: from good-vs-bad skills to conditionally-good skills.
  Near-zero global with wide per-task range (vc-00054 at -0.03 spanning
  +0.50 to -0.67; vc-00021a at +0.05 spanning +0.71 to -0.23) as the
  "most dangerous" object invisible to global filters.
- New application: Bernoulli-mask ATE C[j,i] marginalised over co-occurring
  skills, then soft retrieval C-hat(sj,t) over k=8 dev neighbours (Eq. 6)
  with risk-minimising suppression (Eq. 7). Veto by predicted harm,
  not by embedding similarity, is the conceptual step.
- Repackaged: difference-in-means with binary-outcome variance bound
  (Eq. 2) is textbook randomised ablation with Shapley ancestry.
  Split-then-retire-then-merge with a no-regression dev gate is sound
  engineering to avoid information loss, not theory.
- Repackaged: five hand-written tpl- templates do heavy lifting (+6.0 pp
  alone) from benchmark docs and failure analysis; similarity retrieval
  critique and GraSP-style non-monotonicity are already known.
- Synthesis: keep the heterogeneity lens and per-task masking rule;
  treat the three-stage ASSAY wrapper as one reasonable pipeline, not
  the only way to operationalise measurement-led curation.
## Weaknesses and blind spots
- No per-skill inference: M=15, K=12 gives ~5 inclusions per skill,
  so no H(sj) value is licensed alone. Outcome tests show a heterogeneous
  population without certifying which rows are real.
- Coverage fragility: only 30.9% of challenge tasks reach >=0.50 mean
  similarity to dev neighbours (78.6% on test_normal); kNN on instruction
  embeddings reintroduces similarity-equals-helpfulness under a new name.
- Cost and non-portability: C is per-model (180 rollouts each), per-domain
  (AppWorld library transfers partially to tau-bench), with fixed-library
  assumption and no incremental update for continual skill arrival.
- Uneven baselines and scope: reasoning variants excluded, GPT-4o ReAct
  uses a different checkpoint, tau-bench has no prior skill baselines,
  GPT-4.1 SGC ties CUGA on challenge at 48.2 despite TGC lead.
- Judgment re-enters: LLM writes split triggers from score vectors, gated
  on 15 tasks; only 7/13 splits diverge, merge at 0.85 is under-analysed,
  and tau_mask=-0.10 with tau_min=30 fallback is fixed without tuning curves.
- Binary ok(di) discards partial credit; SGC appendix helps (e.g. 71.4%
  vs 46.4% test_normal, 48.9% vs 30.9% challenge) but masking still
  optimises an all-or-nothing gate.
## Applicability
- Fits any prompt-injected playbook team: runbooks, validation checklists,
  pagination and identity-resolution templates, policy hints.
  Wholesale injection predicts silent L2/L3 regressions without gating.
- Needs disjoint train/dev/test, a KxM rollout harness, and per-model
  recalibration. At 180 rollouts it is nightly curation, not a hot path,
  unless M/K are cut and fallback absorbs the extra noise.
- **Relevance to my work**
  - AI/ML engineering: generate with LLMs, retain only on masked A/B delta;
    log per-skill C-like matrices and drop-keep gaps as eval artefacts.
  - Agentic systems: veto by predicted harm (suppress C-hat < threshold,
    revert to full set when too aggressive); protect pagination, validation,
    confirm-before-mutate, and identity-resolution prefixes from masking.
  - Elisity data platform: onboarding and policy agents share the shape
    (paginate-inventory helps discovery but hurts targeted lookup;
    verify-side-effects helps mutations but hurts read-only audits);
    pilot per-task masking on provisioning and remediation flows first.
## What this changes
- Libraries stop being monotonic assets: adding skills can hurt, and global
  scores cannot see cancellation. Curation becomes conditioning, not pruning.
- Diagnostic before investment: run mask-diversity, drop-keep alignment,
  and reverse-masking; selective masks plus directional loss imply
  per-task gating will pay more than another rewrite pass.
- Retrieval criterion shifts from topical closeness to predicted effect;
  a list-verification rule can be near in embedding space and far in
  causal effect on single-record lookups.
- Costing norm: ~5 inclusions per skill suffices for directional masking
  with fallback, but M=30-50 is needed for 80-98% per-skill power
  if certified heterogeneity is required.
## Verdict
- Strong diagnostic, cheap high-leverage repair, honestly stated limits
  on power, coverage, cost, and reintroduced judgment.
  Full ASSAY is overkill to copy verbatim; per-task masking is not.
- **trial**
