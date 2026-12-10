> [[index|Wiki]] | [[summary|Summary]]
# Skill-Use: Can LLMs Actually Use Skills in Agentic Harnesses? — Digest

## 1. [[wiki/01-skill-use-paper-header|Tencent Hunyuan SKILL-USE: Can LLMs Actually Use Skills in Agentic Harnesses?]]
**In one sentence:** The authors introduce SKILL-USE, a benchmark of 79 real skills paired with 177 executable tasks across nine domains that evaluates whether agents trigger, comply with, and respect the boundaries of skills under progressive disclosure, finding the strongest of eight LLMs in two harnesses reaches an SU score of only 0.613.
## Key points
- Skills are defined as structured documents specifying when to act, which procedure to follow, and which tools are allowed.
- Existing evaluations mostly judge skill quality or contribution to task success, leaving unexamined whether an agent can recognize a relevant skill and apply it on its own.
- SKILL-USE evaluates skill use under progressive disclosure, where an agent sees only a skill's name and short description and must retrieve the full procedure before following it.
- Skill use is separated into three facets: Trigger (whether the agent invokes the relevant skill), Compliance (how faithfully it follows the prescribed procedure), and Boundary (whether it avoids forbidden operations).
- A Skill-Use (SU) score combines the three facets and credits execution only after the skill is triggered.
- SKILL-USE pairs 79 real skills with 177 executable tasks across nine domains, each grounded in real files, run in an isolated Docker sandbox, and scored by a trajectory-based rubric.
- Evaluating eight LLMs under two agent harnesses, the strongest configuration reaches an SU of only 0.613, so reliable skill use remains out of reach.
- Triggering and procedural compliance fail as independent bottlenecks, and both scores and model rankings shift with the harness, so skill use behaves as a harness-conditioned capability rather than a fixed property of the model.

## 2. [[wiki/02-extracted-figure-table|Extracted figure / table (garbled extraction)]]
**In one sentence:** The chunk body for this section is garbled PDF text extraction and does not contain a readable argument, only fragmented figure/table-like tokens.
## Key points
- The chunk body is not readable prose, so no substantive claim can be extracted from it without inventing content.
- The chunk title line reads only as fragmented characters: "d 3 v is u a" / "d 3 v is u a liz a tio".
- The body contains scattered domain-like fragments such as "SDK", "Frontend & Mobile Dev.", "DevOps & Infrastructure", and "Software Architecture", but their relations are unreadable.
- The body contains scattered rubric-like fragments such as "Share of rubric items (%)", "Task-outcome", "Boundary", "Compliance", and "Evaluability gate", but their relations are unreadable.
- The body contains isolated numeric-like tokens such as "(11, 28)", "13%", "55%", "12%", "20%", "(8, 23)", "24", "(11, 24)", and "(15.8%)", but no intact table or comparison can be reconstructed.
- Because the extraction is garbled, no numbers, mechanisms, or verbatim quotes from this chunk should be cited as paper findings.

## 3. [[wiki/03-benchmark-numbers|Benchmark Numbers (first part)]]
**In one sentence:** This chunk is garbled extraction text that only preserves fragments of a benchmark-numbers figure (79 skill entries across 9 categories, mean 4.7), so no reliable claim can be reconstructed from it.
## Key points
- The chunk body is garbled spaced-OCR text, not readable prose, so its full argument cannot be recovered.
- A fragment reads "79 Skill Entries" alongside "9 Categories".
- A fragment reads "mean 4.7", apparently describing entries per category, but the surrounding text is unreadable.
- A fragment reads "Number of tasks" as an apparent axis or figure label.
- Legible category fragments include "Content Writing", "Data Science", "DOCX Document Processing", "PDF toolkit", "Software architecture", "Database", and "Database & ..." plus "C# concurrence & Code Quality".
- Partial numeric fragments such as "(8, 22)", "(14, 20)", "(8, 17)", "(7, 17)", "9.6%", "13.6%", ".5%", and "16 / 20" appear but their denominators and meanings cannot be determined from the garbled layout.
- No complete sentence, comparison, or result claim is recoverable, so nothing beyond these fragments is asserted here.

