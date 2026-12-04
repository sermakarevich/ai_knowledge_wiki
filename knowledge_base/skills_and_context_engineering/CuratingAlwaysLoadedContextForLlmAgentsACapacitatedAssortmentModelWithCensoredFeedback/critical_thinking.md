> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Critical Analysis: Curating Always-Loaded Context for LLM Agents: A Capacitated Assortment Model with Censored Feedback

## Claims vs. evidence
- Size bound: every R(S)≥0 file obeys κC(S)≤w̄Q̄ and |S|≤Q̄/ρ,
  independent of pool N and budget B (Prop. 1/A.1).
  Proof is clean given Assumption 3; calibration (10k tokens × 3 instructions)
  is illustrative, not measured.
- Accretion loss: keeping all positive-solo-value items loses
  ≥κcmin|S_acc|−w̄χḠ, linear in accretion size (Cor. 1).
  Size sweep supports direction: loss 76.2→316.7 (Haiku) and
  75.9→320.4 (Sonnet) from N=800 to 3200, factor 4.2 each.
- Monotone dilution (Assumption 1): strongest evidence.
  Tracked b=40 items fall 0.27→0.05 (Haiku) and 0.91→0.05 (Sonnet) at N=3200;
  in-file < alone in 23/24 (Haiku) and 22/24 (Sonnet) cells by 0.07–0.66.
  IFScale re-analysis: q(n) nonincreasing in 24/24 configs,
  M(500)/500 in [0.067,0.689], always below 1.
- Small optima that do not grow with pool: moderate support.
  At ρexp=0.1 optima are 10,5,10 (Haiku) and 40,20,40 (Sonnet) for N=200/800/3200;
  gross value peaks at b=200 (5.0 Haiku, 23.8 Sonnet) then collapses
  to 0.6 [0.0,1.3] and 4.0 [0.5,9.5] at b=3200.
  Caveat: coarse grid, "not smooth" curves from unranked items, optimum shifts with ρexp.
- Compliance-only deletion is value-blind (Prop. 3, Thm C.5a).
  Two-item instance R({1})=0.249 vs R({2})∈{0.021,−0.023} forces wrong
  deletion w.p.→1 with Hoeffding bounds; typed harm-flag rule fixes it
  with prob 1−(1−0.4η)^n′. Proof convincing; no live-transcript test.
- ETC-m regret O((N/m)L)+T^{2/3} (Thm 2) with unavoidable cap term (Thm 3):
  mixed. Bounds match up to constant when κB≤Δ, m≤2B/cmax.
  D.3 is theorem verification on 60 exact synthetic cells (identical items,
  noiseless gains): slope 1.058 [1.029,1.088], ratio 4.08–5.38.
  Confirms simulator, not robustness.

## Genuinely new vs. repackaged
- New: AGENTS.md curation as capacitated assortment with signed gains,
  setup cost κC(S), and endlessly growing pool.
  Prior memory systems use additive/submodular value where appending
  positive-marginal items is safe; here attention competition makes it harmful.
- New: capacity on total compliance Q̄=χḠ as primitive,
  finite iff g(x)=O(1/x); single-choice χḠ=1 recovers MNL intuition.
  Claim of no prior choice model with sum-cap as primitive is plausible.
- New: censored-transcript identification (Thm C.5):
  compliance reveals q(S) but never value; singletons reveal only θg(a);
  tied loads θ=λa enable load/value separation;
  harm flags reveal ever-harms and sign only in typed hi∈{0,1} case.
- Repackaged: size-sweep empirics restage Jaroslawicz/Harada dilution
  with keyword tasks; IFScale D.2 uses no new model calls.
  Haiku-vs-Sonnet gap (5× capacity, 4× optimum) is useful calibration,
  not a new phenomenon.
- Repackaged: ETC-m is explore-then-commit with batch swap
  s=min(floor(m/2),floor(B/cmax)), J=ceil(N/s).
  Increment is renewing per-epoch cap analysis vs switch-budget/batched/
  streaming/switching-cost bandits, with matched (N/m)L upper/lower terms.
