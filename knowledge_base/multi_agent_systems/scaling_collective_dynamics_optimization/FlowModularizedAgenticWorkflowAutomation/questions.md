---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---
> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Retrieval Practice: Flow: Modularized Agentic Workflow Automation

### Q1. What is Flow's AOV workflow representation and how is the initial workflow selected?
> [!tip]- Answer
> Flow formulates multi-agent work as an activity-on-vertex graph, a directed acyclic graph where each subtask is a node carrying status and logs and directed edges capture precedence dependencies. It generates multiple candidate AOV graphs with an LLM and selects the one with highest parallelism, breaking ties by lowest dependency complexity. This selection rewards modular, concurrently executable workflows that localize later updates. See [[wiki/01-flow-overview-and-introduction|Flow: Overview and Introduction]].

### Q2. How does Flow differ from MetaGPT, CAMEL, and AutoGen in execution?
> [!tip]- Answer
> MetaGPT uses predefined sequential SOP roles such as product manager, project manager, and engineer, CAMEL uses two pre-defined sequentially interacting agents, and AutoGen auto-creates an agent list that still executes sequentially. Flow instead generates complementary subtasks that run in parallel and continuously refines allocations and roles from performance data, especially on subtask failure. High modularity keeps dependency complexity minimal so one subtask can change without disturbing others. See [[wiki/01-flow-overview-and-introduction|Flow: Overview and Introduction]].

### Q3. How is the Flow workflow formally defined as G = (V, E, A)?
> [!tip]- Answer
> Flow defines the workflow as an AOV graph G = (V, E, A) where V are subtasks, E ⊆ V × V are directed precedence edges with eij = (vi, vj) meaning vi must complete before vj starts, and each agent aj handles a subset Tj ⊆ V. A topological sort yields steps of parallel-executable subtasks, and when two same-step subtasks need the same agent a clone a'j is created to run both simultaneously. Unlike AutoGen's sequential subtasks, Flow's subtasks are designed to be complementary and parallel. See [[wiki/02-method-aov-graphs-and-modularity|Method: AOV Graphs and Modularity]].

### Q4. What are Flow's parallelism and dependency-complexity measures and the initial-selection rule?
> [!tip]- Answer
> Parallelism is Pavg = (1/T) Σ St over steps t = 1..T, where St is the set executed in step t and T is the maximum DAG depth, while dependency complexity is Cdependency = σdeg(vi), the standard deviation of direct-connection counts. From K LLM candidates {G1..GK} = f(Pinit, P), Flow picks highest Pavg and breaks ties by lowest Cdependency. The rationale is that LLMs may propose overly complex workflows and correctness cannot be verified early without supervision, so efficiency must be enforced by selection. See [[wiki/02-method-aov-graphs-and-modularity|Method: AOV Graphs and Modularity]].

### Q5. How does Flow's dictionary structure G̃ enable parallel execution?
> [!tip]- Answer
> Each subtask v is a key with value G̃[v] = {"subtask requirement", "status", "data", "num_parents_not_completed", "child", "agent"}, directly convertible to JSON and easily readable by an LLM. Readiness is determined by num_parents_not_completed, so subtasks with zero uncompleted parents run concurrently. Upon each completion Flow systematically reviews whether refinement is needed and dependencies still align with project goals. See [[wiki/03-implementation-and-dynamic-updating|Implementation and Dynamic Updating]].

### Q6. How does Flow verify subtask completion and what were the headline three-task results?
> [!tip]- Answer
> Flow double-checks completion via agent-reported status plus num_parents_not_completed counts and by asking whether all subtask requirements are fulfilled, guarding against inaccurate reporting or anomalies. Experiments on website design, LaTeX Beamer writing, and Gobang game development with GPT-4o-mini and GPT-3.5-Turbo report Flow averaging 93% success and 3.54/4 human satisfaction. That beats AutoGen (66.7, 2.63), MetaGPT (71, 1.60), and CAMEL (48.67, 2.12). See [[wiki/03-implementation-and-dynamic-updating|Implementation and Dynamic Updating]].

### Q7. What happened in the five website-design trials for Flow versus baselines?
> [!tip]- Answer
> Flow reached 80% success across five trials, with four trials producing detailed interactive sections including a venue section with travel and transportation information and a functional registration table with inputs and submit button. MetaGPT produced complete but overly simplistic HTML/CSS missing content such as the venue and map, while CAMEL was executable in four of five runs but lacked required elements and is limited to two agents. One baseline attempt wrote only one or two sentences per section with no maps, tables, or interactive features. See [[wiki/04-experiments-website-design-workflow|Experiments: Website-Design Workflow and Dynamic Update]].

### Q8. How does dynamic updating restructure workflows and what does masking show?
> [!tip]- Answer
> After "Define the website structure" completes, Flow restructures so CSS development proceeds from the generated HTML structures, and in Gobang it adds bridging subtasks such as "[UI module redesign]" and "[Reimplement AI]" to replace bad or missing outputs. With random masking of subtask outputs to "none" over five trials, updating raised success to 87% website, 93% Gobang, and 93% Beamer versus 46%, 0%, and 67% without updating. Sequential baselines propagate missing inputs into uncompilable code, so dynamic repair is presented as essential for error tolerance. See [[wiki/04-experiments-website-design-workflow|Experiments: Website-Design Workflow and Dynamic Update]].

