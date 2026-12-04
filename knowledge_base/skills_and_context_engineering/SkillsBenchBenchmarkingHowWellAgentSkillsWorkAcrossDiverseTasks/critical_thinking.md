> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Critical Analysis: SkillsBench: Benchmarking How Well Agent Skills Work Across Diverse Tasks

## Claims vs. evidence
- Headline claim (+16.6 pp, 33.9% → 50.5%, g 25.5%) is well supported: fixed 87-task × 3-trial frame, 18 configs, complete 261/261 coverage per condition, paired Δ at (config, task) level with 95% CIs.
- "Every configuration improves" holds in the table (+4.1 to +25.7 pp), but the spread matters more than the mean: GLM 5.1 (+25.7) and Gemini 3.1 Pro/CLI (+24.8) gain most, while Flash Lite (+4.1) and Gemini 3.5 Flash (+7.1) barely move.
- "Harness mediates benefit" is evidenced, not asserted: same model diverges by harness (Gemini 3.1 Pro 60.8% CLI vs 52.8% OH; Opus 4.7 61.2% CC vs 53.1% OH), so Skills are not mere extra context.
- "Focused beats exhaustive" has clean dose-response data: 1 skill +18.0, 2–3 +19.0, ≥4 +10.1; compact +19.0 / standard +21.5 vs detailed +14.5 / comprehensive +0.7 (N=5).
- "Small models with Skills match larger ones without" is true but narrow: MiniMax M2.7+Skills (34.9%) beats GLM 5.1/M3 baselines, yet top absolute still belongs to GPT-5.5 (67.3%), so Skills compress but do not erase the frontier gap.
- Self-generated Skills scoring below baseline (−8.1 to −11.5 pp on 3 configs) is the strongest control in the paper, backed by a 12-trajectory audit, not just means.
- Cost/time claims are honest about non-monotonicity: GPT-5.5+Skills is top at $1.67/trial vs Opus 4.8 at $14.02 with lower score; time broadly unchanged, slower half faster with Skills.
- Domain ordering is credible in direction (pretraining-poor procedural niches gain most) even if exact pp values are noisy given N=5–16 per domain.
- Top-10 task autopsy (+67.0 pp mean) grounds the lift in concrete mechanisms: executable scripts, canonical sources, format constraints, asserted invariants.

## Genuinely new vs. repackaged
- Genuinely new: first paired no-Skills vs curated-Skills benchmark with leakage controls (skills never named in instruction, oracle/verifier withheld, 100%-passing oracle gate, deterministic pytest, binary reward).
- Genuinely new: ecosystem census (2.014M source-partitioned Skills, 767K cloned, log-normal sizes, 1.2K-token SKILL.md median, 59.9% single-file) paired with efficacy data — scale context plus controlled experiment in one paper.
- Genuinely new: systematic heterogeneity map — domain spread (Science +28.8 vs Math & OR +9.7), invocation≠resolution finding, three failure patterns (heavy pipeline, displaced native strategy, undebuggable solver), five authoring patterns.
- Genuinely new: negative result on self-authorship with mechanisms (non-discovery in 10/12 pre-baked trajectories, creator/solver interference, confident-error lock-in like 3d-scan-calc 1000× bug).
- Repackaged: Skills themselves are file-system prompt packages (SKILL.md + scripts/references); Harbor containers, task-macro pass rates, and Wald CIs are standard eval machinery.
- Repackaged: "complexity contract" proposal (cost, boundaries, fallback) is sensible guidance, not a validated intervention — no A/B test shows it fixes the 13 negative-delta tasks.
- Split verdict on novelty: benchmark design and failure analysis are new; the underlying Skill artifact is an incremental packaging of prompts, templates, and scripts.
- Honest lineage: paper positions against per-domain fine-tuning and raw capability benchmarks rather than claiming a new agent architecture.

