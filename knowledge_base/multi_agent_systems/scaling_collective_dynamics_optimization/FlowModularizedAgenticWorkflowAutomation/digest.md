> [[index|Wiki]] | [[summary|Summary]]
# Flow: Modularized Agentic Workflow Automation — Digest

## 1. [[wiki/01-flow-overview-and-introduction|Flow: Overview and Introduction]]
**In one sentence:** Flow defines multi-agent workflows as activity-on-vertex (AOV) graphs and improves efficiency and error tolerance through modular design (high parallelism, low dependency complexity) plus continuous dynamic refinement based on historical performance and previous AOVs.
## Key points
- Workflows are defined as an activity-on-vertex (AOV) graph — a directed acyclic graph (DAG) where each subtask is a node with status and logs and directed edges capture dependencies.
- Initial workflow selection generates multiple candidate AOV graphs and selects the one with the highest parallelism and lowest dependency complexity.
- During execution the framework continuously checks and refines the workflow, updating subtask allocations and agent roles based on ongoing performance data and the current workflow, especially when a subtask fails.
- Updates are localized because high modularity means minimal dependency complexity, so updating one subtask/module does not necessarily affect others.
- Dynamic updates reuse the initial-selection rule: generate multiple AOV graphs and select the one with highest parallelism and lowest dependency complexity.
- Modularity is defined as decomposing a complex task into smaller, interchangeable subtask modules that can execute concurrently without bottlenecks, improving efficiency and ease of dynamic updating.
- Baselines compared are MetaGPT (SOPs with predefined sequential roles: product manager, project manager, engineer), CAMEL (two pre-defined agents interacting sequentially), and AutoGen (auto-created agent list executed sequentially); Flow instead executes subtasks in parallel.

## 2. [[wiki/02-method-aov-graphs-and-modularity|Method: AOV Graphs and Modularity]]
**In one sentence:** Flow enhances LLM-powered multi-agent frameworks by formulating workflows as AOV graphs, selecting initial workflows for parallelism and low dependency complexity, and continuously refining the workflow during execution until task completion.
## Key points
- Flow first formulates an initial workflow for execution plan generation and agent allocation, then continuously refines and dynamically updates it during execution until the task is completed, using a dictionary-based structure for simplicity and flexibility.
- The workflow is defined as an AOV graph G = (V, E, A), where V are subtasks, E ⊆ V × V are directed precedence edges (e.g. eij = (vi, vj) means vi must complete before vj starts), and A are agents where each agent aj handles a subset Tj ⊆ V.
- Unlike AutoGen which generates subtasks to be executed sequentially, Flow generates complementary subtasks that can run in parallel, reducing overall process time and increasing efficiency.
- Theorem 3.1 states that with per-subtask fail probability pf (0 < pf < 1), if Workflow B adds at least one dependency DB(v*) = DA(v*) ∪ {b} and DA(v) ⊆ DB(v) for all other v, then E[SA] > E[SB], so additional dependencies reduce expected completed subtasks.
- Parallelism is measured as Pavg = (1/T) Σ St over t=1..T, where St is the set of subtasks executed in step t and T is the total number of steps (maximum depth of the DAG).
- Dependency complexity is measured as Cdependency = σdeg(vi) = sqrt((1/|V|) Σ (deg(vi) − d̄)²), where deg(vi) is the number of direct connections of subtask vi.
- Initial graphs are selected from K LLM candidates {G1, G2, ..., GK} = f(Pinit, P) by highest parallelism score, breaking ties with lowest dependency complexity, because LLM workflows may not prioritize efficiency and correctness cannot be verified early without supervised data.

