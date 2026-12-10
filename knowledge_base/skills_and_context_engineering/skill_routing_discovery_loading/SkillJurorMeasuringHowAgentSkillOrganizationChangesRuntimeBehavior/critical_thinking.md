> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Critical Analysis: SkillJuror: Measuring How Agent Skill Organization Changes Runtime Behavior

## Claims vs. evidence
- Central claim — organization is a runtime intervention, not presentation — is well supported as a process effect but overstated as an outcome effect.
- Behavioral evidence is large and consistent: fanout 1.18 to 3.85 resources/trial, skill-step share 5.4% to 10.8%, support reads 66/410 to 364/410, helper evidence 3/410 to 118/410, distributed-skill-trial rate 20.7% to 48.4%.
- Uptake evidence is also strong: extracted events 717 to 1,902, ERU-positive means 1.33 to 3.92 per trajectory, ERU rate 76.0% to 84.6%, trajectories with ≥2 ERU events 95/410 to 335/410.
- Timing evidence supports the "implement-verify-repair" story: late-phase skill share 8.5% to 15.5%, with absolute skill use rising in every trajectory fifth.
- Outcome evidence is modest and fragile: PD 189/410 (46.1%) vs Baseline 172/410 (42.0%), a +17-pass (+4.1%) gap with paired task-level 95% CI half-width ±6.0%, so the interval covers zero.
- Per-task distribution confirms heterogeneity: 23 PD-better, 44 ties, 15 Baseline-better, with most nonzero deltas only one or two trials out of five.
- Efficiency claim is a trade-off, not a win: yield-normalized time falls 20.1 to 17.8 min/pass, but cost/pass is tied ($1.28 vs $1.31) because per-attempt cost rises ($0.54 vs $0.61 per trial).
- Construction-reliability claim is credible on its own terms: 88/88 Baseline and 88/88 PD materialized, 965/968 rubric items passed, 3/968 adjudicated with documented policy.
- No-Skill context strengthens the skill-matters claim but not the organization claim: No Skill 119/410 (29.0%) vs Baseline 42.0% vs PD 46.1%, so most of the lift comes from having a skill at all.
- Case studies align with the aggregate pattern: simpo-code-reproduction 0/5 to 5/5 under PD, while exoplanet-detection-period falls 5/5 to 3/5 on a 0.01 numeric tolerance and video-tutorial-indexer falls 5/5 to 2/5 strict despite 5/5 runtime completion.
- Origin/Origin-flat ablation usefully rules out "flattening alone" as the driver: both tie Baseline at 172/410 strict passes while costing more tokens and dollars per pass.

## Genuinely new vs. repackaged
- Genuinely new: reframing from skill availability to controlled skill-variant comparison, holding task scope, helpers, workflow obligations, and output contracts fixed.
- Genuinely new: paradigm-constrained transformation `BTsrc --fbase--> BT,Base --fpd--> BT,PD` with three-tier validation, making layout differences attributable rather than confounded by author style.
- Genuinely new: four-dimensional evaluation (outcome, efficiency, paradigm realization, routing quality) with formal within-task contrast Δ_d(T) = A_d(T,PD) − A_d(T,Base).
- Genuinely new: Effective Resource Uptake as a consumption-gated process metric, plus trajectory-thirds timing and bridge traces linking signal to local action to verifier outcome.
- Repackaged: Progressive Disclosure itself is Anthropic (2025) best practice; the paper tests rather than invents it.
- Repackaged: Harbor sandboxing, Codex harness, LLM-as-a-judge labels, cost-aware evaluation, and trajectory-aware benchmarking are composed from prior work (Zhou et al. 2026a; Gu et al. 2024; Erol et al. 2025).
- Repackaged: four translation patterns (targeted efficiency, uptake without success, fanout tax, completion with risk) systematize familiar evaluation-boundary effects rather than discovering a new mechanism.
- Genuinely new relative to Skills-Bench and SWE-Skills-Bench: the unit of analysis moves from adoption (no-skill vs curated vs self-generated) to organization holding knowledge fixed.
- Useful formalization: task bundle B_T,c, trial set R_T,c, and dimension-specific summaries A_d(T,c) make the paradigm effect, runtime mechanism, and translation pattern separable.

