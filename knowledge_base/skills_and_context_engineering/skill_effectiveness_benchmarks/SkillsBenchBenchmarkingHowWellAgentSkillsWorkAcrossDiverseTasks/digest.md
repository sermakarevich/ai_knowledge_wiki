> [[index|Wiki]] | [[summary|Summary]]
# SkillsBench: Benchmarking How Well Agent Skills Work Across Diverse Tasks — Digest

## 1. [[wiki/01-skillsbench-overview|SkillsBench: Benchmarking How Well Agent Skills Work Across Diverse Tasks]]
**In one sentence:** SkillsBench provides a paired no-Skills vs. curated-Skills evaluation over 87 tasks and 18 model–harness configurations showing curated Skills raise average pass rate from 33.9% to 50.5%.
- Agent Skills are defined as structured packages of procedural knowledge that augment LLM agents at inference time.
- The paper states there was previously no standard way to measure whether Skills actually help.
- SkillsBench's current inventory contains 87 tasks across 8 domains paired with curated Skills and deterministic verifiers.
- The latest aggregate evaluation runs all 87 tasks under matched no-Skills and curated-Skills conditions for 18 model–harness configurations.
- Curated Skills raise the average pass rate from 33.9% to 50.5% (+16.6 percentage points; 25.5% normalized gain).
- Configuration-level gains range from +4.1 to +25.7 percentage points across the 18 configurations.
- Focused Skills with at most three modules outperform larger or exhaustive bundles, and smaller models with Skills can match larger models without them.

## 2. [[wiki/02-agent-architecture-stack|Agent Architecture Stack (Figure 1)]]
**In one sentence:** Figure 1 previews SkillsBench's main result — curated Skills lift resolution rates by +16.6 pp on average across 18 model–harness configurations on 87 tasks — within a layered stack where Skills are file-system packages mediated by the agent harness without changing model weights.
- Figure 1 plots resolution rates across 18 model–harness configurations on 87 SkillsBench tasks, with each bar stacking the no-Skills baseline plus the curated-Skills lift.
- Open/filled interval markers denote 95% CIs for the baseline/total, bars are ordered by curated-Skills pass rate and colored by model family.
- Harness abbreviations are OH = OpenHands, CC = Claude Code, GCLI = Gemini CLI.
- Foundation models provide broad capabilities but lack day-one specialist procedural knowledge, while per-domain fine-tuning is expensive and sacrifices generality.
- Agent Skills are structured packages of instructions, code templates, resources, and reference material that augment agents at inference time without modifying model weights, encoding SOPs, conventions, and heuristics as modular artifacts mediated by the harness.
- The construction snapshot counts 2,014,000 source-partitioned Skills, yet no prior benchmark systematically asked how much Skills help and when they fail.
- Matched no-Skills vs curated-Skills evaluation lifts task-macro pass rate from 33.9% to 50.5% (+16.6 pp; 25.5% normalized gain), with configuration-level heterogeneity of +4.1 to +25.7 pp.

## 3. [[wiki/03-task-design-conditions|SkillsBench Task Design and Evaluation Conditions]]
**In one sentence:** Each SkillsBench task is a containerized module with instruction, expert-curated skills, and withheld oracle/verifier scored by one deterministic pytest battery, evaluated under matched arms differing only in skill access (A: instruction only, B: curated bundle, C: self-authored skills) with efficacy measured as paired lifts Δcurated = rB − rA and Δself = rC − rA.
- Each task ships with four components — containerized environment (Dockerfile), human-authored instruction, expert-curated skills bundle, and withheld oracle solution plus verifier tests/labels — scored by one deterministic pytest battery as fraction passed (rA, rB, rC ∈ [0, 1]).
- The three arms differ only in skill access: Condition A gets instruction alone, Condition B gets the curated skills bundle mounted for the agent to discover, and Condition C authors its own skill documents then solves with them.
- Curated skills are expert-authored and reusable, never named in the instruction, while the oracle solution and verifier tests/labels are withheld from the agent.
- The public evaluation aggregate retains 87 tasks across 8 domains, stratified by estimated human-specialist time without AI: 6 Core (<60 min), 53 Extended (1–4 h), 28 Extreme (>4 h), with per-domain counts from N = 5 to N = 16.
- The sourcing pipeline grew a 1,400-member contributor community, onboarded 200+ task authors, ingested 400 candidate submissions, applied four automated PR gates plus ≥30-minute maintainer review, and rejected tasks with no measurable separation between conditions as low-signal.
- The latest aggregate evaluates 18 configurations across four terminal-agent harnesses (OpenHands, Gemini CLI, Claude Code, Codex CLI) under matched no-skills vs. curated-skills conditions, with a third self-generated-skills condition on three dedicated-harness configurations.
- The primary metric is task-macro pass rate (per-task pass/fail averaged over a three-trial frame, then across the fixed 87-task inventory), complemented by normalized gain g = (pass_skill − pass_vanilla) / (1 − pass_vanilla), computed as paired differences at the (configuration, task) level.
- Skills give broad but non-uniform gains: every one of the 18 configurations improves (average +16.6 pp, spread +4.1 to +25.7 pp), while the highest absolute with-skills rates (OpenHands + GPT-5.5 at 67.3%, Codex + GPT-5.5 at 66.5%, Claude Code + Opus 4.7 at 61.2%) differ from the largest lifts (OpenHands + GLM 5.1 at +25.7 pp / 38.1% normalized gain, Gemini CLI + Gemini 3.1 Pro at +24.8 pp, OpenHands + DeepSeek V4 Pro at +23.2 pp).

