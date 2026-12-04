---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: More Skills, Worse Agents? Skill Shadowing Degrades Performance When Expanding Skill Libraries

### Q1. What is the paper's central thesis about expanding skill libraries?

> [!tip]- Answer
> Expanding from oracle-only skills to a 202-skill library drops agent pass rate by up to 21%, averaging 21% across both models tested. The drop decomposes into skill shadowing (wrong-skill selection, the dominant and only significant effect at up to 68% of degradation) versus context overhead (small and indistinguishable from zero). Selection failure, not enlarged context, is therefore the primary bottleneck. See [[wiki/01-overview-skill-shadowing-thesis|More Skills, Worse Agents? Skill Shadowing Thesis]].

### Q2. Why is a wrong skill more dangerous than a wrong tool call?

> [!tip]- Answer
> Skills use broad overlapping natural-language descriptions, so a distractor such as `video-frame-extraction` can superficially match a query better than the helpful skill, as in the mario-coin-counting task where it was invoked in all 26 trajectories. A wrong skill then injects plausible-but-wrong reasoning that the agent treats as authoritative. A wrong tool call instead yields detectable structured errors such as type mismatches or API error codes. See [[wiki/01-overview-skill-shadowing-thesis|More Skills, Worse Agents? Skill Shadowing Thesis]].

### Q3. How are task success, oracle skills, and invocation events formalized?

> [!tip]- Answer
> Task completion is T_q, the fraction of verifier-passed subtasks, with binary pass rate p = Pr[T_q = 1] and fractional pass rate p-bar = E[T_q], coinciding when m = 1. The oracle set S-star(q) holds skills beating the no-skill baseline by threshold tau in isolation, and all others are non-adversarial distractors. Every trajectory with a non-empty oracle set falls into exactly one event: (n) no skill invoked, (m) mixed invocation, or (o) oracle-only invocation. See [[wiki/02-output-verification-method|Output Verification via the Verifier v]].

### Q4. How is library-induced degradation decomposed and bounded?

> [!tip]- Answer
> The drop Delta = p(q, S-star) − p(q, S) decomposes exactly into context overhead Delta_ctx (same selection, worse execution under full-library context) plus skill shadowing Delta_shd (probability mass shifting from o into m and n). Under Assumption 1 that conditional pass rates under the oracle-only library weakly dominate, Lemma 1 bounds Delta_ctx by the worst conditional-rate gap and Lemma 2 bounds Delta_shd by selection instability times selection stakes. Shadowing is large only when selection both shifts and moves mass toward lower-performing events. See [[wiki/02-output-verification-method|Output Verification via the Verifier v]].

### Q5. What pooled experimental numbers show shadowing dominating?

> [!tip]- Answer
> On SkillsBench (88 tasks; 38 task-model pairs with ≥4% single-skill uplift; libraries of 52, 102, and 202 skills; 2,545 trajectories), Delta grows .08 → .14 → .21 while Delta_shd grows .03 → .08 → .14 and is the only component whose 95% CI excludes zero at sizes 102 and 202. Delta_ctx point estimates (.06, .06, .07) never separate from zero, though within-event-o pass-rate falls suggest overhead is real but underpowered. The Lemma 1 and 2 bounds corroborate this: the shadowing bound grows sharply while the overhead bound stays small. See [[wiki/02-output-verification-method|Output Verification via the Verifier v]].

### Q6. How does the trajectory-share distribution shift as the library grows?

> [!tip]- Answer
> Refining Definition 8 into four patterns, oracle-only share falls 88.0% → 80.3% → 64.4% → 52.6% from oracle-only to 52, 102, and 202 skills, while no-skill-invoked share rises 12.0% → 16.1% → 28.3% → 38.5%. Mixed–oracle-invoked stays tiny (0.0% → 1.6%) and mixed–oracle-not-invoked grows modestly (0.0% → 7.3%). The authors read this collapse of oracle-only mass as shadowing being the primary bottleneck. See [[wiki/03-trajectory-share-distribution|Trajectory-Share Distribution Across the Four Invocation Patterns]].

### Q7. What does the per-model decomposition in Table 5 show for Haiku 4.5 versus Sonnet 4.6?

> [!tip]- Answer
> Estimates use 95% joint two-stage clustered-bootstrap CIs (2,000 trials, seed 42) with Delta_ctx + Delta_shd = Delta exactly. For Haiku 4.5 at 202 skills, Delta_shd is .17 [.02, .37] and dominates Delta of .26 [.09, .43] with a CI excluding zero, while Delta_ctx is .09 [−.18, .36]. For Sonnet 4.6 at 202 skills, Delta_ctx (.11 [−.16, .40]) matches or exceeds Delta_shd (.04 [−.04, .15]) at every size but lacks statistical power to distinguish either from zero. See [[wiki/04-per-model-decomposition-results|Table 5: Per-model decomposition of ∆]].

### Q8. How do Haiku's and Sonnet's failure modes differ under library expansion?

> [!tip]- Answer
> On Haiku, oracle-only (event o) collapses and displaced mass goes almost entirely into no-skill-invoked (event n), with mixed buckets staying small — an abandonment mode where the agent picks no skill. On Sonnet, event o declines more gently, event n stays small, and displaced mass goes into the two mixed sub-cases of event m — a wrong-selection mode where the agent keeps invoking skills but increasingly the wrong ones. This per-model contrast underlies the decomposition pattern in Table 1. See [[wiki/05-per-bucket-trajectory-results|Table 10 reports the per-bucket trajectory]].

### Q9. Given the 202-skill, single-provider scope, should a team scaling a skill library prioritize selection routing over context-window fixes?

> [!tip]- Answer
> Yes, prioritize retrieval-based pre-filtering, description disambiguation, or learned routing first, since shadowing is the only significant effect (up to 68% of the drop) while context overhead never separates from zero at this scale. Still treat context-overhead point estimates as suggestive rather than absent, and re-validate both effects before assuming the pattern holds at order-of-magnitude larger libraries or across diverse architectures. Pilot each mitigation with oracle-only versus full-library A/B trials on the team's own models. See [[wiki/03-trajectory-share-distribution|Trajectory-Share Distribution Across the Four Invocation Patterns]].
