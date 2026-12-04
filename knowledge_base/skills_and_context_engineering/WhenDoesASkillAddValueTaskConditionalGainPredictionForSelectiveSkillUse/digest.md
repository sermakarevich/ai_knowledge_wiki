> [[index|Wiki]] | [[summary|Summary]]

# When Does a Skill Add Value? Task-Conditional Gain Prediction for Selective Skill Use — Digest

## 1. [[wiki/01-when-does-a-skill-add-value|When Does a Skill Add Value? Task-Conditional Gain Prediction for Selective Skill Use]]
**In one sentence:** Agent skills often provide no benefit and can hurt performance while adding token costs, so the paper introduces SKILL DELTA, a local predictor that transfers paired with/without-skill execution gains to new tasks to selectively use skills before execution.

- Agent skills are expected to improve task performance, yet the paper finds they often provide no benefit and can even hurt performance while incurring additional token costs.
- The core question is predictive and pre-execution: can we predict whether a skill will help before the agent acts, holding the agent fixed and predicting change in its success chance.
- SKILL DELTA predicts task-conditional skill gains from paired executions of the same agent with and without the skill, with repetition improving precision.
- A local predictor transfers historical gains to new tasks without retraining the agent by aggregating paired gains from eligible historical tasks via nearby fixed task embeddings.
- Under explicit transfer assumptions, the analysis links support coverage, representation mismatch, and execution noise to prediction error and decision regret.
- Across five benchmarks and three target agents, paired history improves observed-gain ranking over skill-assisted outcomes alone in 12 of 15 settings.
- At matched expected skill-use rates, SKILL DELTA selective use improves success over random activation in all 15 settings, with an average absolute gain of 4.3%.
- Most of the advantage comes from allocation across task groups; evidence for additional within-group selection value is strongest on ToolQA and weaker elsewhere.

## 2. [[wiki/02-execution-conditions|Execution Conditions and Method Setup]]
**In one sentence:** Skill value is defined as the task-conditional change in success probability from supplying the skill, estimated from paired with/without-skill executions and used by SKILL DELTA to predict gain from similar historical tasks and selectively apply the skill only when predicted gain exceeds a threshold.

- Gain τ(t,s) is the change in success probability when the skill is supplied; with fixed skill context the notation simplifies to μ₁(t), μ₀(t), τ(t), and π_b(t).
- Two tasks can each have 80% success with the skill yet have gains of zero and 40% when their no-skill success rates are 80% and 40%, so predicting skill-assisted success alone cannot identify which task benefits.
- Observed paired gain is D̂_i = μ̂₁(t_i,s_i) − μ̂₀(t_i,s₀) with E[D̂_i | t_i,s_i] = τ(t_i,s_i) (Eq. 2); one paired execution gives D_i ∈ {−1, 0, 1} for harm, no change, or help, and independent repetitions under a fixed execution distribution reduce noise.
- Selective use policy π̂_η(t,s) = 1{τ̂(t,s) > η} (Eq. 3) applies the skill only when predicted gain exceeds threshold η, with η = 0 selecting positive predicted gains and larger η requiring larger predicted benefit, evaluated against Always-off and Always-on.
- Transfer requires the Lipschitz-like relation |τ(t) − τ(t′)| ≤ L·d(φ(t),φ(t′)) + ε_φ (Eq. 4), where φ is task text, d is distance, and ε_φ captures gain differences unexplained by representation distance, e.g. a calculator skill helping a unit-conversion question but not a definition question on the same medical quantity.
- Theorem 1 bounds prediction error by |τ̂(t) − τ(t)| ≤ Lρ_w(t) + ε_φ + sqrt(2 log(2/δ) Σ w_i(t)²/r_i) (Eq. 5), separating coverage (weighted radius ρ_w), representation residual, and execution noise; larger support pools supply closer neighbors, more neighbors trade noise against transfer bias, and more repetitions improve precision at fixed coverage.
- SKILL DELTA predicts gain by averaging paired gains of up to k eligible neighbors selected by skill/family scope and ranked by question-only cosine similarity, weighted by clipped cosine weights (Eq. 6) with uniform fallback, e.g. gains +1, 0, −1 with weights 0.5, 0.3, 0.2 give τ̂ = 0.3; zero-gain neighbors retain weight and pull the estimate toward zero.
- A wrong selective-use decision costs threshold-relative regret R_η(â,t) = |τ(t) − η|·1{â_η(t) ≠ a_η(t)} (Eq. 7), bounded by gain error R_η ≤ |τ̂(t) − τ(t)| ≤ B(t) (Eq. 8); e.g. at η = 0, skipping a 50%→51% gain loses less than skipping 50%→70%, so evaluation must consider gain magnitude alongside ranking (AUROC), success rate, token usage, and matched-use-rate advantage over a random policy with the same use rate.

