> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Critical Analysis: GUARD: Stabilizing Recursive Self-Improvement with Regret Guidance

## Claims vs. evidence
- Claim: GUARD improves monotonically with "0 drops, 0 forget" on Drift Gauntlet (73.22% final, +3.3pp). Evidence: strong within its own protocol — 12/12 block transitions non-decreasing, 4/4 streams positive, vs 3–8 drops for every baseline. Single-model Gemini 4, matched budgets, held-out rollouts memoized per task.
- Claim: leads PAST-Bench (Proc. 0.830, Mech. 0.878, Upd. 0.924, Evolve 0.436) at 0.167 pollution floor. Evidence: solid directionally — 0/48 family losses on write-precision/pollution, 0.000 procedural pollution on 10/12 families. But paired family p-values (0.016, 0.031) are unadjusted and none survive Holm across 18 comparisons.
- Claim: 80.80% ACC on hosted EvoHarnessBench at half the cost (−54.5% tokens, −22.5% calls). Evidence: good controlled comparison — all five GUARD configs beat every baseline, 0/43 exhaustions vs 6–10/43, compact 2,315-char playbook. Single vendor (Gemini 4 every role) limits generality.
- Claim: each component matters. Evidence: the best-supported part — removing Analyze drops macro ACC −7.33pp; removing Soft-HURT drops −10.35pp and regresses 3/5 domains; bypassing the gate on Calendar v3 costs −6.98pp; parallel M=2 beats equal-budget sequential by +2.23pp with 64% fewer rejected rounds.
- Claim: theory guarantees non-regressive gating. Evidence: partial — Theorem 1 bounds paid-for regressions and gives concentration (Eq. 16), but authors concede it holds "within each round's gated task buffer rather than telescoping unconditionally across distribution shifts" and the sample rule is "only a scaling law," not a finite-sample certificate at benchmark counts.
- Weak-evidence corners: Fin-Rate & Ledger +12.50pp rests on n=16 with CI [+0.00, +31.25] and sign-flip p=0.50; main-text suites use N_rep=1; 19/19 "non-regressive promotions" are scored by the system's own self-reviewer, not oracle labels.
- Claim: professional suites generalize (PRBench-Legal +7.19pp, CI [+1.85, +12.85], p=0.0251). Evidence: moderate — 24 TRAIN / 16 frozen DEV with reference-free gating, lowest replicate variance (σw=5.56), Tier-1 gains 54.90%→62.10%; but single finance DEV task (n=1) and SEC-ledger slice (7/8) warn against over-reading sub-domains.
- Claim: routing is not the whole story. Evidence: decent control — same signature routing granted to GEPA (71.55%) and Meta-Harness (71.08%) still trails GUARD (73.22%), and routing-free GUARD still holds 72.35% with F=0.00pp, attributing ~74% of gain to Analyze/Propose/Soft-HURT.
- Claim: contrastive pooling is sample-efficient. Evidence: ITSM dual-axis test is clean — identical Analyze/Gate, shared seed s0, no cross-round ContrastEvolve, yet M=2 wins +2.23pp pooled (p=0.0267), turns BWT positive (+0.61% vs −1.28%), and halves rejected rounds.