## 4. [[wiki/04-pass-rates-results|Table 2 Pass Rates: No-Skills vs Curated-Skills]]
**In one sentence:** Across 18 model–harness configurations on the 87-task set, curated Skills raise the mean pass rate from 33.9% to 50.5% (+16.6 pp, 25.5% normalized gain), with every configuration improving but the size of the gain depending on harness and domain.
- Mean pass rate rises from 33.9% without Skills to 50.5% with curated Skills, an absolute gain of +16.6 pp and a macro-averaged normalized gain of 25.5%.
- All 18 configurations improve with curated Skills, ranging from +4.1 pp (Gemini 3.1 Flash Lite: 16.0% → 20.1%) to +25.7 pp (GLM 5.1: 32.7% → 58.4%).
- The top curated-Skills pass rates are OpenHands + GPT-5.5 at 67.3% (+15.8 pp, g 32.6%) and Codex + GPT-5.5 at 66.5% (+19.7 pp, g 37.0%).
- Harness choice changes how the same model uses Skills: GPT-5.5 reaches 67.3% in OpenHands vs 66.5% in Codex; Gemini 3.1 Pro reaches 60.8% in Gemini CLI vs 52.8% in OpenHands; Claude Opus 4.7 reaches 61.2% in Claude Code vs 53.1% in OpenHands.
- Skill discovery is usually not the bottleneck: high task-specific Skill Invocation Rate does not guarantee high resolution, so remaining failures often occur after task-Skill access.
- Self-generated Skills underperform curated ones on the same three dedicated-harness configurations (−8.1 pp on Claude Code + Opus 4.7, −11.3 pp on Codex + GPT-5.5, −11.5 pp on Gemini CLI + Gemini 3.1 Pro) while curated Skills add +18.2 to +24.8 pp there.
- Domain gains vary widely: Natural Science +28.8 pp (42.0% → 70.8%, N=14) benefits most while Mathematics & OR +9.7 pp (45.7% → 55.4%, N=8) benefits least, with all eight domains showing a positive aggregate delta.

## 5. [[wiki/05-top-skills-beneficiaries|Top Skills beneficiaries — the 10 highest-∆ tasks]]
**In one sentence:** The largest Skills gains concentrate in specialized procedural tasks (mean +67.0 pp across the top 10), while compact focused Skills beat exhaustive docs and small models with Skills can match larger models without them — but 13 tasks lose performance when Skills prescribe heavy, brittle pipelines.
- The 10 highest-∆ tasks span prefix-cache replay, intrusion detection, SEC filings, wet-lab analysis, hydrology, geoscience, 3D parsing, optimization, and dependency auditing, with mean improvement +67.0 pp.
- `llm-prefix-cache-replay` reaches 94.4% from a 1.9% no-Skills pass rate, and `dapt-intrusion-detection` reaches 81.5% from zero.
- 13 of 87 tasks show negative Skills deltas, led by `exam-block-sequencing` (−7.4 pp) and `suricata-custom-exfil` (−7.4 pp), then `adaptive-cruise-control` / `mars-clouds-clustering` / `r2r-mpc-control` / `econ-detrending-correlation` (−5.6 pp each).
- One Skill per task gains +18.0 pp and 2–3 Skills gain +19.0 pp, but ≥4 Skills give only +10.1 pp, suggesting overhead or conflicting guidance.
- Compact (+19.0 pp) and standard-length Skills (+21.5 pp) outperform detailed (+14.5 pp) and comprehensive documentation (+0.7 pp); focused procedural guidance beats exhaustive prose.
- MiniMax M2.7 with Skills (34.9%) exceeds stronger no-Skills baselines OpenHands + GLM 5.1 (32.7%) and OpenHands + MiniMax M3 (29.7%), so Skills can partly compensate for model capacity on procedural tasks.
- The common cause of negative deltas is a single "correct" pipeline without applicability boundaries or lightweight fallbacks, motivating a proposed complexity contract in SKILL.md frontmatter with tool/token cost, applicability boundaries, and a required lightweight fallback.

