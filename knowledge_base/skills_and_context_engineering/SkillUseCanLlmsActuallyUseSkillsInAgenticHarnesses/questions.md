---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: Skill-Use: Can LLMs Actually Use Skills in Agentic Harnesses?

### Q1. What is SKILL-USE and what headline result does the paper report?

> [!tip]- Answer
> SKILL-USE is a benchmark that pairs 79 real skills with 177 executable tasks across nine domains to test whether agents trigger, comply with, and respect the boundaries of skills under progressive disclosure. Each task runs in an isolated Docker sandbox with real files and is scored by a hidden trajectory-based rubric. The strongest of eight LLMs under two harnesses reaches an SU score of only 0.613, so reliable skill use remains out of reach. See [[wiki/01-skill-use-paper-header|Tencent Hunyuan SKILL-USE: Can LLMs Actually Use Skills in Agentic Harnesses?]].

### Q2. What does the extracted figure/table chunk contain and what is its evidential limit?

> [!tip]- Answer
> The chunk contains only garbled PDF text extraction with fragmented figure- or table-like tokens and no readable prose argument. Its scattered domain fragments such as SDK and DevOps & Infrastructure and rubric fragments such as Compliance and Boundary have unreadable relations. No numbers, mechanisms, or verbatim quotes from this chunk should be cited as paper findings. See [[wiki/02-extracted-figure-table|Extracted figure / table (garbled extraction)]].

### Q3. What does the first benchmark-numbers chunk preserve and why can no claim be reconstructed from it?

> [!tip]- Answer
> The chunk preserves only spaced-OCR fragments of a benchmark-numbers figure, including 79 Skill Entries across 9 Categories and a mean of 4.7. Legible category fragments include Content Writing, Data Science, DOCX Document Processing, and PDF toolkit, plus uninterpretable numeric tokens such as (8, 22) and 13.6%. Because character order and layout are scrambled, no complete sentence, comparison, or result claim is recoverable. See [[wiki/03-benchmark-numbers|Benchmark Numbers (first part)]].

### Q4. What is the only legible claim from the continued benchmark-numbers chunk?

> [!tip]- Answer
> The only legible source is the Figure 1 caption describing the composition and coverage of SKILL-USE across 79 skills in nine categories. Panel (a) shows domain distribution with inner and outer rings, panel (b) marks skill and task totals per domain, and panels (c) and (d) show rubric-item composition and skill-exclusive requirements per task as a difficulty proxy. All other OCR tokens such as percentages and axis ticks are garbled and are not treated as factual claims. See [[wiki/04-benchmark-numbers-continued|Benchmark Numbers (Continued)]].

### Q5. How does SKILL-USE define Trigger, Compliance, Boundary, and the gated SU score?

> [!tip]- Answer
> Trigger is whether the agent retrieves the relevant skill from its name and short description alone, Compliance is adherence to the prescribed procedure, and Boundary is avoidance of forbidden operations. The consolidated score is SU(y) = g(y; s) [α C(y) + (1 − α) B(y)], with α fixed at 0.7 to weight Compliance above Boundary. Execution receives credit only after the skill is triggered, enforcing a recognize-then-follow reading. See [[wiki/05-introduction-llm-agents|Introduction — LLM Agents and Skills Motivation]].

### Q6. What is the scale, rubric structure, and main experimental result of SKILL-USE?

> [!tip]- Answer
> SKILL-USE contains 79 real skills and 177 executable tasks across nine domains, graded by 177 hidden trajectory-level rubrics holding 1,314 items averaging 7.4 per rubric and 4.8 skill-exclusive requirements per task. Only skill-derived Compliance and Boundary items contribute to Skill-Use, while Evaluability gates carry zero weight and task-outcome items sit outside Skill-Use. The strongest configuration is GPT-5.5 under Claude Code at 0.613 SU, with GPT-5.5 leading under CC and Claude Opus 4.8 under Codex, making SU a model-harness property. See [[wiki/06-domain-coverage-skill-use|Domain Coverage of SKILL-USE]].

### Q7. How do skill type, injection mode, library size, and scope affect skill use?

> [!tip]- Answer
> File processing, database, and data science skills show the highest Compliance because they prescribe a named tool or format, while business analysis and software architecture score lower due to open-ended planning. Preloading the full skill mainly raises Trigger, especially for weak-trigger models, with little change to conditional execution quality. Growing the library from 1 to 10 skills creates an entry cost paid mostly in no-skill misses, and strong within-scope SU correlates negatively with out-of-scope avoidance. See [[wiki/07-security-considerations|Security and Skill-Type Effects on Skill-Use]].