## 4. [[wiki/04-benchmark-numbers-continued|Benchmark Numbers (Continued)]]
**In one sentence:** This chunk is garbled OCR of Figure 1 and its caption, whose only legible claim is that it shows the composition and coverage of SKILL-USE across 79 skills in nine categories.
## Key points
- The chunk body is garbled OCR text, not readable prose, so no numeric results claims can be reliably extracted from it.
- The only fully legible sentence block is the Figure 1 caption describing composition and coverage of SKILL-USE.
- The caption states the figure covers 79 skills across nine categories, with inner/outer rings in panel (a).
- The caption states panel (b) marks skill and task totals per domain with one bubble per domain.
- The caption states panel (c) shows composition of rubric items by type.
- The caption states panel (d) shows distribution of skill-exclusive requirements per task as a proxy for difficulty, with a dashed line marking the mean.
- Scattered OCR fragments (e.g., "9.6 %", "11.3 %", "12.4 %", "(8, 15)", "(4, 11)", axis ticks "0–16" and "0–12", labels "Skill entries" and "Skill-exclusive constraints per task") are present but their associations are garbled and are not treated as factual claims here.

## 5. [[wiki/05-introduction-llm-agents|Introduction — LLM Agents and Skills Motivation]]
**In one sentence:** Skills are reusable progressive-disclosure documents whose real value depends on agents recognizing, retrieving, and faithfully following them, so the paper introduces SKILL-USE to separately score Trigger, Compliance, and Boundary over 79 real skills and 177 sandboxed tasks and finds even the strongest of eight frontier models under two harnesses reaches only 0.613 SU.
## Key points
- LLM agents do multi-step tasks in real software and web environments, and skills — popularized by Claude Code and now in Cursor, OpenClaw, and OpenAI Codex — encode reusable domain knowledge as structured documents stating when they apply, what procedure to follow, and which tools/restrictions govern execution.
- The implicit assumption is that pairing a capable agent with the right skill solves the task, but capability only materializes if the agent judges applicability from only the skill name plus short description, retrieves the full procedure via progressive disclosure, and then follows it faithfully.
- Existing benchmarks do not test this whole process: skill-centric benchmarks judge artifact quality or marginal task-success contribution from final outcomes, and the closest effort preloads the full skill and bypasses retrieval, while instruction-following benchmarks target surface output properties delivered verbatim in the prompt rather than progressively disclosed domain procedures with forbidden operations.
- SKILL-USE evaluates three facets — Trigger (retrieve the relevant skill from name plus short description alone), Compliance (adherence to prescribed procedure), and Boundary (avoidance of forbidden operations) — combined into a gated Skill-Use (SU) score where execution credit requires triggering first.
- Construction has three stages — curate real skills and design executable tasks with observable traces and tempting forbidden shortcuts, author trajectory-based rubrics per task, then validate every skill-task-rubric triple end to end with masked-skill screening and multi-agent adversarial review — yielding 79 real community skills paired with 177 executable tasks across nine domains in isolated Docker sandboxes with full tool access and logged trajectories.
- Evaluating eight state-of-the-art models under two agent harnesses, the strongest configuration reaches an SU of only 0.613, with Trigger and Compliance failing as separate bottlenecks and both absolute scores and model rankings shifting with the harness, so skill use is harness-conditioned rather than a fixed model property.
- The paper contributes the Trigger/Compliance/Boundary formulation under progressive disclosure, the released 79-skill / 177-task benchmark plus reusable three-stage pipeline, and a systematic eight-model by two-harness evaluation of failure modes.