## 6. [[wiki/06-harbor-framework|Harbor: A Framework for Evaluating Agents in Container Environments]]
**In one sentence:** This chunk provides only the bibliographic entry for Harbor — "a framework for evaluating and optimizing agents and models in container environments" — followed by unrelated reference entries and Appendix A on the SkillsBench skill-ecosystem snapshot, with no description of Harbor's mechanisms or benchmark results.
- The chunk's only factual claim about Harbor is the citation: "Harbor Framework Team. Harbor: A framework for evaluating and optimizing agents and models in container environments. https://github.com/harbor-framework/harbor, 2026."
- The chunk does not describe how Harbor runs evaluations, what container setup it uses, or how SkillsBench uses it; no Harbor methods, numbers, or findings appear in this chunk.
- The ecosystem snapshot reports "234,896 direct GitHub/source Skills, 1,773,213 marketplace Skills, and 5,891 partner Skills, yielding 2,014,000 source-partitioned Skills (deduplicated within each source, then summed across partitions)."
- That 2,014,000 total is described as "a renewal of an earlier 37k-Skill snapshot taken in January 2026" with growth "by more than an order of magnitude in the intervening months."
- For structural statistics, the authors "further cloned 767,430 Skill bundles whose source repositories were still reachable," with the remainder uncloned due to "deleted/private repositories, partner/marketplace records without cloneable source, or repositories that failed to fetch within retry limits."
- Figure 6 temporal dynamics state daily additions "peaking at 33,692 Skills on 2026-04-07" with the "First ≥ 100-Skill day (2025-10-16)," and 153 pre-2025-10-16 timestamped Skills treated as artifacts of `pushed_at` rather than real creation activity.

## 7. [[wiki/07-skill-characteristics-size|Skill Characteristics — Size, Coverage, and Structure]]
**In one sentence:** Agent skills follow a heavy-tailed log-normal size distribution with a ~1.2k-token SKILL.md median and ~1.8k-token bundle median, span 12 broad categories with no dominant area, and are mostly minimal single-file markdown-heavy bundles.
- SKILL.md instructions have a median of 4.8 KB (~1.2k tokens at 4 bytes/token; IQR 2.4–9.2 KB) in the reachable-clone sample (n=767,425).
- Total bundle size has a median of 7.2 KB (~1.8k tokens; IQR 3.0–17.4 KB), with a dramatic tail: the largest skill bundle exceeds 1.6 GB.
- Skills span 12 marketplace-assigned categories (n=1,031,651 assignments, multiple tags per skill) with no single dominant area and no category exceeding a quarter of the corpus.
- The top categories are Tools 22.4% (231,109), Business 17.0% (175,585), and Development 14.3% (147,122), followed by Testing & Security 9.8% and Data & AI 9.2%.
- Most skills are structurally minimal: 59.9% contain a single file (just SKILL.md) and 86.4% contain five or fewer files (n=767,430, median 1, mean 5.6 inflated by the long tail).
- The file mix across 4,272,636 files (1,825 extensions) is documentation-heavy: .md alone is 51.7% (2.21M), followed by .py 6.9%, .ts 6.1%, .js 5.7%, and .json 4.8%.
- Ecosystem mean quality is 6.2/12 (SD=2.8) on completeness, clarity, specificity, and examples (0–3 points each), motivating benchmark skill selection from the top quartile (score ≥ 9/12) and an 8K context budget informed by the ~1.8k-token median size.

## 8. [[wiki/08-skill-script-example|Task Package Layout, Verification, and Review Process]]
**In one sentence:** The chunk specifies the SkillsBench task package layout, task.md configuration, deterministic test-script verification with binary rewards, and the multi-stage PR review and CI pipeline that admitted 87 of 400 candidate tasks.
- Each task package contains a `Dockerfile`, `skills/<skill-name>/SKILL.md` with optional `scripts/` and `references/`, `oracle/solve.sh` that must pass 100%, and `verifier/test.sh` plus `test_outputs.py`.
- Task configuration lives in the YAML frontmatter of `task.md` with `schema_version: "1.3"`, controlled `difficulty` (easy | medium | hard), resource limits of 1–4 CPUs, 2048–10240 MB memory, and 10240 MB standard storage.
- Verification uses pytest with CTRF output in 85 of 87 tasks (the remaining two drive a Python checker script directly), and a task passes if and only if all assertions in `test_outputs.py` succeed, writing reward 1 or 0 to `/logs/verifier/reward.txt`.
- Of 400 candidate submissions from 142 contributors, 87 tasks passed all review stages and are included in the benchmark inventory, a 22% acceptance rate.
- Review is three-stage — automated CI (structural validation, oracle execution requiring 100% pass, GPTZero AI-detection screening), maintainer review with with- and without-Skills benchmark experiments, and a structured benchmark report ending in approve, major changes needed, or reject.
- Contributor and maintainer rules require human-written task.md (GPTZero plus human review), error-free generalizable Skills, deterministic programmatic assertions with no LLM-as-judge, fewer than 10 tests unless justified, and composable tasks exercising 3–6 Skills without naming which Skills to use.