## Genuinely new vs. repackaged
- Genuinely new: paired regret Priority = Δhurt + Δgap with exact pinning (Priority=0 iff obeyed-by-incumbent and unhurt). It provably ranks any fresh 1→0 regression above equal-obedience gaps while pinning exactly mastered criteria — frequency-only and signed-difference baselines each fail one property.
- Genuinely new: Soft-HURT promotion rule (promote iff mean gain exceeds mean hurt) plus one-shot scoped repair and a deduplicated rejection ledger reused without re-execution. Prior gates are score-band (RRSI), Pareto-archive (GEPA), or ungated append/rewrite (Hermes+, RRSI-rewrite, Meta-Harness).
- Useful synthesis, not new math: pre-execution atomic checklists (TICK-style) + two-layer review (deterministic sandbox Layer 1, LM semantic Layer 2); group-standardized candidate fitness Â_m without critic (GRPO-style, no clipping/KL); best-vs-worst ContrastEvolve prompt evolution; per-signature routing with replay anchors.
- Positioning vs. RRSI/GEPA/Meta-Harness is fair on mechanics: RRSI lacks paired ranking and gating; GEPA keeps a Pareto archive with no incumbent gate; Meta-Harness picks best self-scored candidate ungated. The "grader-free UED" label stretches — there is no environment designer; UED contributes only the regret vocabulary.
- Closest cousin is RRSI (only other row with regret ranking + budget control), but its single-candidate self-critic with score-band gate is exactly what GUARD's ablations punish: sequential M=1 needs 11 ledger entries vs 4 for parallel M=2.
- What survives stripping the labels: hurt+gap arithmetic, gain-must-exceed-hurt promotion, [iff]-scoped playbook edits. What does not transfer without the paper's harness: the acronym stack (UED/GRPO/ContrastEvolve) and the theorems, which restate gating prudence in formal dress.

## Weaknesses and blind spots
- Circular grading: solver, reviewer, and distiller are the same model family (often the same Gemini 4 config). Self-review concordance (82.2% rank agreement) measures self-consistency, not truth; 19/19 gate fidelity is fidelity to itself.
- Checklist dependence: everything downstream (regret, fitness, gate) inherits C(q) quality. A missing or wrong atomic predicate is invisible — no hurt is ever recorded. No checklist-precision/recall audit is reported.
- Noise vs. gate: N_rep=1 with δ_noise thresholds and single-rollout binary verdicts makes Δhurt fragile; the K_gr≥3 analysis admits partial regressions (1→2/3) score below static 0→0 gaps. Small-n professional suites show it (σ_w=30.62 for RRSI on Fin-Rate; GUARD σ_w=0.00 looks suspiciously clean).
- Generality: hosted + drift results are single-model Gemini 4; teacher-student runs use gemini-flash + claude-opus. No cross-vendor solver swap, no open-weights replication, no cost accounting for reviewer/distiller calls at adaptation time (deployment is 1×, adaptation is O(TMQ)).
- Scope of guarantees: theorems assume fixed Q_g, independent sub-Gaussian replicate noise, and invariants that stay resolved once fixed (assumption d) — exactly what drift violates. Factored-speedup and targeted-repair bounds assume independence and dense per-criterion grading that the checklist may not deliver.
- Frozen-model ceiling: zero weight updates by design. If the harness language cannot express the fix (e.g., fin_rate stuck at 12.50%), GUARD plateaus by construction; rejection then masquerades as stability.
- Routing confound: signature routing (bfcl/sciworld/bird:<db>) does real work — single-global-playbook GUARD still hits 72.35% vs 73.22%, so ~26% of the gain is routing, and granted routing still leaves baselines behind, but production schemas rarely arrive this clean.
- Ledger staleness: rejected entries are windowed (Lmax ∈ {12, 40}) and never re-executed; under compound drift an early rejection can pin a stale veto while the world moved on. No ledger-eviction or re-validation policy is evaluated.
- Repair narrowness: at most one in-round scope-guard repair when 1 ≤ |Q⁻| ≤ h_rep. The Calendar-v3 save (0.00pp vs −6.98pp) shows the gate working, but there is no evidence the single-repair budget suffices outside calendar-style narrow triggers.
- Missing negatives: no report of checklist-derivation cost at scale (O(Q) calls cached, but C=O(1) assumed), no failure analysis of Layer-2 semantic grading disagreement, and no open-ended instruction-following test where [iff] scoping could over-constrain creativity.
- Baseline asymmetry: PAST-Bench persistent arms run Hermes+ with flash-solver/opus-optimizer while GUARD's hosted wins are single-model Gemini 4 — strong inside each suite, but cross-suite backbone shifts make the "universal leader" reading weaker than any single table suggests.

