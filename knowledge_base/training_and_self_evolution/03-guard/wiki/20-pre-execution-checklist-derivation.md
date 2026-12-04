> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Pre-execution Checklist Derivation (§4.1)
**In one sentence:** Deriving the fixed atomic checklist C(q) costs one pre-execution model pass per source task at t = 0, cached unchanged across all rounds and candidates, while solver rollouts, two-layer review, Analyze/Propose/Gate stages, deployment, and memory each carry the stated asymptotic and empirical costs.
## Key points
- Checklist derivation costs O(Q) single-pass model calls once at t = 0, cached unchanged across all T rounds and M parallel candidates, plus O(Q) local CPU for benchmark field stripping.
- Solver rollouts under execution scoring total (1 + T(M + Irep))Q = O(TMQ) rollouts and O(TMQH) environment steps, with O(TQ) sequential depth via parallel M candidates and |G| groups; conditional [iff] repair adds at most one extra Q-task sweep (Irep in {0, 1}, per-round depth 2Q).
- Two-layer self-review adds zero model calls in Layer 1 (O(H) CPU per rollout for execution-verifiable predicates) and O(C) localized single-pass judgments per rollout in Layer 2, totaling O(TMQC) calls under execution scoring and O(TQC) under critic scoring with C = O(1).
- Analyze costs O(QC log(QC)) CPU for sorting plus O(QM) CPU for same-task contrasts with zero LLM calls; Propose costs M + 1 single-pass distiller calls per group per round (O(T|G|M) total) with O(T|G|(BW + Lmax + BB)) cumulative prefill vs. Meta-Harness O(T²QH); Gate costs O(Q) CPU arithmetic.
- Deployment discards P(t,g), the two-layer self-reviewer, and L(g), running one (1x) rollout per held-out task with O(BW) = O(1) prompt overhead; on EvoHarnessBench (43 test tasks, Gemini 4) the 2,315-character playbook reaches 0/43 budget exhaustions, 59,651 tokens/task (−54.5% vs W0), and 167.6 min total (within 6% of W0, 2.6x faster than RRSI).
- Memory has three tiers: (i) active deployment prompt O(BW) = O(1) in T; (ii) active proposer prefill O(BW + Lmax + BB), O(1) in T; (iii) host RAM/disk holding O(QC) cached predicates plus O(|G|MBW) pool strings, with the on-disk rejection log windowed to Lmax = O(1) active entries.
---
## Pre-execution checklist derivation
**Covers:** §4.1 complexity (item 1)

Deriving the fixed atomic checklist C(q) "requires a single pre-execution model pass per source task once at t = 0 (O(Q) single-pass calls total; benchmark field stripping in §5 is O(Q) local CPU work), cached unchanged across all T rounds and M parallel candidates."

## Solver rollouts (§4.3)
**Covers:** §4.3 complexity (item 2)

- "Multi-turn environment rollouts dominate wall-clock adaptation cost."
- "Under execution scoring on a fixed task set Q(g) (Theorem 1), GUARD executes one baseline pass under W0 plus M candidate passes per round, reusing recorded incumbent scores without re-running incumbents (plus at most Irep ∈ {0, 1} conditional re-score when in-round [iff] repair fires on 1 ≤ |Q(m−★)| ≤ h(rep), which adds at most one extra Q-task sweep in that round, i.e., worst-case per-round rollout depth 2Q), totaling (1 + T(M + Irep))Q = O(TMQ) rollouts (O(TMQH) environment steps)."
- "Because the M candidates within round t depend only on (W(t−1,g), B(t,g), P(t,g)), they execute in parallel across workers and across the |G| groups, yielding O(TQ) sequential rollout depth."
- "This matches single-candidate RRSI/Hermes+ in asymptotic wall-clock depth and matches K-candidate GEPA/Meta-Harness (O(TKQ)) in total work at M = K = 2."
- Stage-expanded continual suites (hosted EvoHarnessBench, stage t adds q tasks, re-scores incumbent and M candidates on cumulative tq tasks): "total rollouts scale as Σ(T,t=1)(M + 1)tq = O(T²Mq) with O(T²q) sequential depth."
- "Under critic scoring on stateful cross-session benchmarks (PAST-Bench), GUARD executes O(TQ) (1×) online episode rollouts, adding zero environment rollouts over Hermes+, RRSI, or Meta-Harness."