## 3. [[wiki/03-implementation-and-dynamic-updating|Implementation and Dynamic Updating]]
**In one sentence:** Flow manages multi-agent workflows as a dictionary-based structure G̃ with per-subtask status and dependency counts that enables parallel execution and systematic post-completion verification and refinement.
## Key points
- Each subtask v is a key in G̃ with value `G̃[v] = {"subtask requirement", "status", "data", "num_parents_not_completed", "child", "agent"}`.
- Readiness is determined by `num_parents_not_completed`: subtasks with a count of zero are eligible to run concurrently.
- The dictionary structure converts directly to JSON and is described as easily readable and summarizable by LLM, giving simplicity and flexibility.
- Upon each subtask completion Flow performs a systematic review to determine if the workflow requires refinement and dependencies remain aligned with project goals.
- Flow double-checks completion both via agent-reported `status` and `num_parents_not_completed` counts and by asking if all requirements of the subtask are fulfilled, to prevent errors from inaccurate reporting or anomalies.
- Experiments compare Flow to AutoGen, Camel, and MetaGPT using GPT-4o-mini and GPT-3.5-Turbo agents on website design, LaTeX Beamer writing, and gobang game development.
- Averaged over three tasks, Flow reports 93% success rate and 3.54/4 human satisfaction versus AutoGen (66.7, 2.63), MetaGPT (71, 1.60), and CAMEL (48.67, 2.12).

## 4. [[wiki/04-experiments-website-design-workflow|Experiments: Website-Design Workflow and Dynamic Update]]
**In one sentence:** In website-design trials Flow achieved an 80% success rate with detailed interactive sections while baselines produced simplistic or incomplete sites, and dynamic workflow updating sharply raised error-handling success rates (87–93% vs 0–67% without updating).
## Key points
- Flow achieved an 80% success rate across five website-design trials, with one trial failing to generate an HTML website and the other four producing detailed, interactive sections.
- Flow's venue section included travel information and local transportation options, and its registration section was fully functional with a complete table, input boxes, and a submit button.
- MetaGPT created complete HTML and CSS meeting basic functionality but its outputs were overly simplistic, missing content and key sections like the required venue and map.
- CAMEL's outputs were executable in four out of five runs but lacked necessary elements, achieving only basic functions; it restricts communication to only two agents regardless of task complexity.
- One CAMEL result generated complete HTML code but omitted the CSS file, and in one (unnamed baseline) attempt each website section contained only one or two sentences without maps, tables, or interactive features.
- After the "Define the website structure" subtask completes, Flow restructures the workflow so CSS development proceeds from the generated HTML structures and elements (Fig. 3(a)).
- In the Gobang game example (Fig. 3(b)), Flow adds a bridging subtask to handle gaps and can add two new subtasks to replace bad ones, including additions such as "[UI module redesign]" and "[Reimplement AI]".
- With random masking of subtask outputs replaced by "none" over five trials, dynamic updating raised success rates to 87% (Website Design), 93% (Gobang Game Development), and 93% (LaTeX Beamer Writing), versus 46%, 0%, and 67% without updating.

