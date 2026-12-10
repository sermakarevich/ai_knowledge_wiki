> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Critical Analysis: Do Context Files Help Coding Agents? A Two-Agent Ablation Study on Real Repositories

## Claims vs. evidence
- Claim: injection strategy does not move correctness (bounded ≤10pp Claude, ≤15pp Codex). Evidence: Table 1 — Claude 53.3/55.6/55.6%, Codex 58.8/56.9/52.9%; omnibus p=1.00/0.66. Pairing is within-task, which is strong, but omnibus is admitted near-mechanical under floor/ceiling structure.
- Claim: null holds where power exists. Evidence: 4 Codex-borderline tasks give NONE 58% vs. ALWAYS ON 42% vs. SELECTIVE 42%. Directionally against context; small-n but the most informative slice, and it favors the null.
- Claim: failures gate on skill, not knowledge. Evidence: triage of near-misses (510 precision bug, 907 reactive-vs-proactive refresh, 554 miswired check, 593 type reasoning) plus 36-cell probe where real AGENTS.md never flips a near-miss (Codex 0/18; 907 NONE 109/1 never crosses). Probe is well-targeted; n=3 repeats keeps it suggestive, not decisive.
- Claim: borderline difficulty is agent-specific. Evidence: ρ=0.75/p=0.001 across 15 shared tasks, yet 6 borderline for exactly one agent and 6 differ in floor/ceiling (~40% mismatch). Correlation plus mismatch table makes this the best-supported secondary claim.
- Claim: only narrow process effects survive. Evidence: Claude SELECTIVE cache-creation lower 11/11 (p=0.001, pHolm=0.012); opshin full-suite runs 3.67→2.44→1.67 with ~24% wall-clock drop. First is confirmatory; second is explicitly post-hoc (n=4–5, p=0.125–0.25) and honestly labeled exploratory.
- Evaluation discipline is a strength: SWE-bench-style Tier-C gold tests applied after completion, agent blind to tests, egress-locked pod with remotes scrubbed and future history pruned. Correctness signal is therefore clean even where power is thin.
- Floor/ceiling structure limits what any strategy could show: most per-task markers coincide at 0 or 1, so the informative mass is the borderline subset — a point the authors make rather than bury.
- Dose ordering adds weak mechanistic texture: SELECTIVE < ALWAYS ON < NONE on both full-suite counts and duration for opshin/Claude, consistent with a warning-compliance story rather than random noise.

## Genuinely new vs. repackaged
- New: first controlled cross-family ablation isolating injection strategy (NONE vs. ALWAYS ON vs. SELECTIVE) on Claude Code and Codex with shared workspace, prompt, and gold-test pipeline.
- New: agent-specific borderline band as reconciliation mechanism for Paper 1 vs. Paper 2 — a testable hypothesis, not just a literature review gloss.
- New: pre-registered manipulation-validity probe design (re-run convention-closest near-misses under all strategies × both agents) as an antidote to inert-manipulation critiques of null results.
- New: quantified power reality — ∆=30pp caught only 57% at n=17/reps=3; ∆=10pp needs ~120–200 tasks; repeats 3→10 buy little (13%→58% at ∆=15pp). Task variance dominates.
- New: classifier-portability lesson — Codex emits 1 turn event/session, so turn≥30 silently dropped 8 high-effort tasks (18–51 calls, 410–1220s); tool calls recover them.
- Repackaged: correctness null confirms Gloaguen et al. (2026); cost-mechanics reading of Lulla et al. is reinterpretation, offered without access to prior task sets.
- Repackaged: TOST/permutation/bootstrap/Wohlin apparatus, RAG-vs-static-context framing, and SWE-bench-style gold evaluation are standard methods applied carefully, not invented here.
- Repackaged: efficiency-null detail (Codex tool calls 32/32/32, tokens ±3.8%, |dz|<0.2) restates the known harness-sensitivity point from Yang et al. (2024) without extending it.
- Genuinely useful synthesis: the paper makes the "larger corpus strengthens the null" direction-of-bias argument explicit — SELECTIVE had strictly more material on pdm/firebase and still did not win, which rescues a confounded arm into supporting evidence.

