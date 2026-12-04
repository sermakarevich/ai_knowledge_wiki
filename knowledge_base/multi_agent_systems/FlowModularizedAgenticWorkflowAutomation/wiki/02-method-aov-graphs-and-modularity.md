> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Method: AOV Graphs and Modularity
**In one sentence:** Flow enhances LLM-powered multi-agent frameworks by formulating workflows as AOV graphs, selecting initial workflows for parallelism and low dependency complexity, and continuously refining the workflow during execution until task completion.
## Key points
- Flow first formulates an initial workflow for execution plan generation and agent allocation, then continuously refines and dynamically updates it during execution until the task is completed, using a dictionary-based structure for simplicity and flexibility.
- The workflow is defined as an AOV graph G = (V, E, A), where V are subtasks, E ⊆ V × V are directed precedence edges (e.g. eij = (vi, vj) means vi must complete before vj starts), and A are agents where each agent aj handles a subset Tj ⊆ V.
- Unlike AutoGen which generates subtasks to be executed sequentially, Flow generates complementary subtasks that can run in parallel, reducing overall process time and increasing efficiency.
- Theorem 3.1 states that with per-subtask fail probability pf (0 < pf < 1), if Workflow B adds at least one dependency DB(v*) = DA(v*) ∪ {b} and DA(v) ⊆ DB(v) for all other v, then E[SA] > E[SB], so additional dependencies reduce expected completed subtasks.
- Parallelism is measured as Pavg = (1/T) Σ St over t=1..T, where St is the set of subtasks executed in step t and T is the total number of steps (maximum depth of the DAG).
- Dependency complexity is measured as Cdependency = σdeg(vi) = sqrt((1/|V|) Σ (deg(vi) − d̄)²), where deg(vi) is the number of direct connections of subtask vi.
- Initial graphs are selected from K LLM candidates {G1, G2, ..., GK} = f(Pinit, P) by highest parallelism score, breaking ties with lowest dependency complexity, because LLM workflows may not prioritize efficiency and correctness cannot be verified early without supervised data.
---
## Flow overview
Flow introduces modularity and dynamic workflow updating into LLM-powered multi-agent frameworks. As depicted in Fig. 2, given the task requirement, Flow first formulates the initial workflow for execution plan generation and agent allocation, then continuously refines it during execution until completion.

> "Our proposed Flow enhances multi-agent frameworks powered by LLM by introducing modularity and dynamic workflow updating."

**Covers:** Section 3 opening (p. 4)

## Formulating a workflow as an AOV graph
Activity on Vertex (AOV) graph is a type of directed acyclic graph where vertices represent subtasks and edges denote precedence relations. Flow defines the multi-agent workflow as an AOV graph G = (V, E, A), with V the set of subtasks, E ⊆ V × V directed edges, and A the set of agents for all subtasks. Each agent aj ∈ A is associated with a role responsible for a subset Tj ⊆ V. For example, eij = (vi, vj) ∈ E indicates subtask vi must be completed before vj starts.

> "Note that AutoGen [26] also automatically generates subtasks and agents. However, the subtasks are designed to be executed sequentially. For Flow, we allow for the generation of complementary subtasks that can run in parallel."

**Covers:** Section 3, AOV formulation (p. 4)

## Modularity, Theorem 3.1, and quantitative measures
Modularity divides a system into separate independently operating modules, allowing focus on individual components without affecting the entire system; it is essential for scalability and flexibility by reducing dependency complexity so the system can adapt to new tasks or reassignment without extensive restructuring. Theorem 3.1 demonstrates additional dependencies reduce the expected success rate, so Flow advocates independently executable subtasks.

Theorem 3.1 verbatim conditions:

> "Consider two topologically sorted workflows A and B each consisting of N subtasks according to their execution order. Suppose 1. (Random fail probability) Each subtask v ∈ T fails with probability pf, where 0 < pf < 1. 2. (Additional dependency in Workflow B) There exist at least one subtask v* ∈ T and a subtask b ∈ T such that the set of immediate predecessors (dependencies) of v* in Workflow B is DB(v*) = DA(v*) ∪ {b}, where DA(v*) is the set of immediate predecessors of v* in Workflow A. For all other subtasks v ≠ v* DA(v) ⊆ DB(v). The expected number of completed subtasks in Workflow A is strictly greater than in Workflow B: E[SA] > E[SB]."

To encourage modularity, Flow defines two measures:

| Measure | Definition in chunk |
|---|---|
| Parallelism Pavg | Average subtask ratio over steps: Pavg = (1/T) Σ St, where St is set executed in step t, T total steps (maximum DAG depth) |
| Dependency complexity Cdependency | Standard deviation of direct-connection counts: Cdependency = σdeg(vi) = sqrt((1/\|V\|) Σ (deg(vi) − d̄)²), where deg(vi) is number of direct connections on G |

Two illustrative comparisons from the chunk:

- Workflow 1 dependencies: A → C, B → C, A → D, B → D, C → D; Workflow 2 dependencies: A → C, B → C, C → D. Both have the same parallelism, but Workflow 2 is structurally simpler with fewer edges.
- Workflow 3: A → B → C → D may have similar dependency complexity to Workflow 2, but Workflow 2 provides greater modularity and separation, so both dependency complexity and modularity must be evaluated.

**Covers:** Section 3, Modularity subsection (pp. 5–6)

## Generate an initial AOV graph
Given task requirement prompt P, an LLM f generates K candidates {G1, G2, ..., GK} = f(Pinit, P) from the initialization prompt Pinit, each Gk = (Vk, Ek, Ak) evaluated on parallelism and dependency complexity. The workflow with the highest parallelism score is prioritized; ties are broken by lowest dependency complexity.

Sample Prompt for Initialization Pinit (verbatim):

> "You are an intelligent workflow planner. Given the following task requirements, generate a set of necessary sub-tasks along with their dependencies and assign appropriate agents to each task. Ensure that tasks that can be executed in parallel are identified to enhance efficiency. The workflow should be represented as a dictionary where each key is a task and its value contains the task's status, data, number of parents not completed, child tasks, and assigned agent."
> "Task Requirements: {TASK_REQUIREMENTS}"
> "Output Format: { "Task_A": { "status": "not started", "data": null, "num_parents_not_completed": 0, "child": ["Task_B", "Task_C"], "agent": "Agent_1" }, "Task_B": { "status": "not started", "data": null, "num_parents_not_completed": 1, "child": ["Task_D"], "agent": "Agent_2" }, ... }"

Rationale given in chunk for prioritizing parallelism/modularity early and refining data-driven during running:

1. LLM-generated workflows possess reasoning capabilities but may not prioritize efficiency; without explicit encouragement, the applied workflow is very likely overly complex with inefficient implementation.
2. Verifying correctness is inherently challenging as no additional data is available as supervised information at an early stage; parallelism and modularity compensate.

**Covers:** Section 3, initial AOV generation (p. 6)

## Execution plan generation and agent allocation
After obtaining the best AOV graph, a topological sort produces linear order o : V → {1, 2, ..., |V|} such that for any edge (vi, vj) ∈ E, o(vi) < o(vj). The result is a sequence of steps where each step contains parallel-executable subtasks, minimizing steps while respecting dependencies. Each agent aj ∈ A handles Tj ⊆ V; if two subtasks vp and vq require the same agent aj at the same step si, a clone a'j is created to run both simultaneously without increasing wait time.

**Covers:** Section 3, execution plan subsection (p. 7)

## Workflow refinement and dynamic updating
Flow uses the LLM as a global inspector to monitor progress and dynamically modify the AOV graph from global information. Given P, update prompt Pupdate, current graph Gt, and data Dt with subtask status and agent outputs, it generates K candidates {G^{t+1}_1, G^{t+1}_2, ..., G^{t+1}_K} = f(Pupdate, P, D^t), selecting by the same rule (highest parallelism, then lowest dependency complexity). Figure 2 caption states: outputs are evaluated and if errors are detected the workflow is dynamically updated by modifying the task graph iteratively until successful completion. Modularity allows deletion, addition, editing, rerunning, and reassignment of agents without necessarily affecting other agents or subtasks, which helps when requirements become more challenging and dependencies highly complex. With sufficient data and compute, the LLM could be fine-tuned with reinforcement learning to maximize task completion speed, resource utilization, and minimization of workflow disruptions.

Prompt for Update Pupdate (verbatim):

> "You are an intelligent workflow updater. Based on the current workflow and the all subtasks' progress data, update the workflow for achieving the objective by adding, removing, or modifying subtasks as necessary. Ensure that the updated workflow maintains modularity and maximizes parallel execution."

**Covers:** Section 3, refinement/updating subsection through p. 7