## 5. [[wiki/05-references-fragment|References Fragment — Cited Multi-Agent Literature and Appendix Opening]]
**In one sentence:** This chunk preserves a references slice (entries [12]–[32] plus tail of a Bolaa entry) and the paper's appendix opening, including the full contents table and the start of the human-evaluation and experiment-setup sections.
## Key points
- The chunk is a references fragment spanning numbered entries [12] through [32], plus the trailing author line "Caiming Xiong, and Silvio Savarese" from a Bolaa (2023) entry.
- Cited works include Liu et al. (2024) on a dynamic LLM-powered agent network, Moder et al. (1983) on CPM/PERT project management, and OpenAI's GPT-4o mini (2024, accessed 2024-09-29).
- Cited works also include Prasad et al. ADAPT (2023), Qian et al. on scaling multi-agent collaboration (2024), Ramesh et al. zero-shot text-to-image (2021), and Shinn et al. Reflexion (NeurIPS 2023).
- Cited works also include Significant Gravitas AutoGPT (MIT License), Song et al. LLM-Planner (ICCV 2023, pp. 2986–2997), Sun et al. DetermLR (ACL 2024, pp. 9828–9862), and Taha Operations Research (Pearson, 2017).
- Cited works also include Wang et al. Voyager (2023), Wang et al. TDAG (2024), Wooldridge & Jennings pitfalls of agent-oriented development (AGENTS '98, pp. 385–391), and Wu et al. AutoGen (ICLR 2024 LLM Agents Workshop).
- Cited works also include Yao et al. ReAct (ICLR 2023), Ye et al. rational decision-making agent (2024), Zhang et al. AFlow (ICLR 2025), Zhou et al. LATS (ICML 2024, vol. 235, pp. 62138–62160), Zhou et al. Agents framework (2023), and Zhuge et al. language agents as optimizable graphs (2024).
- The appendix Contents table lists sections 1–6 plus appendices A–G with page numbers, and Section A states each framework output was ranked by 50 participants with 4 points for 1st place, 3 for 2nd, etc., averaged for the final result.

## 6. [[wiki/06-appendix-experiment-fragment|Appendix Experiment Setups: LaTeX Beamer, Gobang, Website, and LLM Variation]]
**In one sentence:** This appendix chunk specifies the task prompts, configurations, and 0/1-averaged evaluation metrics for LaTeX Beamer writing, Gobang game development, and ICLR2025 website design, plus two LLM-variation studies on workflow updates and performance.
## Key points
- LaTeX Beamer task is a 2-hour, ~30-page lecture-slides prompt covering reinforcement-learning algorithms with motivation, problem, intuitive solution, and detailed mathematical equations, tested in 5 configurations varying page count (30 vs 20) and required components (equations vs pseudocode vs motivation plus intuitive solution only).
- Beamer evaluation uses 3 binary metrics — Compilable (1 if LaTeX compiles to valid Beamer, else 0), Completeness (1 only if all required components present, else 0), and Page Limit (adherence to specified limits) — averaged and shown as percentage.
- Gobang task requires a game with naive AI and UI that ends on win or full board, indicates whose turn it is, announces the winner, and lets the user play black or white, developed via parallelism over game logic, AI move generation, and UI design, averaged over five trials.
- Gobang evaluation uses 3 binary metrics — Compilable (no terminating errors), Interactable (1 only if both user and AI movement work), and Game Rule (1 for correct termination on five aligned pieces) — averaged into a percentage.
- Website task requires an ICLR2025 site (April 27–May 1, 2025, San Francisco, California, United States, organized by the International Association for Learning Representations) with example HTML per section plus sample CSS, comprehensive schedule, and venue section with map, testing coordination over UI, functionality, and design guidelines.
- Website evaluation uses 3 binary metrics — Compilable (HTML renders, else 0), Basic Information (conference name, date, location, organizer all present, else 0), and Sections (required sections including schedule and venue present, else 0).
- LLM-variation studies run each task five times: the updates study compares GPT-3.5-Turbo vs GPT-4o-mini on Initial Tasks, Changed Tasks, and Changed Ratio (changed/init), while the performance study runs GPT-3.5-Turbo across frameworks where Flow reaches 87% overall on Gobang versus 40% AutoGen, 53% MetaGPT, and 67% CAMEL.

## 7. [[wiki/07-framework-comparison-table|Framework Comparison Tables, Time Cost, Metrics, and Workflow Examples]]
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

## 8. [[wiki/08-appendix-workflow-update-prompt|Prompt for Workflow Update (D.3) and Update Strategies]]
**In one sentence:** The chunk specifies the D.3 workflow-update prompt — evaluate only completed tasks, audit structure and `next`/`prev` links, allow modify/add/remove plus reorganization for parallelism with token-saving output rules — and pairs it with two update strategies (concurrent vs. batched), the multi-agent execution framework, limitations, and the start of the Theorem 3.1 proof.
## Key points
- The update prompt first evaluates only tasks with `"status": "completed"`, checking that each task's `"data"` is sufficient, detailed, and directly contributes to the `final_goal`.
- It then audits all tasks (`completed`, `pending`, `in-progress`) for completeness, missing critical tasks or dependencies, logical `"next"` and `"prev"` connections, and inefficiencies such as unnecessary dependencies, bottlenecks, or redundant steps.
- Allowed edits are Modify (clarify vague directives), Add (new tasks with clear detailed descriptions to fill gaps), Remove (redundant or obsolete tasks), plus reorganizing `"next"`/`"prev"` to enhance parallel execution and efficiency.
- Output rule saves tokens: return empty `json{}` when no changes are needed, otherwise return only the updated workflow structure (task parameters and connections) without `"data"` fields.
- Two update strategies are defined: Update Concurrently (trigger update immediately on subtask completion and merge, optimizing running time but risking unnecessary API calls) versus Update After Task Completion (wait for all running subtasks, then update and allocate, reducing API calls but increasing running time); the paper states all experiments use the second strategy to avoid waste of API usage.
- The multi-agent framework (E.1–E.3) uses LLM-generated initial workflows with dependencies for parallel execution, automatic flexible role generation with one agent per subtask matched by expertise, monitoring plus dynamic restructuring on failure (remove/modify, reassign, add alternatives, bypass), and dependency minimization via standard deviation of the task-graph degree distribution.
- Limitations (F) state that even selecting the highest-modularity candidate is still not most efficient, a specially trained workflow model maximizing completion speed, resource utilization, and disruption minimization could help, and the updater's need for global information breaks down with long context, addressable by a `rig` or hierarchical approach.

## 9. [[wiki/09-appendix-workflow-proof-fragment|Appendix Proof Fragment: Workflow A vs B Success Expectations]]
**In one sentence:** Adding one extra dependency d to subtask v* in Workflow B multiplies its success probability by P(d) < 1, so its expected number of successfully completed subtasks is strictly lower than Workflow A's by ΔP > 0.
## Key points
- Workflow B success probability follows `P_B(v) = (1 − p_f) × ∏_{i∈D_B(v)} P_B(i)` (equation 2), where p_f is the per-subtask failure factor.
- Base case: subtasks with no dependencies (`D_A(v) = D_B(v) = ∅`) have identical success probability `P_A(v) = P_B(v) = 1 − p_f` in both workflows.
- Inductive setup: the distinguished subtask v* has exactly one additional dependency d in Workflow B, so `D_B(v*) = D_A(v*) ∪ {d}`.
- Factoring the product over `D_B(v*)` gives `P_B(v*) = P_A(v*) × P_B(d)`, using `P_A(i) = P_B(i)` for all other predecessors i ≠ v*.
- Because `0 < P_B(d) = P_A(d) < 1` (since p_f > 0), it follows that `P_B(v*) = P_A(v*) × P_A(d) < P_A(v*)`.
- All other subtasks (v ≠ v*) have identical dependency sets and hence identical probabilities: `P_A(v) = P_B(v)`.
- Expected successes `E[S_A] = Σ_{v∈T} P_A(v)` and `E[S_B] = Σ_{v∈T} P_B(v)` differ only at v*, yielding `E[S_B] = E[S_A] − ΔP < E[S_A]` with `ΔP = P_A(v*) − P_B(v*) > 0`.

## The argument in five moves
1. Sequential SOP-style frameworks fail to adjust at runtime, so Flow reformulates work as AOV DAGs selected for maximum parallelism and minimum dependency complexity.
2. Modularity is formalized and justified: extra dependencies provably lower expected completions, motivating Pavg and degree-dispersion metrics plus dictionary/JSON execution with cloning and double-checked verification.
3. A global LLM inspector updates the graph after completions via the D.3 prompt (modify/add/remove, rewire next/prev, empty-json no-op) using batched after-completion updates to save API calls.
4. Controlled trials on website, Gobang, and Beamer show faster parallel execution and higher success and human ratings than AutoGen, CAMEL, and MetaGPT, with masking experiments isolating dynamic updating as the error-tolerance mechanism.
5. Appendix detail makes the claim auditable — prompts, binary metrics, LLM-variation and time-cost tables, custom-metric rejections, worked workflows, and the A-vs-B proof — while conceding candidate selection is still not optimal and global context limits scaling.