## Two-layer self-review (§4.1)
**Covers:** §4.1 complexity (item 3)

- "Layer 1 grades execution-verifiable predicates deterministically in the local sandbox (O(H) CPU per rollout, zero model calls)."
- "Layer 2 grades semantic predicates one at a time in O(C) localized single-pass judgments per rollout, adding O(TMQC) unbatched single-pass calls under execution scoring (O(TQC) under critic scoring, with C = O(1)) without multi-turn tool interaction."

## Three closed-loop stages (Analyze, Propose, Gate)
**Covers:** §§4.2–4.4 complexity (item 4)

- Analyze (§4.2): "computing obey(c; W), Δhurt,t(c), and Δgap,t(c) and sorting QC criteria by (𝕀[Δhurt,t > 0], Priority(t)(c), Δhurt,t(c)) takes O(QC log(QC)) pure CPU time, and extracting same-task (τ+, τ−) contrasts takes O(QM) CPU time (zero LLM calls)."
- Propose (§4.3): "compiling M candidates via Distill and evolving (s(t+1)+, s(t+1)−) via ContrastEvolve costs M + 1 single-pass distiller calls per group and round (O(T|G|M) total), while within-group standardized fitness normalization costs O(T|G|M) CPU time."
- "Because each distiller call reads bounded (W(t−1,g), B(t,g)) and at most Lmax active ledger entries, cumulative proposer prefill tokens over T rounds grow linearly in T as O(T|G|(BW + Lmax + BB)), whereas raw-trace archive search (Meta-Harness) grows per-round trace prefill as O(tQH) and cumulative prefill quadratically as Σ(T,t=1) O(tQH) = O(T²QH)."
- Gate (§4.4): "evaluating Eq. (12) and updating L(g) takes O(Q) CPU arithmetic (zero LLM calls unless conditional [iff] repair triggers)."

## Deployment (test-time) complexity and empirical runtime
**Covers:** deployment complexity; EvoHarnessBench Table 2 numbers

- "At deployment, P(t,g), the two-layer self-reviewer, and L(g) are discarded: each held-out task q(test) runs a single (1×) rollout conditioned on W(T,g), incurring zero Best-of-M sampling or reviewer calls and O(BW) = O(1) prompt-prefix overhead independent of T."
- "Empirically, compact [iff]-guarded rules shorten test-time trajectories instead of slowing them down: on hosted EvoHarnessBench under unified Gemini 4 (43 test tasks; Table 2), GUARD's final playbook (2,315 characters vs. 4,538 in Meta-Harness, 5,123 in GEPA, 6,989 in MemToolAgent, and 10,013 in RRSI), combined with two-layer gating (§6.4), reaches 0/43 eight-step budget exhaustions (vs. 6–10/43 on baselines), cutting inference tokens per task to 59,651 (−54.5% vs. W0's 131,032, and −24.2% to −30.0% below evolving baselines) and keeping 43-task test evaluation wall-clock time (167.6 min, 233.8s/task) within 6% of W0 (158.8 min)" and "2.6× faster than RRSI (439.4 min)."

## Space and active-context complexity
**Covers:** memory tiers

- "Memory scales along three distinct tiers: (i) active deployment prompt context is O(BW) = O(1) in T (and progressive wiki_read loads only referenced sections on multi-file suites), avoiding the O(T) prompt growth and 0.500 memory pollution of uncompacted buffers; (ii) active proposer prefill context is O(BW + Lmax + BB) (O(1) in T under capped contrasts/rationales, vs. O(|Q(g)|(C + H)) uncapped), avoiding both the O(TQH) raw-trace archive of Meta-Harness and the O(TKQ) instance-Pareto score matrix of GEPA; and (iii) host working RAM and disk hold O(QC) cached pre-execution predicates plus O(|G|MBW) active pool strings in RAM, while the deduplicated on-disk rejection log is windowed to Lmax = O(1) active entries whenever read back into model context."

