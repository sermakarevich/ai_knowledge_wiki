---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: SkillsBench: Benchmarking How Well Agent Skills Work Across Diverse Tasks

### Q1. What is SkillsBench and what headline result does it report?

> [!tip]- Answer
> SkillsBench is a paired no-Skills versus curated-Skills benchmark whose current inventory holds 87 tasks across 8 domains with curated Skills and deterministic verifiers. Its latest aggregate evaluates all 87 tasks under matched conditions across 18 model–harness configurations. Curated Skills raise the mean pass rate from 33.9% to 50.5% (+16.6 pp; 25.5% normalized gain), with configuration-level gains from +4.1 to +25.7 pp. See [[wiki/01-skillsbench-overview|SkillsBench: Benchmarking How Well Agent Skills Work Across Diverse Tasks]].

### Q2. How does Figure 1 frame Agent Skills within the agent architecture stack?

> [!tip]- Answer
> Figure 1 stacks each configuration's no-Skills baseline plus its curated-Skills lift across the 87 tasks, ordering bars by curated-Skills pass rate with 95% CIs and harness abbreviations OH, CC, and GCLI. A Skill is a reusable file-system procedural package (SKILL.md plus optional scripts, templates, and examples) that augments the agent at inference time without changing model weights. The harness mediates the Skill by discovering it, injecting its instructions, and exposing its resources during execution. See [[wiki/02-agent-architecture-stack|Agent Architecture Stack (Figure 1)]].

### Q3. What are the three evaluation arms and how is skill efficacy scored?

> [!tip]- Answer
> Each task ships as a containerized module with an instruction, an expert-curated skills bundle, and a withheld oracle plus verifier scored by one deterministic pytest battery as fractions rA, rB, rC. Condition A gives instruction alone, Condition B mounts the curated bundle for discovery, and Condition C requires the agent to author its own skill documents before solving. Efficacy is the paired lift at the (configuration, task) level: Δcurated = rB − rA and Δself = rC − rA, summarized as task-macro pass rate plus normalized gain g. See [[wiki/03-task-design-conditions|SkillsBench Task Design and Evaluation Conditions]].

### Q4. What does Table 2 show about pass rates, harnesses, and skill invocation?

> [!tip]- Answer
> Table 2 reports the mean rising from 33.9% to 50.5% (+16.6 pp, 25.5% macro-averaged normalized gain), with all 18 configurations improving from +4.1 pp (Gemini 3.1 Flash Lite, 16.0% → 20.1%) to +25.7 pp (GLM 5.1, 32.7% → 58.4%). The top absolute systems are OpenHands + GPT-5.5 (67.3%), Codex + GPT-5.5 (66.5%), and Claude Code + Opus 4.7 (61.2%), yet Finding 3 shows the same model scores differently by harness, so the harness mediates realized benefit. Finding 4 adds that high task-specific Skill Invocation Rate does not guarantee resolution, so remaining failures occur after task-Skill access. See [[wiki/04-pass-rates-results|Table 2 Pass Rates: No-Skills vs Curated-Skills]].

### Q5. Which tasks benefit most from Skills, and what does Finding 6 say about skill design?

> [!tip]- Answer
> The 10 highest-Δ tasks average +67.0 pp and span prefix-cache replay, intrusion detection, SEC filings, wet-lab analysis, hydrology, geoscience, 3D parsing, optimization, and dependency auditing, led by llm-prefix-cache-replay (1.9% → 94.4%) and dapt-intrusion-detection (0% → 81.5%). Thirteen of 87 tasks show negative deltas, led by exam-block-sequencing and suricata-custom-exfil (−7.4 pp each), sharing the root cause of a single heavy pipeline without applicability boundaries or lightweight fallbacks. Finding 6 states compact (+19.0 pp) and standard-length (+21.5 pp) Skills beat detailed (+14.5 pp) and comprehensive prose (+0.7 pp), 1–3 Skills beat ≥4, and MiniMax M2.7 with Skills (34.9%) can exceed stronger no-Skills baselines. See [[wiki/05-top-skills-beneficiaries|Top Skills beneficiaries — the 10 highest-∆ tasks]].