## 3. [[wiki/03-sra-bench-evaluation-domains|SRA-Bench Evaluation Domains and Protocol]]
**In one sentence:** Four SRA-Bench domains plus SpreadsheetBench are evaluated under three fixed agent stacks with paired with/without-skill executions, and a unified leave-one-task-out k=6 same-family signed-gain predictor (SkillDelta) is tested for gain-sign ranking (RQ1) and selective-use decision value (RQ2).

- Task/skill inventory is ToolQA (1,430 tasks / 14 skills), MedCalc-Bench (1,100 / 55), BigCodeBench (1,136 / 139), LogicBench (760 / 19), and SpreadsheetBench (399 / 1 external skill source).
- Three fixed target-agent stacks — Qwen-Turbo, GLM-5.3-Flash, DeepSeek-V4-Flash — each run every task with and without its skill at temperature zero with frozen artifacts and benchmark-provided evaluators.
- Skill-enabled condition uses the supplied skill for ToolQA and LogicBench, a calculator skill for MedCalc-Bench, all gold skills for BigCodeBench, and an externally optimized spreadsheet skill with a pinned evaluation harness.
- Execution repeats: Qwen-Turbo and GLM-5.3-Flash use one paired execution per task except LogicBench (three-repeat means); DeepSeek-V4-Flash uses three-repeat means on all five benchmarks; profiles and token ledgers are frozen per stack and never pooled.
- SkillDelta prediction averages signed gains from up to k=6 same-family neighbors with nonnegative cosine weights on shared question-only text-embedding-3-small vectors (1,536 dims, L2-normalized), enabling the skill only when score is strictly positive.
- RQ1 gain-sign AUROC: paired evidence improves over the no-outcome reference on 12 of 15 stack–benchmark panels and over the with-skill-only reference on 12, exceeding both on 10; SkillDelta continuous scores exceed binary self-judge scores on all 15 panels.
- RQ2 decision value: SkillDelta improves success over Always-off and saves tokens versus Always-on on all 15 panels (mean 63.12% vs 64.04% Always-on, 20.8% mean token savings, range 3.0–49.4%), with 14 task-bootstrap intervals excluding zero and +4.3% mean success over rate-matched random activation (0.61% within-group + 3.72% between-group).
- Direct self-judgment enables the skill on over 91% of tasks in 14 of 15 panels (exception DeepSeek-V4-Flash SpreadsheetBench at 44.4%) and increases total tokens by 2.6–98.2% relative to Always-on including its routing call.

## 4. [[wiki/04-model-results|What makes transfer work, limitations, and conclusion]]
**In one sentence:** Paired-history transfer depends on support coverage, neighborhood locality-vs-noise trade-offs, and execution repetitions, and SKILL DELTA uses it to improve success over random activation mainly by allocating skills across task groups, with reuse-dependent deployment costs and representation limits.