## Weaknesses and blind spots
- Selection inflates the headline: tasks with "no measurable separation between conditions" were rejected as low-signal, and only 87/400 (22%) survived — the benchmark selects for Skill-separable tasks by construction.
- Small N per slice: domains N=5–16, comprehensive bucket N=5; domain and complexity rankings are noisy and contributor-estimated difficulty (Core/Extended/Extreme) is uncalibrated.
- Coverage is terminal-container only (Ubuntu 24.04, no GPU, 1–4 CPUs, temp 0, 8K sliding window); no multi-turn, human-in-the-loop, long-horizon, or non-terminal agent validity is shown.
- Binary all-or-nothing scoring hides partial progress; near-misses (e.g., earthquake-plate 7/8 tests, 8.2% coordinate error) count the same as total failure.
- Self-generated arm is thin: only 3 configs, one protocol deviation (Claude max vs high effort), bounded audit visibility (no creator sessions for pre-baked family, Gemini CLI omits tool outputs).
- Leakage audit is imperfect: the clearest self-generated "win" (fix-visual-stability) is admitted sandbox leakage — an answer key, not reuse — raising questions about subtler verifier-overfitting in curated top-10 (+67.0 pp mean, prefix-cache 1.9%→94.4%).
- Metric reporting gaps: normalized gain is point-estimate only, CI formula extracted without sqrt(n), cost spans two orders of magnitude without variance analysis, and several figures extract as garbled PDF text.
- GPTZero + human review is a weak guarantee of human authorship; maintainer with/without-Skills experiments during review may themselves tune tasks toward the reported effect.
- Runtime errors are rare (0.8%, mostly command timeouts) but timeout-as-failure backfill and rerun-until-healthy selection could mask flaky-task variance.
- Token usage moves both directions with Skills (up for Gemini/Sonnet, down for Opus), so no general efficiency claim follows; budget per Skill from the ~1.8K-token median, not from averages.

## Applicability
- Directly applicable wherever agents do expertise-heavy procedural work: ship 1–3 compact Skills with executable defaults, canonical sources, format constraints, and verifier-facing invariants — not exhaustive manuals.
- Add applicability boundaries and a lightweight fallback to every Skill; the three failure patterns are a ready code-review checklist.
- Evaluate Skills by paired lift (Δ and normalized gain), not vibes or invocation rate; high invocation does not imply resolution.
- Do not rely on agents writing their own Skills at solve time with current harnesses; invest in expert curation and discovery (task-specific frontmatter) instead.
- **Relevance to my work**
  - AI/ML engineering: adopt the paired A/B harness (no-Skills vs curated-Skills, deterministic verifier, 3-trial frame) for regression-testing prompt/Skill changes before rollout.
  - Agentic systems: treat harness discovery loop as first-class — same model gains vary ±8 pp by harness; fix listing/loading/matching before adding more Skill text; enforce ≤3-skill, ~2–8K-token budget.
  - Elisity data platform: highest leverage is Science/Industrial-style procedural gaps (signal processing, FJSP-like constrained optimization, intrusion/security parsing) where curated Skills gave +16 to +56 pp; encode canonical datasets, parsing quirks, and OR-Tools/solver configs as executable Skills with validation checks.

## What this changes
- Shifts the burden of proof: Skill claims now need paired Δ/g on held-out tasks with deterministic verifiers, not demos or invocation counts.
- Reframes Skill authoring as distillation of verifier-facing procedure (scripts, defaults, invariants, format constraints) with explicit non-applicability conditions.
- Downgrades runtime self-generated Skills from roadmap to anti-pattern until discovery and creator/solver separation are fixed; curation wins by ~30 pp on the same configs.
- Makes harness selection a capability decision: OpenHands/GPT-5.5, Codex/GPT-5.5, Claude Code/Opus 4.7 lead absolutely, while GLM/DeepSeek/MiniMax gain most relatively — a cheap-model-plus-Skills tier becomes viable for procedural workloads.
- Leaves open whether results transfer outside containerized coding/science tasks or survive less Skill-separable, messier enterprise distributions.
- Open question the paper does not answer: how Skills compose or conflict when stacked beyond three, and how to version them as procedures drift.

## Verdict
- Strongest reason to take it seriously: large, complete, paired aggregate with honest heterogeneity, failure taxonomy, and a negative control — rare methodological care.
- Strongest reason to discount: 22% acceptance + rejection of low-separation tasks means +16.6 pp is an upper bound on Skill-separable work, not an expected enterprise lift; confirm on own task sample before scaling curation spend.
- Practical takeaway: curate few, compact, executable, boundary-marked Skills; measure paired lift; fix harness discovery; do not trust self-authored packs or comprehensive docs.
- Watch item: rerun the paired protocol quarterly as harnesses evolve, since harness effects currently rival model effects.
- Overall judgment: method worth copying and Skill-design rules worth enforcing, but headline number should not drive resourcing. **trial**