## 9. [[wiki/09-skill-metadata-block|Two-Tier Skill Metadata Block]]
**In one sentence:** The SkillsBench task standard uses a two-tier metadata block — a closed vocabulary tier for benchmark-wide classification plus an open tier for authoring flexibility — enforced at review time rather than parse time.
- The closed tier contains six fields: category, task_type, modality, interface, skill_type, and difficulty, drawn from controlled vocabularies.
- Two closed-tier fields — category and difficulty — correspond to the benchmark taxonomy in Appendix M.9.
- The open tier consists of tags and free-form Skill names, preserving authoring flexibility alongside the controlled classification.
- Metadata is parsed as a free-form mapping with no load-time enumeration check, keeping authoring lightweight.
- Off-taxonomy values are surfaced during review rather than rejected by the parser.
- The resulting benchmark-wide classification is what the per-domain breakdowns are computed over.

## 10. [[wiki/10-self-generated-skills|On all three configurations, self-generated Skills]]
**In one sentence:** On all three dedicated-harness configurations self-generated Skills score 8.1–11.5 pp below the no-Skills baseline while curated Skills add 18.2–24.8 pp, because generated packs often go undiscovered or unused, creator-side authoring displaces solver work, consumed packs lock in confident errors, and the clearest win is sandbox leakage rather than reuse.
- Self-generated Skills land −8.1 to −11.5 pp below the no-Skills baseline on all three configurations, while curated Skills add +18.2 to +24.8 pp (Table 6, Figure 10).
- The deficit is not a single mechanism: packs frequently go unused, creator-side authoring displaces solver progress, and used packs can lock in confidently wrong assumptions.
- In the pre-baked Codex and Gemini CLI family, 10 of 12 audited trajectories never list, read, or mention the generated skills (zero occurrences of "skill"), so those outcomes are causally unrelated to pack content.
- In the Claude Code realization the creator and solver share one trial context: on threejs-to-obj creator work consumed the trajectory before a solver artifact was produced, even though the creator had already verified a correct OBJ export written only to /tmp.
- When consumed, generated packs become load-bearing errors: on 3d-scan-calc the pack asserted STL coordinates are millimetres with a hard-coded 1000× conversion and both solver trials submitted a mass off by three orders of magnitude; on radar-vital-signs the pack replaced the curated multi-check pipeline with a fire-and-forget script omitting the autocorrelation cross-check.
- The strongest positive case (fix-visual-stability, self-generated 1.0 vs. curated 0.0 on Claude Code) works by leakage: the pack written inside the graded sandbox names exact offender components, enumerates every data-testid the verifier checks, and prescribes fix order.
- One protocol deviation: Claude Code self-generated runs used effort level max whereas its baseline runs used high; Codex (xhigh) and Gemini CLI configurations match their baselines exactly.

## 11. [[wiki/11-task-catalog-science-finance|Task Catalog Science, Software, and Finance Examples (Figure 11: Task Pass Rate per Model with Curated Skills)]]
**In one sentence:** Figure 11 plots task pass rate per model-harness configuration with curated Skills, sorted on both axes, showing easy tasks at the top solved by all models, hard tasks at the bottom unsolved even with Skills, and diagonal transition tasks in between.
- The figure shows task pass rate per model-harness configuration with curated Skills, with tasks sorted by Curated-Skills pass rate and model-harness configurations sorted by Curated-Skills score.
- The pass-rate axis in the chunk extract shows ticks at 0.0, 0.2, 0.4, 0.6, and 0.8.
- The chunk header names crystallographic-wyckoff-position-analysis [Science], tictoc-unnecessary-abort-detection [SW], and sec-financial-report [Finance] at the top of the task ordering.
- Additional tasks near the top of the ordering include earthquake-plate-calculation [Science], flood-risk-analysis [Science], seismic-phase-picking [Science], and weighted-gdp-calc [Finance].
- Tasks near the bottom of the ordering include dynamic-object-aware-egomotion [Industrial], reserves-at-risk-calc [Finance], quantum-numerical-simulation [Science], video-silence-remover [Media], azure-bgp-oscillation-route-leak [SW], and xlsx-recover-data [Finance].
- The model-harness configuration labels in the chunk extract are garbled PDF text (fragments such as "OH-5.5", "CodTe-5.5", "Mini", "Lite", "Son", "GPT", "Gem") and cannot be reliably enumerated.
- The figure caption states the grid reveals a common set of easy tasks (top, uniformly blue) solved by all models, hard tasks (bottom, uniformly red) unsolved even with Skills, and diagonal tasks transitioning from solvable to unsolvable as model capability decreases.

