> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Prompt for Workflow Update (D.3) and Update Strategies
**In one sentence:** The chunk specifies the D.3 workflow-update prompt — evaluate only completed tasks, audit structure and `next`/`prev` links, allow modify/add/remove plus reorganization for parallelism with token-saving output rules — and pairs it with two update strategies (concurrent vs. batched), the multi-agent execution framework, limitations, and the start of the Theorem 3.1 proof.
## Key points
- The update prompt first evaluates only tasks with `"status": "completed"`, checking that each task's `"data"` is sufficient, detailed, and directly contributes to the `final_goal`.
- It then audits all tasks (`completed`, `pending`, `in-progress`) for completeness, missing critical tasks or dependencies, logical `"next"` and `"prev"` connections, and inefficiencies such as unnecessary dependencies, bottlenecks, or redundant steps.
- Allowed edits are Modify (clarify vague directives), Add (new tasks with clear detailed descriptions to fill gaps), Remove (redundant or obsolete tasks), plus reorganizing `"next"`/`"prev"` to enhance parallel execution and efficiency.
- Output rule saves tokens: return empty `json{}` when no changes are needed, otherwise return only the updated workflow structure (task parameters and connections) without `"data"` fields.
- Two update strategies are defined: Update Concurrently (trigger update immediately on subtask completion and merge, optimizing running time but risking unnecessary API calls) versus Update After Task Completion (wait for all running subtasks, then update and allocate, reducing API calls but increasing running time); the paper states all experiments use the second strategy to avoid waste of API usage.
- The multi-agent framework (E.1–E.3) uses LLM-generated initial workflows with dependencies for parallel execution, automatic flexible role generation with one agent per subtask matched by expertise, monitoring plus dynamic restructuring on failure (remove/modify, reassign, add alternatives, bypass), and dependency minimization via standard deviation of the task-graph degree distribution.
- Limitations (F) state that even selecting the highest-modularity candidate is still not most efficient, a specially trained workflow model maximizing completion speed, resource utilization, and disruption minimization could help, and the updater's need for global information breaks down with long context, addressable by a `rig` or hierarchical approach.
---
## D.3 Prompt for Workflow Update
**Covers:** p. 30, Section D.3 (User input: 1. Update the Workflow; 2. Output Format)

The prompt has two numbered parts:

**1. Update the Workflow:**
- Evaluate Completed Tasks: `Focus: Examine only tasks with '"status": "completed"'`; `Check Data:` verbatim — `Ensure that '"data"' for each task is sufficient, detailed, and directly contributes to the 'final_goal'`.
- Assess Workflow Structure: `Examine All Tasks: Review all tasks, including those labeled '"completed"', '"pending"', and '"in-progress"'`; `Check Adequacy:` verbatim — `Confirm the workflow is complete and logically structured to achieve the 'final_goal'`, `Ensure there are no missing critical tasks or dependencies`, `Verify that '"next"' and '"prev"' connections between tasks are logical and facilitate seamless progression`; `Identify Inefficiencies:` verbatim — `Detect and address unnecessary dependencies, bottlenecks, or redundant steps that hinder the workflow's efficiency`.
- Allowed Changes: `Modify: Clarify and detail the objectives of tasks with insufficient or vague directives to ensure they meet the 'final_goal'`; `Add: Introduce new tasks with clear, detailed descriptions to fill gaps in data or structure`; `Remove: Eliminate redundant or obsolete tasks to streamline the workflow`.
- Maintain Logical Flow: verbatim — `Reorganize task connections ('"next"' and '"prev"') to enhance parallel execution and improve overall workflow efficiency`.

**2. Output Format:**
- `If No Changes Are Made:` verbatim — `Return an empty JSON object to indicate that no modifications were necessary: 'json{}'`.
- `If Changes Are Made:` verbatim — `Return a JSON object containing the updated workflow without including the '"data"' fields to optimize token usage. This JSON should only include the structural changes (task parameters and connections)`.

## D.4 Workflow Update Strategies
**Covers:** pp. 30–32, Section D.4 (two strategies plus stated experimental choice)