### Q8. At what SU threshold does a skill switch from hurting to helping task completion?

> [!tip]- Answer
> Paired gain TCskill − TCbase turns from negative to positive near an SU score of 0.5, based on 779 triggered runs paired with no-library baselines. Below 0.5 the model commits to a prescribed toolchain or format without carrying it through, producing an artifact that is neither what the skill demands nor what the model would produce unaided. Above 0.5 the skill acts as a scaffold that raises completion, so a library pays off only with faithful execution of an operational recipe. See [[wiki/08-paired-gain-results|The paired gain turns from negative]].

### Q9. How does the four-phase funnel narrow 105,586 GitHub candidates to 79 skills?

> [!tip]- Answer
> Phase 1 filters and clusters 105,586 to 15,000 by stars and duplicates, Phase 2 fetches under quota from 1,500 to 1,000 with per-category quotas of 80, 50, or 20, and Phase 3 admits only documents clearing both sden ≥ 0.30 and ssty ≥ 0.25 to reach 400. Phase 4 applies masked-skill evaluation to keep 80–150 candidates tiered by exclusive, verifiable, and dimensionally covered constraints, then adds retained SkillsBench and SkillLearnBench entries to reach 79. Table 2 positions SKILL-USE as the only benchmark covering Trigger, Compliance, and Boundary in an open process-level setting under progressive disclosure. See [[wiki/09-github-mining-method|Four-Phase Mining of Public GitHub Skills]].

### Q10. What three checks must a skill-task-rubric triple pass before release?

> [!tip]- Answer
> A triple is released only if it passes executability, consistency, and rubric-reliability checks, and any unrepairable triple is discarded. Executability requires tools, dependencies, and assets to resolve in the sandbox with shared relative paths, while consistency requires each task requirement to trace to a skill passage and each rubric item to target a producible signal. Reliability is tested by replaying each rubric on passing and failing traces, supported by a 79-triple crowd audit at 86/100 agreement and κ = 0.65 plus fixed temperature-0 Ubuntu-22.04 runtime settings. See [[wiki/10-skill-task-rubric-release|We Release a Skill-Task-Rubric Triple Only]].

### Q11. What does Figure 9 show about per-skill gain from preloading?

> [!tip]- Answer
> Figure 9 ranks skills by paired ΔSU defined as preloaded minus native, with abstract-named skills such as moltbook-validator at +0.62, structured-autonomy-plan at +0.42, and tdd at +0.27 gaining most. Keyword-rich names such as drizzle-orm-schema, geospatial-analysis, and pcap-analysis gain little or reverse down to −0.30. The pattern shows preloading acts on recognition rather than execution, with hard low-trigger skills driving most between-model variance. See [[wiki/11-skill-ranking-results|Figure 9 ranks skills by paired ΔSU]].

### Q12. Which out-of-scope tasks split models and how stable is the leaderboard?

> [!tip]- Answer
> Nine of 53 out-of-scope tasks are disagreement tasks where six models split on invoking versus refraining, with Avoid counts from 5/6 on docs_only_negative and api_security_inventory down to 3/6 on warehouse_inventory_note. Named over-invokers concentrate on Claude Opus 4.7 and GPT-5.5, summarized as Claude Opus and GPT-5.5 accounting for most inappropriate invocations. Three independent rescores preserve the leaderboard with swaps only within about 0.01 SU, and Compliance is the most stable metric at ICC(2,1) 0.604 versus 0.530 for SU. See [[wiki/12-over-invocation-analysis|Over-Invocation Analysis and Docs-Only Negatives]].

### Q13. What ethical safeguards and reproducibility artifacts does SKILL-USE provide?

> [!tip]- Answer
> SKILL-USE is built only from public GitHub skills and open-source datasets under redistribution-permitting licences with no personally identifying information. Human audits use informed crowd annotators compensated above the local minimum wage, all runs execute in isolated containers, and rubrics plus prompts are released for external reproduction and audit. The benchmark measures skill use in an agentic harness and is explicitly not a certification of safety or deployment readiness. See [[wiki/13-ethical-statement|Ethical Statement and Closing Matter]].

### Q14. Should a team add a skill library to improve task completion by default?

> [!tip]- Answer
> No, a team should add a skill library only when its models reliably exceed about 0.5 SU and the skill supplies an operational recipe rather than stylistic guidance. Below that threshold partial adherence commits to a toolchain without completing it and depresses completion relative to the no-skill baseline. Each candidate should therefore be validated with paired with-skill versus no-skill runs and gated on Trigger plus Compliance before broad deployment. See [[wiki/08-paired-gain-results|The paired gain turns from negative]].
