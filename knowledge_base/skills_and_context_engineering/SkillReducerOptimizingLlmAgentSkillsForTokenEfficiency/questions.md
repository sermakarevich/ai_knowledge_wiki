---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: SkillReducer: Optimizing LLM Agent Skills for Token Efficiency

### Q1. What token-efficiency problem motivates SkillReducer, and what is the per-invocation cost of a 10,000-token skill?

> [!tip]- Answer
> LLM coding-agent skills are pre-packaged instruction sets injected into the context window on every invocation, so each token incurs recurring monetary cost plus attention dilution. At current API pricing a 10,000-token skill costs $0.03 to $0.15 per invocation, which scales to hundreds of dollars for teams with frequent agent usage. A large-scale study of public skills is therefore motivated to quantify this injection-cost severity. See [[wiki/01-skillreducer-overview|SkillReducer Overview: Token-Efficiency Problem for LLM Agent Skills]].

### Q2. How is a skill formally decomposed for routing and loading, and why do the authors reject uniform token-level pruning for compressing it?

> [!tip]- Answer
> A skill `s` consists of description `s.d` for routing, body `s.b` injected on invocation, references `s.R` loaded alongside the body, and scripts that are out of scope because they do not consume context the same way. Runtime matching compares a request against all descriptions, then injects the winner's body plus references, either monolithically or tiered with on-demand `read_file` loading. Uniform methods such as LLMLingua perplexity pruning or direct LLM rewriting fail here because skills interleave actionable rules with examples and background and must preserve both routing correctness and task performance. See [[wiki/02-empirical-study-setup|Empirical Study Setup (arXiv:2603.29919v2 empirical)]].

### Q3. What does the Fig. 1 fragment actually preserve, and what must a careful reader refuse to conclude from it?

> [!tip]- Answer
> The fragment preserves only the caption on token-length distributions of descriptions and skill bodies across three sources, panel labels for description length and log-scale body length with ticks at 0 to 200 and repeated 10s, plus bare category labels and an uninterpretable numeric row. Its sole prose is the truncated lead-in about a bimodal quality problem with no mechanism or evidence following. No quantitative comparison or causal claim can be extracted beyond those labels, so any distribution shape or cross-source ranking inferred from this chunk alone would be fabrication. See [[wiki/03-numeric-figure-fragment|Numeric figure fragment (Fig. 1 token-length distributions)]].

### Q4. What three empirical findings define skill bloat, and how are they formalized as a cost-optimization problem?

> [!tip]- Answer
> Descriptions are poorly calibrated with 26.4% missing and 44.1% missing or under 20 tokens, bodies are only 38.5% actionable core rules with the rest background, examples, and templates, and 14.8% of Wild skills carry reference files totaling 1.67M tokens across 100 SkillHub skills regardless of task relevance. UMAP with GMM clustering at k equals 5 and silhouette 0.393 confirms the five-category taxonomy is structurally grounded rather than a classifier artifact. Total cost is formalized as Cost(s) equals |s.d| plus |s.b| plus the sum over references, minimized subject to routing equivalence and functional retention via description minimization, taxonomy-driven compression, and cross-file dedup with reference annotation. See [[wiki/04-umap-embedding-analysis|UMAP Embedding Analysis and Poorly Calibrated Skill Descriptions]].

### Q5. How do symptoms F1, F2, and F3 map consequences to SkillReducer stages?

> [!tip]- Answer
> F1 states 26.4% of descriptions are missing or too short so the router never selects the skill while its tokens are still paid, while verbose descriptions waste tokens on non-routing filler, requiring minimally sufficient descriptions in Stage 1. F2 states only 38.5% of body content is actionable core rules, requiring core-always-loaded separation with non-core deferred to on-demand modules in Stage 2. F3 states reference files load in full regardless of relevance, requiring body-reference dedup plus routing metadata for task-dependent loading in Stage 2. See [[wiki/05-missing-descriptions-symptom|F1 Symptom: 26.4% of Descriptions Missing]].

### Q6. How does Stage 1 validate a compressed description, and how are the 26.4% of missing or short descriptions handled?

> [!tip]- Answer
> Phase 1 delta-debugs semantic clauses against a simulated routing oracle with TF-IDF distractors plus an adversarial shadow skill, then Phase 2 builds Qval from queries where the original description triggers via REALTRIGGER through the Claude Code CLI and accepts the compressed form only if every Qval query still triggers. Otherwise selective restore greedily adds back up to three deleted units by trigger rate, falling back to the original description on failure, which yields 100% routing preservation across non-obsolete skills. For missing or short descriptions under 40 tokens, the LLM generates a replacement from primary capability, trigger condition, and unique identifiers before the same oracle validation. See [[wiki/06-qval-trigger-mechanism|Qval Trigger Mechanism and Selective Restore]].