## Applicability
- Directly reusable: paired hurt-vs-gap triage for any agent log pipeline; Soft-HURT-style "promote only if gain > hurt" for prompt/skill PRs; [iff <condition>] narrow-trigger discipline (broad `[always]` rules caused the documented regressions); rejection-ledger pattern to avoid re-testing failed prompts.
- Preconditions: deterministic execution checks (Layer 1) must exist — sandbox state, SQL results, tool-call traces. Purely semantic tasks with no verifiable predicates get only LM-graded Layer 2, where the circularity objection bites hardest.
- Cost profile fits nightly/weekly harness evolution (O(TMQ) adaptation, O(1) deployment prompt), not per-task online learning.
- Concrete pilot: replay last quarter of agent prompt/skill edits through paired triage — label each incident regressed vs unsolved-gap, pin checks the incumbent passed, and require gain>hurt on a held-out oracle split before merge.
- Do-not-copy list: same-model self-grading as promotion authority; global-playbook edits without signature scoping; end-of-task unconditional action rules (the paper's own top regression source).
- Metric to track: block-drop rate (drops per 12 transitions), hurt-task count, pollution rate, and tokens-per-solved-task — the four numbers where GUARD separates from baselines, not raw accuracy alone.
- **Relevance to my work**
  - AI/ML engineering: adopt the Analyze→Propose→Gate split for prompt experiments — pin mastered checks, rank newly-broken above unsolved, gate on hurt-penalized fitness; replicates the −7pp/−10pp ablation lesson without buying the whole framework.
  - Agentic systems: M=2 parallel candidate pooling with best-vs-worst contrast is cheap (+2.2pp over sequential at equal budget in their ITSM test) and maps to current multi-sample rollout infra; narrow `[iff tool-call/phrase]` scoping is an immediate code-review rule.
  - Elisity data platform: drift-gauntlet pattern (signature-routed playbooks + replay anchors + non-regression gate) fits schema-shifting data agents; Layer-1-style deterministic checks (row counts, schema conformance, query results) are already available, making this the strongest-transfer setting — but only with oracle-held-out eval, never self-graded promotion.

## What this changes
- It reframes RSI stability as a measurement problem, not a generation problem: decompose trajectories into atomic pre-execution checks, then split "what did we break" from "what is still unsolved" before proposing any edit.
- It makes "do no harm" operational without a grader: hurt-penalized fitness plus a gain-must-exceed-hurt gate turns stability from a hope into a logged, auditable decision with bounded paid-for regressions.
- It downgrades reflection-archives and Pareto-archives: persistent memory without paired triage and gating accumulates stale clauses (Hermes+/GEPA) or triples pollution (RRSI/Meta-Harness rewrites).
- It does not change the need for external ground truth: all guarantees and gains are denominated in self-review scores, so production use still requires an oracle eval the loop never sees.
- It shifts the burden from cleverer proposers to stricter gates: M=2 with gating beats 2T sequential search without it, and the gate alone decides Calendar-v3's 7pp swing.
- It normalizes tiny, scoped, reversible edits over rewrites: winner rules attach to one tool call or literal phrase and complete the data chain; loser rules with synonyms and `[always]` fire everywhere and hurt solved tasks.

## Verdict
- Strongest result: zero-forgetting across 12 drift blocks with positive plasticity (+4.55pp) while every baseline drops — backed by ablations showing the gate and the Analyze stage each carry multiple points.
- Biggest caveat: self-graded, single-vendor, small-n evidence with significance that does not survive correction and theory that stops at the buffer boundary.
- Scope verdict: compelling harness-governance pattern, unproven autonomous RSI loop. The paper earns its stability claims inside its own scoring; it does not earn "reference-free" as "grader-free in production."
- Practical takeaway: steal the triage arithmetic, the hurt-gated promotion, and the narrow-trigger discipline now; do not import the closed self-grading loop as a production auto-improver without an independent evaluator.
- **trial**