- Fixed within-family, cosine-weighted k = 6 scores with each target excluded from support underlie the Figure 3 success–token trade-off sweeps, with stars at default (η = 0) and triangles at the highest retrospectively found success.
- Larger within-family support pools generally help ToolQA and MedCalc-Bench by providing closer neighbors and reducing the coverage term Lρw, while LogicBench varies across agents and need not improve monotonically.
- Neighborhood size trades noise against locality: ToolQA favors intermediate neighborhoods, while MedCalc-Bench and LogicBench show agent-dependent minima or gains from broader pooling because larger effective support reduces execution noise but can increase ρw.
- With neighborhoods fixed, increasing execution repetitions r reduces gain MAE in all nine Figure 4 panels with diminishing returns, consistent with the r−1/2 noise term that improves support-gain precision while leaving coverage and representation unchanged.
- Representation limits prediction: TF–IDF yields higher gain-sign AUROC on three of five Qwen-Turbo benchmarks, with BigCodeBench rising from 0.527 to 0.582 under the same paired history, and semantic similarity alone need not preserve skill-benefit similarity.
- Deployment reuses paired evaluation records for repeated execution under stable agent/skill conditions; reported token savings exclude bank construction, target encoding, and retrieval, and agent or skill changes require rechecking the bank.
- Across five benchmarks and three agents, selection improves success over random activation at the same expected skill-use rate, mainly from allocation across task groups with the clearest additional within-group value on ToolQA.

## 5. [[wiki/05-ai-use-statement|AI-Use Statement and Declarations]]
**In one sentence:** This chunk contains the paper's AI-use, ethics, and reproducibility declarations plus the start of the references and Appendix A, stating AI-assisted writing/coding/analysis with author responsibility, benchmark-only human-subject scope with audited hosted-model use, and code-only public release with retained task-level outcomes in a separate supplement.

- The authors led the research while AI tools assisted with writing, coding, and analysis, and the authors revised, checked, and take full responsibility for the final paper.
- The work uses existing agent benchmarks and collects no new human-subject data.
- Experiments invoke hosted language-model services with model identities, token usage, failures, and costs recorded for audit, while credentials and private service metadata are excluded from released artifacts.
- Applications involving safety-critical instructions require a separate safety assessment beyond the task-success and token metrics studied here, with deployment trade-offs discussed in Section 6.
- The public code repository provides the core predictor, evaluation utilities, data-collection code, and DeepSeek Harness plugin.
- The separate review supplement contains retained task-level outcomes, embeddings, and scripts for recomputing main metrics, RQ3 curves, threshold sweeps, selection components, and Ridge controls.
- The public release contains code only; experimental protocols and proofs appear in the appendix.

## 6. [[wiki/06-proof-joint-support-outcome-distribution|Proof. Fix the joint support-outcome distribution.]]
**In one sentence:** Two extensions with identical observed support distributions can give opposite target gains, so support-only prediction cannot be uniformly correct, and the chunk then proves a local gain-prediction bound separating transfer mismatch from execution noise and translates it into threshold, regret, abstention, and fresh-task generalization guarantees.

- Two extensions can both have μ₀(t⋆) = 1/2 with μ₁⁺(t⋆) = 3/4 versus μ₁⁻(t⋆) = 1/4, giving opposite target gains but identical distributions for every observed support variable.
- A support-based predictor has the same distribution in both worlds and therefore cannot be correct uniformly.
- If two conditions independently succeed with probability 1/2, then τ(t) = 0, yet one paired execution gives Pr(D_b = 1) = Pr(D_b = −1) = 1/4, so the observed label 1{D_b > 0} used for RQ1 AUROC differs from the expected gain τ_b.
- Theorem 1 decomposes error as τ_b(t) − τ(t) = Z_w(t) + b_w(t), where Z_w(t) is execution noise and b_w(t) is transfer mismatch, with |b_w(t)| ≤ Lρ_w(t) + ε_φ and Pr(|Z_w(t)| ≥ x) ≤ 2 exp(−x² / (2v_w(t))).
- With k equally weighted neighbors and r repetitions, v_w = 1/(kr); at δ = 0.05 and k = 6 the minimum noise terms are approximately 1.109 for r = 1 and 0.640 for r = 3, and since |τ| ≤ 1 the r = 1 case cannot certify a zero-threshold decision.
- Effective support is n_eff(t) = (Σ_i w_i(t)²)⁻¹ with v_w(t) = 1/(r n_eff(t)) when all r_i = r, and at most k nonzero weights with equal r gives v_w ≥ 1/(kr) by Cauchy–Schwarz.
- On the event |τ_b(t) − τ(t)| ≤ B(t), threshold disagreement implies |τ(t) − η| ≤ B(t); routing regret satisfies Equation (8) and is at most B_δ(t) on the Theorem 1 event, while the three-way abstention gate and conservative rule a_safe(t) = 1{τ_b(t) − B_δ(t) > η} have regret at most 2B_δ(t).
- Fresh-task generalization gives Pr(|τ_b(T) − τ(T)| > B_δ(T)) ≤ δ, decision error ≤ δ + Pr(|τ(T) − η(T)| ≤ B_δ(T)), mean regret ≤ L E[ρ_w(T)] + ε_φ + E[√v_w(T)], and a k-neighbor rate with u_n,k = (2k/(cn))^{1/ν} and coverage-failure probability e^{−k/4}.

