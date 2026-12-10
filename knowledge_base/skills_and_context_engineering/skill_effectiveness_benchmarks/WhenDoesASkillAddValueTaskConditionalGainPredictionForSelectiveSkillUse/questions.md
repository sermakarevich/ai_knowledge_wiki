---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: When Does a Skill Add Value? Task-Conditional Gain Prediction for Selective Skill Use

### Q1. Why does the paper reframe skill use as pre-execution gain prediction for a fixed agent?

> [!tip]- Answer
> Because supplied skills often provide no benefit and can hurt success while adding token costs, so retrieving a relevant skill does not prove benefit. The paper holds the agent fixed and asks how its success chance changes with the skill before acting. See [[wiki/01-when-does-a-skill-add-value|When Does a Skill Add Value?]].

### Q2. What does the SKILL DELTA schematic in Figure 1 show from paired evidence to selective use?

> [!tip]- Answer
> It shows paired Off-versus-On outcomes giving observed gains of help (+1), harm (−1), or zero, then transfer through nearby question-only embeddings to predict gain for a new task. Thresholding that prediction decides Skip versus Use before the first model step. See [[wiki/01-when-does-a-skill-add-value|When Does a Skill Add Value?]].

### Q3. Why is predicting skill-assisted success alone insufficient to identify which task benefits?

> [!tip]- Answer
> Gain is defined as τ(t,s) = μ₁ − μ₀, so two tasks can each have 80% success with the skill yet have gains of zero and 40% when no-skill success is 80% and 40%. Only the second task benefits despite identical skill-assisted outcomes. See [[wiki/02-execution-conditions|Execution Conditions and Method Setup]].

### Q4. How is observed paired gain estimated and what does one paired execution reveal?

> [!tip]- Answer
> Support gain is estimated as D̂ᵢ = μ̂₁ − μ̂₀ with E[D̂ᵢ] = τ, and independent repetitions under a fixed execution distribution reduce noise. With one paired execution, Dᵢ ∈ {−1, 0, 1} records harm, no change, or help, combining expected gain with execution noise. See [[wiki/02-execution-conditions|Execution Conditions and Method Setup]].

### Q5. What are the three error sources in Theorem 1 and how does evidence scaling address each?

> [!tip]- Answer
> Error is bounded by |τ̂ − τ| ≤ Lρw + εφ + noise, separating coverage radius, representation residual, and execution noise. Larger pools can supply closer neighbors, more neighbors trade noise against transfer bias, and more repetitions improve precision at fixed coverage and representation. See [[wiki/02-execution-conditions|Execution Conditions and Method Setup]].

### Q6. How does the default SKILL DELTA predictor compute τ̂ and choose an action?

> [!tip]- Answer
> It averages signed paired gains from up to k = 6 same-family neighbors ranked by question-only cosine similarity with clipped-cosine weights and uniform fallback, where zero-gain neighbors pull the estimate toward zero. The policy π̂η = 1{τ̂ > η} uses the skill only when predicted gain exceeds η, with empty support falling back to score zero and Skip. See [[wiki/02-execution-conditions|Execution Conditions and Method Setup]].

### Q7. What evaluation inventory and protocol underlie the main RQ1 and RQ2 results?

> [!tip]- Answer
> Five benchmarks span ToolQA, MedCalc-Bench, BigCodeBench, LogicBench, and SpreadsheetBench across three fixed stacks Qwen-Turbo, GLM-5.3-Flash, and DeepSeek-V4-Flash with paired with/without-skill runs at temperature zero. Leave-one-task-out prediction uses shared 1,536-dim question embeddings with same-family k = 6 signed-gain scores and a strictly positive threshold. See [[wiki/03-sra-bench-evaluation-domains|SRA-Bench Evaluation Domains and Protocol]].

### Q8. What do RQ1 gain-sign ranking and RQ2 decision-value results show?

