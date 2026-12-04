> [[index|Wiki]] | [[summary|Summary]]

# An Empirical Study of Agent Skills' Downstream Utility — Digest

## 1. [[wiki/01-empirical-study-overview|Empirical Study Overview]]

**In one sentence:** This study defines downstream utility as the pass-rate difference versus No-Skill on the same tasks under the same model–harness configuration and investigates it on 87 SkillsBench tasks across nine configurations, marketplace candidates from 37,596 Skills, and multi-Skill organizations to explain when relevant Skills help, hurt, or are overlooked.

- Downstream utility is defined as the difference in task pass rate between a Skill condition and the No-Skill condition on the same tasks under the same model–harness configuration.
- The study uses 87 SkillsBench tasks, compares the same Skills across nine configurations, then examines alternative published Skills and organizations of fixed Skill sets under three selected configurations.
- Marketplace candidates are retrieved from a curated corpus of 37,596 Skills, with LLM-assisted analysis of content, execution traces, and final artifacts followed by author review.
- The same Skills help some configurations and hurt others on 36.78% of tasks, with trajectories showing recommended procedures can become an execution burden.
- Relevance rankings overlook more useful candidates; reranking by support for required operations raises first-choice pass rates by 4.35–5.80 percentage points across the three configurations.
- The authors derive 17 authoring practices linking executable procedures to recovery, preservation of task requirements, and checks on final artifacts.
- Stage Plan and Dependency DAG outperform use order alone, with DAG's additional benefits concentrated in tasks supplied with five or six Skills.

## 2. [[wiki/02-skill-procedures-and-operation-gaps|Skill Procedures and Operation Gaps]]

**In one sentence:** Identifying which guidance agents actually used requires execution traces and final artifacts because skills may supply procedures agents cannot execute or omit operations agents must supply, so the study compares alternative skills' executions with LLM-assisted operation analysis to link procedures, adaptation, and outcomes.

- Execution traces and final artifacts are needed to identify the guidance used and execution problems when skills supply procedures or omit operations agents must supply.
- The study combines real-world skill comparisons with LLM-assisted analysis, filtering marketplace skills to retain 37,596 skills and using 87 SkillsBench tasks with 232 supplied skills across three LLMs and three agent harnesses.
- Same skills yield gains under some model–harness configurations and losses under others on 36.78% of tasks, where recommended procedures can become an execution burden when agents struggle to implement or adapt them (Finding 1).
- Task relevance can mask gaps in operations a skill supports (Finding 2a): lower-ranked candidates outperform the first choice in 23.19% of task–configuration groups.
- Assessing operation support improves selection: reranking the same candidates raises first-choice pass rates by 4.35–5.80 percentage points across three configurations (Finding 2b).
- Skill authoring for utility links executable procedures to recovery and checks on the final artifact, summarized as 17 authoring practices including preserving justified acceptance criteria and specifying which changes require rechecking (Finding 2c).
- For multi-skill organization, Stage Plan and Dependency DAG yield greater downstream utility than Sequence across all three configurations, with DAG's additional gains over Stage Plan concentrated in tasks with five or six skills at 3.03–12.12 percentage points (Finding 3).

## 3. [[wiki/03-agents-harnesses-and-skill-use|Agents, Harnesses, and Skill Use]]

**In one sentence:** Skill utility depends on the model–harness configuration because harnesses manage context, tool calls, and execution control while Skills supply reusable procedural knowledge under the SKILL.md specification, and prior retrieval, organization, and empirical work leaves open whether alternative published Skills improve completion of the same tasks.

