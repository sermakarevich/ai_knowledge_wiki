[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Corpus and Benchmark Skills: Controlled Execution and Utility Design
**In one sentence:** The chunk defines Benchmark Skills and the controlled experiment design — task subsets (87/23/41), nine model–harness configurations with Skill vs No-Skill conditions run three times, pass-rate utility equations, and the RQ1/RQ2 comparison and marketplace-candidate retrieval procedure.
## Key points
- Benchmark Skills are the benchmark-supplied Skills and resources provided identically across configurations in the Benchmark-Skill condition, contrasted with a No-Skill condition that provides neither Skills nor a consult-and-use request.
- Task subsets are fixed per research question: all 87 tasks for RQ1 (same Skills across model–harness configurations), 23 single-Skill tasks for RQ2 (alternative Skills for the same task), and 41 tasks with at least three Skills for RQ3 (ordering, stage grouping, and dependencies).
- Execution crosses three LLMs — GPT-5.5 (proprietary coding/tool-use), DeepSeek-V4-Flash (open-weight MoE, 284B total / 13B activated), Qwen3.5-27B (open-weight 27B dense) — with three harnesses: Codex and OpenCode (coding-oriented) and OpenClaw (general-purpose tool use/automation), each retaining native interfaces, tools, and execution-control mechanisms.
- Each task is run three times per condition per configuration in a fresh environment, with the task instruction explicitly asking agents to consult and use Skills only in Skill conditions.
- Downstream utility is the pass-rate change relative to No-Skill: `Pc(x;T) = (1/|T|) Σ pt,c,x` (Eq. 1, within-task average of three runs then equal average across tasks) and `Δc(x;T) = Pc(x;T) − Pc(No-Skill;T)` (Eq. 2), where the sign indicates gain or loss and the original task verifier judges success from final state.
- RQ1 evaluates all nine configurations on 87 tasks, comparing gains across harnesses for the same model, across models under the same harness, and model pass-rate gaps within each harness, plus a four-group task-level split (gains without losses; losses without gains; both; no changes) with trajectory comparison for the both-gains-and-losses group.
- RQ2/RQ3 reuse only three configurations — the per-model harness with the highest Benchmark-Skill pass rate in RQ1 — retaining all three models while limiting scale, and RQ2 compares seven conditions per task (Benchmark-Skill + five marketplace candidates M1–M5 + No-Skill) under those three configurations.
- Marketplace alternatives are selected by retrieve-then-rerank with the original task instruction as query: exclude records sharing the normalized body or source URL of the benchmark-supplied Skill, retrieve 200 candidates with BM25, keep the top 50 by text-embedding-3-large cosine similarity on name+description, then rank bodies with Claude-opus-4.6 to obtain top-five M1–M5 in relevance order (per-task ranks, not a shared Skill).
---
## Task subsets and Benchmark-Skill conditions
**Covers:** RQ task split + condition definition (chunk lines 3–10)

| RQ | Task subset | Comparison objective |
|---|---|---|
| RQ1 | all 87 tasks | utility of the same Skills across model–harness configurations |
| RQ2 | 23 tasks supplied with a single Skill | how alternative Skills support the same task |
| RQ3 | 41 tasks supplied with at least three Skills | how ordering, stage grouping, and dependencies for the same Skill set affect downstream utility |

> "Skills, which we refer to as Benchmark Skills."
> "for a given task, the Benchmark-Skill condition provides the same benchmark-supplied Skills and resources across configurations."

## Controlled execution
**Covers:** Section 3.2 (chunk lines 12–28)

LLMs and harnesses:

| Component | Instances |
|---|---|
| LLMs | GPT-5.5 (proprietary, coding and tool-based tasks); DeepSeek-V4-Flash (open-weight MoE, 284B total and 13B activated parameters); Qwen3.5-27B (open-weight 27B dense) |
| Harnesses | Codex and OpenCode (coding-oriented execution); OpenClaw (general-purpose tool use and automation) |

> "Each harness retains its native interfaces and tools, as well as the mechanisms it uses to control task execution."

Task execution rules:
- Skill conditions provide the corresponding Skills, and "the task instruction explicitly asks agents to consult and use them."
- "The No-Skill condition provides neither Skills nor the corresponding consultation and use request."
- "We run each task under each condition three times per configuration, using a fresh environment for every run."

## Utility evidence
**Covers:** Section 3.3 (chunk lines 30–58)

Utility measurement:
- "After each execution, the task's original verifier assesses the final state: runs that pass verification are recorded as successful, and all others as unsuccessful."
- "We measure task performance by pass rate and downstream utility by the pass-rate change relative to No-Skill."
- "As in SkillsBench, repeated outcomes are first averaged within each task and then averaged equally across tasks."
- Eq. 1: `Pc(x;T) = (1/|T|) Σ_{t∈T} pt,c,x`, where `pt,c,x` is "the fraction of three runs that pass for task t under configuration c and condition x."
- Eq. 2: `Δc(x;T) = Pc(x;T) − Pc(No-Skill;T)` on "the same task set and model–harness configuration."
- "The sign of Δc(x;T) indicates a pass-rate gain or loss relative to No-Skill."

Execution evidence:
> "Building on outcome evaluation, we examine execution trajectories and final artifacts to compare Skill use in actual operations and relate it to task outcomes across conditions."

## RQ1: Skill utility across model–harness configurations
**Covers:** Section 3.4 (chunk lines 60–23)

- "we cross three LLMs with three agent harnesses and evaluate all nine configurations on the 87 tasks."
- "Each configuration includes Benchmark-Skill and No-Skill conditions."
- "Execution follows Section 3.2, with evaluation defined in Section 3.3."
- "For each configuration, we compute overall pass rates under both conditions and the gain from Benchmark-Skill relative to No-Skill."
- Comparisons: "gains across harnesses for the same model and across models under the same harness," and "model pass-rate gaps under the two conditions within each harness."
- Task level: "we distinguish four groups based on gains and losses across the nine configurations, comprising gains without losses, losses without gains, both gains and losses, and no changes."
- "For tasks showing both gains and losses, we compare case trajectories across configurations to examine Skill resource use and the handling of task constraints."
- Scale reduction for RQ2/RQ3: "we select the harness with the highest Benchmark-Skill pass rate for each model, yielding three configurations," which "retains all three models while limiting the experiment scale."

## RQ2: Utility differences among Skills targeting the same capability
**Covers:** Section 3.5 (chunk lines 26–34)

- "RQ2 uses 23 tasks, each supplied with one Benchmark Skill, so that alternative Skills for the same task can be compared and their differences examined through content and execution evidence."
- Rationale: "This focuses the comparison on individual Skill support and reduces variation from multi-Skill coordination."
- "Under the three configurations selected in RQ1, we compare candidate utility, examine operation information for selection, and trace content use during execution."

## Alternative Skill selection (retrieve-then-rerank)
**Covers:** Section 3.5.1 (chunk lines 36–65)

| Stage | Detail from chunk |
|---|---|
| Corpus | marketplace corpus in Section 3.1; query is "the original task instruction" |
| Exclusion | "exclude records sharing the normalized body or source URL of the task's benchmark-supplied Skill" |
| Retrieve 200 | "retrieve 200 candidates with BM25" |
| Rerank to 50 | "encode the task instruction and each candidate's name and description using text-embedding-3-large and retain the 50 candidates with the highest cosine similarity" |
| LLM rank to 5 | "use Claude-opus-4.6 to rank these 50 candidates using the task instruction and their names, descriptions, and bodies"; "call the top five Skills marketplace candidates and denote them M1–M5 in relevance order" |
| Rank scope | "Each rank refers to a candidate for that task, rather than a single Skill shared across all tasks in the benchmark" |
| Body role | "Beyond names and descriptions, the SKILL.md body provides specific procedures and applicability conditions" |

Per-task conditions and scoring:
- "Each task has seven conditions comprising Benchmark-Skill, five marketplace candidates, and No-Skill."
- "Under the three configurations selected in RQ1, each candidate condition provides one Skill with its original content and supporting resources."
- "Execution and evaluation follow Sections 3.2 and 3.3, respectively."
- "We compute each condition's overall pass rate and each Skill condition's downstream utility relative to No-Skill."

**Covers:** Sections 3.2–3.5.1; plan Covers = corpus construction and benchmark-supplied skills