### Q6. What does the Harbor page actually establish, and what ecosystem numbers accompany it?

> [!tip]- Answer
> The page's only factual claim about Harbor is the bibliographic citation describing it as a framework for evaluating and optimizing agents in container environments, with no account of its mechanisms or results. The substantive numbers belong to the Appendix A ecosystem snapshot: 234,896 direct GitHub/source Skills, 1,773,213 marketplace Skills, and 5,891 partner Skills totaling 2,014,000 source-partitioned Skills. Of these, 767,430 bundles from reachable repositories were cloned, and daily additions peaked at 33,692 Skills on 2026-04-07. See [[wiki/06-harbor-framework|Harbor: A Framework for Evaluating Agents in Container Environments]].

### Q7. What do the ecosystem statistics say about skill size, coverage, and structure?

> [!tip]- Answer
> Skill sizes are heavy-tailed and log-normal: SKILL.md medians are 4.8 KB (~1.2k tokens; IQR 2.4–9.2 KB) and total bundle medians are 7.2 KB (~1.8k tokens; IQR 3.0–17.4 KB), with the largest bundle exceeding 1.6 GB. Coverage spans 12 marketplace categories with none above a quarter of the corpus, led by Tools (22.4%), Business (17.0%), and Development (14.3%). Most bundles are minimal (59.9% single-file, 86.4% with five or fewer files), the file mix is documentation-heavy (.md 51.7%), and mean quality is 6.2/12, motivating top-quartile selection and an 8K context budget. See [[wiki/07-skill-characteristics-size|Skill Characteristics — Size, Coverage, and Structure]].

### Q8. What is the task package layout and how are tasks verified and reviewed?

> [!tip]- Answer
> Each package contains a Dockerfile, skills/<skill-name>/SKILL.md with optional scripts/ and references/, oracle/solve.sh that must pass 100%, and verifier/test.sh plus test_outputs.py, with task.md YAML frontmatter (schema_version 1.3, difficulty, 1–4 CPUs, 2048–10240 MB memory, 10240 MB storage). Verification runs pytest with CTRF output in 85 of 87 tasks and passes only if every assertion in test_outputs.py succeeds, writing reward 1 or 0 to /logs/verifier/reward.txt. Of 400 submissions from 142 contributors, 87 passed the three-stage review (automated CI with oracle execution and GPTZero screening, maintainer with/without-Skills experiments, structured benchmark verdict), a 22% acceptance rate. See [[wiki/08-skill-script-example|Task Package Layout, Verification, and Review Process]].

### Q9. How does the two-tier skill metadata block work?

> [!tip]- Answer
> The closed tier holds six controlled-vocabulary fields — category, task_type, modality, interface, skill_type, and difficulty — of which category and difficulty map to the Appendix M.9 benchmark taxonomy. The open tier of tags plus free-form Skill names preserves authoring flexibility. Metadata parses as a free-form mapping with no load-time enumeration check, so off-taxonomy values surface during review rather than being rejected by the parser, while still yielding the benchmark-wide classification behind the per-domain breakdowns. See [[wiki/09-skill-metadata-block|Two-Tier Skill Metadata Block]].

### Q10. Why do self-generated Skills underperform curated Skills?

> [!tip]- Answer
> On all three dedicated-harness configurations self-generated Skills score 8.1–11.5 pp below the no-Skills baseline while curated Skills add +18.2 to +24.8 pp (e.g., Codex + GPT-5.5: 46.8 → 35.5 self-generated vs 66.5 curated). The audited deficit has four mechanisms: generated packs frequently go unused (10 of 12 Codex/CLI trajectories never mention "skill"), creator-side authoring displaces solver work (threejs-to-obj produced no solver artifact), consumed packs lock in confident errors (3d-scan-calc's 1000× conversion, radar-vital-signs' missing cross-check), and the clearest win is sandbox leakage rather than reuse (fix-visual-stability names verifier-checked components). See [[wiki/10-self-generated-skills|On all three configurations, self-generated Skills]].