- ReAct-style action execution [23] is managed by an agent harness that handles context, tool calls, and execution control.
- SWE-agent and OpenHands investigate agent interface design and general-purpose software execution platforms, respectively [24, 25].
- Codex and OpenCode support coding tasks through file operations and command execution [26, 27], while OpenClaw connects models to external tools and services for general-purpose tool use and automation [28].
- Skill-Use shows the same model can exhibit different Skill-use behavior across harnesses [12], so the paper defines utility as depending on the model–harness pairing, called a model–harness configuration.
- Under the Agent Skills specification, each Skill contains a required SKILL.md file with YAML metadata and a Markdown body, optionally accompanied by scripts, references, and assets, with progressive disclosure exposing name and description for discovery, body upon activation, and supporting resources as needed [1].
- Retrieval alone does not ensure use: SRA finds retrieving a relevant Skill does not ensure appropriate decisions about loading and use [11], and the paper compares observed utility within a fixed, relevance-filtered candidate set.
- Multi-Skill organization schemes compared while holding original Skills and resources fixed provide no additional organization instructions, a use sequence, stage objectives, or artifact dependencies, with trajectories used to trace passing, checking, and revising intermediate results between Skills.
- Prior downstream evaluations (SkillsBench [8], SWE-Skills-Bench [9], Skill-Use [12]) establish outcome differences and obstacles to Skill use but do not test whether alternative published Skills following different practices improve completion of the same tasks under the same configuration.

## 4. [[wiki/04-methodology-and-author-review|Qwen + OpenCode Pattern Author Review]]

**In one sentence:** The study combines controlled execution with content and trajectory analysis across RQ1/RQ2/RQ3 to link task requirements, Skill content, observed use and outcomes, filtering 124,425 marketplace records to 37,596 candidates for evaluation on 87 SkillsBench tasks.

- Methodology "combine[s] controlled execution with content and trajectory analysis to link task requirements, Skill content, observed use, and task outcomes," examining how Skill content and organization relate to downstream utility.
- RQ1 "examines the utility of the same Skills across model–harness configurations and selects configurations for subsequent analyses," with Figure 1 giving the overview of the empirical study.
- RQ2 "compares alternative Skills for the same task to derive content design insights," comparing relevant published Skills using original instructions and resources.
- Configuration and organization effects are examined "while holding the supplied Skills fixed," and one analysis "compares organizations of the same Skill set to examine cross-Skill coordination."
- Joint analysis of "content, trajectories, and final artifacts relates these utility differences to observed Skill use, providing evidence for authoring, selection, and coordination decisions."
- Marketplace corpus starts from 124,425 records (47,645 from claude-plugins.dev and 76,780 from ClawHub, snapshots of August 20, 2026) and filters to 37,596 Skills for candidate retrieval via completeness, popularity, language, and deduplication stages.
- Task benchmark is SkillsBench with 87 tasks spanning eight domains (collected as of September 20, 2026), including 232 benchmark-supplied Skills, distributed by supplied Skill count as 23, 23, 20, 9, 6, 5, 1 tasks for 1–7 Skills per task.

## 5. [[wiki/05-corpus-and-benchmark-skills|Corpus and Benchmark Skills: Controlled Execution and Utility Design]]

**In one sentence:** The chunk defines Benchmark Skills and the controlled experiment design — task subsets (87/23/41), nine model–harness configurations with Skill vs No-Skill conditions run three times, pass-rate utility equations, and the RQ1/RQ2 comparison and marketplace-candidate retrieval procedure.

