> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]] | [[intermediate|Intermediate]]

# Expert Analysis: Waiting for Gödel: Do Self-Improving Agents Improve at Improving?

This paper reframes RSI from a trajectory question — do benchmark scores accelerate? — to a mechanism question:
does a self-edit produce a better editor of the same target?
Under harness-only self-modification with fixed weights, its answer is sobering:
task reward rises everywhere, editor advantage barely does.

## Claims vs. evidence

**Claim 1: Accelerating scores neither imply nor preclude RSI.**
The formalism is clean. With capability `q(t)`, trajectory tests look for `q-dot > 0, q-ddot > 0`
(power law `q-dot = c q^alpha`). Successive self-edit gains `g(An; An) = r(An+1) - r(An)`
confound editor and target contributions (Appendix C splits an editor term via
counterfactual `g(An; An+1)` from a target term). Headroom shrinkage can decelerate gains
even if every editor improves; richer target opportunity or monotone rescaling
(e.g. concave compression at high reward) can accelerate them without better editors.
Composite indices such as Epoch's Capabilities Index mitigate single-benchmark saturation
but remain outcome measures. Critique holds.

**Claim 2: Fixed-target editor advantage isolates improving ability.**
Defined as `e(B; A, C) = g(B; A) - g(B; C) = r(B[[A]]) - r(B[[C]])`
under same target code, budget, and evaluation history. Mean advantage
`e-bar(T; Ak, A0)` averages `m = 3` shared targets x 3 independent edits.
Holding the column fixed (Fig. 4) separates editor from target opportunity,
and spanning the archive reward range tests robustness as targets change.
Stochasticity is acknowledged: each comparison measures realised,
not definitive, advantage. Methodologically sound.

**Claim 3: Harness self-modification raises validation reward in all runs.**
Strong evidence. Five editor configurations x three benchmarks
(Polyglot 224 tasks 112/112, Terminal-Bench 2.0 89 tasks 44/45, ARC-AGI-3 252 games 126/126),
20 generations Polyglot/ARC and 10 Terminal-Bench, 6 h per edit,
full train trajectories but only mean validation reward visible.
Best-so-far curves (Fig. 3) rise above `A0` everywhere.
Stronger bases finish higher: Kimi-K3.1-Pro > Kimi-K3 > GLM-5.3-Flash as solver+editor;
with GLM-5.3-Flash fixed as solver, Opus 5.5 > Sonnet 5.5 > GLM-5.3-Flash.
Extends HarnessOpt-Bench intuition into a loop where editor and target co-evolve.

**Claim 4: Despite dual-objective selection, evolved editors are not reliably better editors.**
Supported but noisy. Parents sampled by `w_i = exp(be*rho_e + br*rho_r) - (c_i/kappa)^3`
with `be = 4, br = 2, kappa = 6`, favouring task reward plus parental advantage
`e_{n+1} = e(Ain; A_{n+1}, Ain)`; final `Ak` picked by mean descendant reward `S_k` (>=2 descendants).
Yet Fig. 4 `e-bar` is positive in most cells but varies by model/benchmark
and is "not uniformly distinguishable from zero"; both `A0` and `Ak` improve weak targets
and sometimes degrade strong ones. Appendix D changes are real — log analysers,
guideline maintenance, lineage reconstruction, regression detection, patch validation,
reviewer spawning, context management, interface checks (D.1.5), ARC probe (D.2.1),
deliverables check (D.2.2) — but streamline execution rather than intervention choice.

**Claim 5: Evolved editors are cheaper per edit; Hyperagents gap is a prompt artefact.**
Fig. 5 counts completion+reasoning tokens excluding prompt tokens;
`Ak` mostly uses fewer tokens per edit. Plausible but incomplete (see below).
The Hyperagents rerun is sharpest: public repo, joint score averaging paper-review accuracy
and robotics walking fitness, median best-so-far over 5 seeds.
Original one-line prompt reproduces the large full-vs-fixed gap (Fig. 6a);
adding `The path to previously generated agents ... is {eval_path}.` substantially narrows it (6b);
the explicit-objective prompt closes the median gap (6c, both benchmarks per Fig. B.1).
Much attributed "meta-improvement" is recovered by informing the baseline.

## Genuinely new vs. repackaged

Genuinely new here:
- Editor/target decomposition of RSI gains with an explicit counterfactual, turning Good/Schmidhuber/Godel-machine intuition into a testable estimand.
- Paired protocol: self-edit `A_{n+1} = Ain[[Ain]]` then child-edits-parent under identical history/budget archived with `(r, e)`, plus a multi-target swap with target-dependent history (`A0..At`, no later generations).
- Starting-harness relativity made operational: advantage is relative to `A0` (mini-swe-agent, temp 0.7, single `bash`, 400 turns, 12k truncation), with a prompt-sensitivity audit as a required control for any "better improver" claim.
- Validation-access discipline: full train trajectories but mean-only validation, blocking solution-copying while still leaking a selection signal.