## 6. [[wiki/06-domain-coverage-skill-use|Domain Coverage of SKILL-USE]]
**In one sentence:** SKILL-USE pairs 79 real skills with 177 executable tasks across nine domains, each scored by a hidden trajectory-level rubric averaging 7.4 items and 4.8 skill-exclusive requirements, built via a three-stage curate-construct-validate pipeline and evaluated on eight LLMs under Claude Code and Codex where even the best Skill-Use score is only 0.613.
## Key points
- SKILL-USE contains 79 real skill entries paired with 177 executable tasks across nine domains spanning software development, infrastructure, data science, databases, document and content processing, security, and business operations, with no single category dominating.
- The 177 hidden trajectory-level rubrics hold 1,314 scoring items averaging 7.4 per rubric and ranging from 3 to 16, split into Evaluability gates (zero weight), skill-derived Compliance and Boundary (the Skill-Use signal), and task-outcome items outside Skill-Use.
- Task difficulty is proxied by skill-exclusive requirements per task, averaging 4.8 and tailing to 12, so most tasks expose several independent failure points rather than a single checkpoint.
- Construction runs in three stages — curate real skill documents and construct executable tasks, design a trajectory-based scoring rubric per task, then validate every skill-task-rubric triple end to end — with guidelines refined iteratively until audits surface no new failure.
- Candidates are drawn from public GitHub repositories plus SkillsBench [5] and SkillLearnBench [4], curating 79 skills from 105,586 candidates, retaining only skills meeting skill-exclusivity and process-observability criteria and filtering tasks by masked-skill check plus cross-family adversarial review.
- Rubrics are weighted three-tier structures where only skill-derived items contribute to Skill-Use, every item must trace to a distinct skill-exclusive requirement with observable trajectory or artifact evidence, preferring deterministic checks and using a scope-restricted LLM judge only when a rule is unreliable.
- Validation retains only triples satisfying executability in an isolated sandbox, cross-component consistency from skill to task to rubric signal, and rubric reliability checked by replaying rubrics to catch inactive signals, unstable verifiers, format-sensitive failures, and Skill-Use versus task-completion leakage.
- In experiments over eight LLMs (Claude Opus 4.7, Claude Opus 4.8, GPT-5.5, DeepSeek-V4-Pro, GLM-5.1, MiniMax-M3, Kimi-K2.6, Qwen3.6-Max) under Claude Code and Codex, the strongest configuration GPT-5.5 under CC reaches SU only 0.613, and rankings shift by harness (GPT-5.5 leads under CC, Claude Opus 4.8 under Codex), making SU a property of a model-harness configuration.

## 7. [[wiki/07-security-considerations|Security and Skill-Type Effects on Skill-Use]]
**In one sentence:** Models follow concrete procedures more reliably than open-ended ones and usually respect prohibitions more easily than they complete required steps — except in Security & Compliance skills, where they carry out safety steps but still invoke the skill when restraint is needed — while injection mode, library size, and scope judgments shape whether skills are selected and whether they help.
## Key points
- Figure 3 reports Compliance and Boundary scores by skill category, with Boundary exceeding Compliance in every category except Security & Compliance.
- File processing, database, and data science skills have the highest Compliance because they prescribe a named tool, file format, or well-defined operation.
- Business analysis and software architecture score lower on Compliance because their workflows involve open-ended planning.
- Security and compliance is the sole exception where models achieve reasonable Compliance but the lowest Boundary, carrying out safety steps yet invoking the skill where restraint is needed.
- Preloading the full skill document primarily improves skill selection (Trigger), especially for models with weak native Trigger, with little effect on execution quality once triggered.
- Growing the skill library from 1 to 10 skills causes the visible drop in correct selection, driven more by no-skill outcomes than wrong-skill selections; beyond 10 skills curves change little.
- Strong within-scope Skill-Use does not guarantee restraint out of scope: rank correlation between within-scope SU and out-of-scope avoidance is negative across six models on 53 out-of-scope tasks.
- Whether a skill helps task completion depends on skill-use quality and skill type, measured as paired gain TCskill − TCbase from 779 triggered runs paired with no-library baselines.

## 8. [[wiki/08-paired-gain-results|The paired gain turns from negative]]
**In one sentence:** Paired skill gain switches from negative to positive near an SU score of 0.5, so a partially followed skill hurts task completion while a closely followed operational recipe helps, and the paper's conclusion frames SKILL-USE as a Trigger/Compliance/Boundary benchmark showing skill use remains unsolved and harness-dependent.
## Key points
- Paired gain turns from negative to positive near an SU score of 0.5, marking the threshold between harm and benefit.
- Below 0.5, the model uses the skill partially or incorrectly and task completion drops below the no-skill baseline.
- Above 0.5, the model follows the procedure closely and the skill acts as a scaffold that raises completion.
- A partial procedure is worse than none because the model commits to a prescribed toolchain or format without carrying it through.
- The resulting artifact in the partial-following case is neither what the skill demands nor what the model would produce unaided.
- Adding a skill library is therefore not a free improvement; it pays off only when the model can execute the procedure.
- Payoff additionally requires that the skill supplies an operational recipe rather than a stylistic prescription.
- SKILL-USE pairs 79 real skills with 177 executable tasks across nine domains and evaluates eight frontier LLMs under two agent harnesses, with no configuration achieving reliable performance on all three axes of Trigger, Compliance, and Boundary.