## Weaknesses and blind spots
- Underpowered by design: MDE >30pp; TOST bounds are descriptive, explicitly "not a powered equivalence claim" at n=15–17 clusters. A true 5–10pp effect — practically relevant at scale — cannot be excluded.
- Narrow scope: 3 Python repos, style-guide-type context, 248–1236 words; no other languages, monorepos, or exceptionally detailed files. Authors scope it; readers must not overgeneralize.
- SELECTIVE confound: content-matched only for opshin; pdm/wiki ~10× and firebase ~18× AGENTS.md size. Channel vs. corpus cannot be separated for 2/3 repos; cache-footprint attribution is therefore qualified.
- Asymmetric injection (Claude system prompt vs. Codex user-prepend), no natural "file sits in workspace" arm; ALWAYS ON every-turn injection is stronger than real discovery, so ecological-validity inference runs one direction only.
- Screening asymmetry: borderline band calibrated on Codex over 84 candidates; 2 high-effort tasks Codex-only under Claude budget cap; Codex-leaner/faster cross-agent read is confounded by tokenizer and accounting.
- Quality and provenance caveats: Good/Excellent ratings are authors' own rubric, not third-party audit; Claude repeat-0 ran locally (sensitivity check holds at ±3.3pp, but mixed provenance remains).
- Opshin cost-avoidance effect is post-hoc, single-repo, Claude-only, firebase showing opposite sign (+82s); purpose-built task-specific context ("a fact the agent provably cannot infer") is explicitly untested.
- Missing moderator analysis: file size spans 248–1236 words yet no size/quality interaction is tested; the "Excellent"-rated firebase file failing to help is noted but not modeled.
- Model snapshot risk: results pin claude-sonnet-4-6 and gpt-5.5 at one date; attention to mid-context or system-prompt handling (Liu et al. 2024a) may shift with updates, dating the null.
- Single-researcher provenance with AI-assisted drafting (disclosed, verified against data) plus full release mitigates but does not remove the need for independent replication at ~120-task scale.

## Applicability
- Directly applicable wherever AGENTS.md/CLAUDE.md investment is debated: generic style-guide context should not be expected to lift pass rates on real PR tasks.
- Portable methods: within-task paired ablation, per-agent borderline screening, manipulation-validity probe on near-misses, and power-by-tasks (not repeats) transfer to any agent-harness evaluation.
- Cost/latency angle is the actionable residue: warnings about expensive operations (e.g. ">20 min full suite") plus on-demand retrieval can cut wasted work without changing correctness.
- Non-applicable as stated: cross-language generalization, monorepo navigation, and semantic-retrieval SELECTIVE variants are out of scope and should not be read as covered.
- **Relevance to my work**
  - AI/ML engineering: deprioritize polishing generic repo guides for correctness; invest in task decomposition, tooling, example-driven prompts, and targeted cost/safety warnings instead.
  - Agentic systems: screen eval tasks per agent for dynamic range before ablating; use tool calls (not turns) as the portable effort metric; budget ~100+ tasks for ≤10pp claims.
  - Elisity data platform: trial a SELECTIVE-style wiki (short hint + on-demand reads) carrying build/test/latency guardrails for data-pipeline repos; measure full-suite invocations, wall-clock, and tokens — not just pass rate — since process savings are where context paid off.

## What this changes
- Stops the "just write a better AGENTS.md and correctness follows" theory for generic context: within <10–15pp bounds, it does not, and more material (10–18× wiki) still did not convert to passes.
- Reframes prior contradictions as compatible: correctness null on both families + mechanics-driven cost numbers + agent-specific informative bands, rather than one side being wrong.
- Shifts context-file ROI from outcome to process: keep files short and operational (what not to run, which tests are targeted, error-handling conventions); deliver selectively rather than always-on.
- Raises the bar for future claims: any context-effect study without per-agent screening, paired design, probe against inert manipulation, and a power calculation to ~120 tasks is under-identified.
- Reorders the context-engineering backlog: retrieval-hint + targeted warnings before encyclopedic guides; measure cache footprint and wasted test runs alongside pass rate.
- Leaves open a crisp next experiment: content-matched SELECTIVE split plus a natural-discovery arm, and one task-specific-fact probe per repo to test the boundary the authors concede.
- Practical metric shift: report blind full-suite invocations and cache-creation tokens as first-class outcomes; they moved where pass rates did not.

## Verdict
- A careful, honest, underpowered null with unusually good self-critique: confounds named, exploratory analyses labeled, data and harness released (291 runs, 288 evaluated, 36-cell probe). Single independent-researcher study, 3 Python repos, two model snapshots (sonnet-4-6, gpt-5.5) — so treat bounds as provisional, not universal.
- The skill-vs-knowledge triage and agent-specific-band arguments are the durable contributions even if the exact bounds shift with scale.
- Limits to respect: do not cite this as proof that "context never matters" — the study cannot see <30pp effects, excludes task-specific facts, and shows context changing behavior (fewer blind suites, perturbed strategies) without flipping outcomes.
- Practical upshot: do not fund generic-context authoring for correctness gains; do fund selective delivery plus cost-guardrail content and per-agent eval discipline. **trial**
