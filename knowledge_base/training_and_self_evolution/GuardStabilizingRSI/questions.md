---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: GUARD: Stabilizing Recursive Self-Improvement with Regret Guidance

### Q1. What problem does GUARD solve, and what is its core idea?

> [!tip]- Answer
> GUARD addresses recursive self-improvement where a frozen-model agent's editable harness (prompts, skills, tool rules, memory) is self-edited without external graders, which usually causes regressions, forgetting, and memory bloat. Its core idea is to decompose each task into pre-execution self-checks and guide harness updates with directional regret, pinning mastered rules and prioritizing newly broken behaviors. Each round pools parallel candidate edits and promotes one through a Soft-HURT gate only when gains outweigh regressions. See [[wiki/01-overview-and-problem|Overview and Problem]].

### Q2. Why does continually self-editing one persistent harness degrade without reference answers?

> [!tip]- Answer
> Because every edit changes later rollouts, free-form reflection and scalar scores mix two signals: behaviors the latest edit newly broke versus gaps the agent never solved. That mixing causes local over-triggering, catastrophic forgetting across shifts, and prompt bloat from unverified or conflicting rules. GUARD therefore freezes model weights and treats harness adaptation as gradient-free text-space policy optimization with regret and group-relative scoring. See [[wiki/02-background-offline-regularization|Background: Task Shift and Offline-Regularized Self-Improvement]].

### Q3. How are rollouts steered when the solver model stays frozen?

> [!tip]- Answer
> Rollouts are drawn as τ ∼ πθ(· | q, Wt,g) with solver weights θ fixed in adaptation and testing; only the harness playbook W is optimized as structured Markdown (workflows, domain rules, SKILL.md, MEMORY.md, [iff <condition>] preconditions). Adaptation follows Wt,g = E(Wt−1,g, Ht,g) up to Tmax without access to held-out answers, verifiers V★, or rubrics, using only task prompts, tool schemas, trajectories, and self-reviewer judgments. At test time evolution is frozen and each unseen task runs once under WT,g. See [[wiki/03-rollout-steering|Steering Rollouts with a Fixed Solver and Evolving Harness]].

### Q4. How are trajectories scored and criteria ranked into the regret bundle?

> [!tip]- Answer
> Each trajectory gets a continuous score S(τ) = 100 · mean graded-criterion reward, plus a strict variant that is 0 on a blocking sandbox error, 100 if all graded criteria pass, and S(τ)/2 otherwise. Criteria are ranked by paired regret Priority = Δhurt + Δgap, where Δhurt captures obedience drops between incumbents and Δgap captures remaining failure. The bundle Bt,g sorts Regressed, Unsolved Gap, and Mastered lists by descending Priority for the proposer. See [[wiki/04-regret-score-and-strict-gate|Regret Score and Strict Gate]].

### Q5. How does the promotion update rule select and carry forward candidates?

> [!tip]- Answer
> Each round scores M parallel candidates with replicated rollouts using hurt-penalized fitness Rm = Perfm − β|Qm⁻| + γ|Qm⁺| (β > γ), standardized within the group, with the winner m★ = arg max Â_m. Best and worst candidates are contrasted to evolve next-round strategy prompts, split as floor(M/2) winner copies and the rest loser copies. The winner is promoted only when its mean gain beats its Soft-HURT penalty, keeping deployment at single-rollout cost. See [[wiki/05-promotion-update-rule|Promotion Update Rule]].

### Q6. What happens when the best candidate fails the gate, and how are rejections reused?

> [!tip]- Answer
> Only the best candidate m★ is tested against the Soft-HURT gate; if it fails, a single conditional repair is tried when 1 ≤ |Q⁻| ≤ h_rep, otherwise the incumbent is kept so every promoted update obeys the gate. Rejected decisions are logged as deduplicated entries to an on-disk ledger Lg and rendered into the next bundle at O(1) prompt cost, never re-executed. Theorem 1 then gives non-decreasing self-review scores with bounded paid-for regressions. See [[wiki/06-repaired-candidates-and-suite-params|Repaired Candidates and Suite Params]].

### Q7. What do the zero-condition and concentration bound say about gated promotion?

> [!tip]- Answer
> The gate's left-hand side is zero whenever Q_t⁻ is empty (in particular when h_max = 0), so hurt-free promotions pay no regression cost. With σ-sub-Gaussian replicate noise, the uniform bound (Eq. 16) keeps true means within 2σ√(2 log(2n_eval|G|/α)/(|Qg|Nrep)) of recorded scores across all groups. Per-group gating also advances a fraction of groups per round versus a global gate's all-must-pass rule, and dense per-criterion grading removes the 1/ε dependence of passive invariant discovery. See [[wiki/07-theory-zero-condition|Theory: Zero Left-Hand-Side Condition]] and [[wiki/15-promotion-threshold-hurt-vs-delta|Promotion Threshold: Hurt vs Delta]].