## 7. [[wiki/07-balancing-analysis|Balancing coverage and noise for fixed δ, and evaluating frozen and cross-fitted policies]]
**In one sentence:** For fixed δ, balancing the (k/n)^{1/ν} coverage term against the (kr)^{-1/2} noise term gives an order (nr)^{-1/(ν+2)} error radius when the optimizing k is feasible, while frozen and leave-one-task-out policy values are unbiased under action–outcome independence and the appendix fixes the k = 6 empirical protocol with exact inventory and baseline numbers.

- For fixed δ, balancing (k/n)^{1/ν} and (kr)^{-1/2} gives order (nr)^{-1/(ν+2)} for the coverage and noise terms in the error radius when the optimizing k is feasible, with representation error remaining.
- The rate requires source mass near target tasks as in Equation (18) and does not follow from a within-inventory audit alone.
- Proposition 8 (Frozen finite-panel value, Eq. 20) states the estimator V̂(π̂) = (1/m) Σ [π̂(tj)Yj1 + (1 − π̂(tj))Yj0] is unbiased for mean success on the fixed target inventory when the policy is fixed independently of execution outcomes, with no smoothness or coverage assumptions.
- Leave-one-task-out evaluation gives the marginal identity E[ajYj1 + (1 − aj)Yj0 | t1:m] = E[aj | t1:m]μ1(tj) + (1 − E[aj | t1:m])μ0(tj) when aj is fitted from other tasks only; configuration selection still requires separate validation.
- Main inventories each contain 4,825 evaluable tasks: Qwen-Turbo and GLM-5.3-Flash each have 12,690 condition records, DeepSeek has 28,950 condition records over the same 4,825 tasks, all using shared 1,536-dimensional question vectors for the main analysis.
- Main results use same-family, cosine-weighted k = 6 neighbors with the zero-threshold signed-gain rule; keeping the same protocol with k = 3 yields 61.83% mean success, 4.63% matched-rate advantage, and 26.87% execution-token savings versus 63.12%, 4.33%, and 20.83% for k = 6, averaged with all 15 panels weighted equally.
- SKILL DELTA beats the self-judge baseline in balanced accuracy on 14 of 15 agent–benchmark cells (exception: DeepSeek BigCodeBench −0.03% [−3.36, 3.21]), with the largest gains on ToolQA and MedCalc-Bench (e.g. Qwen-Turbo ToolQA +30.41% [27.99, 32.75]).

## 8. [[wiki/08-task-bootstrap-intervals|Task-Bootstrap Intervals for Main Results (Table 5)]]
**In one sentence:** Task-bootstrap 95% intervals confirm positive success gains almost everywhere except Qwen-Turbo SpreadsheetBench, and decompose the 4.33% selection advantage into 0.61% within-group selection plus 3.72% between-group allocation, with Ridge policy controls and sweep/archive settings fixing the uncertainty accounting.