- Benchmark Skills are the benchmark-supplied Skills and resources provided identically across configurations in the Benchmark-Skill condition, contrasted with a No-Skill condition that provides neither Skills nor a consult-and-use request.
- Task subsets are fixed per research question: all 87 tasks for RQ1 (same Skills across model–harness configurations), 23 single-Skill tasks for RQ2 (alternative Skills for the same task), and 41 tasks with at least three Skills for RQ3 (ordering, stage grouping, and dependencies).
- Execution crosses three LLMs — GPT-5.5 (proprietary coding/tool-use), DeepSeek-V4-Flash (open-weight MoE, 284B total / 13B activated), Qwen3.5-27B (open-weight 27B dense) — with three harnesses: Codex and OpenCode (coding-oriented) and OpenClaw (general-purpose tool use/automation), each retaining native interfaces, tools, and execution-control mechanisms.
- Each task is run three times per condition per configuration in a fresh environment, with the task instruction explicitly asking agents to consult and use Skills only in Skill conditions.
- Downstream utility is the pass-rate change relative to No-Skill: `Pc(x;T) = (1/|T|) Σ pt,c,x` (Eq. 1, within-task average of three runs then equal average across tasks) and `Δc(x;T) = Pc(x;T) − Pc(No-Skill;T)` (Eq. 2), where the sign indicates gain or loss and the original task verifier judges success from final state.
- RQ1 evaluates all nine configurations on 87 tasks, comparing gains across harnesses for the same model, across models under the same harness, and model pass-rate gaps within each harness, plus a four-group task-level split (gains without losses; losses without gains; both; no changes) with trajectory comparison for the both-gains-and-losses group.
- RQ2/RQ3 reuse only three configurations — the per-model harness with the highest Benchmark-Skill pass rate in RQ1 — retaining all three models while limiting scale, and RQ2 compares seven conditions per task (Benchmark-Skill + five marketplace candidates M1–M5 + No-Skill) under those three configurations.
- Marketplace alternatives are selected by retrieve-then-rerank with the original task instruction as query: exclude records sharing the normalized body or source URL of the benchmark-supplied Skill, retrieve 200 candidates with BM25, keep the top 50 by text-embedding-3-large cosine similarity on name+description, then rank bodies with Claude-opus-4.6 to obtain top-five M1–M5 in relevance order (per-task ranks, not a shared Skill).

## 6. [[wiki/06-candidate-retrieval-and-reranking|Candidate Retrieval and Reranking]]

**In one sentence:** Five marketplace candidates are aggregated by relevance rank (M1–M5) and reranked by atomic-operation support scores (MR1–MR5) to test whether relevance predicts utility, feeding a utility-grounded authoring analysis over comparison groups.

- Five marketplace candidates per task are reranked by descending atomic-operation match score as MR1–MR5, reusing execution results to aggregate pass rates by rank.
- Within each configuration, reranking gain is the mean task-level pass-rate difference between MR1 and M1 (Section 3.3).
- Candidates with higher relevance ranks do not necessarily yield higher downstream utility (Section 4.2), differing in operation coverage, inputs and outputs, and applicability conditions.
- Atomic operations are defined as "basic operation units explicitly described in the source that act on concrete objects and have identifiable outcomes," extracted with Claude-opus-4.6 from task instructions and from SKILL.md plus supporting files.
- Each task operation is labeled Full (1), Partial (0.5), Absent (0), or Conflicting (−1), scored as `Match(t,s) = (N_F + 0.5 N_P − N_C) / |O_t|` averaged equally across operations (Eq. 3).
- The authoring-practices unit of analysis is a candidate comparison group for the same task and configuration, organized into five stages: Preparation, Adaptation, Implementation, Verification, and Correction.
- The initial sample is 10 groups covering nine tasks and 210 trajectories drawn from 1,449 RQ2 runs forming 69 comparison groups (three runs under each of seven conditions); analysis follows case comparison, LLM induction with Claude-opus-4.6, and author review.

## 7. [[wiki/07-multi-skill-organization|RQ3: Effects of Multi-Skill Organization]]

**In one sentence:** RQ3 compares the same complete skill set under Flat, Sequence, Stage Plan, and Dependency DAG organization on 41 tasks with at least three Benchmark Skills, while the chunk's included RQ1 results show Benchmark Skills improve pass rates in all nine configurations but gains and even sign depend on model–harness fit and can become an execution burden.

