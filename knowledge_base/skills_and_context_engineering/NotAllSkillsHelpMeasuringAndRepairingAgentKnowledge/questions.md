---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: Not All Skills Help: Measuring and Repairing Agent Knowledge

### Q1. What failure mode motivates ASSAY, and how does ASSAY separate the roles of LLM judgment and empirical measurement?

> [!tip]- Answer
> The failure mode is that skills distilled from successful trajectories become overhead or distraction when their task-context assumptions are violated, yet prior pipelines delegate generation, retention, and retrieval entirely to LLM judgment with no check of whether a skill helps. ASSAY keeps judgment only for the creative act of generating candidate skills and restructuring proposals, while all retention and per-task application decisions derive from the randomized-masking causal matrix C. This separation is implemented in three stages: measure per-skill effects on a held-out set, restructure offline under a development gate, and suppress negatively predicted skills per test task. See [[wiki/01-not-all-skills-help-measuring-and|ASSAY Overview]].

### Q2. How is the cell C[j,i] constructed under Bernoulli sampling, and what do the row mean C̄(j) and row range H(sj) measure?

> [!tip]- Answer
> Each of K masks includes every skill independently with probability f, and C[j,i] is the difference in mean success on development task di between masks that include sj and masks that exclude it, which unbiasedly estimates the average treatment effect marginalised over co-occurring skills. The row mean C̄(j) averages C[j,i] over all M development tasks to capture average marginal contribution, while the row range H(sj) takes max minus min over tasks to capture cross-task variation. A skill with H(sj) ≥ τ is defined as causally heterogeneous, and one with high H but near-zero C̄ is the most dangerous because opposing effects cancel in aggregate. See [[wiki/02-under-bernoulli-sampling-skills-are-included|Bernoulli Attribution]].

### Q3. How do the AppWorld and τ-bench evaluations differ in environment, agent, metric, and data splits, and what attribution budget do they share?

> [!tip]- Answer
> AppWorld simulates nine consumer apps where a ReAct agent writes multi-step Python via a code REPL with a 40-step budget, scored by Task Goal Completion on 168 test_normal and 417 test_challenge tasks; τ-bench simulates retail customer service where the native ToolCallingAgent converses with a GPT-4o customer under a 30-turn budget, scored by exact database-state match on 115 retail tasks with no partial credit. All agent calls use temperature 0 with strictly disjoint train/dev/test partitions, and C is recomputed per model because causal structure depends on the interpreting model. Both share K=12 masks at inclusion probability f=0.4 over M=15 development tasks, costing 180 rollouts per model with per-cell std at most 0.29. See [[wiki/03-benchmarks-appworld-simulates-consumer-tasks|Benchmarks]].

### Q4. Why do conditionally harmful skills survive any global curation threshold, and how does this paper position itself against prior skill-generation and retrieval work?

> [!tip]- Answer
> Both example skills have near-zero global scores because large positive effects on some tasks cancel large negative effects on others, so no global keep-or-remove threshold can isolate their conditional harm. Only per-task measurement disaggregated by task reveals the sign reversal, and only per-task masking can suppress the skill where it hurts while keeping it where it helps. Against prior work, the paper treats methods like Reflexion, ExpeL, ACE, and CUGA as raw-material generators that never aggregate cross-task evidence, and treats embedding-similarity retrieval as conflating topical relevance with helpfulness, since a semantically close verification skill can still induce wasteful steps. See [[wiki/04-both-skills-would-survive-selection|Global Thresholds Fail]].

### Q5. What does the GPT-5.1 attribution matrix reveal about the prevalence of heterogeneity, and which outcome-level tests confirm it is causal rather than noise?