- Repackaged: NP-hardness via capacitated MNL with costs
  (Kunnumkal, Désir) is cited, not extended; commit step assumes
  an exact oracle despite NP-hardness.

## Weaknesses and blind spots
- Tied loads θi=λai with known λ, known g, ai≤amax, γs>0 drives
  Lemmas C.10/C.11, yet paper's own exponential example shows
  non-identifiability across the 1/β peak. No evidence it holds for prose rules.
- Magnitude feedback is assumed; without it Prop. C.6 forces linear regret.
  Real transcripts rarely give calibrated Xi,t∈[−1,1]; harm rate η unknown,
  gap sightings give δipi rate not value. Deployable regime = impossible regime.
- Exact oracle for NP-hard capped assortment (Assumption C.3) with no
  approximation carried into regret. No tractable solver is given.
- Regret validation is synthetic only: N identical items, a=0.02, p=0.3,
  noiseless gains, no spurious candidates. Learning term T^{2/3} "not claimed tight";
  tuning needs unknown Δmax (bounded by nB+κB).
- Lab setup overstates cost: whole system prompt as file, no tools,
  prompt caching off. Production KV-cache reduces κ and shifts optimum right.
  Order effects (first fifth ~2× followed at b=800) violate set-level qi(S).
- Scale mismatch: collapse at b≥200–400, far above typical AGENTS.md sizes
  where McMillan/Zhang find no drop. Price ρexp is swept without $/latency grounding.
- Summarizer that "pool grows, file should not" is assumed, never evaluated.
  Thm 1 two-sighting rule needs W, ε, ΛF/ΛD that are hard to set;
  Prop. A.2 deletion-closure needs monotone dilution, contradicted by
  paper's own synergy counterexample (adding item 1 raises compliance of 2,3).
- D.2 preregistration drift: 6/5/13 vs planned 4/8/12 classes,
  slope ratio <0.1 in only 2/6 weak, llama-4-scout 0.067 below 0.07 floor.
  Capacity taxonomy K<100/100–350/>350 looks unstable.

## Applicability
- Practical rule: cap always-loaded files at tens of items; prune from
  accretion closure by measured value, not by follow-rate ranking;
  demand harm/gain evidence before admission.
- Do not schedule ETC-m literally under nonstationary p,q,r and unknown g/λ.
  Use (N/m)L as review-budget planner for human-in-the-loop velocity.
- **Relevance to my work**
  - AI/ML engineering: enforce B and break-even ρ=κcmin/w̄ as PR check
    on AGENTS.md/SKILL.md; log marginal compliance MC per added block in CI
    as in Tables 2–3; model caching-on as smaller κ, same small-file conclusion.
  - Agentic systems: replace least-followed janitors with typed harm tracking
    plus two-sighting admission gate; front-load critical rules given position bias;
    throttle summarizer output since pool growth drives cost.
  - Elisity data platform: prefer typed hi∈{0,1} allow/deny rules for high-stakes
    connectors; instrument near-miss gap sightings because absent guardrails
    signal only on incident; favor per-connector/per-tenant packs
    over one global always-loaded file.

## What this changes
- Ends "append everything useful" default: positive solo value does not imply
  membership in any optimal file; loss grows linearly with accretion size.
  Curation becomes subset selection under attention tax.
- Reframes observability: follow-rate dashboards cannot rank value (Thm C.5a).
  Fund magnitude/harm signals and bridge items calibrating δ vs p,
  or accept linear regret (Prop. C.6).
- Makes review bottleneck plannable: testing N candidates at m edits per
  L-session epoch costs Ω(NL/m) before learning starts — distinct from
  global switch budgets that never renew.
- Scopes modeling: if θ∝a fails, estimator and T^{2/3} bound do not transfer.
  Fall back to Assumption-2 bounds (Prop. A.3/A.4) or direct A/B pruning by R(S).

## Verdict
- Design theory and anti-pattern proof, not deployable learner:
  tied loads, known g, magnitude feedback, exact oracle are too strong,
  and empirics are scale-stressed beyond typical files.
  Still, size cap, accretion arithmetic, and compliance≠value are actionable now.
- **trial**
