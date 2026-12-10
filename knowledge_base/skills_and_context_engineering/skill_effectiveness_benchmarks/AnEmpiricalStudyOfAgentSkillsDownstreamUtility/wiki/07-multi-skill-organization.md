> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# RQ3: Effects of Multi-Skill Organization
**In one sentence:** RQ3 compares the same complete skill set under Flat, Sequence, Stage Plan, and Dependency DAG organization on 41 tasks with at least three Benchmark Skills, while the chunk's included RQ1 results show Benchmark Skills improve pass rates in all nine configurations but gains and even sign depend on model–harness fit and can become an execution burden.
## Key points
- RQ3 uses 41 tasks supplied with at least three Benchmark Skills under the three configurations selected in RQ1, retaining the complete skill set, original content, and resources with only organizing instructions added.
- Four organization conditions are compared: Flat with only a general instruction to consult skills, Sequence specifying use order, Stage Plan dividing execution into ordered stages with intermediate objectives, and Dependency DAG with per-use nodes, prerequisite dependencies, and passed artifacts.
- Organization instructions were manually constructed using only SkillsBench task descriptions and corresponding Skills, checked by another author for support in source materials, distinguishing explicitly specified relationships from author choices.
- Organization gains are measured by mean task-level pass-rate difference from Flat, grouped by number of supplied Skills, with trajectory checks for whether orders were followed, stage objectives met, and artifacts read, used, or revisited.
- Table 3 shows Benchmark Skills improve overall pass rate in all nine configurations with gains of 4.60–19.54 percentage points, from Qwen + Codex (2.30% to 6.90%) to GPT + OpenCode (24.14% to 43.68%, +19.54 pp).
- The same Skills widen the GPT–Qwen gap: under OpenCode the No-Skill gap of 10.73 pp widens to 19.16 pp with Skills, and the higher No-Skill model obtains larger gains by 3.45–8.43 pp under the same harness.
- 32 of 87 tasks (36.78%) show gains in one configuration and losses in another, so configuration changes not only gain size but whether skills help at all.
- The exam-block-sequencing case shows execution burden: DeepSeek + Codex passes all three No-Skill runs (e.g., simulated annealing and local search) but times out in all three Benchmark-Skill runs stuck debugging integer programming, while GPT switches to an allowed heuristic and retains a feasible solution.
---
## RQ3 design: same skills, different organization
**Covers:** Section 3.6 RQ3 setup and organization conditions

The experiments compare "the downstream utility of the same Skill set under different use orders, stage groupings, and artifact dependencies" using "41 tasks supplied with at least three Benchmark Skills under the three configurations selected in RQ1." All Skill conditions "retain the complete Skill set, original content, and resources, with instructions organizing their use."

- **Flat.** "Original Skills are provided with a general instruction to consult and use them, without task-specific organization instructions."
- **Sequence.** "The order in which Skills should be used is specified." Instructions "may specify subsets or repeated uses of Skills."
- **Stage Plan.** "Execution is divided into ordered stages, each identifying the Skills to use and specifying the intermediate objective they should achieve."
- **Dependency DAG.** "Each node represents one use of a Skill." "Prerequisite dependencies and artifacts passed between nodes are explicitly specified, with subsequent nodes instructed to execute only when the required artifacts are available."

## Construction and measurement
**Covers:** Section 3.6 instruction construction, evaluation, and analysis procedure

"The authors manually constructed the experimental organization instructions using only SkillsBench task descriptions and the corresponding Skills. Another author checked whether use orders, stage objectives, and artifact dependencies were supported by the source materials [19]. The review distinguished explicitly specified relationships from author choices and resolved disagreements through evidence review and discussion."

"Execution and evaluation follow Sections 3.2 and 3.3, respectively. We report each condition's overall pass rate and downstream utility relative to No-Skill, measuring organization gains by the mean task-level pass-rate difference from Flat. We also group tasks by the number of supplied Skills to compare pass rates and organization gains across groups."

