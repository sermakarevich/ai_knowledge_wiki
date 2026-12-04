[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Skill Procedures and Operation Gaps
**In one sentence:** Identifying which guidance agents actually used requires execution traces and final artifacts because skills may supply procedures agents cannot execute or omit operations agents must supply, so the study compares alternative skills' executions with LLM-assisted operation analysis to link procedures, adaptation, and outcomes.
## Key points
- Execution traces and final artifacts are needed to identify the guidance used and execution problems when skills supply procedures or omit operations agents must supply.
- The study combines real-world skill comparisons with LLM-assisted analysis, filtering marketplace skills to retain 37,596 skills and using 87 SkillsBench tasks with 232 supplied skills across three LLMs and three agent harnesses.
- Same skills yield gains under some model–harness configurations and losses under others on 36.78% of tasks, where recommended procedures can become an execution burden when agents struggle to implement or adapt them (Finding 1).
- Task relevance can mask gaps in operations a skill supports (Finding 2a): lower-ranked candidates outperform the first choice in 23.19% of task–configuration groups.
- Assessing operation support improves selection: reranking the same candidates raises first-choice pass rates by 4.35–5.80 percentage points across three configurations (Finding 2b).
- Skill authoring for utility links executable procedures to recovery and checks on the final artifact, summarized as 17 authoring practices including preserving justified acceptance criteria and specifying which changes require rechecking (Finding 2c).
- For multi-skill organization, Stage Plan and Dependency DAG yield greater downstream utility than Sequence across all three configurations, with DAG's additional gains over Stage Plan concentrated in tasks with five or six skills at 3.03–12.12 percentage points (Finding 3).
---
## Why traces and artifacts are needed
**Covers:** opening fragment — procedures, missing operations, guidance used and execution problems

> "procedures, or supply missing operations, so execution traces and fi-nal artifacts are needed to identify the guidance used and execution problems."

## Empirical study design
**Covers:** study approach, corpus, task/skill operations and review method

The study conducts "an empirical study combining real-world Skill comparisons with LLM-assisted analysis."

- Collects skills from claude-plugins.dev [17] and ClawHub [18] and filters for "content completeness, adoption, language, and duplication, retaining 37,596 Skills [3]."
- Retrieves "relevant alternatives for tasks supplied with a single Skill" and compares "their execution using each candidate's original instructions and resources."
- Uses "an LLM to extract and compare task and Skill operations and identify patterns in Skill content, execution trajectories, and final artifacts [2, 13, 16]."
- "Two authors review these patterns against the source evidence, examine alternative explanations, and derive authoring practices from the comparisons [19, 20]."
- Uses "87 SkillsBench tasks and their 232 supplied Skills, with three LLMs and three agent harnesses."

## Research questions
**Covers:** RQ1–RQ3 definitions and RQ2/RQ3 task subsets

| RQ | Question | Design in chunk |
|---|---|---|
| RQ1 | How does the downstream utility of the same Skills vary across model–harness configurations? | Cross three models with three harnesses; compare execution with and without benchmark-supplied Skills in all nine configurations, at both overall and task level; use results to select one configuration per model for RQ2 and RQ3. |
| RQ2 | How does downstream utility differ among Skills targeting the same task capability? | Compare benchmark-supplied Skill with top five relevance-ranked marketplace candidates on 23 single-Skill tasks; decompose task requirements and Skill procedures into atomic operations — "basic actions on concrete objects with identifiable outcomes" — and rerank by operation support; compare candidate content, trajectories, and deliverables within candidate groups. |
| RQ3 | How do Skill organization strategies affect downstream utility in multi-Skill tasks? | On 41 tasks supplied with at least three Skills, keep Skill set and resources fixed and compare Flat (no organization instructions) with Sequence (use order), Stage Plan (stage objectives), and Dependency DAG (artifact dependencies); examine how intermediate results are passed, checked, and revised. |

RQ1 rationale: "Aggregate gains do not show whether a Skill's benefit transfers across configurations." RQ2 rationale: "Relevance-based retrieval supplies candidates, but whether relevance predicts utility is untested." RQ3 rationale: "To isolate the effect of organization."

## Actionable findings preview
**Covers:** Findings 1, 2a/2b/2c, and 3 as stated in this chunk

- Finding 1: "Skills help when their procedures match what the target model–harness configuration can execute and adapt." Same skills yield "gains under some configurations and losses under others on 36.78% of tasks." "Trajectories show that recommended procedures can become an execution burden when agents struggle to implement or adapt them."
- Finding 2a: "task relevance can mask gaps in the operations a Skill supports." "Lower-ranked candidates outperform the first choice in 23.19% of task–configuration groups."
- Finding 2b: "support improves selection among relevant candidates." "Reranking the same candidates raises first-choice pass rates by 4.35–5.80 percentage points across three configurations."
- Finding 2c: "Skill authoring for utility links executable procedures to recovery and checks on the final artifact." Includes "preserving justified acceptance criteria when changing methods and specifying which changes require rechecking final artifacts."
- Finding 3: "Stage Plan and Dependency DAG yield greater downstream utility than Sequence across all three configurations." "DAG's additional gains over Stage Plan concentrate in tasks supplied with five or six Skills, reaching 3.03–12.12 percentage points." "Trajectories show that intermediate artifacts support source checking and propagation of corrections."

The chunk states 17 authoring practices are summarized "From content and execution comparisons."

## Main contributions
**Covers:** three contribution bullets

- "We address the gap between Skill content analysis and downstream performance evaluation by jointly examining published Skills, execution traces, and final artifacts. This analysis distinguishes supplied support from agents' actual use and relates these differences to task outcomes."
- "We systematically analyze how downstream utility varies across model–harness configurations, relevant Skill alternatives, and organizations of the same Skill set. Within-task comparisons reveal the limits of relevance-based selection and quantify the benefits of operation-support reranking and organization through stage objectives and artifact dependencies."
- "We derive a five-stage framework of 17 authoring practices grounded in the content and execution of real-world Skills, addressing the need for utility-informed authoring guidance."

## Background start
**Covers:** Section 2 / 2.1 opening — LLM Agents and Agent Skills

> "Agent Skills are read and used by LLM agents during task execution. Their utility depends on how models interpret the instructions and on the tools and control mechanisms provided by the execution framework."

Models "such as GPT, DeepSeek, and Qwen generate action decisions from task instructions and environmental feedback [21, 22], following the interleaving of reasoning and" [chunk truncated].

**Covers:** chunk 02-procedures-or-supply-missing-operations-so (pp. 1–2 in chunk order, through Section 2.1 opening)