### Q11. What does Figure 11 (task pass rate with curated Skills) reveal about the task ordering?

> [!tip]- Answer
> Figure 11 plots per-model-harness pass rate with curated Skills, sorting tasks by curated-Skills pass rate and configurations by curated-Skills score on a 0.0–0.8 pass-rate axis. The top (easy) rows include crystallographic-wyckoff-position-analysis, tictoc-unnecessary-abort-detection, sec-financial-report, earthquake-plate-calculation, flood-risk-analysis, and seismic-phase-picking, while the bottom (hard) rows include dynamic-object-aware-egomotion, reserves-at-risk-calc, quantum-numerical-simulation, video-silence-remover, azure-bgp-oscillation-route-leak, and xlsx-recover-data. The caption's reading is a common easy set solved by all models, a hard set unsolved even with Skills, and a diagonal transition band in between. See [[wiki/11-task-catalog-science-finance|Task Catalog Science, Software, and Finance Examples (Figure 11: Task Pass Rate per Model with Curated Skills)]].

### Q12. What does the No-Skills per-model figure preserve, and what is its evidential limit?

> [!tip]- Answer
> The figure is titled verbatim "Task Pass Rate per Model--Harness Configuration -- No Skills", with pass-rate axis ticks 0.0–1.0 and the y-axis "Task (sorted by Curated-Skills pass rate)". It preserves only task-label strings with domain tags (e.g., spring-boot-jakarta-migration [SW], offer-letter-generator [Office], 3d-scan-calc [Industrial]) in extract order. No per-model or per-harness numeric pass rates are legible in the garbled extraction, so no model-comparison claim can be stated from this chunk. See [[wiki/12-task-pass-rate-per-model|Task Pass Rate per Model — Harness (No Skills)]].

### Q13. What can be recovered from the aggregate-scores extraction, and what does Figure 12 confirm?

> [!tip]- Answer
> The chunk body is garbled PDF-extracted figure text rather than a readable aggregate score table, so no exact scores can be recovered from it. Its only fully legible sentence is the Figure 12 caption: task pass rate per model without Skills shows the blue region contracting substantially versus Figure 11, confirming Skills shift many tasks from unsolved to solved. The remaining content is fragmentary axis labels ("Model--Harness Configuration (sorted by Curated-Skills score)", "Delta Pass Rate" 0.0–0.6) and model-name fragments without complete model-score pairs. See [[wiki/13-aggregate-scores-table|Aggregate Scores Table]].

### Q14. How do skill quantity, complexity, and failure patterns explain when Skills hurt?

> [!tip]- Answer
> One Skill per task gains +18.0 pp (32.2% → 50.2%, N=23) and 2–3 Skills gain +19.0 pp (N=43), but ≥4 Skills gain only +10.1 pp (N=21), consistent with overhead and conflicting guidance; likewise Compact (+19.0 pp) and Standard (+21.5 pp) beat Detailed (+14.5 pp) and Comprehensive (+0.7 pp). Figure 13's uplift grid is mostly blue (positive) with scattered red (negative) cells. Three repeatable hurt patterns are: (A) heavyweight pipeline crowding out simpler execution, (B) Skill activation displacing a stronger native strategy, and (C) the Skill pointing at a solver the agent cannot debug — each with a named authoring remedy. See [[wiki/14-task-catalog-cyber-industrial|Skill Design Factors, Failure Modes, and Confidence Intervals (chunk labeled cyber/industrial catalog)]].

### Q15. What does Table 10 consolidate, and what does the time–performance view add?

> [!tip]- Answer
> Table 10 scores all 18 configurations on the fixed 87 × 3 trial frame per condition with complete 261/261 public coverage, confirming +16.6 pp mean gain (range +4.1 to +25.7 pp; 25.5% normalized gain). OpenHands + GPT-5.5 is highest absolute (67.3%; No Skills 51.5%, Δ +15.8 pp), OpenHands + GLM 5.1 has the largest absolute lift (+25.7 pp), and Gemini CLI + Gemini 3.1 Pro the highest normalized gain (38.7%). Figure 14's time–performance plane shows every model family improving with curated Skills at broadly unchanged agent time, while the pooled failure-mode snapshot orders configurations by solved rate. See [[wiki/15-aggregate-results-table-10|Table 10 consolidates the latest aggregate results]].