- RQ3 uses 41 tasks supplied with at least three Benchmark Skills under the three configurations selected in RQ1, retaining the complete skill set, original content, and resources with only organizing instructions added.
- Four organization conditions are compared: Flat with only a general instruction to consult skills, Sequence specifying use order, Stage Plan dividing execution into ordered stages with intermediate objectives, and Dependency DAG with per-use nodes, prerequisite dependencies, and passed artifacts.
- Organization instructions were manually constructed using only SkillsBench task descriptions and corresponding Skills, checked by another author for support in source materials, distinguishing explicitly specified relationships from author choices.
- Organization gains are measured by mean task-level pass-rate difference from Flat, grouped by number of supplied Skills, with trajectory checks for whether orders were followed, stage objectives met, and artifacts read, used, or revisited.
- Table 3 shows Benchmark Skills improve overall pass rate in all nine configurations with gains of 4.60–19.54 percentage points, from Qwen + Codex (2.30% to 6.90%) to GPT + OpenCode (24.14% to 43.68%, +19.54 pp).
- The same Skills widen the GPT–Qwen gap: under OpenCode the No-Skill gap of 10.73 pp widens to 19.16 pp with Skills, and the higher No-Skill model obtains larger gains by 3.45–8.43 pp under the same harness.
- 32 of 87 tasks (36.78%) show gains in one configuration and losses in another, so configuration changes not only gain size but whether skills help at all.
- The exam-block-sequencing case shows execution burden: DeepSeek + Codex passes all three No-Skill runs (e.g., simulated annealing and local search) but times out in all three Benchmark-Skill runs stuck debugging integer programming, while GPT switches to an allowed heuristic and retains a feasible solution.

## 8. [[wiki/08-configuration-comparison-results|Utility Differences among Skills Targeting the Same Capability (RQ2)]]

**In one sentence:** Relevance-ranked first-choice skills often underperform lower-ranked alternatives, but reranking by atomic-operation support raises first-choice pass rates by 4.35–5.80 percentage points across all three configurations.

- Among 69 comparison groups (23 tasks × 3 configurations), 27 (39.13%) have different pass rates across the five marketplace candidates M1–M5.
- Under Qwen + OpenCode, marketplace candidates M1, M3, and M4 have lower overall pass rates than No-Skill (17.39%), only M2 (20.29%) exceeds it, and M5 (17.39%) ties it.
- In 16 of 69 comparison groups (23.19%), the first-choice candidate M1 has a lower pass rate than at least one lower-ranked candidate.
- Aggregated by rank, the highest-performing marketplace groups are M3 for GPT + Codex (43.48%), M4 for DeepSeek + OpenClaw (42.03%), and M2 for Qwen + OpenCode (20.29%) — never M1.
- The lab-unit-harmonization example shows M1 (medical-unit-converter) matches the topic but requires known source/target units, leaving unit identification, incomplete-record removal, notation normalization, and physiological-range checks to the agent.
- Reranking by atomic-operation support (MR1) improves over M1 by 4.35 pp under GPT + Codex (42.03% to 46.38%), 4.35 pp under DeepSeek + OpenClaw (40.58% to 44.93%), and 5.80 pp under Qwen + OpenCode (14.49% to 20.29%).
- Under Qwen + OpenCode, reranking turns the first choice from a loss relative to No-Skill (14.49% vs 17.39%) into a gain (20.29% vs 17.39%) with candidate set, skill content, and execution records unchanged.

## 9. [[wiki/09-atomic-operation-support-analysis|Atomic Operation Support Analysis]]

**In one sentence:** Atomic-operation matching distinguishes candidates by usable support for required task operations — not just topical relevance — and reranking by that support raises first-choice pass rates by 4.35–5.80 percentage points.

- Atomic-operation matching scores directly usable support, support requiring additional substantive logic, absent support, and constraint conflicts against individual task requirements (per Section 3.5.2).
- On lab-unit-harmonization, MR1 is the original M2 (clinical-data-cleaner), while M1's conversion interface requires known source and target units.
- M2 provides unit-standardization guidance, a drop strategy for incomplete rows, outlier detection using clinical thresholds, and reference-range checks beyond known-unit conversion.
- Although both candidates concern medical unit processing, they differ in operations supported and steps left for the agent to supply.
- In one successful GPT + Codex run with M2, the agent reads the Skill's threshold reference file, removes incomplete rows, converts numeric formats, processes units per feature, and checks output formats, missing values, and numeric ranges.
- Skill utility depends not only on relevance to the task but also on usable support for its required operations.
- Finding 2b: within the same candidate sets, atomic-operation reranking raises first-choice pass rates by 4.35–5.80 percentage points over relevance ranking.
- Content and execution analysis yields 17 authoring practices in 5 stages (Table 6) covering conditions of use, execution procedures, and required outcomes.