| Strategy | Trigger | Process | Stated trade-off |
|---|---|---|---|
| Update Concurrently | When a subtask is completed, immediately triggers the workflow update function, even if other subtasks are still running | Obtain updated workflow and merge with current state | `optimizing running time. However, it can result in unnecessary API calls, as some subtasks still in progress may become redundant or misaligned with the updated workflow` |
| Update After Task Completion | When a subtask is completed, no new tasks allocated immediately; waits for all running subtasks to finish before triggering update | After update, new subtasks allocated based on updated workflow; batches updates | `reduces unnecessary API calls but increases overall running time, as new subtasks are delayed until the workflow update is complete` |

Verbatim experimental choice: `In our paper, all the experiments are obtained by using the second strategy to avoid the waste of API usage.` Section E.2 restates the same pair as `(a) Update Concurrently` and `(b) Update After Subtask Completion`, adding `Chosen Strategy: In practice, the system uses the second strategy to reduce API usage.`

## E Framework of the Multi-Agent Framework
**Covers:** pp. 32–34, Sections E.1 Overview, E.2 Key Components, E.3 Workflow Execution Process

- Overview (E.1) verbatim claim: `The multi-agent framework is designed to execute complex tasks by decomposing them into subtasks, which are managed and executed by individual agents. The framework leverages LLM to generate and update workflows dynamically, ensuring robustness, efficiency, and adaptability.`
- Agents: `Automatic Role Generation: Roles are automatically generated by LLM during workflow generation and updates`; `Flexibility: By default, roles are not fixed`; `Role Constraints: In scenarios with resource constraints, roles can be explicitly defined to limit the number of agents or types of expertise in prompt`; `Matching Expertise: Subtasks are assigned to agents whose roles best match the task requirements`; `Only one agent is assigned per subtask to maintain clarity and responsibility`.
- Workflow Management: `Initial Workflow: The LLM generates an initial workflow that outlines all subtasks and their dependencies required to achieve the final goal`; `Dependencies are defined to ensure logical progression and to facilitate parallel execution where possible`.
- Dynamic Restructuring: monitors all subtasks; `If a subtask fails or is deemed unsolvable, the system triggers an update process`; re-evaluates impact on all subtasks and overall goal; adjusts by `Reassigning Subtasks`, `Adding New Subtasks`, `Bypassing Unnecessary Steps`.
- Task Execution: `Maximizing Parallel Execution: The workflow is designed to allow subtasks without dependencies to be executed in parallel`; `Dependency Metric: The system analyzes the standard deviation of the degree distribution in the task graph to identify and minimize critical dependency points`; `By minimizing unnecessary dependencies, the system reduces potential bottlenecks and enhances robustness`.
- Execution Process (E.3, 6 steps): 1. Initial Workflow Generation, 2. Agent Role Assignment, 3. Subtask Execution (parallel where dependencies allow), 4. Monitoring and Updates (concurrently or after all current subtasks), 5. Dynamic Restructuring (Detection, Re-evaluation, Adjustment, Continuity `without significant delays`), 6. Completion (`until all subtasks are completed and the final goal is achieved`).

## F Limitation and Future Work
**Covers:** p. 34, Section F (full paragraph)

Verbatim claims: `Although we have generated multiple candidate workflows and selected the one with the highest modularity, it is still not the most efficient.` Proposed: `a model trained specifically for workflow management could significantly enhance the framework's performance` with `the LLM could be designed to maximize a reward function centered on key performance indicators such as task completion speed, resource utilization, and minimizing disruptions in the workflow`. Constraint: `The workflow updater requires global information to function effectively, which can become problematic as the context length increases.` Proposed fix verbatim: `employing a rig or a hierarchical approach to more precisely identify errors or areas lacking efficiency, thereby facilitating more targeted updates and improvements within the workflow`.

## G Proof of Theorem 3.1 (fragment present in chunk)
**Covers:** p. 34 onward, Section G opening only (truncated in chunk)

Present definitions only: `Let PA (v) and PB (v) denote the probability that subtasks v is successfully completed in Workflow A and Workflow B, respectively`; `let DA (v) and DB (v) be the sets of immediate predecessors of v in Workflow A and Workflow B, respectively`; success probability in Workflow A given as `PA (v) = (1 − pf ) × [product over i in DA (v)] PA (i)` labeled `(1)`; the chunk ends mid-proof and contains no further derivation or result.

**Covers:** Sections D.3, D.4, E.1–E.3, F, and G-opening; pp. 30–34 in chunk pagination