### Q16. How do Skills prevent implementation pitfalls, and what do invocation rates show?

> [!tip]- Answer
> Manufacturing-fjsp-optimization rises from 0% to 55.6% (+55.6 pp) because its Skill encodes constraint propagation, objective formulation, and OR-Tools configuration that naive schedules ignoring maintenance windows lack. The J.2 failure gallery (wrong plate-boundary coordinate, missing PWT/HP-filter data, missing report.json, LaTeX delimiter violations, NaN propagation) and the J.3 top-10 table (mean +67.0 pp, from llm-prefix-cache-replay +92.6 pp down to manufacturing-fjsp-optimization +55.6 pp) show Skills closing verifier-facing procedural gaps. Task-specific invocation ranges from 99.2% (Codex GPT-5.5) to 46.4% (OpenHands Gemini 3.1 Flash Lite), yet invocation alone does not fix resolution. See [[wiki/16-skills-prevent-pitfalls|Skills prevent common implementation pitfalls: manufacturing-fjsp-optimization]].

### Q17. What do the ablation, cost, time, and definition analyses establish?

> [!tip]- Answer
> In the 9,396-trial aggregate, curated Skills outscore no Skills while runtime errors stay rare (78 of 9,396, 0.8%, dominated by 72 command timeouts with zero agent-process or subprocess crashes). Per-trial cost spans ~$0.15–$22.70 without tracking capability monotonically: OpenHands + GPT-5.5 leads at 67.3% for $1.67 while OpenHands + Claude Opus 4.8 reaches 54.1% at $14.02, and Skills move tokens both up and down by configuration. Skills lift the fleet mean +16.6 pp at broadly unchanged agent time (slower-half configurations even run faster), and a Skill is defined as a portable procedural package under environment/skills/ with required SKILL.md, excluding system prompts, few-shot examples, RAG retrievals, and tool docs. See [[wiki/17-ablation-no-skills-comparison|No-Skills Ablation, Cost/Time Tradeoffs, and Skill Definition]].

### Q18. What makes each task a self-contained module and how is quality enforced?

> [!tip]- Answer
> Each task bundles four required components — a human-solvable Instruction, a Docker Environment with data plus skills/, a 100%-passing Oracle in oracle/, and a deterministic programmatic Verifier in verifier/ with tolerances and no LLM-as-judge. From 400 candidates by 142 contributors, automated validation (structure, 100% oracle pass, GPTZero plus human instruction checks, leakage audits) and five-criterion human review (data validity, realism, oracle, Skill, anti-cheating) with with/without-Skills experiments retain 87 tasks. The final inventory spans 8 domains as Core 6, Extended 53, and Extreme 28 by specialist-time estimates. See [[wiki/18-task-module-structure|Each Task Is a Self-Contained Module]].

### Q19. Given the full SkillsBench evidence, should a team make curated Skills the default for expertise-heavy agent work?

> [!tip]- Answer
> Yes, with guardrails: adopt compact curated Skills (1–3 modules, verifier-facing detail, executable defaults, applicability boundaries, and lightweight fallbacks) as the default, since they lift the fleet mean +16.6 pp at broadly unchanged time and small models with Skills can match larger ones without them. Do not ship exhaustive prose bundles, ≥4-skill stacks, or unreviewed self-generated packs, which show diminishing returns (+0.7 to +10.1 pp) or below-baseline scores (−8.1 to −11.5 pp) plus the three repeatable hurt patterns. Validate each Skill with paired with/without-Skills trials under the team's own harness before rollout. See [[wiki/19-reasoning-tasks-catalog|Reasoning Tasks Catalog and Experimental Protocol Details]].