> [!tip]- Answer
> On 15 development tasks by 103 curated skills, over 90% of skills have per-task range exceeding τsplit=0.40 with nearly every row containing both green help and red harm cells, while uniformly good or uniformly bad skills are effectively absent across all seven models. Per-cell permutation tests lack power at M=12, so the paper validates heterogeneity at outcome level: 96% selective masks with mean Jaccard 0.30, a 0.147 Drop-vs-Keep attribution gap, sign-reversing cases, split divergence in 7 of 13 splits, a 4.7 pp degradation under reverse masking, and 71%/70% bootstrap sign stability. Together these show masking direction, not mere context reduction, drives the gain. See [[wiki/05-causal-attribution-matrix|Attribution Matrix]].

### Q6. Describe the two sign-reversing AppWorld skills and where the pipeline gains concentrate by difficulty and action type.

> [!tip]- Answer
> Contact Validation vc-00054 has global C̄=-0.03 but ranges from +0.50 on shared-expense reconciliation where it catches name ambiguities to -0.67 on single-app tasks where it forces irrelevant cross-referencing; Response Checking vc-00021a has global C̄=+0.05 but ranges from +0.71 on mutation-heavy tasks where it catches silent failures to -0.23 on read-only tasks where it is pure overhead. Gains concentrate on harder multi-step work: for GPT-5.1 on test_challenge the uncurated ACE library degrades L2 and L3 relative to bare ReAct while the full method recovers to 68.7 and 71.3, and on τ-bench all models are near-perfect on read-only queries with the largest curation gains on complex return and cancel actions. See [[wiki/06-central-empirical-finding|Heterogeneity Finding]].

### Q7. What was wrong with skill psw-00007, how was it repaired, and why does statistical validation rely on outcome-level evidence at M=12?

> [!tip]- Answer
> The original psw-00007 unconditionally required looping over page_index, which helps browsing or scanning many emails but wastes step budget on targeted purchases of a known item. Repair splits it into psw-00007a that keeps exhaustive pagination only for browsing or multi-message scanning and psw-00007b that forbids it for targeted or prior-seller-constrained purchases, with trigger conditions proposed by the base LLM and both variants passing the no-regression gate on all 15 attribution tasks. Per-cell tests at M=12 have only 38.5% power to detect a ±0.30 effect with per-cell σ=0.29, so the paper leans on k=8 averaging that cuts decision noise to σ≈0.10 with 97.2% directional stability plus six convergent outcome-level signals. See [[wiki/07-skill-repair-before-after-case|Skill Repair]].

### Q8. What are the fixed ASSAY hyperparameters for attribution, restructuring, and masking, and what does the sequential ablation show about their relative contributions?

> [!tip]- Answer
> Attribution fixes M=15 development tasks, K=12 masks, and keep probability f=0.4; restructuring fixes τsplit=0.40, at most 15 split candidates, τretire=0.10, and merge similarity 0.85; masking uses k=8 neighbours, softmax temperature 5, mask threshold -0.10, and minimum 30 retained skills with Qwen3-Emb-0.6B embeddings. Sequential ablation on GPT-5.1 AppWorld test_normal gives +6.0 pp for templates, +2.0 pp more for offline restructuring, and +7.5 pp more for per-task masking to reach 77.4, confirming the bottleneck is matching skills to tasks at inference time rather than removing globally bad skills. Library sizes before restructuring range from 71 to 126 on AppWorld, so the same fixed settings transfer across models without per-cell tuning. See [[wiki/06-central-empirical-finding|Heterogeneity Finding]].

### Q9. Your team has budget for only one curation investment: deeper offline restructuring of the library or per-task masking at inference time — which do you prioritize for AppWorld-style multi-step tasks and why?

> [!tip]- Answer
> Prioritize per-task masking at inference time, because ablation shows it contributes the largest increment (+7.5 pp versus +2.0 pp for offline restructuring) and directly addresses the dominant pattern that over 90% of skills are conditionally helpful. Offline restructuring alone leaves a static library that cannot adapt when a skill's assumptions fail on a new task, while masking with fallback personalizes the active subset per task and degrades gracefully. Reserve deeper restructuring for cases where splits show systematic divergence or where masking logs reveal repeatedly suppressed skills worth rewriting as conditional variants. See [[wiki/05-causal-attribution-matrix|Attribution Matrix]].
