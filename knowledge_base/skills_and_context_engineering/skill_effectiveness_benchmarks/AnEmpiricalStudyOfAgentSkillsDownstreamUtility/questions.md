---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: An Empirical Study of Agent Skills' Downstream Utility

### Q1. How does the study define downstream utility and at what scale does it test it?

> [!tip]- Answer
> Downstream utility is the pass-rate difference between a Skill condition and the No-Skill condition on the same tasks under the same model–harness configuration. The study tests it on 87 SkillsBench tasks across nine configurations, with marketplace candidates drawn from a curated corpus of 37,596 Skills. See [[wiki/01-empirical-study-overview|Empirical Study Overview]].

### Q2. What are the study's three research questions and their task subsets?

> [!tip]- Answer
> RQ1 asks how the same Skills' utility varies across model–harness configurations using all 87 tasks. RQ2 compares alternative Skills for the same capability on 23 single-Skill tasks using atomic-operation decomposition. RQ3 compares organization of the same Skill set on 41 tasks with at least three Skills, tracing how intermediate results are passed, checked, and revised. See [[wiki/02-skill-procedures-and-operation-gaps|Skill Procedures and Operation Gaps]].

### Q3. What is a model–harness configuration and what does the Agent Skills specification require?

> [!tip]- Answer
> A model–harness configuration is the pairing of a target model with the harness that manages its context, tool calls, and execution control, since the same model can show different Skill-use behavior across harnesses. Under the Agent Skills specification each Skill has a required SKILL.md file with YAML metadata and a Markdown body, optionally with scripts, references, and assets. Progressive disclosure exposes name and description for discovery, the body on activation, and supporting resources as needed. See [[wiki/03-agents-harnesses-and-skill-use|Agents, Harnesses, and Skill Use]].

### Q4. How was the marketplace corpus built and what benchmark was used?

> [!tip]- Answer
> The corpus starts from 124,425 records from claude-plugins.dev and ClawHub snapshots of August 20, 2026, then filters by completeness, popularity, language, and SHA-256 deduplication to 37,596 Skills. The task benchmark is 87 SkillsBench tasks spanning eight domains with 232 benchmark-supplied Skills, distributed from 23 one-Skill tasks down to one seven-Skill task. See [[wiki/04-methodology-and-author-review|Qwen + OpenCode Pattern Author Review]].

### Q5. How is downstream utility measured and how are RQ1 and RQ2 conditions structured?

> [!tip]- Answer
> Each task runs three times per condition per configuration in a fresh environment, judged by the original verifier. Pass rate averages three runs within each task then equally across tasks, and utility is the Skill-condition pass rate minus No-Skill on the same task set and configuration. RQ1 evaluates all nine configurations on 87 tasks, while RQ2 and RQ3 reuse the per-model harness with the highest Benchmark-Skill pass rate and RQ2 compares seven conditions per task: Benchmark-Skill, five marketplace candidates M1–M5, and No-Skill. See [[wiki/05-corpus-and-benchmark-skills|Corpus and Benchmark Skills: Controlled Execution and Utility Design]].

### Q6. How does atomic-operation reranking score a candidate Skill?

> [!tip]- Answer
> Atomic operations are basic operation units on concrete objects with identifiable outcomes, extracted with Claude-opus-4.6 from task instructions and from SKILL.md plus supporting files. Each task operation is labeled Full (1), Partial (0.5), Absent (0), or Conflicting (−1) and scored as Match(t,s) = (N_F + 0.5 N_P − N_C) / |O_t|, averaged equally across operations. Candidates are reranked by descending score as MR1–MR5 and reranking gain is the mean task-level pass-rate difference between MR1 and M1. See [[wiki/06-candidate-retrieval-and-reranking|Candidate Retrieval and Reranking]].

### Q7. What four multi-Skill organization schemes does RQ3 compare, and what does Finding 1 state?

> [!tip]- Answer
> RQ3 retains the complete Skill set and resources on 41 tasks with at least three Skills and compares Flat with only a general consult-and-use instruction, Sequence specifying use order, Stage Plan dividing execution into ordered stages with intermediate objectives, and Dependency DAG with per-use nodes, prerequisite dependencies, and passed artifacts. Finding 1 states that utility depends on fit between supplied procedures and the configuration's ability to execute and adapt them. Recommended procedures can become an execution burden, even on tasks the configuration can solve without Skills. See [[wiki/07-multi-skill-organization|RQ3: Effects of Multi-Skill Organization]].

