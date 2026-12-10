> [[index|Wiki]] | [[summary|Summary]]
# More Skills, Worse Agents? Skill Shadowing Degrades Performance When Expanding Skill Libraries — Digest
## 1. [[wiki/01-overview-skill-shadowing-thesis|More Skills, Worse Agents? Skill Shadowing Thesis]]
**In one sentence:** Expanding a skill library from oracle helpful skills to a 202-skill library drops agent pass rate by up to 21%, and that drop decomposes into skill shadowing (wrong-skill selection, the dominant and only significant effect, up to 68% of degradation) versus context overhead (small and indistinguishable from zero).
## Key points
- Skill libraries let agents load task-specific instructions on demand so non-expert users solve domain tasks without knowing which skills exist or how they work.
- Scaling from a small set of known-helpful (oracle) skills to a 202-skill library degrades pass rate by up to 21%, and by 21% averaged across both models in the authors' experiments.
- The paper defines library-induced degradation as the pass-rate drop between loading only known-helpful skills and loading the full library.
- The drop is decomposed by conditioning on skill invocation into skill shadowing (agent selects wrong skills more often as the library expands) and context overhead (enlarged context degrades execution even when selection is correct).
- Upper bounds are derived on both effects, and both empirical estimates and bounds show shadowing grows with library size while context overhead remains small and indistinguishable from zero.
- Skill shadowing accounts for up to 68% of degradation and is the only statistically significant effect; selection failure, not enlarged context, is the primary bottleneck.
- Shadowing example: in the mario-coin-counting task, the `video-frame-extraction` skill description superficially matched the query better than the helpful skill and was invoked in ALL 26 trajectories.
- Wrong skills are more dangerous than wrong tools because skills use broad overlapping natural-language descriptions and inject plausible-but-wrong reasoning treated as authoritative, whereas wrong tool calls produce detectable structured errors.
## 2. [[wiki/02-output-verification-method|Output Verification via the Verifier v]]
**In one sentence:** The chunk defines task success via an external verifier v (binary vs fractional pass rates), then formalizes oracle/distractor skills and invocation events to decompose the library-induced pass-rate drop into context-overhead and skill-shadowing effects with upper bounds, and reports experiments where the drop grows with library size and shadowing dominates.
## Key points
- The verifier v is external to the agent trajectory: it evaluates the final environment state and the agent cannot observe or interact with it.
- Task completion is the random variable T_q = #{passed subtasks verified by v}/m ∈ {0, 1/m, …, 1} (Eq. 2); binary pass rate p(q, A_θ, S) = Pr[T_q = 1] (Eq. 3) and fractional pass rate p̄(q, A_θ, S) = E[T_q] (Eq. 4), which coincide when m = 1.
- The oracle skill set S⋆(q) = {S_i ∈ S | p(q, {S_i}) − p(q, ∅) ≥ τ} (Eq. 5) is determined empirically per task in isolation against a no-skill baseline with threshold τ; all non-oracle skills S \ S⋆(q) are distractors, not adversarially constructed.
- Every trajectory with S⋆(q) ≠ ∅ falls into exactly one invocation event: (n) no skill invoked (I = ∅), (m) mixed invocation (I ≠ ∅ and I ⊈ S⋆(q)), or (o) oracle-only invocation (∅ ≠ I ⊆ S⋆(q)).
- The library-induced pass-rate drop is Δ(q, S) = p(q, S⋆(q)) − p(q, S) (Eq. 6), exactly decomposed (Eq. 10) into context overhead Δ_ctx (same selection, worse execution under full-library context) plus skill shadowing Δ_shd (same conditional pass rates, probability mass shifting from o into m and n).
- Under Assumption 1 (ρ⋆_E ≥ ρ_E for E ∈ {n, o}), Lemma 1 bounds 0 ≤ Δ_ctx ≤ max(ρ⋆_n − ρ_n, ρ⋆_o − ρ_o), and Lemma 2 bounds Δ_shd by selection-instability times selection-stakes, ≤ |π⋆_n − π_n| + |π⋆_o − π_o| (Eqs. 13–14).
- Experiments on SkillsBench (88 tasks; 38 (task, model) pairs with ≥4% single-skill uplift: 21 Haiku 4.5 + 17 Sonnet 4.6; oracle-only baseline vs expanded libraries |S| ∈ {52, 102, 202}; 2,545 trajectories) find Δ grows .08 → .14 → .21 with Δ_shd (.03 → .08 → .14) the only component whose 95% CI excludes zero at |S| = 102 and 202, while Δ_ctx point estimates (.06, .06, .07) never separate from zero.
## 3. [[wiki/03-trajectory-share-distribution|Trajectory-Share Distribution Across the Four Invocation Patterns]]
**In one sentence:** As the skill library grows from oracle-only to 202 skills, the oracle-only trajectory share falls from 88.0% to 52.6% while the no-skill-invoked share rises from 12.0% to 38.5%, which the authors read as skill shadowing being the primary bottleneck.
## Key points
- Table 2 refines Definition 8's partition into four invocation patterns: oracle only, mixed – oracle invoked, mixed – oracle not invoked, and no skill invoked.
- At S = S⋆ (n = 552), trajectories are 88.0% oracle only, 0.0% mixed – oracle invoked, 0.0% mixed – oracle not invoked, and 12.0% no skill invoked.
- At |S| = 52 (n = 542), the shares shift to 80.3% oracle only, 0.9% mixed – oracle invoked, 2.8% mixed – oracle not invoked, and 16.1% no skill invoked.
- At |S| = 102 (n = 988), the shares are 64.4% oracle only, 1.4% mixed – oracle invoked, 5.9% mixed – oracle not invoked, and 28.3% no skill invoked.
- At |S| = 202 (n = 494), the shares are 52.6% oracle only, 1.6% mixed – oracle invoked, 7.3% mixed – oracle not invoked, and 38.5% no skill invoked.
- The Discussion states skill shadowing is the primary bottleneck when scaling a skill library: "once semantically similar skills compete for selection, accuracy degrades regardless of the underlying model."
- Proposed next steps are retrieval-based pre-filtering, description disambiguation, learned routing, or other techniques attacking the shadowing bottleneck directly.
- The study's scope is 202 skills on two models from a single provider with modest context overhead, so whether patterns and mitigations hold at an order-of-magnitude larger scale or across diverse architectures remains an open question.
## 4. [[wiki/04-per-model-decomposition-results|Table 5: Per-model decomposition of ∆]]
**In one sentence:** Table 5 decomposes ∆ (Definition 9) into ∆ctx and ∆shd (Eq. 10) per model, showing ∆shd dominates for Haiku 4.5 with a CI excluding zero at the largest library, while ∆ctx matches or exceeds ∆shd for Sonnet 4.6 but without statistical power to distinguish from zero.
## Key points
- Table 5 decomposes ∆ (Definition 9) into ∆ctx and ∆shd (Eq. 10), with ∆ctx + ∆shd = ∆ on every point estimate.
- Estimates use 95% joint two-stage clustered-bootstrap CIs with 2,000 trials and random seed 42; bold marks CIs excluding zero.
- For Haiku 4.5 at |S|=52: ∆ctx .09 [−.10, .27], ∆shd .02 [−.04, .07], ∆ .10 [−.08, .28].
- For Haiku 4.5 at |S|=102: ∆ctx .15 [−.04, .34], ∆shd .07 [.00, .16], ∆ .22 [.05, .39].
- For Haiku 4.5 at |S|=202: ∆ctx .09 [−.18, .36], ∆shd .17 [.02, .37], ∆ .26 [.09, .43], with ∆shd dominating and its CI excluding zero at this largest library.
- For Sonnet 4.6: |S|=52 gives .05 [−.22, .33] / .01 [−.07, .10] / .06 [−.21, .33]; |S|=102 gives .03 [−.23, .30] / .02 [−.06, .10] / .05 [−.21, .31]; |S|=202 gives .11 [−.16, .40] / .04 [−.04, .15] / .15 [−.11, .41].
- For Sonnet 4.6, ∆ctx matches or exceeds ∆shd at every library size, but the chunk states there is not necessary statistical power to distinguish from zero.
- Pooled estimates appear in Table 1, not in Table 5.
## 5. [[wiki/05-per-bucket-trajectory-results|Table 10 reports the per-bucket trajectory]]
**In one sentence:** Table 10 shows Haiku and Sonnet fail differently as the skill library grows — Haiku abandons skill use while Sonnet increasingly invokes the wrong skills — a contrast that underlies the decomposition pattern in Table 1.
## Key points
- Table 10 reports per-bucket trajectory shares as the skill library grows.
- On Haiku, "oracle only" (event o) collapses with library expansion.
- On Haiku, the displaced mass from event o goes almost entirely into "no skill invoked" (event n).
- On Haiku, the two mixed buckets stay small at every library size.
- Haiku's failure mode under expansion is therefore abandonment: it picks no skill rather than the wrong skill.
- On Sonnet, event o declines more gently and event n stays small.
- On Sonnet, the displaced mass goes into the two "mixed" sub-cases of event m, so its failure mode is wrong selection: it keeps invoking skills but increasingly the wrong ones.
- This per-model contrast underlies the decomposition pattern in Table 1.
## The argument in five moves
1. Skills let agents load domain instructions on demand, but scaling from oracle-only to a 202-skill library drops pass rate by up to 21%.
2. The drop is formalized as library-induced degradation Δ and exactly decomposed by invocation event into skill shadowing (selection shifts from o into m and n) and context overhead (worse execution at fixed selection), with upper bounds factoring shadowing into selection instability times selection stakes.
3. Pooled experiments show Δ grows .08 → .14 → .21 with library size while only Δ_shd separates from zero and reaches up to 68% of the drop, leaving context overhead small and indistinguishable from zero.
4. Trajectory shares confirm the mechanism: oracle-only mass collapses 88.0% → 52.6% as no-skill-invoked mass rises 12.0% → 38.5% with growing mixed invocation.
5. Per-model cuts qualify the pooled verdict: Haiku fails by abandonment (mass into n, shadowing dominant and significant) while Sonnet fails by wrong selection (mass into m, context overhead matching shadowing but underpowered), so selection — via pre-filtering, disambiguation, or routing — is the primary bottleneck within the studied 202-skill, single-provider scope.