## Appendix C setup (as present in chunk)
**Covers:** App. C–C.2 setup; Tables C.1–C.2

Appendix C "evaluates GUARD across two public rubric-dense professional suites (PRBench-Legal & Harvey LAB [2] and Fin-Rate & Ledger [16, 27]; §C.2), reports the complete 24-row per-stream continual breakdown and per-group learning dynamics on Drift Gauntlet [5] (§C.3), and concludes with the five-domain EvoHarnessBench breakdown, matched Analyze/Gate leave-one-out ablation, and nine-row calibration audit (§C.4)."

Scoring/splits/models (§C.1): "a judge grades each trajectory τ on a weighted rubric {cj} (Σj wj = 100, score vj ∈ [0, 1], critical flag κj ∈ {0, 1}), giving Uncapped Score V(τ) = Σj wjvj and Official Capped Score (capped at 30 if any critical criterion fails)." Both suites "evolve over three adaptation rounds (R1–R3 from baseline R0 = W0) on 24 TRAIN tasks and evaluate post-hoc on 16 frozen DEV tasks (Nrep = 2 single-rollout trials/task under the frozen round harness, with zero test-time candidate pooling or self-review), with all distillation, in-round [iff] repair, and Soft-HURT gating (δnoise = 15) operating strictly reference-free on TRAIN self-reviews in hermetic workspaces with progressive wiki_read."

| Arm | Experience source and optimizer |
|---|---|
| No-Evolve (W0) | Base agent executing without a learned playbook. |
| RRSI [45] | Multi-round failure-driven reflective playbook rewrite on TRAIN self-reviews. |
| Meta-Harness [20] | Counterfactual diagnostic harness search over full TRAIN execution histories. |
| GUARD (Ours) | Paired priority Δhurt + Δgap, rule pinning, [iff] guards, prior-free contrastive prompt evolution, and Soft-HURT gating (§4). |

Table C.1 arm taxonomy. All arms within each benchmark share identical agent and optimizer/judge models (§C.1).

| Experiment (rounds; splits) | Arm | Analyze stage | Propose stage | Gate rule | Reported in |
|---|---|---|---|---|---|
| PRBench-Legal & Harvey LAB and Fin-Rate & Ledger (3; 24 train, 16 frozen DEV×2) | No-Evolve (W0) / RRSI / Meta-Harness | none / TRAIN self-review / trace history | – / reflective rewrite / harness search | – / rewrite / trace search | Tab. C.3, Fig. C.1 |
| PRBench-Legal & Harvey LAB and Fin-Rate & Ledger (3; 24 train, 16 frozen DEV×2) | GUARD (Ours) | paired Δhurt + Δgap, rule pinning, (τ+, τ−) contrasts | M ∈ {2, 4} pool, [iff] guards, m+/m− evolution | TRAIN Soft-HURT | Tab. C.3, Fig. C.1 |
| EvoHarnessBench 5-domain Analyze/Gate ablation (16 stages; 97 source, 236 test) | No-Evolve (W0) / w/o Analyze / w/o Gate | – / 1 − obey (no pinning or contrasts) / full Analyze | – / M = 2 pool (m+/m−) / M = 2 pool (m+/m−) | – / Soft-HURT / unconditional | Tab. C.7 |
| EvoHarnessBench 5-domain Analyze/Gate ablation (16 stages; 97 source, 236 test) | GUARD (Ours) | paired Δhurt + Δgap, rule pinning, (τ+, τ−) contrasts | M = 2 pool, [iff] guards, m+/m− evolution | Soft-HURT | Tab. C.7 |

Table C.2 active closed-loop stages. "Every arm adapts strictly without reference solutions, oracle skills, or held-out rubrics; TRAIN Soft-HURT gates on TRAIN pre-execution checklist self-reviews (δnoise = 15, in-round [iff] repair; §4.4)."

**Covers:** pre-execution checklist derivation (§4.1); chunk also spans solver-rollout, review, Analyze/Propose/Gate, deployment, space complexity and App. C–C.2 setup as above