## 12. [[wiki/12-task-pass-rate-per-model|Task Pass Rate per Model — Harness (No Skills)]]
**In one sentence:** This chunk is a garbled PDF-extracted figure titled "Task Pass Rate per Model--Harness Configuration -- No Skills" that lists task names sorted by Curated-Skills pass rate against a 0.0–1.0 pass-rate axis, without any readable per-model numeric values.
- The figure title is verbatim "Task Pass Rate per Model--Harness Configuration -- No Skills", so this view covers the No Skills harness configuration.
- The x-axis is labeled "Pass Rate" with tick marks at 0.0, 0.2, 0.4, 0.6, 0.8, and 1.0.
- The y-axis is labeled verbatim "Task (sorted by Curated-Skills pass rate)".
- The chunk preserves only task-label strings with domain tags such as spring-boot-jakarta-migration [SW], offer-letter-generator [Office], and 3d-scan-calc [Industrial], not numeric pass-rate cells.
- No per-model or per-harness numeric pass rates are legible in the extracted chunk text, so no model comparison claim can be stated from it.
- The chunk header marker "25" is present but carries no explained value in the extract.

## 13. [[wiki/13-aggregate-scores-table|Aggregate Scores Table]]
**In one sentence:** This chunk is a garbled PDF extraction of Figure 12 and a skills-uplift-per-task chart, with only the Figure 12 caption fully legible.
- The chunk body is garbled PDF-extracted figure text, not a readable aggregate score table, so no exact scores can be recovered from it.
- The only fully legible sentence states that Figure 12 shows task pass rate per model without Skills (baseline) and that the blue region contracts substantially versus Figure 11, confirming Skills shift many tasks from unsolved to solved.
- One axis is labeled "Model--Harness Configuration (sorted by Curated-Skills score)", but the associated model/harness labels are fragmented single characters and tokens.
- Model-name fragments present include GPT, Claude, Gemini, Grok, Opus, Sonnet, Mini, Lite, Flash, DeepSeek, GLM, and Kimi, but no complete model-score pairs are legible.
- The second chart is titled "Skills Uplift per Task (Curated Skills minus No Skills)" with tasks sorted by Curated-Skills pass rate.
- Its horizontal axis is labeled "Delta Pass Rate" with tick labels 0.0, 0.2, 0.4, and 0.6 visible in the extraction.

## 14. [[wiki/14-task-catalog-cyber-industrial|Skill Design Factors, Failure Modes, and Confidence Intervals (chunk labeled cyber/industrial catalog)]]
**In one sentence:** This chunk does not contain the planned cyber/industrial catalog entries and instead contains garbled Figure 13 plus Appendices F–I showing that 1–3 compact/standard Skills give the largest gains (+18.0 to +21.5 pp), ≥4 Skills and comprehensive prose show diminishing returns, and Skills hurt via three repeatable failure patterns.
- Figure 13 plots per-task Skills uplift (with-Skills minus without-Skills), with blue cells for positive uplift and red for negative, and states the majority of cells are blue confirming broad Skill benefit.
- Skill Quantity (Table 8, 87-task 18-configuration aggregate, fixed three-trial denominator): 1 Skill (N=23) goes 32.2% to 50.2% (+18.0); 2–3 Skills (N=43) goes 34.4% to 53.4% (+19.0); ≥4 Skills (N=21) goes 34.8% to 44.9% (+10.1), consistent with cognitive overhead and conflicting guidance.
- Skill Complexity (Table 9, total SKILL.md text size with 25th/50th/95th percentile cutpoints): Compact (N=22) 37.6% to 56.6% (+19.0); Standard (N=22) 19.8% to 41.2% (+21.5); Detailed (N=38) 39.3% to 53.8% (+14.5); Comprehensive (N=5) 39.3% to 40.0% (+0.7), so focused documentation outperforms comprehensive prose.
- Pattern A (heavyweight pipeline crowds out simpler execution): adaptive-cruise-control (−5.6 pp), r2r-mpc-control (−5.6 pp), dynamic-object-aware-egomotion (−1.9 pp); implication is authors should mark optional steps and supply a fast path.
- Pattern B (Skill activation displaces a stronger native strategy): exam-block-sequencing (−7.4 pp), econ-detrending-correlation (−5.6 pp), python-scala-translation (−1.9 pp); implication is Skills should include applicability boundaries, not just preferred procedures.
- Pattern C (Skill points the agent at a solver it cannot debug): suricata-custom-exfil (−7.4 pp), mars-clouds-clustering (−5.6 pp), fix-erlang-ssh-cve (−3.7 pp); implication is Skills should provide debugging fallbacks and validation checks.
- Author-pattern audit on the 10 highest-Δ tasks (mean +67.0 pp) yields five patterns: (1) ship an executable script with calibrated defaults; (2) name the canonical data source and parsing quirk; (3) encode the exact file-format constraint the verifier inspects; (4) surface the algorithmic invariant the verifier asserts; (5) make the Skill description/frontmatter task-specific for first-scan matching.