> [!tip]- Answer
> For RQ1, paired history improves AUROC over the no-outcome reference in 12 of 15 panels and over with-skill-only in 12, and beats binary self-judge scores on all 15. For RQ2, SkillDelta improves success over Always-off and saves tokens versus Always-on on all 15 panels, with +4.3% mean success over rate-matched random activation. See [[wiki/03-sra-bench-evaluation-domains|SRA-Bench Evaluation Domains and Protocol]].

### Q9. What limits transfer and deployment according to the discussion and conclusion?

> [!tip]- Answer
> Representation limits prediction since TF–IDF beats semantic embeddings on three of five Qwen-Turbo benchmarks, including BigCodeBench rising from 0.527 to 0.582. Deployment reuses paired banks under stable agent and skill conditions, but reported savings exclude bank construction and encoding, so reuse determines value. See [[wiki/04-model-results|What makes transfer work, limitations, and conclusion]].

### Q10. What do the AI-use, ethics, and reproducibility declarations state?

> [!tip]- Answer
> Authors led the research with AI assistance for writing, coding, and analysis while retaining full responsibility after revision and checking. The work uses existing benchmarks with no new human-subject data, audits hosted-model identity and costs, and releases code only plus a separate supplement with outcomes and recomputation scripts. See [[wiki/05-ai-use-statement|AI-Use Statement and Declarations]].

### Q11. Why can support-only prediction not uniformly identify unseen-task gain, and what does the bound imply for small k?

> [!tip]- Answer
> Two extensions can share μ₀ = 1/2 with μ₁ of 3/4 versus 1/4, giving opposite gains but identical support-outcome distributions, so no support-only predictor is uniformly correct. With k = 6 and δ = 0.05 the minimum noise terms are about 1.109 for r = 1 and 0.640 for r = 3, so r = 1 cannot certify a zero-threshold decision since |τ| ≤ 1. See [[wiki/06-proof-joint-support-outcome-distribution|Proof. Fix the joint support-outcome distribution.]].

### Q12. What rate balance and unbiased policy-evaluation results support the empirical protocol?

> [!tip]- Answer
> Balancing coverage (k/n)^{1/ν} against noise (kr)^{−1/2} gives order (nr)^{−1/(ν+2)} when the optimizing k is feasible, requiring source mass near targets rather than following from a within-inventory audit. Frozen and leave-one-task-out estimators are unbiased under action–outcome independence, and the same k = 6 protocol with k = 3 yields 61.83% success versus 63.12% with greater token savings. See [[wiki/07-balancing-analysis|Balancing coverage and noise for fixed δ, and evaluating frozen and cross-fitted policies]].

### Q13. How do task-bootstrap intervals decompose the 4.33% selection advantage?

> [!tip]- Answer
> With scores fixed over 10,000 resamples, only Qwen-Turbo SpreadsheetBench success-gain interval includes zero at [−0.8, 5.5], while BigCodeBench AUROC intervals remain weakest. The 4.33% matched-rate advantage splits exactly into 0.61% within-group selection and 3.72% between-group allocation, with reliable within-group selection only on ToolQA. See [[wiki/08-task-bootstrap-intervals|Task-Bootstrap Intervals for Main Results]].

### Q14. What sparse-support and shift evidence constrains fine-grained selection?

> [!tip]- Answer
> BigCodeBench has 86 focal groups with median size three including 29 singletons, so singletons have zero within-group selection after target exclusion and bundles vary within groups. Prospective Qwen-Turbo panels retain success gains over Always-off but natural-shift BigCode AUROC falls to .502, separating improvement over skipping from gain ranking. See [[wiki/09-task-skill-structure|Task–Skill Structure and Support Coverage]].

### Q15. Should a team deploying repeated tasks prioritize SKILL DELTA gating over always-on skills or LLM self-judgment?

> [!tip]- Answer
> Yes when the agent, skills, and task mixture are stable enough to reuse a paired bank, because selective gating beats rate-matched random use mainly via cross-group allocation while saving execution tokens versus Always-on. Prefer it over self-judgment since self-judgment enables the skill on over 91% of tasks in most panels and raises total tokens, and recheck the bank after agent or skill changes. See [[wiki/04-model-results|What makes transfer work, limitations, and conclusion]].