### Q8. Why does relevance ranking overlook higher-utility candidates in RQ2?

> [!tip]- Answer
> Among 69 comparison groups, 27 (39.13%) have different pass rates across M1–M5, and in 16 groups (23.19%) the first-choice M1 loses to a lower-ranked candidate. Aggregated by rank, the best marketplace group is never M1: M3 for GPT + Codex, M4 for DeepSeek + OpenClaw, and M2 for Qwen + OpenCode. Reranking by atomic-operation support raises first-choice pass rates by 4.35, 4.35, and 5.80 percentage points across the three configurations. See [[wiki/08-configuration-comparison-results|Utility Differences among Skills Targeting the Same Capability (RQ2)]].

### Q9. How do M1 and M2 differ on lab-unit-harmonization?

> [!tip]- Answer
> M1 (medical-unit-converter) matches the medical-unit topic but requires known source and target units, leaving unit identification, incomplete-record removal, notation normalization, and physiological-range checks to the agent. MR1, originally M2 (clinical-data-cleaner), provides unit-standardization guidance, a drop strategy for incomplete rows, outlier detection with clinical thresholds, and reference-range checks. In one successful GPT + Codex run with M2, the agent reads the threshold reference, cleans rows and formats, processes units per feature, and checks outputs and ranges. See [[wiki/09-atomic-operation-support-analysis|Atomic Operation Support Analysis]].

### Q10. What are the five stages of the 17 authoring practices and what does the DAG evidence show?

> [!tip]- Answer
> The practices group into Preparation, Adaptation, Implementation, Verification, and Correction, linking executable procedures to recovery and checks on the final deliverable. Examples include preserving justified acceptance criteria during repair and specifying which changes require rechecking final artifacts. With the same Skills, Stage Plan and DAG outperform Sequence, and DAG's extra gains over Stage Plan concentrate in five- or six-Skill tasks at 3.03–12.12 percentage points. See [[wiki/10-authoring-practices-for-utility|Finding 2c: Skill Authoring for Utility]].

### Q11. What harness and evaluation extensions do the authors describe for validation and generalization?

> [!tip]- Answer
> They describe harness support connecting candidate assessment, execution, and multi-Skill coordination, including identifying unsupported operations, checking prerequisites, tracking guidance use, and deriving stage objectives and artifact dependencies. They also describe reporting validation tasks and configurations, testing transfer across tasks, configurations, and Skill combinations, and assessing execution time, token use, and maintenance effort. The studied scope is 87 tasks across eight domains, three models, three harnesses, and snapshots of two platforms. See [[wiki/11-validation-tasks-and-configurations|Validation Tasks and Configurations]].

### Q12. What validity limits qualify the conclusions?

> [!tip]- Answer
> Each condition is repeated only three times, so task-level pass rates have limited resolution and stay sensitive to execution randomness. Reranking was motivated on the current task set and compared before and after on the same candidates and execution records, so its stability needs independent tasks. RQ3 five- and six-Skill groups hold only six and five tasks, so group differences may reflect task composition. See [[wiki/12-conclusions-and-validity|Conclusions and Validity]].

### Q13. What literature does the reference tail [34]–[59] cover?

> [!tip]- Answer
> It covers agent memory with Agent Workflow Memory, tool retrieval, and skill retrieval and organization including SkillRet, SkillRouter, SKCC, Group of Skills, Graph-of-Skills, and SkillDAG. It also covers skill quality and efficiency work, the SkillsBench task directory, the GPT-5.5, DeepSeek-V4-Flash, and Qwen3.5-27B models, and methods for retrieval and evaluation including BM25 and LLM-as-judge studies. See [[wiki/13-references|References Tail]].

### Q14. Your team reuses marketplace Skills and can only fund operation-support reranking or DAG-style organization tooling — which should you prioritize and why?

> [!tip]- Answer
> Prioritize operation-support reranking first if first-choice failures dominate, since it converts relevance-ranked picks into higher-utility picks without new execution and turned a Qwen + OpenCode loss into a gain. Fund DAG-style organization next when multi-Skill tasks dominate, since its largest gains appear in five- or six-Skill tasks where intermediate artifacts support transfer and correction. Base the final choice on your own tasks and configurations because reported gains are scoped to the studied benchmark and harnesses. See [[wiki/11-validation-tasks-and-configurations|Validation Tasks and Configurations]].
