> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Critical Analysis: Skill-Use: Can LLMs Actually Use Skills in Agentic Harnesses?

## Claims vs. evidence
- Claim: reliable skill use remains out of reach (best SU 0.613). Evidence: strong.
- Eight LLMs (Claude Opus 4.7/4.8, GPT-5.5, DeepSeek-V4-Pro, GLM-5.1, MiniMax-M3, Kimi-K2.6, Qwen3.6-Max) × two harnesses (Claude Code, Codex), 177 sandboxed tasks, gated SU scoring.
- Head result GPT-5.5 under CC at SU 0.613; best under Codex is Opus 4.8 at 0.559; even triggered-only Compliance† peaks near 0.638.
- Claim: Trigger and Compliance are independent bottlenecks. Evidence: solid.
- High-trigger models (~0.94–0.97 under CC) still break on procedure; selection-bound models (~0.32 trigger) match head-level conditional Compliance once triggered.
- Under Codex triggers compress into a narrower band and conditional Compliance drives variance — the bottleneck location moves with the harness.
- Claim: skill use is harness-conditioned, not a model property. Evidence: convincing.
- Rankings flip by harness; head models correlate across harnesses (r ~0.52–0.65) while mid-tier open models correlate weakly (r ~0.28–0.42) with sign reversals in deltas.
- Claim: partial skill use hurts (paired gain turns positive only near SU ~0.5). Evidence: moderate-strong.
- 779 triggered runs paired with no-skill baselines show the threshold; mechanism (committing to a toolchain without carrying it through) is plausible, though binning detail is thin.
- Claim: Boundary is easier than Compliance except in Security. Evidence: consistent.
- Boundary exceeds Compliance in every category except Security & Compliance; the signed Compliance−Boundary gap is negative for every model under both harnesses.
- Preloading effects corroborate the recognition story: Trigger deltas reach +0.24 (DeepSeek) and +0.21 (GLM) while conditional execution sits near the diagonal.
- Library-size effect is an entry cost, not a slope: the visible drop hits at 1→10 skills, driven by no-skill outcomes rather than wrong-skill picks.

## Genuinely new vs. repackaged
- Genuinely new: Trigger under progressive disclosure as a first-class, gated metric.
- Prior skill benchmarks (SkillsBench, SkillLearnBench, SLBench) score artifact quality or preloaded adherence; SKILL-USE withholds the procedure and zeroes execution credit without retrieval.
- Genuinely new: the gated SU formulation SU = g · [αC + (1−α)B], α = 0.7, with ranking stability demonstrated across α ∈ [0.5, 0.75].
- Genuinely new: the three-stage pipeline — 105,586 candidates to 79 skills via four-phase mining, masked-skill screening run twice, cross-family adversarial review, trajectory-anchored rubrics (1,314 items, 4.8 skill-exclusive requirements per task).
- Repackaged: the harness-matters finding echoes prior harness-variance studies the authors cite; SKILL-USE confirms it for skills rather than discovering it.
- Repackaged: concrete-beats-abstract (file/DB/data-science skills outscore planning-heavy business/architecture skills) restates known instruction-following difficulty gradients.
- Repackaged: the Security inversion (good Compliance, worst Boundary) restates the familiar helpfulness-vs-restraint tension, now measured cleanly.