For execution analysis, "we compared organization conditions for the same task and configuration, checking whether use orders were followed, stage objectives were met, and intermediate artifacts were read, used, or revisited by subsequent operations. Cases with pass-rate gains and losses informed design insights for cross-Skill coordination and their scope of applicability."

## RQ1 context included in chunk: skill utility across configurations
**Covers:** Section 4 / 4.1 Table 3, Figure 2, Finding 1 as present in chunk

Table 3: Pass rates and gains over No-Skill across model–harness configurations. Bold values indicate the highest Benchmark-Skill pass rate and gain within each model.

| Configuration | No-Skill (%) | Benchmark-Skill (%) | Gain (pp) |
|---|---|---|---|
| GPT + Codex | 42.15 | 54.02 | 11.88 |
| GPT + OpenClaw | 30.65 | 47.89 | 17.24 |
| GPT + OpenCode | 24.14 | 43.68 | 19.54 |
| DeepSeek + Codex | 34.10 | 44.44 | 10.34 |
| DeepSeek + OpenClaw | 35.63 | 50.19 | 14.56 |
| DeepSeek + OpenCode | 36.40 | 48.28 | 11.88 |
| Qwen + Codex | 2.30 | 6.90 | 4.60 |
| Qwen + OpenClaw | 3.45 | 17.24 | 13.79 |
| Qwen + OpenCode | 13.41 | 24.52 | 11.11 |

"As Table 3 shows, Benchmark Skills improve the overall pass rate in all nine configurations, with gains of 4.60–19.54 percentage points over No-Skill." "Under OpenCode, GPT and Qwen gain 19.54 and 11.11 percentage points, respectively, widening their pass-rate gap from 10.73 to 19.16 percentage points." "Under the same harness, GPT already has a higher No-Skill pass rate and obtains a Skill gain 3.45–8.43 percentage points larger than Qwen's."

"However, the same Skills can yield gains on a task in one configuration and losses in another. Figure 2 shows this pattern in 32 of the 87 tasks (36.78%), and the differences appear both across models under the same harness and across harnesses for the same model. What varies with the configuration is therefore not only the size of a Skill's gain but whether it helps at all."

Figure 2: "Task-level gains over No-Skill from the same Benchmark Skills across nine configurations. Rows and columns represent configurations and tasks, respectively. Tasks are grouped by gains and losses across configurations, with group sizes in parentheses." Groups: Gains & losses (32), Gains no losses (32), Losses only (8), Unchanged (15).

Execution-burden example: "exam-block-sequencing allows solvers, heuristics, or hybrid methods, while its supplied Skills prioritize integer programming." "DeepSeek + Codex passes all three No-Skill runs but times out in all three Benchmark-Skill runs. One successful No-Skill run uses simulated annealing and local search. In contrast, one Benchmark-Skill run omits count coefficients from the integer program's objective function, then repeatedly debugs the search process after correcting the formulation, eventually timing out." "GPT passes all three runs with the same Skills under the same harness. In one run, its solver process is also terminated, but it then switches to an allowed heuristic method, retains a feasible solution, and checks the final files before delivery." "This contrast suggests that when a configuration struggles to carry out Skill-recommended procedures, the guidance can add execution burden and reduce task performance below No-Skill."

Selection rule: "Following the selection rule in Section 3.4, RQ2 and RQ3 use the configuration with the highest Benchmark-Skill pass rate for each model, namely GPT + Codex (54.02%), DeepSeek + OpenClaw (50.19%), and Qwen + OpenCode (24.52%)."

Verbatim Finding 1 as present in chunk:

> "Finding 1: Skill utility depends on the fit between supplied procedures and the target model–harness configuration's ability to execute and adapt them. Recommended procedures can become an execution burden, even on tasks the configuration can solve without Skills."

**Covers:** RQ3: effects of multi-skill organization strategies