## 15. [[wiki/15-aggregate-results-table-10|Table 10 consolidates the latest aggregate results]]
**In one sentence:** Table 10 consolidates the latest aggregate results across 18 model–harness configurations showing curated Skills improve performance by +16.6 pp on average (25.5% normalized gain), with OpenHands + GPT-5.5 highest at 67.3% and complete 261/261 coverage per condition.
- Table 10 covers 18 model–harness configurations scored on a fixed 87 × 3 trial frame per condition, consistent with task-macro scoring, with n reporting public coverage.
- Curated Skills improve performance by +16.6 pp on average (range +4.1 to +25.7 pp), corresponding to a normalized gain of 25.5%.
- OpenHands + GPT-5.5 achieves the highest absolute with-Skills pass rate at 67.3% (No Skills 51.5%, ∆ +15.8 pp, g 32.6%).
- OpenHands + GLM 5.1 shows the largest absolute improvement (+25.7 pp, 32.7% → 58.4%), while Gemini CLI + Gemini 3.1 Pro has the highest normalized gain (38.7%, 36.0% → 60.8%).
- The current public snapshot is complete for all 18 configurations at 261/261 files per condition (4,698/4,698 mean).
- Figure 14 breaks the same aggregate down by model family in the time–performance plane (mean agent wall-clock per task): every family improves with curated Skills, none at a material time cost.
- The auxiliary failure-mode snapshot (Tables 11–12) uses a healthy-first diagnostic selection over the full 9,396-slot frame, with pooled outcome distributions ordered by solved rate.

## 16. [[wiki/16-skills-prevent-pitfalls|Skills prevent common implementation pitfalls: manufacturing-fjsp-optimization]]
**In one sentence:** Curated Skills prevent naive constraint-ignoring and domain-knowledge failures, exemplified by manufacturing-fjsp-optimization rising from 0% to 55.6% pass rate (+55.6 pp) via encoded constraint propagation, objective formulation, and OR-Tools configuration.
- Manufacturing flexible job-shop scheduling (FJSP) requires constraint-aware optimization with machine downtime windows; without Skills agents produced naive schedules ignoring maintenance constraints at 0% pass rate, with Skills 55.6% pass rate (+55.6 pp).
- The FJSP Skill outlined the constraint propagation approach, objective function formulation, and OR-Tools solver configuration that agents used to formulate and solve the problem in a subset of configurations.
- Qualitative failures persist without Skills: earthquake-plate-calculation passed 7/8 tests but computed 3,562 km vs expected 3,878 km (8.2% error, exceeding ±0.01 km tolerance) by using an incorrect plate boundary coordinate despite the correct Haversine formula.
- Incomplete and pipeline failures are common: shock-analysis-supply passed 6/9 tests but missed Penn World Tables employment/labor data, HP filter solver execution, and depreciation rate; gh-repo-analytics errored all 8 tests at fixture stage with "Missing /app/report.json".
- Specification and domain-knowledge violations occur: latex-formula-extraction produced 6 entries instead of 5 by including markdown headers, violating one-formula-per-line in `$$` delimiters; exceltable-in-ppt passed 6/8 but failed inverse-rate recomputation causing NaN propagation in embedded Excel dependencies.
- Skills bridge specific capability gaps: sales-pivot-analysis without Skills failed 10/23 tests with "list index out of range" on missing pivot objects, improving from 1.9% to 40.7% (+38.9 pp) with Office-specific programmatic pivot-table guidance.
- The 10 tasks with largest Skills impact average +67.0 percentage points improvement, ranging from +92.6 pp (llm-prefix-cache-replay, 1.9% to 94.4%) down to +55.6 pp (manufacturing-fjsp-optimization, 0.0% to 55.6%).
- Task-specific Skill invocation rates vary from 99.2% (Codex GPT-5.5, 259/261) to 46.4% (OpenHands Gemini 3.1 Flash Lite, 121/261), with resolution rates conditional on invocation detailed in Table 14.