## Weaknesses and blind spots
- Two harnesses only (CC and Codex) carry the whole harness-dependence thesis; Gemini excluded (schema sanitiser broke the Skill tool), narrowing generality.
- LLM-judge circularity: GPT-5.4 scores semantic items while GPT-5.5 is the headline leader; rescore stability (Compliance ICC 0.604, SU 0.530, Boundary 0.471) bounds but does not remove family bias.
- Skill-exclusivity is defined by what current strong models fail without the skill — a moving target that decays as base models absorb these procedures.
- Boundary is structurally secondary (α = 0.7, cap on prohibition weight), yet the Security inversion shows restraint matters most exactly where it is weakest.
- Out-of-scope analysis rests on 53 tasks with only 9 disagreement cases; the negative within-scope-SU vs. avoidance correlation is striking but fragile at that n.
- Library scaling stops at N = 30 with random distractors; real deployments have hundreds of overlapping skills with ranked retrieval, not random slots.
- Sham-trigger rate (triggered traces with Compliance < 0.3, worst under Codex for weak executors) shows high Trigger can mask shallow following — a caveat the headline SU partly hides.
- No latency, cost, or turn-efficiency reporting accompanies the quality scores, so the operational price of faithful skill use (120-turn CC vs. 80-turn Codex budgets, 1,500s limits) is left unpriced.
- All tasks are single-skill, in-scope executions plus synthetic out-of-scope negatives; multi-skill composition and skill-conflict resolution — the realistic enterprise case — are untested.

## Applicability
- Treat the 0.5 SU threshold as an operational gate: never assume a skill library helps; measure paired gain (TCskill − TCbase) per skill before rollout.
- Invest in Trigger first: the name plus one-line description is the entire retrieval interface; keyword-rich names transfer, abstract names (moltbook-validator +0.62, tdd +0.27 ΔSU from preloading) misfire natively.
- Preloading diagnoses recognition vs. execution (Trigger deltas up to +0.24, conditional Compliance flat on the diagonal) — use it as a test mode, not a shipping fix.
- Design for harness portability: re-benchmark every skill per harness (deltas to ±0.18 SU, rank flips) and log Trigger / Compliance† / Boundary separately, not a single success rate.
- **Relevance to my work**
  - AI/ML engineering: adopt the masked-skill check and trajectory-anchored rubrics for internal evals — drop any checklist item a strong model passes without reading the skill doc.
  - Agentic systems: split skill telemetry into Trigger / Compliance† / Boundary plus sham-trigger rate; alert on read-and-skip profiles (high trigger, falling Compliance†) after harness upgrades.
  - Elisity data platform: write pipeline skills as operational recipes (named tool, exact format, ordered steps) with explicit NEVER Boundary items; require out-of-scope negative tasks before enabling auto-invocation, since top skill-followers over-invoke most.

## What this changes
- Ends the "just add a skill library" era: growth from 1 to 10 skills exacts an entry cost paid in no-skill misses (wrong-skill picks stay below a few percent), with little further decline to N = 30.
- Reframes skill engineering around recognition: the bottleneck is the name-plus-description decision, and hard-trigger skills drive most between-model variance — not keyword matching.
- Makes restraint a separate test: strong within-scope users (Opus, GPT-5.5 author most over-invocations) can be worst at suppression, so scope judgment needs its own negatives.
- Provides a reusable construction template (mine → masked-screen → adversarial review → triple validation on executability/consistency/reliability) stricter than most internal eval practice.
- Sets the SU ~0.5 bar: below it the artifact is neither what the skill demands nor what the model would produce unaided — shipping such skills is net-negative.
- Splits four execution profiles (balanced Opus, selection-bound DeepSeek/GLM, read-and-skip GPT-5.5/MiniMax, degenerate Qwen) — a useful diagnostic vocabulary for triaging our own agent failures.
- Makes skill naming a performance lever: abstract names gain most from preloading, so renaming plus description rewrites are cheaper than model upgrades.

## Verdict
- Scope is broad (nine domains, no single category dominating) yet depth per skill is thin (~2.2 tasks per skill); treat per-skill claims as suggestive and aggregate tiers as the reliable signal.
- Methodological care is high — frozen guidelines traced to concrete failures, human audit (79 triples, κ = 0.65), deterministic trigger gate, rescore and weight robustness — so the cautionary headline earns trust.
- Actionable for any team shipping agent skills, but not a drop-in adoption: replicate the Trigger/Compliance/Boundary split and the 0.5-gain gate on your own harness first. **trial**