### Q9. What does the references-fragment page preserve and how was human evaluation scored?
> [!tip]- Answer
> The page preserves references entries [12]–[32] plus the trailing Bolaa author line, spanning DyLAN/MACNET collaboration, CPM/PERT management, GPT-4o mini, ADAPT, AutoGPT, LLM-Planner, Voyager, AutoGen, ReAct, AFlow, LATS, Agents, and related work. It also records the appendix contents table for sections 1–6 plus appendices A–G. For human evaluation, 50 participants ranked each framework's output per task with 4 points for 1st place, 3 for 2nd, and so on, averaged for the final result. See [[wiki/05-references-fragment|References Fragment — Cited Multi-Agent Literature and Appendix Opening]].

### Q10. What are the Beamer, Gobang, and website task prompts and binary metrics?
> [!tip]- Answer
> Beamer asks for ~30-page, 2-hour reinforcement-learning slides with motivation, problem, intuitive solution, and equations across five page-count and component configs; Gobang asks for a naive-AI plus UI Five-in-a-Row game ending on win or full board with turn indication and black/white choice; website asks for an ICLR2025 San Francisco site with per-section HTML, sample CSS, schedule, and venue map. Each task uses three 0/1 metrics averaged to a percentage: Beamer Compilable/Completeness/Page Limit, Gobang Compilable/Interactable/Game Rule, and Website Compilable/Basic Information/Sections. LLM-variation studies add update-frequency and GPT-3.5-Turbo cross-framework tables. See [[wiki/06-appendix-experiment-fragment|Appendix Experiment Setups: LaTeX Beamer, Gobang, Website, and LLM Variation]].

### Q11. What do the GPT-3.5-Turbo tables and time-cost comparison show, and why custom metrics?
> [!tip]- Answer
> With GPT-3.5-Turbo Flow leads Website Design at 100/100/40/80 overall versus MetaGPT 67, CAMEL 33, and AutoGen 7, and Beamer at 100/100/0/67 versus CAMEL 53 and AutoGen/MetaGPT 13 each. Flow without updates is fastest in all six model×task time cells, while enabling updates adds overhead everywhere, framed as an adaptability-versus-efficiency trade-off. Standard speedup, Amdahl's and Gustafson's Laws, and cyclomatic complexity are rejected because single/multiprocessor times and serial fractions are unobtainable and control-flow complexity misses dependency concentration. See [[wiki/07-framework-comparison-table|Framework Comparison Tables, Time Cost, Metrics, and Workflow Examples]].

### Q12. What does the D.3 update prompt check and which update strategy was used?
> [!tip]- Answer
> The D.3 prompt first evaluates only "status": "completed" tasks for sufficient detailed data contributing to the final_goal, then audits all completed, pending, and in-progress tasks for missing tasks, illogical next/prev links, and unnecessary dependencies or bottlenecks. Allowed edits are Modify vague directives, Add gap-filling tasks, Remove redundancies, and reorganize next/prev for parallelism, returning empty json{} when unchanged and otherwise only structure without data fields. All experiments use Update After Task Completion batching to save API calls rather than immediate concurrent updates. See [[wiki/08-appendix-workflow-update-prompt|Prompt for Workflow Update (D.3) and Update Strategies]].

### Q13. How does the proof show one extra dependency strictly lowers expected completions?
> [!tip]- Answer
> Workflow B follows PB(v) = (1 − pf) × ∏ over DB(v) PB(i), with base case PA(v) = PB(v) = 1 − pf when dependency sets are empty. For the distinguished v* with DB(v*) = DA(v*) ∪ {d}, factoring gives PB(v*) = PA(v*) × PB(d), and since 0 < PB(d) < 1 the product is strictly smaller. All other subtasks share dependency sets so PA(v) = PB(v), hence E[SB] = E[SA] − ΔP with ΔP = PA(v*) − PB(v*) > 0. See [[wiki/09-appendix-workflow-proof-fragment|Appendix Proof Fragment: Workflow A vs B Success Expectations]].

### Q14. Should a team building failure-prone multi-step coding pipelines adopt Flow's dynamic AOV updating?
> [!tip]- Answer
> Yes, when subtask outputs can be missing or wrong and localized repair matters: masking experiments show updating lifts success from 46% to 87% on website, 0% to 93% on Gobang, and 67% to 93% on Beamer by adding or replacing subtasks. The cost is extra running time in every model×task cell plus an updater needing global context that strains long inputs, so prefer batched after-completion updates and a hierarchical or rig fix at scale. For strictly sequential or tiny tasks the overhead is harder to justify. See [[wiki/08-appendix-workflow-update-prompt|Prompt for Workflow Update (D.3) and Update Strategies]].