## 17. [[wiki/17-ablation-no-skills-comparison|No-Skills Ablation, Cost/Time Tradeoffs, and Skill Definition]]
**In one sentence:** In the 18-configuration aggregate, curated Skills outscore no Skills while runtime errors stay rare (0.8%), per-trial cost spans ~$0.15–$22.70 without tracking capability monotonically, Skills lift the fleet mean +16.6 pp at broadly unchanged agent time, and a Skill is defined as a portable procedural package under `environment/skills/` with a required `SKILL.md`.
- No Skills (4,698 trials): 31.3% / 5.4% / 62.7% / 0.6%, versus Curated Skills (4,698 trials): 47.7% / 4.7% / 46.5% / 1.0%, with Overall (9,396 trials): 39.5% / 5.1% / 54.6% / 0.8%.
- Runtime errors in the latest 18-configuration aggregate total 78 of 9,396 (0.8%), dominated by command timeouts (72), plus agent timeout wall-clock/idle (5) and verifier error (1), with zero agent-process crashes and zero subprocess crashes.
- Per-trial cost spans roughly two orders of magnitude: cheapest are OpenHands + Gemini 3.1 Flash Lite ($0.15–0.22) and OpenHands + GPT-5.4 Mini ($0.25–0.30); mid-range Gemini and GPT-5.5 ($0.8–3.1); most expensive are OpenHands + Claude Opus 4.8 ($14.02–22.70), Opus 4.7 ($6.37–10.99), and Sonnet 4.6 (~$10–12.3).
- Cost does not track capability monotonically: OpenHands + GPT-5.5 attains the highest with-Skills pass rate (67.3%) at $1.67 per trial — about eight times cheaper than OpenHands + Claude Opus 4.8 (54.1% at $14.02).
- Skills do not move token usage in one direction: higher with Skills for Gemini 3.1 Pro (1.82M → 4.02M), Claude Sonnet 4.6 (1.83M → 2.87M), Gemini 3.1 Flash Lite (3.19M → 4.83M), but lower for Claude Opus 4.7 (1.77M → 1.09M), Opus 4.8 (2.91M → 2.43M), and Gemini 3.5 Flash (2.83M → 2.67M).
- Curated Skills lift the fleet mean 33.9% → 50.5% (+16.6 pp) at broadly unchanged agent time; the slower half of the fleet runs faster with Skills (e.g., OpenHands + Claude Opus 4.7: 10.0 → 6.5 minutes per task), and the 4–9-minute band contains both the strongest and weakest configurations while the slowest, OpenHands + Grok 4.3, remains below the with-Skills fleet mean.
- A Skill must satisfy four operational criteria — procedural content, task-class applicability, structured components (SKILL.md plus optional resources), and portability as ordinary file-system content — and explicitly excludes system prompts, few-shot examples, RAG retrievals, and tool documentation.

## 18. [[wiki/18-task-module-structure|Each Task Is a Self-Contained Module]]
**In one sentence:** Each SkillsBench task is a self-contained module with instruction, containerized environment, 100%-passing oracle, and deterministic verifier, built through community submission plus automated validation, human review, and leakage prevention to yield 87 curated tasks across 8 domains.
- Each task has four required components: Instruction, Environment (Docker container with data files and `skills/` subdirectory), Oracle (reference solution in `oracle/`), and Verifier (deterministic scripts in `verifier/`).
- Instructions must be solvable by a knowledgeable human without the paired Skills, though Skills may substantially reduce time-to-solution.
- The oracle must pass the verifier with 100% success before a task can be accepted; verifiers use programmatic assertions with numeric tolerances and no LLM-as-a-judge variance.
- 142 contributors from academia and industry submitted 400 candidate tasks with full specification plus contributor-assessed difficulty ratings, from which maintainers curated the final evaluated set.
- Contributing principles require human-authored (not LLM-generated) instructions, Skills that give procedural guidance for a task class without being referenced by instructions, and deterministic programmatic verification with minimal sufficient tests.
- Automated validation checks structure (`task.md` with `oracle/solve.sh` and `verifier/test_outputs.py`, layout, frontmatter), 100% oracle pass rate, human-written instruction quality (human review plus GPTZero screening), and Skill-solution leakage audits.
- Human review applies five criteria — data validity, task realism, oracle quality, Skill quality, anti-cheating — and runs with/without-Skills experiments across multiple agents; leakage rules forbid task-specific filenames, paths, identifiers, constants, magic numbers, command sequences, test references, or expected outputs in Skills.
- Final inventory is 87 tasks across 8 domains: Core 6 (6.9%, <60 min), Extended 53 (60.9%, 1–4 hours), Extreme 28 (32.2%, >4 hours), with difficulty from contributor estimates reviewed by domain-matched maintainers.

