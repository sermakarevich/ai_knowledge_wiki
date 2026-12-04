> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Critical Analysis: More Skills, Worse Agents? Skill Shadowing Degrades Performance When Expanding Skill Libraries
## Claims vs. evidence
- Core claim: scaling from oracle-only skills to a 202-skill library
  drops pass rate by up to 21% (pooled Δ .08 → .14 → .21 at |S| = 52/102/202).
  Evidence is strong within scope: 2,545 trajectories over 38 pairs
  on SkillsBench, with 95% clustered-bootstrap CIs excluding zero for Δ.
- Decomposition claim: shadowing (Δ_shd .03 → .08 → .14) dominates
  and is the only component significant at |S| = 102 and 202,
  reaching ~68% of Δ at 202; context overhead (Δ_ctx .06/.06/.07)
  never separates from zero. Pooled numbers plus Lemmas 1–2 bounds
  corroborate the direction.
- Mechanism claim: oracle-only share collapses 88.0% → 52.6%
  while no-skill share rises 12.0% → 38.5% (Table 2). This monotonic
  shift is large, not borderline, and the mario-coin-counting case
  (distractor in all 26 trajectories) makes shadowing concrete.
- Caveat: significance is pooled. Per-model Table 5 shows Haiku 4.5
  drives the result (Δ_shd .17 [.02, .37] at 202), while every Sonnet 4.6
  CI includes zero and Δ_ctx ≥ Δ_shd at all sizes. The headline is thus
  a pooled average over two failure modes, not a universal law.
- Context-overhead "zero" is absence of evidence, not evidence of absence.
  Point estimates stay positive, event-o pass rates still fall with
  library size (Tables 7–8), and CIs are very wide
  (e.g. Δ_ctx .07 [−.13, .25] pooled at 202). The honest reading,
  which the authors state, is underpowered — not disproven.
## Genuinely new vs. repackaged
- Genuinely new: the exact decomposition Δ = Δ_ctx + Δ_shd
  via conditioning on invocation events (Eq. 10), plus upper bounds
  factoring shadowing into selection instability × selection stakes
  (Lemma 2). Invocations become observable intermediate state,
  turning "more context hurts" into two estimable quantities.
- Genuinely new: abandonment vs. wrong-selection distinction (Table 10).
  Haiku retreats into event n (no skill), Sonnet drifts into event m (mixed).
  Most selection literature predicts only wrong selection;
  systematic abandonment under choice overload is a useful refinement.
- Repackaged: the warning that selection accuracy collapses as candidate
  count grows echoes tool-use scaling (90%+ below ~30 candidates down
  to ~13.6% at 11k) and older retrieval / HuggingGPT-style routing work.
  The paper quantifies it for skills rather than discovering it.
- Repackaged: mitigations — retrieval pre-filtering, description
  disambiguation, learned routing — are imported from cited prior work,
  not tested here. The contribution is a sharper diagnosis, not a cure.
- The "wrong skills are worse than wrong tools" framing (overlapping
  natural-language scope, authoritative plausible-but-wrong reasoning
  vs. detectable structured errors) is insightful but conceptual;
  it is illustrated by one example, not measured against tools.
## Weaknesses and blind spots
- Narrow scale and provider: 202 skills, two models from one provider
  (Haiku 4.5, Sonnet 4.6). Context overhead is "modest" at this scale
  by the authors' admission; at 2k or 11k skills, or with different
  context handling, the Δ_ctx vs. Δ_shd balance could flip.
- Filtered sample: only 38 (task, model) pairs with ≥4% single-skill
  uplift are analyzed, and oracle sets are defined ex post (Eq. 5, τ).
  This selects tasks where skills matter and the oracle baseline looks
  good, likely overstating real-world mixed-workload effects.
- Oracle realism: S⋆(q) (trivial selection) is a clean control but an
  unattainable baseline. Real systems never know S⋆; the 21% measures
  distance from an ideal, not from the next-best practical router.
- Assumption 1 (ρ⋆_E ≥ ρ_E) is plausible but load-bearing for Lemma 1
  non-negativity; violations (larger libraries teaching better strategies)
  would complicate bounds. Distractors are "not adversarially constructed,"
  so worst-case or adversarial descriptions remain untested.
- No mitigation is evaluated: no retrieval, routing, or disambiguation
  variant is ablated, so we learn where the bottleneck is but not which
  fix pays off or at what cost and latency.
- Thin per-model power: n = 494 at |S| = 202 pooled, split further per
  model; Sonnet CIs span ~0.5 points; single-seed, single-benchmark.
## Applicability
- Directly applicable wherever agents choose from flat skill/description
  lists at prompt time: coding assistants with many SKILL.md files,
  data-platform copilots with overlapping domain packs, multi-team
  registries without namespacing.
- The abandonment finding matters operationally: silent non-invocation
  (event n rising to 38.5%) is harder to monitor than wrong-tool errors.
  Logging invocation events (n/m/o) per query, as the paper does,
  is a cheap observability upgrade.
- Mitigation direction is pragmatic even unvalidated: cap the selection
  set per query (retrieval pre-filter to top-k), disambiguate descriptions
  (unique triggers, negative scope: "use X, not Y"), and route by task
  embedding before exposing D(S). All three are cheap to prototype.
- Less applicable where skills are few (<20), hierarchically namespaced,
  or invoked via typed routers; the measured drop at |S| = 52 is small
  (Δ .08, Δ_shd .03) and barely significant.
- **Relevance to my work**
  - AI/ML engineering: adopt the n/m/o taxonomy and Δ decomposition
    as standard evaluation for registry changes; gate new skills
    on measured Δ_shd, not just isolated uplift.
  - Agentic systems: enforce top-k pre-filtering plus description linting
    (overlap detection, trigger keywords, explicit non-goals); treat
    "no skill invoked" rate as a first-class SLO alongside pass rate.
  - Elisity data platform: domain skills (clusters, policies, telemetry)
    have highly overlapping descriptions, the exact shadowing condition;
    pilot scoped packs per persona/workflow rather than one flat library,
    and log per-query selection vs. oracle labels on golden tasks.
## What this changes
- Changes the default scaling assumption: adding skills is not
  monotonically helpful; each addition taxes selection. Growth should
  require a shadowing regression test, not just a unit test.
- Shifts priority from context-window engineering to selection engineering
  at current scales: description design, retrieval, and routing deserve
  more effort than compressing skill bodies, since Δ_ctx is unproven
  while Δ_shd is significant.
- Changes monitoring: track invocation-event distribution (o/m/n shares)
  and selection instability, not only end-task pass rate, to distinguish
  abandonment from mis-selection and attribute regressions correctly.
- Does not change the long-term picture: at 10× scale, context overhead
  may re-emerge, and no router is validated here — so build the measurement
  harness first, full routing infrastructure second.
## Verdict
- A careful, well-scoped diagnosis with exact decomposition, honest CIs,
  and per-model qualification. It mostly earns its headline at pooled level
  but overstates universality given Sonnet is underpowered and the oracle
  baseline is idealized.
- Strongest for teams past ~50 skills or planning a shared registry;
  weakest as a buying guide for mitigations, since none is tested.
- Practical next step: replicate Tables 1–2 on own golden tasks with
  top-k pre-filter on/off; report Δ_shd plus n/m/o shares before
  committing to a router.
- **trial**