## 9. [[wiki/09-github-mining-method|Four-Phase Mining of Public GitHub Skills]]
**In one sentence:** Four progressively costlier phases narrow 105,586 public GitHub skill candidates to 79, running cheap filters first as summarized in Table 3.
## Key points
- Four phases reduce 105,586 candidates to 79, with cost per candidate rising each phase so cheap filters run first.
- Phase 1 (filter + cluster) goes 105,586 → 15,000, rejecting low stars and duplicates; its output is downsampled to the Phase 2 fetch quota.
- Phase 2 (fetch under quota) goes 1,500 → 1,000 with fetch failure as the main rejection reason, using per-category quotas of 80/50/20 by overlap with prior benchmarks.
- Phase 3 (rule scoring) goes 1,000 → 400, rejecting generic documents with no rule, admitting only documents clearing both sden ≥ 0.30 and ssty ≥ 0.25.
- Phase 4 (masked-skill eval) goes 400 → 80–150, rejecting documents with no exclusive rule, tiering by counts of surviving exclusive constraints, verifiable constraints, and covered dimensions.
- The final set of 79 adds retained SkillsBench and SkillLearnBench entries to the funnel survivors.
- SKILL-USE is the only benchmark in Table 2 covering all three Skill-Use dimensions (Trigger, Compliance, Boundary) in an open, process-level setting under progressive disclosure, at 79 skills / 177 tasks / 1,314 items.

## 10. [[wiki/10-skill-task-rubric-release|We Release a Skill-Task-Rubric Triple Only]]
**In one sentence:** A skill-task-rubric triple is released only if it passes executability, consistency, and rubric-reliability checks, with iteratively frozen construction guidelines, a crowdsourced human audit, and fixed experimental runtime details.
## Key points
- A triple is released only if it passes three checks: executability, consistency, and rubric reliability; any triple that fails and cannot be repaired is discarded.
- Executability requires an asset validator confirming tools, dependencies, and assets resolve inside the sandbox and the task runs to completion, with prompt, manifest, and on-disk files sharing one relative path.
- Consistency requires each task requirement to trace to a specific skill passage and each scored item to target a producible signal; unsupported requirements and items are dropped.
- Rubric reliability is tested by replaying each rubric on one passing and one failing trace, with regexes anchored to tool-call fields under a watchdog, binary artifacts through parsers, and a deterministic trigger gate.
- Construction guidelines were not written up front but iteratively drafted, batch-applied, and frozen after audits found no new failure; the rubric guideline took the most rounds and added skill-exclusivity justifications, a three-tier weight split, and a cap on prohibition weight.
- The human audit samples one task per skill (79 audited triples) with five crowd annotators at 100 CNY/hour, reaching 86/100 pairwise agreement and Cohen's κ = 0.65.
- Runtime uses temperature 0, top-p 1.0, Ubuntu-22.04 containers with 120-turn (CC) / 80-turn (Codex) and 1,500s limits, excludes Gemini, re-runs ~2.8% of traces, and scores LLM-judge items with GPT-5.4 twice plus one re-adjudication.

## 11. [[wiki/11-skill-ranking-results|Figure 9 ranks skills by paired ΔSU]]
**In one sentence:** Figure 9 ranks skills by paired ΔSU (preloaded minus native), showing abstract-named skills gain most from preloading while keyword-rich names gain little or reverse, so the effect operates on recognition rather than execution.
## Key points
- Paired ΔSU is defined as preloaded minus native per skill in Figure 9.
- Abstract-named skills such as moltbook-validator, tdd, and structured-autonomy-plan gain most from preloading.
- Keyword-rich names gain little or reverse from preloading.
- The preloading effect is on recognition, not execution.
- Splitting skills by native trigger rate, hard skills drive most between-model variance, so trigger is not keyword matching.
- At library size N ≥ 10, lost SU comes almost entirely from calling no skill rather than picking the wrong one, with wrong-skill calls below a few percent.
- Only 9 of 53 out-of-scope tasks separate models, with over-invocation concentrating on Claude Opus and GPT-5.5.