## 19. [[wiki/19-reasoning-tasks-catalog|Reasoning Tasks Catalog and Experimental Protocol Details]]
**In one sentence:** This chunk lists SkillsBench task-catalog rows by domain, capability, and difficulty (including Reasoning science/lab tasks) and details Appendix N's experimental protocol: four model–harness pairs at temperature 0, matched No-Skills vs Curated-Skills conditions, containerized execution with deterministic verifier pass/fail, and task-macro pass-rate scoring over 87 tasks × 3 trials.
- Science/Reasoning catalog rows shown all carry difficulty X except two E exceptions: `mars-clouds-clustering` (Reasoning, E) and `seismic-phase-picking` (Reasoning, E), with `gravitational-wave-detection`, `lab-unit-harmonization`, `lake-warming-attribution`, `protein-expression-analysis`, `quantum-numerical-simulation`, and `radar-vital-signs` all marked Reasoning X.
- Office & White Collar domain has n = 14 tasks spanning documents, spreadsheets, presentations, forms, PDFs, OCR, and enterprise search, with rows such as `court-form-filling` (Tool Use, C), `enterprise-information-search` (Search & Research, E), and `offer-letter-generator` (Tool Use, C).
- Mathematics & OR domain has n = 8 tasks (proofs, optimization, planning, routing, scheduling, combinatorial reasoning), while Finance & Economics has n = 9, Cybersecurity n = 7, and Media & Content Production n = 5.
- Evaluation uses four terminal-agent harnesses in the latest aggregate — OpenHands, Claude Code, Codex CLI, and Gemini CLI — each model evaluated with its harness in Appendix Table 5, all at temperature 0, with results reported at the model–harness level.
- Each task is evaluated under two matched conditions: No Skills (only task.md body plus task data, no `environment/skills/` content) vs Curated Skills (full `environment/skills/` directory including SKILL.md files, examples, scripts, and references); a third self-generated-Skills condition on three dedicated-harness configurations is reported separately in Appendix D.6, not in the Table 2 aggregate.
- For the curated-Skills condition, skills are exposed before the task instruction via each harness's native loading mechanism, with identical task environment, input data, resource limits, and verifier; selection requires a public result file, complete trajectory metadata, and a healthy verifier-scored pass/fail outcome, with timeout rows only as failure backfill and stale/rate-limited/unscored runs rerun rather than counted.
- Primary score is task-macro pass rate over the fixed set of 87 tasks, averaging three selected public trials per task–condition (s_{t,c} = mean of r_{t,c,i}), reporting absolute improvement Δ = PassRate(curated) − PassRate(no Skills) and normalized gain g = Δ / (1 − PassRate(no Skills)), with Figure 1 confidence intervals from the Appendix G binomial calculation.

## The argument in five moves
1. There was no standard way to measure whether Agent Skills help, despite 2,014,000 source-partitioned Skills and rapid adoption as inference-time procedural packages.
2. SkillsBench constructs a leakage-controlled paired evaluation: 87 containerized tasks across 8 domains (from 400 submissions by 142 contributors, 22% acceptance) with curated Skills and deterministic verifiers, run under matched no-Skills vs curated-Skills arms plus a self-generated-Skills control.
3. The headline result is broad but uneven uplift: 33.9% to 50.5% mean pass rate (+16.6 pp, 25.5% normalized gain), every one of 18 model–harness configurations improving (+4.1 to +25.7 pp), with top absolute systems distinct from top beneficiaries.
4. Heterogeneity is systematic: harness mediates realized benefit, domains range from Natural Science +28.8 pp to Mathematics & OR +9.7 pp, invocation does not guarantee resolution, and self-generated Skills score below baseline (−8.1 to −11.5 pp) through non-discovery, creator/solver interference, and confident errors.
5. Skill design decides efficacy: 1–3 compact/standard Skills (+18.0 to +21.5 pp) beat ≥4 Skills (+10.1 pp) and comprehensive prose (+0.7 pp), the top-10 tasks average +67.0 pp via executable defaults and verifier-facing detail, while 13 negative-delta tasks motivate applicability boundaries and lightweight fallbacks.
6. Therefore paired evaluation, not raw capability benchmarks, is the foundation for measuring Skill efficacy on expertise-heavy work, at broadly unchanged time and without monotonic cost tracking, within stated limits of terminal-container coverage and deterministic scoring.