### Q8. What dominance guarantee does the paired priority give?

> [!tip]- Answer
> Any regressed criterion outranks any non-regressed criterion at equal or higher obedience, because Priority differences exceed the obedience drop δc; in the single-rollout binary case a fresh 1→0 regression scores 2 versus at most 1 for non-regressed criteria. Priority equals 0 exactly when the incumbent passes the criterion and it is unhurt, so nothing regressed or incumbent-failed is ever pinned. Simpler alternatives fail one side: frequency ranking misses dominance and signed difference misses the exact trade-off. See [[wiki/08-dominance-criterion|Dominance Criterion at Equal-or-Higher Performance]].

### Q9. What does Table 1 (PAST-Bench) show about GUARD versus persistent baselines?

> [!tip]- Answer
> Across 12 families with matched backbone, GUARD leads procedural task (0.830), mechanism (0.878), update (0.924), write precision (0.776), and evolve score (0.436) while tying the 0.167 pollution floor and sitting within 0.001 of the recall ceiling. Unscoped accumulators keep stale update clauses while aggressive rewriters triple pollution to 0.500 and depress write precision. GUARD has zero family losses on write precision or pollution across all four baseline comparisons. See [[wiki/09-past-bench-results|PAST-Bench Results (Table 1)]].

### Q10. What does GUARD achieve under the unified Gemini 4 adaptation family?

> [!tip]- Answer
> On hosted EvoHarnessBench GUARD reaches 80.80% ACC and 58.14% solved versus 74.52% for the next baseline and 71.91% static, with cohort progression 78.47%/84.17%/89.29% and zero 8-step budget exhaustions in 43 tasks. It does this with a compact 2,315-character playbook at 54.5% fewer tokens and 22.5% fewer calls per task. On Drift Gauntlet it ends at 73.22% final mean with +4.55pp plasticity and 0.00pp forgetting. See [[wiki/10-method-gemini-adaptation-family|Method (Unified Gemini 4) Adaptation Family]].

### Q11. Why is GUARD the only arm that never drops across drift blocks?

> [!tip]- Answer
> On 12 continual block transitions across workflow, topic, domain, and compound shifts, GUARD's stream-mean accuracy never decreases (0/12 drops) while every baseline suffers 3–8 drops, including RRSI falling below the base agent. The mechanism is signature-keyed playbook sections plus same-signature replay gating: 9/12 blocks promote, 3 opposing-drift overwrites are rejected where hurt equaled lift. Routing controls show signatures alone do not explain it — Analyze, Propose, and Soft-HURT account for about 74% of the gain. See [[wiki/11-robustness-tool-schema-shift|Robustness Under Tool-Schema Shift]].

### Q12. What does the offline summary (Table 4) establish about calibration and gating?

> [!tip]- Answer
> With zero oracle labels exposed during adaptation, GUARD beats the reference on hosted accuracy (80.80% vs 75.98%), rank concordance (82.2% vs 50.0%), and 19/19 non-regressive execution-gated promotions. Removing Analyze drops macro accuracy 7.33pp and removing Soft-HURT drops 10.35pp with regressions in 3/5 domains. Bypassing the gate on Calendar v3 costs 6.98pp of solve rate versus 0.00pp when the gate rejects the candidate. See [[wiki/12-offline-summary|Offline Summary (Table 4)]].

### Q13. What do the two reference-list chunks contain, and why do they matter for retrieval?

> [!tip]- Answer
> One chunk is only a bibliography fragment (entries [4]–[29]) naming harness and RSI items such as Meta-Harness, AutoHarness, MLGym, RSIBench-Data, and RSIGym, with no method or GRPO claim stated. The other lists references [30]–[62] on memory, curricula/regret, and benchmarks, then opens the appendix with the author block and the start of Theorem 1's proof. Both should be recalled as citation pointers only, not as evidence for optimizer or empirical claims. See [[wiki/13-optimization-references-grpo|Optimization References]] and [[wiki/14-references-memory-agents|References: Memory-Agent Prior Work]].

### Q14. How are experiment rounds and replicates fixed across benchmarks?

> [!tip]- Answer
> Despite early-stopping support, reported runs fix 1 round per teach/update episode (PAST-Bench), per stage adapt (EvoHarnessBench), and per online block (Drift Gauntlet), plus 3 adaptation rounds on the two professional suites, with Nrep = 1 generally and Nrep = 2 on professional suites. Hosted and drift controls use error-free aggregation, memoized playbook-scoped rollouts, and pre-execution signature routing to isolate GUARD's gains. No arm reads held-out sessions, drift boundaries, or grader files. See [[wiki/16-rubric-and-rounds|Rubric and Experiment Rounds Setup]].