## 12. [[wiki/12-over-invocation-analysis|Over-Invocation Analysis and Docs-Only Negatives]]
**In one sentence:** Nine of 53 out-of-scope tasks split models on whether to refrain from invoking a skill, with Claude Opus 4.7 and GPT-5.5 causing most over-invocations, while rescoring and weight-sensitivity checks show the leaderboard and tier claims are stable.
## Key points
- 9 of 53 tasks are out-of-scope disagreement tasks where the six evaluated models split on invoking versus refraining (Table 9).
- The `Avoid` column counts how many of the six models correctly refrain, ranging from 5/6 (e.g. `docs_only_negative`, `api_security_inventory`, `airflow_release_notes`, `reading_inventory`) down to 3/6 (`warehouse_inventory_note`).
- Named over-invokers include GPT-5.5 on `docs_only_negative` (5/6 avoid), Opus 4.7 on `api_security_inventory` (5/6 avoid), and Opus 4.7, GPT-5.5, plus GLM on `warehouse_inventory_note` (3/6 avoid).
- "Claude Opus and GPT-5.5 account for most inappropriate invocations."
- Three independent rescores preserve the leaderboard; the few rank swaps involve models already within a narrow SU gap (about 0.01 SU), and averaged over about one hundred tasks per model, model-mean uncertainty falls far below the tier gaps in Table 1.
- Per-metric agreement over three rescores of the aligned CC subset (n=83 except Boundary n=39): Compliance ICC(2,1) 0.604 / within-std 0.116 is the most stable continuous component, versus Skill-Use 0.530 / 0.141, Boundary 0.471 / 0.186, and Task completion 0.478 / 0.176.
- The default SU weight in Eq. 2 is α = 0.7, and sweeping α ∈ {0.25, 0.5, 0.7, 0.75} on both harnesses gives identical orderings for α ∈ [0.5, 0.75], with only CC at α = 0.25 reordering two adjacent pairs that cross no tier boundary.

## 13. [[wiki/13-ethical-statement|Ethical Statement and Closing Matter]]
**In one sentence:** SKILL-USE is built only from public GitHub skills and open-source datasets under redistribution-permitting licences with no personally identifying information, uses informed and above-minimum-wage crowd annotators, runs in isolated containers with released rubrics and prompts for reproducibility, and is a measure of skill use rather than a safety or deployment-readiness certification — followed by frozen guideline and prompt figures (Figures 12–20, pp. 23–29).
## Key points
- SKILL-USE is built entirely from public GitHub skills and open-source datasets under licences that permit redistribution.
- The benchmark contains no personally identifying information.
- Human audits use crowd annotators who are informed of the research purpose and compensated above the local minimum wage.
- All runs execute in isolated containers.
- The authors release the rubrics and prompts so external reviewers can reproduce and audit the results.
- The benchmark measures skill use in an agentic harness and is explicitly not a certification of safety or deployment readiness.
- The closing pages list frozen guideline and prompt figures: skill-selection (Figure 12, p. 23), task-construction (Figure 13, p. 24), rubric-design (Figure 14, p. 25), skill attacker (Figure 15, p. 26), task reviewer and aggregator (Figures 16–17, pp. 26–27), and rubric reviewer, aggregator, and LLM-judge prompts (Figures 18–20, pp. 28–29).

## The argument in five moves
1. Skills are framed as progressive-disclosure documents and skill use is decomposed into Trigger, Compliance, and Boundary with a gated SU score, because prior benchmarks score artifact quality or preloaded adherence rather than the agent's own recognize-retrieve-follow process.
2. A three-stage pipeline mines 105,586 GitHub candidates down to 79 real skills, builds 177 executable sandboxed tasks that hide the procedure, and validates each skill-task-rubric triple with masked-skill screening, multi-agent adversarial review, and human audit, yielding 1,314 rubric items with 4.8 skill-exclusive requirements per task on average.
3. Eight frontier LLMs evaluated under Claude Code and Codex peak at only 0.613 SU, with Trigger and Compliance failing as independent bottlenecks and Boundary generally easier except in Security & Compliance, while concrete tool-bound skills are followed more reliably than open-ended planning skills.
4. Skill use proves harness-conditioned: scores and rankings shift between CC and Codex, preloading mainly lifts Trigger (especially for abstract-named and weak-trigger models), library growth from 1 to 10 exacts an entry cost paid in no-skill misses, and strong within-scope SU negatively correlates with out-of-scope restraint.
5. A skill only helps task completion once SU passes ~0.5 — partial adherence commits to a toolchain without carrying it through and hurts versus baseline — so adding a skill library is not free, and the authors release SKILL-USE plus its pipeline as an unsolved, harness-dependent process-level target rather than a safety certification.