## 10. [[wiki/10-authoring-practices-for-utility|Finding 2c: Skill Authoring for Utility]]

**In one sentence:** Authoring skills for utility means linking executable procedures to recovery and checks on the final deliverable — rechecking results after changes and preserving justified acceptance criteria during repair — while organizing the same skills around stage objectives or artifact dependencies further increases pass rates, especially via intermediate artifacts that support transfer and correction.

- Finding 2c links executable procedures to recovery and checks on the final deliverable, emphasizing rechecking results after changes and preserving justified acceptance criteria during repair.
- Sequence, Stage Plan, and Dependency DAG all achieve higher overall pass rates than Flat in all three configurations, while Stage Plan and DAG also outperform Sequence using the same Skills and supporting resources.
- DAG improves over Flat by 6.50, 11.38, and 6.50 percentage points under GPT + Codex, DeepSeek + OpenClaw, and Qwen + OpenCode respectively, achieving the highest or tied-highest overall pass rate.
- DAG's additional gains over Stage Plan occur mainly among tasks supplied with five or six Skills: +12.12, +3.03, and +9.09 percentage points across the three configurations, versus identical rates in the four-Skill group and identical (GPT, Qwen) or +1.67 pp for DeepSeek in the three-Skill group.
- In the 11-task five-or-six-Skill group, Stage Plan improves over Flat by 15.15–18.18 percentage points and DAG by 21.21–27.27 points, both exceeding their gains in the combined three- and four-Skill group.
- Intermediate artifacts specified in organization instructions serve both to connect operations and to support checks and revisions, enabling cross-Skill result transfer and correction before delivery.
- In jpg-ocr-stat, GPT + Codex passes 0/3 runs under Flat, Sequence, and Stage Plan but 3/3 under DAG, where the agent inspects extracted fields, reads saved OCR text, reruns extraction, updates the field file, and rebuilds the workbook.
- The study grounds 17 authoring practices in observed content and execution differences by comparing relevant published alternatives on the same tasks, retaining original instructions and resources, and jointly examining Skill content, execution traces, and final artifacts with LLM-assisted analysis and author review.

## 11. [[wiki/11-validation-tasks-and-configurations|Validation Tasks and Configurations]]

**In one sentence:** Reported skill gains can only be judged and reused if tasks and configurations used for validation are documented, harnesses support assessment and multi-skill coordination, and validity is scoped to the studied 87 tasks, eight domains, three models, and three harnesses.

- Validation reporting should state tasks and configurations used so users can judge whether reported gains apply to their setting and decide what to retest before deployment.
- Harness support should connect candidate assessment, execution, and multi-skill coordination, including identifying unsupported operations, checking prerequisites, and tracking which guidance agents use.
- Organization tooling should derive stage objectives and artifact dependencies, retain intermediate results, and flag downstream operations or checks affected by changes.
- Tools must represent both results passed between Skills and conditions for checking them, because when an upstream artifact changes its consumers may need to rerun and earlier checks may become invalid.
- Authoring practices provide concrete variables for controlled experiments on individual content changes and their interactions, combining pass rates with evidence of guidance use.
- Further evaluation should test transfer across tasks, configurations, and Skill combinations, including selection and interference in larger libraries, and assess execution time, token use, and maintenance effort against gains.
- The study scope is 87 tasks across eight domains, three models, and three harnesses with candidates from snapshots of two public platforms, with RQ2 using 23 tasks and RQ3 using 41 tasks under the selected configuration for each model.

## 12. [[wiki/12-conclusions-and-validity|Conclusions and Validity]]

**In one sentence:** The study concludes that Skill utility varies by model–harness configuration and can be improved by operation-support reranking and objective/dependency-based organization, subject to validity limits from only three repetitions per condition, same-task-set reranking, and small uneven RQ3 groups.