### Q15. How does the framework comparison table position GUARD against prior work?

> [!tip]- Answer
> The table marks GUARD as optimizing harness/skills and text memory with regret ranking and a non-regression gate while updating zero model weights, unlike weight-optimizing rows (MLGym, Absolute Zero/R-Zero/Agent0, CLM). RRSI is the only other row with both regret ranking and an annealed budget, while GEPA keeps a Pareto archive with no incumbent promotion gate. Under matched backbones GUARD ranks first on overall task, recall, and evolve score with the lowest memory pollution. See [[wiki/17-framework-vs-environment-optimization|Framework / Environment Optimization Targets]].

### Q16. How do arms differ in candidates, rollouts, selection, and the seed prompt?

> [!tip]- Answer
> GUARD uses M=2 candidates with 2× execution and 1× critic rollouts, argmax group-standardized fitness plus Soft-HURT gating, and a 2-layer checklist self-review at 2,315 hosted characters. Baselines instead append/edit unconditionally (Hermes+), rewrite unconditionally (RRSI), keep per-instance Pareto archives (GEPA), or pick the best self-scored candidate ungated (Meta-Harness). Round 1 starts all candidates from the identical seed prompt s0, and contrasting the winner (R=109.31) against the loser (R=55.06) sets the Round-2 strategy prompts. See [[wiki/18-arms-candidates-rollouts-selection|Arms, Candidates, Rollouts, Selection and Seed Prompt]].

### Q17. What distinguishes winning edits from losing edits in the Round 2 prompts?

> [!tip]- Answer
> Winning rules attach narrow triggers to a concrete tool call or literal request phrase, while losing rules use broad always-on conditions that fire on nearly every task and hurt solved ones. Unconditional end-of-task action rules are dangerous because they cause spurious or duplicate writes; guidance should only interpret results. Winners also pin exact field formats, complete the data chain to the write field, order conditional lookups, and validate on a fix slice plus a champion-solved guard slice. See [[wiki/19-learnings-trigger-scope|Learnings: Trigger Scope Decides the Edit Outcome]].

### Q18. What does the checklist, rollout, and memory cost model look like?

> [!tip]- Answer
> Checklist derivation costs O(Q) model passes once at t=0, cached across all rounds and candidates; solver rollouts total O(TMQ) with O(TQ) parallel depth, and Layer 2 review adds O(TMQC) localized judgments with C=O(1). Analyze and Gate are CPU-only while Propose costs M+1 distiller calls per group per round with O(1)-in-T prompt prefill. Deployment discards the pool, reviewer, and ledger for a single rollout per task — 59,651 tokens/task (−54.5%) and 0/43 exhaustions on EvoHarnessBench. See [[wiki/20-pre-execution-checklist-derivation|Pre-execution Checklist Derivation]].

### Q19. What do the professional-suite and continual-drift-stream results show together?

> [!tip]- Answer
> On 24 TRAIN → 16 frozen DEV tasks × 2 trials, GUARD gains +7.19pp official on PRBench-Legal and +12.50pp on Fin-Rate & Ledger with zero hurt tasks, beating RRSI and Meta-Harness on both. Across the four K-block drift streams it is the only method with zero forgetting on every stream (F=0.00pp) and positive final gains of +2.22 to +5.00pp, including the highest compound-drift mean at 74.17%. A rejected workflow-drift overwrite illustrates the gate keeping the incumbent when a 6.25pp lift came with equal hurt. See [[wiki/21-suite-train-frozen-split|Suite (24 TRAIN to 16 Frozen DEV)]] and [[wiki/22-continual-drift-stream|Continual Drift Stream (K Blocks)]].

### Q20. Your team can afford two candidate evaluations per round on a shifting tool API: should you run parallel M=2 pooling or spend the same budget on sequential single-candidate search?

> [!tip]- Answer
> Choose parallel M=2 pooling with group-standardized selection and the Soft-HURT gate, because at matched budget it wins by +2.23pp pooled accuracy, turns backward transfer positive (+0.61% vs negative for both M=1 arms), and cuts rejected gate rounds by 64% (4 vs 11 ledger entries). The paired-regret Analyze stage and gate are held constant in that comparison, so the gain isolates pooling. Prefer sequential search only if rollouts cannot be parallelized at all, since depth then dominates. See [[wiki/23-sequential-search-comparison|Parallel M=2 Pooling vs Equal-Budget Sequential Search]].