## Weaknesses and blind spots
- Statistical power is the central weakness: 82 tasks × 5 trials with a ±6.0% CI means the headline +4.1% cannot exclude no aggregate effect; the honest finding is behavioral, not outcome superiority.
- Single-substrate generality: one Codex/Harbor/GPT-5.4-high configuration, so model-, harness-, and prompt-sensitivity effects are unmeasured.
- ERU depends on LLM-assisted labels with no human-ground-truth reliability rate; boundary audits check coverage (807/807 calls) but not judge correctness or position bias.
- Construction audit circularity risk: a policy-aware Harbor GPT-5.4 audit judges variants built in a Harbor/GPT pipeline, with semantic equivalence asserted by rubric rather than proven.
- Exclusion and cutoff choices shape the estimate: 6/88 tasks dropped pre-run (2 credential, 4 >100k-token Baseline tails) plus a 56-task imputed Origin-flat view that borrows Baseline rows for 26 single-skill tasks.
- Scope is one contrast only: PD vs flat Baseline; scriptization, metadata/routing design, multi-skill libraries, and selection errors (Song et al. 2026) are explicitly out of scope.
- RQ4 strata are thin: code/security n=13, numeric n=14, media n=8, optimization/control n=12, with two-dimensional combinations withheld as exploratory — case studies illustrate but do not license strong moderator claims.
- Cost accounting rests on assumed GPT-5.4 standard rates and display-token conventions excluding cached reads, limiting deployment cost transfer.
- Partial-reward and broad-acceptance diagnostics are relegated to appendices, so sensitivity of the headline strict-pass (reward == 1) definition to near-miss outputs is underexplored in the main text.
- Prompt-slicing boundaries for bridge examples and LLM-judge event extraction (717 vs 1,902 events) mean PD's higher event count partly reflects more opportunities to be judged positive, not only better uptake per access.

## Applicability
- Use PD where agents must explore, diagnose, and repair with feedback (code reproduction, system diagnostics); keep flat centralized layouts where success is a rigid numeric tolerance or exact schema serialization.
- Design rule worth borrowing: concise root as router with explicit when/why-to-load pointers, granular constraints offloaded to references, helpers treated as on-demand debugging assets.
- Do not copy the +4.1% as an expected lift; copy the measurement apparatus: matched variants, repeated trials, yield-normalized cost, trajectory timing, and uptake-gated routing quality.
- For platform skills, pair every PD rollout with a flat control on the same tasks and require both trajectory deltas (fanout, late-stage reuse, ERU) and strict-pass deltas before claiming a win.
- **Relevance to my work**
  - AI/ML engineering: adopt the Δ_d(T) within-task contrast and yield-normalized min/tokens/cost per pass for prompt and skill regressions instead of reporting raw pass rate alone.
  - Agentic systems: implement PD-style lean roots with conditional routing for repair-heavy agents, and flat single-file bundles for threshold-gated or schema-gated tasks to avoid fanout tax and omission risk.
  - Elisity data platform: route diagnostic and remediation skills (network, policy, compliance checks) through PD with late-stage helper access, while keeping exact-output export and serialization skills flat and centralized.

## What this changes
- Shifts skill authoring guidance from aesthetic brevity to actionable routing: the root must anchor tool use at friction points, not merely be short.
- Makes trajectory evidence a first-class benchmark output: pass/fail alone obscured the largest effects, which appeared in fanout, timing, and ERU before aggregates.
- Narrows the universal-PD claim: PD changes search everywhere but converts to passes only when the evaluation boundary rewards iterative uptake rather than exact conformance.
- Sets a methodological bar for future skill claims: no organization claim without knowledge-matched counterfactuals, matched runtime, multi-trial deltas, and an ablation showing flattening or brevity alone does not explain the gain.
- Reframes cost discussions: higher per-attempt spend can still lower cost per success if yield rises, so platform accounting should report attempt, success-path, and yield views jointly as Table 4 does.

## Verdict
- Strengths: clean causal grain, audited construction pipeline, paired trajectory-plus-outcome evidence, honest heterogeneity and limitation reporting.
- Limits: outcome effect within noise, single model and harness, judge-based uptake metric, one paradigm contrast, thin task strata.
- Practical takeaway: a routing design pattern with a measurement toolkit, not a proven pass-rate intervention.
- Next step before wider rollout: replicate the PD-vs-flat contrast on a second model and a platform-representative task slice with pre-registered strict-pass and ERU deltas.
- **trial**