Repackaged or consolidating:
- Lineage is explicit: Good (1965), Schmidhuber (1987/1993/2003), success-story algorithm, fitness-monotonic execution, STaR/ReST/self-distillation, Self-Refine/APE/OPRO/DSPy/GEPA/AFlow/GPTSwarm/AlphaEvolve, ADAS/Meta-Harness, Godel Agent/SICA/Darwin Godel Machine/Harness[2]/Prime Agent.
- Improving-the-improver precedents: Promptbreeder (mutation prompts), STOP (scaffold rewriting, closest precedent), Hyperagents joint evolution, Huxley–Godel descendant-guided expansion, Self-Rewarding LMs, Red Queen co-evolution, learned-optimizer cross-task evaluation.
- Benchmark critique extends StreamBench/SEA-Eval/SEAGym/EvoPathBench (fixed updater) and capability suites (kernel/post-train/data/algorithm/evaluator/RE-Bench/RSI-Exam) that measure contributory skills, not the loop itself.

## Weaknesses and blind spots

- Thin power: `m = 3` targets with 3 attempts each, +/-1 SE bars, no uniform significance, no pre-registered "ignition" threshold (cf. Srikanth et al.). One positive `e` is correctly called insufficient for sustained feedback, yet no accumulation model is tested.
- Leaky selection proxies: `S_k` conflates editing skill with inheriting strong parents; `be/br/kappa` sensitivity is unreported; validation mean enters both history and selection, enabling mild hill-climbing.
- Deliberately narrow scope that stays narrow: sandboxed, fixed weights, protected controller/orchestrator/evaluators/launchers/patch-helpers, trusted `A0` snapshot plus patch stacks. Parent selection, tasks, and evaluation are fixed "laws of physics", so weight-space programming, model-directed training, curricula-at-the-edge, hardware investment, and org-level co-evolution remain named futures, not tests. "Limited gains" therefore neither certifies safety nor calibrates near-term risk.
- Under-measured efficiency: token counts exclude prompt tokens where codified guidelines inflate cost, and ignore wall-clock, latency, retries, and the 6 h cap with no cost limit. Cheaper per edit need not mean more attempts per budget.
- Baseline dependence cuts both ways: if one sentence recovers the Hyperagents gap, the authors' own `A0` (already given eval-path plus explicit RSI objective per A.4.2) may be a strong ceiling compressing `e-bar`. Harmful instruction accumulation narrowing search is noted but not quantified.
- Reporting gaps: per-task variance hidden by mean-only validation; strong-target regressions unexplained; line churn (~3k lines Kimi-K3 vs. ~115k Opus 5.5 over 20 Polyglot gens) not linked to `e-bar`; no `be = 4` vs. reward-only ablation.

## Applicability

General rule: never accept a rising self-improvement curve as evidence of a better improver.
Demand a fixed-target, matched-budget, shared-history editor comparison
across reward-spaced targets, with an informed baseline that already sees
eval paths and the explicit objective.

**Relevance to my work**
- For AI/ML engineering: adopt the paired-edit audit for any auto-ML or scaffold-optimisation loop — freeze a target commit, let baseline vs. evolved scaffolds each propose N patches under identical logs/budget, and compare post-edit deltas before claiming compounding.
- For agentic systems: treat harness additions (reviewers, regression gates, log summarisers, interface/deliverables checks) as latency/token optimisations by default, not reasoning upgrades; gate them on `e-bar`-style deltas and prompt-inclusive cost, and watch for instruction bloat narrowing search.
- For the Elisity data platform: apply the same discipline to data-agent iterations (pipeline builders, eval harnesses, anomaly triage) — version prompts/tools explicitly, keep evaluators and launchers trusted and immutable, log train-only trajectories while reporting held-out means, and require the "one-sentence baseline" test before crediting an evolved orchestrator with better data-improvement ability.

## What this changes

- Demotes benchmark acceleration (including composite indices) from RSI detector to screening signal, and promotes direct editor comparison as the pre-deployment blueprint "easiest to steer while still weak".
- Makes baseline hygiene mandatory: any fixed-editor ablation must receive eval locations, prior patches/trajectories, and the self-improvement goal in the prompt, or its gap is uninterpretable.
- Splits the optimisation target: base-model upgrades change *which* intervention is chosen; harness self-edits currently change *how cheaply* it executes. Roadmaps betting on harness-only compounding should reallocate toward weights, curricula, bottleneck experiments, and evaluator co-design.
- Raises the bar for "ignition" claims: one local `e > 0` is necessary but not sufficient; sustained RSI needs accumulation curves of `e-bar` across generations and targets, not best-so-far reward curves.

## Verdict

Strong methods paper with a negative harness-only result under tight sandboxing
and a devastating prompt-sensitivity check on prior Hyperagents interpretation,
but underpowered and scope-limited by design.
Use it as an evaluation template, not as safety clearance
or a reason to abandon recursive-loop research.
For our agent and platform loops, run the fixed-target audit with an informed baseline
before scaling any self-evolving harness.

**trial**