### Q7. How does Gate 2 test a compressed skill, and how does the promote-to-core loop repair failures?

> [!tip]- Answer
> Gate 2 runs five diverse tasks per skill mixing core-only and needs-reference items under three conditions: D with no skill, A with the original body plus all references, and C with the compressed core plus read_file access to annotated references capped at six calls. Scoring is hybrid with 52.3% code-execution tests and 47.7% LLM-judge rubric tasks, and a skill passes only if Retention equals 1.0 on every task where the original non-zero baseline is the denominator. Failed non-core items are promoted to core_rule in original uncompressed form and Gate 2 is re-run for up to two iterations, a loop guaranteed to terminate as the core set grows monotonically within the finite item set. See [[wiki/07-trigger-condition-clause|Trigger-Condition Clause]].

### Q8. What token reductions does SkillReducer achieve, and what does the one-time compression cost imply?

> [!tip]- Answer
> Stage 1 cuts description tokens by 48.0% mean and Stage 2 cuts body tokens by 39.0% mean with about 1,000 tokens saved per skill, while SkillsBench bodies drop from 359K to 84K and a 200-skill wild sample reaches 77.5% mean core reduction rising to 95.8% for extra-large skills. Expected body cost from the empirical core ratio 0.383 and 0.3 loading rate is 0.568 times the original, and measured end-to-end input savings average 26.8% with no output inflation. Compression needs roughly 20 to 40 LLM calls per skill or about $14 to $18 for 600 skills, a one-time expense amortized within a few hundred invocations. See [[wiki/08-token-reduction-results|Token Reduction Results (Mean Body −39.0%)]].

### Q9. What do the same-budget baseline comparison and the component ablation show about what actually preserves quality?

> [!tip]- Answer
> At matched token budgets SkillReducer scores 0.909 with 0.949 retention and significantly beats LLMLingua at 0.820 retention, direct LLM compression, truncation, and random removal with p values at or below 0.003. Ablation shows taxonomy-driven classification is the key component because removing it drops retention to 0.919 for a 6.8 point gap, while reference dedup alone is safest at 1.000 retention and even beats the original by keeping the full body untouched. The Gate 2 feedback loop recovers 31 of 38 triggered skills across two rounds for 81.6% total recovery. See [[wiki/09-ablation-tables|Ablation Tables (Tables IV and VI)]].

### Q10. Why do further iterations show diminishing returns, and how broadly do the compressed skills transfer?

> [!tip]- Answer
> Feedback-triggering skills are systematically harder with longer bodies at 2,990 versus 1,673 tokens and lower core-rule share at 43.2% versus 51.1%, yet retention stays between 0.910 and 0.956 from light to aggressive compression with pass rates above 80%. Compression by DeepSeek-V3 transfers across five models from four families with mean retention 0.965 and across compressors, and 30 skills on OpenCode v1.2.27 retain 0.944 with compressed scores slightly above originals. About 10.7% of skills are already obsolete because even original descriptions never trigger, so Gate 2 doubles as a lifecycle signal for retirement. See [[wiki/10-diminishing-returns-finding|Diminishing Returns Beyond the First Iteration]].

### Q11. What does the marketing-strategy-pmm case study demonstrate end to end, and what bounds does the theory place on savings?

> [!tip]- Answer
> Description compression cuts 87 to 32 tokens by dropping inferable trigger phrases, body compression cuts 2,543 to 540 tokens by splitting templates, examples, and background into annotated references, and external references drop 9,476 to 6,691 tokens via dedup. Invocation falls from 12,019 to 540 tokens core-only or 7,231 tokens with all references loaded, with Gate 2 scoreC of 1.0 versus scoreA of 0.93 for a less-is-more gain. Expected cost theory with core ratio 0.383, internal factor 0.63, and loading rate 0.30 predicts about 0.426 times body cost for 57.4% best-case and 30.9% conservative reduction, bracketing the measured 26.8% to 43.2%. See [[wiki/11-silhouette-score-case-study|Silhouette Score and marketing-strategy-pmm Case Study]].

### Q12. Given the reported savings, quality gates, and failure modes, should a team adopt SkillReducer as a build-time preprocessing step for its skill library?

> [!tip]- Answer
> Yes for libraries with repeated invocations, because one-time compression buys large recurring savings with preserved quality and beats token-matched baselines while transferring across models and frameworks. The team should still gate deployment on Gate 2 retention, keep the two-iteration promote-to-core loop plus fallback, and retire the roughly 10% obsolete skills rather than compressing them. Caution is warranted only for skills with rules interleaved in examples where taxonomy separation can lose implicit dependencies and finite Gate 2 tasks may miss deployment failures. See [[wiki/11-silhouette-score-case-study|Silhouette Score and marketing-strategy-pmm Case Study]].