- Each condition is repeated three times, with outcomes averaged within each task and then averaged equally across tasks to reduce the influence of individual runs.
- With only three repetitions per task and condition, task-level pass rates have limited resolution and remain sensitive to execution randomness [59].
- RQ2 isolates selection-order effects by comparing gains before and after reranking on the same candidate set and existing execution records.
- The reranking method was motivated by observations on the current task set, so stability of its gains requires evaluation on independent tasks.
- RQ3 group differences may reflect task composition because the five- and six-Skill groups contain only six and five tasks, respectively.
- On 87 SkillsBench tasks, the same Skills vary in utility across model–harness configurations, and relevance rankings do not fully reflect candidate utility.
- Reranking by task-operation support improves first-choice pass rates across the three evaluated configurations, and with the Skill set unchanged, schemes specifying stage objectives or artifact dependencies achieve higher overall pass rates than specifying order alone.

## 13. [[wiki/13-references|References (Tail: [34]–[59])]]

**In one sentence:** This chunk is the paper's reference-list tail, entries [34] through [59], covering agent memory, skill retrieval/routing, skill optimization, models, and evaluation methods.

- Entry [34] cites Zora Zhiruo Wang, Jiayuan Mao, Daniel Fried, and Graham Neubig (2025), "Agent Workflow Memory," in the Forty-second International Conference on Machine Learning.
- Entries [35]–[36] cite tool-retrieval work: Shi et al. (2025) on benchmarking tool retrieval for LLMs and Lu et al. (2026) on document expansion boosting tool retrieval.
- Entries [37]–[42] cite skill-retrieval and organization work: SkillRet (2026), SkillRouter (2026), SKCC (2026), Group of Skills (2026), Graph-of-Skills (2026), and SkillDAG.
- Entries [43]–[45] cite skill quality and efficiency work: Wang et al. (2026) on measuring and repairing agent knowledge, Gao et al. (2026) on SkillReducer for token efficiency, and Gong et al. (2026) on SkillMoo multi-objective optimization for software engineering.
- Entry [46] cites the SkillsBench Contributors (2026) SkillsBench Task Directory, accessed 2026-09-20.
- Entries [47]–[49] cite models used: OpenAI GPT-5.5 (accessed 2026-09-24), DeepSeek-V4-Flash Model Card (accessed 2026-09-24), and Qwen3.5-27B Model Card (accessed 2026-09-24).
- Entries [50]–[57] cite retrieval and evaluation methods: Robertson and Zaragoza (2009) BM25, Sun et al. (2023) on LLMs as re-ranking agents, Ahmed et al. (2025) and Wang et al. (2025) on LLM/human annotation and evaluation, and planning work by Sun et al. (2023), Wang et al. (2023), and Singh et al. (2023).

## The argument in five moves

1. Downstream utility is defined as pass-rate change versus No-Skill on the same tasks under the same model–harness configuration, and the same Skills are tested across nine configurations on 87 SkillsBench tasks to see whether gains transfer.
2. Utility does not transfer reliably: the same Skills help some configurations and hurt others on 36.78% of tasks, because recommended procedures can become an execution burden the configuration cannot execute or adapt.
3. Among relevant alternatives for the same task, topical relevance masks operation gaps — lower-ranked candidates beat the first choice in 23.19% of groups — so reranking the same candidates by atomic-operation support raises first-choice pass rates by 4.35–5.80 percentage points.
4. Content-to-outcome comparison grounds 17 authoring practices across Preparation, Adaptation, Implementation, Verification, and Correction that link executable procedures to recovery, preservation of justified acceptance criteria, and rechecking of final deliverables.
5. Holding the Skill set fixed, Stage Plan and Dependency DAG outperform use order alone across all three configurations, with DAG’s extra gains concentrated in five- or six-Skill tasks where intermediate artifacts support transfer, source checking, and correction before delivery.
6. These claims are scoped by validity limits — three runs per condition, reranking tuned on the same task set, and small uneven RQ3 groups — so reported gains must be judged against documented tasks and configurations before reuse.
