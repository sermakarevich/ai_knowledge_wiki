[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Framework Comparison Tables, Time Cost, Metrics, and Workflow Examples
**In one sentence:** With GPT-3.5-Turbo Flow leads on Website Design (overall 80) and LaTeX Beamer (overall 67), runs faster than MetaGPT/CAMEL/AutoGen on most tasks while updates add overhead, and justifies custom parallelism/dependency metrics plus parallel workflow examples and AOV update pseudocode.
## Key points
- On Website Design with GPT-3.5-Turbo (Table 7), Flow scores 100% Compilable, 100% Basic Information, 40% Sections, 80 Overall versus MetaGPT 80/60/60/67, CAMEL 40/40/20/33, and AutoGen 20/0/0/7.
- On LaTeX Beamer Writing with GPT-3.5-Turbo (Table 8), Flow scores 100% Compilable, 100% Completeness, 0% Page Limit, 67 Overall versus CAMEL 80/80/0/53 and AutoGen and MetaGPT each 13 Overall.
- The chunk concludes Flow shows "significant advantages in task quality" and "consistently maintains a high standard of performance" even with the "less powerful LLM like GPT-3.5-Turbo".
- Time-cost comparison (Table 9, 5 runs averaged) shows Flow (w/o update) is fastest in all 6 model×task cells, e.g. GPT-3.5-Turbo Website 23.46 ± 10.84 vs MetaGPT 85.14 ± 18.52, and GPT-4o-mini Gobang 60.45 ± 14.78 vs AutoGen 148.72 ± 25.34.
- Adding Flow updates increases time in every cell (e.g. GPT-3.5-Turbo Gobang 26.12 ± 11.35 to 33.57 ± 12.46; GPT-4o-mini Beamer 53.19 ± 17.65 to 83.34 ± 15.89), described as "trade-off between adaptability and efficiency".
- Standard speedup, Amdahl's Law, Gustafson's Law, and cyclomatic complexity are rejected as inapplicable because workflow times on single vs multiple processors are not obtainable, tasks are hybrid serial/parallel so serial fraction fs cannot be defined, and CC misses dependency concentration/dispersion.
- Proposed replacements are a parallelism metric based on concurrent-execution potential without timing or serial/parallel assumptions, and a dependency metric based on standard deviation of the task-graph degree distribution to expose bottlenecks.
- Example workflows parallelize Beamer subtasks (motivation, problem, intuitive solution, equations), Gobang UI plus game logic with rules-before-code ordering, and website pages plus CSS, implemented via the UpdateGraph/Flow pseudocode selecting maximal parallelism Pavg and minimal dependency complexity Cdependency.
---
## Table 7: Website Design with GPT-3.5-Turbo
**Covers:** Table 7 (p. 23)

| Model | Compilable | Basic Information | Sections | Overall Score |
|---|---|---|---|---|
| AutoGen [26] | 20 | 0 | 0 | 7 |
| MetaGPT [8] | 80 | 60 | 60 | 67 |
| CAMEL [10] | 40 | 40 | 20 | 33 |
| Flow (Ours) | 100 | 100 | 40 | 80 |

All values are Success Rate (%).

## Table 8: LaTeX Beamer Writing with GPT-3.5-Turbo
**Covers:** Table 8 (p. 23)

| Model | Compilable | Completeness | Page Limit | Overall Score |
|---|---|---|---|---|
| AutoGen [26] | 40 | 0 | 0 | 13 |
| MetaGPT [8] | 20 | 20 | 0 | 13 |
| CAMEL [10] | 80 | 80 | 0 | 53 |
| Flow (Ours) | 100 | 100 | 0 | 67 |

All values are Success Rate (%). Verbatim finding:

> "Based on this table, we can observe that when using models with relatively low performance, our framework demonstrates significant advantages in task quality. Overall, even when using less powerful LLM like GPT-3.5-Turbo, our framework consistently maintains a high standard of performance."

## B.6 Time Cost of Different Baselines (Table 9)
**Covers:** Section B.6, Table 9 (pp. 23–24)

Method: "Using the same model to perform the same tasks, we recorded the execution times", with "Each task was executed five times, and the average execution time was calculated."

| Task | Flow (w/o update) | Flow (w/ update) | MetaGPT | CAMEL | AutoGen |
|---|---|---|---|---|---|
| GPT-3.5-Turbo Gobang Game | 26.12 ± 11.35 | 33.57 ± 12.46 | 34.00 ± 15.12 | 121.52 ± 20.87 | 31.00 ± 14.67 |
| GPT-3.5-Turbo Website | 23.46 ± 10.84 | 34.23 ± 13.12 | 85.14 ± 18.52 | 41.96 ± 12.89 | 44.00 ± 15.34 |
| GPT-3.5-Turbo Latex Beamer | 18.34 ± 9.73 | 24.12 ± 10.89 | 29.92 ± 14.87 | 166.00 ± 22.64 | 31.00 ± 16.78 |
| GPT-4o-mini Gobang Game | 60.45 ± 14.78 | 72.34 ± 13.45 | 99.45 ± 16.92 | 110.94 ± 19.67 | 148.72 ± 25.34 |
| GPT-4o-mini Website | 51.98 ± 20.19 | 52.14 ± 14.89 | 127.49 ± 17.52 | 74.53 ± 18.34 | 86.78 ± 21.23 |
| GPT-4o-mini Latex Beamer | 53.19 ± 17.65 | 83.34 ± 15.89 | 66.72 ± 19.45 | 106.34 ± 20.78 | 95.21 ± 22.56 |

Table caption in source: "Comparison of task performance across different framework, including standard deviations. The standard deviations reflect realistic variability with increased variance across tasks and framework." Verbatim conclusion:

> "The results demonstrate that incorporating the Flow mechanism significantly enhances efficiency compared to other methods, as seen in reduced execution times in both models. However, the introduction of updates incurs additional computational overhead, resulting in a noticeable increase in execution time, highlighting the trade-off between adaptability and efficiency. Nonetheless, Flow maintains faster execution times compared to several other frameworks."

## C Custom Metrics for Parallelism and Dependency
**Covers:** Sections C–C.3 (pp. 24–25)

- C.1 Parallelism metrics rejected: Speedup `S = T1/Tp` "requires actual execution on both single and multiple processors" which "are not readily obtainable because our focus is on task-solving workflows rather than on processing workloads that can be easily benchmarked in this way."
- Amdahl's Law and Gustafson's Law rejected: both "require knowledge of fs, the proportion of the task that is inherently serial, and p, the number of processors", but "task graphs have complex dependency structures, where tasks cannot be neatly categorized as strictly 'serial' or 'parallel'" since a task may wait on upstream dependencies yet run concurrently with unrelated tasks.
- C.2 Dependency metric rejected: Cyclomatic Complexity `CC = E − N + p` "focuses on the control flow within code and overlooks the distribution of dependency relationships among tasks in a workflow graph" and "does not capture the 'dependency concentration' or 'dispersion'."
- C.3 Proposed metrics: "1). Parallelism Metric: This metric does not rely on execution time measurements or require assumptions about tasks being strictly serial or parallel. It directly reflects the workflow's potential for concurrent task execution"; "2). Dependency Metric: We focus on the 'dependency concentration' or 'dependency dispersion' by analyzing the standard deviation of the degree distribution in the task graph."

## D Examples of Flow's Workflow
**Covers:** Section D, Figures 6–10 (pp. 25–28)

- LaTeX Beamer (Fig. 6): "Flow concurrently generates the four required components for each algorithm: motivation, problem, intuitive solution, and mathematical equations" via nodes [Gather motivational content], [Describe the problem], [Outline structure], [Provide intuitive solutions], [Develop detailed mathematical equations], [Compile content to LaTex], [Review and proofread].
- Gobang game (Fig. 7): "Flow recognizes that the UI and main game logic can be separated and executed in parallel", with nodes [Define interface], [Build UI], [Define rules], [Develop code for logic], [Develop naive AI], [Combine UI & logic & AI], [Test]; "the game rules must be defined first before the corresponding code can be deployed."
- Website design (Fig. 8): "Flow treats different parts of the HTML as individual subtasks", with [Define the website structure], [Develop CSS], [Integrate html css] plus parallel [Create homepage], [Create about page], [Create Schedule page], [Create Location page], [Create Registration page], [Create Speaker page], [Create Contact page]; "if an issue arises in one part of the HTML, it will not impact the performance of other sections."
- Also present: "Figure 9: A workflow of Website Design in VSCode" and "Figure 10: Different multi-agent frameworks' LaTeX Beamer" (titles only in chunk).

## D.2 Pseudocode for Updating AOV
**Covers:** Section D.2, Algorithms 1–2 (p. 29)

Algorithm 1 Helper Function for Updating Graph — `Function UpdateGraph(G̃, P, Pinit)`:
1. `{G̃1, G̃2, ..., G̃K} ← f(G̃, P, Pinit)` — "Generate updated candidate workflows using LLM"
2. `Pmax ← −∞ Cmin ← +∞ G̃optimal ← None` — "Initialize selection variables"
3. For each candidate `G̃k`: "Compute Parallelism Pk ← Pavg(G̃k)" and "Compute Dependency Complexity Ck ← Cdependency(G̃k)"; "if Pk > Pmax or (Pk == Pmax and Ck < Cmin) then Pmax ← Pk Cmin ← Ck G̃optimal ← G̃k"; return `G̃optimal`.

Algorithm 2 Flow — Data: "Task Requirements P, Initialization Prompt Pinit, Update Prompt Pupdate"; Result: "Optimized Multi-Agent Workflow":
- Step 1: "Implement a Workflow using a dictionary structure" with `G̃[v] = {status, data, num_parents_not_completed, child, agent}`.
- Step 2: "Generate an Initial Workflow": `G̃ ← UpdateGraph({}, Pinit, P)`.
- Step 3: "Workflow Refinement and Dynamic Updating": while incomplete, if update required then `G̃ ← UpdateGraph(G̃, Pupdate, P)`, "Perform Topological Sort on G̃ to obtain updated execution order σ" and "Assign agents Aj to their respective sub-tasks Tj ⊆ V"; execute available subtasks in parallel when `num_parents_not_completed == 0`, assigning an available agent or cloning `a'j`, executing concurrently, setting status to completed, storing output in `G̃[vi].data`, and decrementing `G̃[c].num_parents_not_completed` for each child `c`.

**Covers:** Tables 7–9 and Sections B.6–D.2 (pp. 23–29 of chunk 07-table-7-comparison-of-llm-based-multi-agent)