- Table 5 reports 10,000 task resamples with scores and actions fixed: gains are absolute success-rate differences from Always-off, with point estimates in Figure 2 and Table 2.
- The only success-gain interval including zero is Qwen-Turbo SpreadsheetBench at [-0.8, 5.5]; all other 14 stack-benchmark success-gain intervals are entirely positive.
- AUROC intervals are weakest on BigCodeBench (e.g. Qwen-Turbo [0.478, 0.577]) and strongest on ToolQA/MedCalc-Bench (e.g. Qwen-Turbo ToolQA [0.849, 0.907], MedCalc-Bench [0.751, 0.810]).
- Selection value at matched skill-use rate (Figure 6, 5,000 task or whole-family resamples) gives an equal-weight mean absolute advantage over random activation of 4.33%, with all point estimates positive but some intervals including zero.
- Advantage over global matched-rate random activation decomposes exactly (Eq. 21) into within-group selection plus between-group allocation, using recorded groups: skill families (ToolQA, MedCalc-Bench, LogicBench), focal groups (BigCodeBench), task types (SpreadsheetBench).
- Across 15 panels, the equal-weight within-group mean is 0.61% [0.37, 0.93] and between-group mean is 3.72% [3.47, 3.91], summing to 4.33%, from 5,000 within-group task bootstraps preserving group sizes; only ToolQA shows reliable within-group selection (three-agent mean 4.41%, every agent interval excludes zero).
- Single- and dual-Ridge policy controls (Table 6) use identical grouped partitions, shared signed-gain head plus incremental-token head for Dual Ridge, and validation selecting least-token policy with success no lower than Always-on; Dual Ridge adds savings (e.g. Qwen MedCalc-Bench 19.55% save, GLM MedCalc-Bench 62.44% save) with intervals conditioning on fixed test policies.

## 9. [[wiki/09-task-skill-structure|Task–Skill Structure and Support Coverage]]
**In one sentence:** Task–skill inventories create sparse within-group support — e.g. BigCodeBench's 86 focal groups have median size three including 29 singletons — which zeroes out within-group selection and limits reusable evidence, while frozen Qwen-Turbo predictors still post prospective success gains on unseen tasks even as ranking falls to chance under natural distribution shift.

- All three agents share the audited task IDs and supplied conditions, so the task–skill structure counted once covers every agent; Table 1 lists the task and skill inventories.
- Single-skill families give fixed per-skill support: ToolQA has 100 tasks for each of 13 skills and 130 for one, MedCalc-Bench has 20 tasks per skill, and LogicBench has 40, with analysis groups matching the supplied skills.
- BigCodeBench injects all annotated skills together to form 575 distinct bundles, with 3,140 annotation edges giving each task two to six supplied skills; the edges record membership, not separate skill interventions.
- The 86 BigCodeBench focal analysis groups have median size three including 29 singletons, so a large inventory still offers little support within a particular group and group size limits available support for within-family predictors.
- A singleton has no within-group support after target exclusion and its within-group selection term is exactly zero since its action equals the group's use rate (likewise for any uniform-action group), and eligible neighbors can receive different skill combinations because group membership does not fix the injected bundle.
- SpreadsheetBench uses one shared skill for 274 cell-level and 125 sheet-level tasks, so its two analysis groups distinguish task types rather than different skills.
- Prospective Qwen-Turbo stress tests on unseen/shifted tasks retain success gains over Always-off (+20.00%, +16.21%, +2.00%, +7.00%) but the natural-distribution BigCode panel's AUROC falls to .502, showing improvement over skipping and gain ranking must be assessed separately under shift.

## The argument in five moves

1. Skills often add no benefit and can hurt while costing tokens, so the question is reframed as pre-execution prediction of task-conditional gain for a fixed agent rather than predicting skill-assisted success alone.
2. Gain is formalized as the change in success probability between skill and no-skill conditions, measured by paired executions, with a Lipschitz-like transfer assumption linking gain similarity to task-embedding distance plus a representation residual.
3. SKILL DELTA implements this as a local estimator averaging signed paired gains from up to k same-family, cosine-weighted neighbors with a threshold rule, bounded by Theorem 1 into coverage, representation, and execution-noise terms that map to regret and abstention guarantees.
4. Across five benchmarks and three fixed agent stacks, paired history beats skill-only outcomes at gain-sign ranking in 12 of 15 settings and selective use beats rate-matched random activation everywhere (+4.3% mean), while saving tokens versus Always-on — mostly via between-group allocation with clear within-group selection only on ToolQA.
5. Evidence scaling, representation ablations, and prospective stress tests confirm the mechanism and its limits: larger pools and more repetitions reduce coverage and noise errors, TF-IDF can beat semantic embeddings, and under natural shift success gains persist even as ranking falls to chance, making bank reuse central to deployment.
