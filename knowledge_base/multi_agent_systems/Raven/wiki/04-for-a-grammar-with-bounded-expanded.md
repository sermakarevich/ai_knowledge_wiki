> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Theory Roles and Multi-Agent Collaboration: Graph Planning, Admission, and Execution

**In one sentence:** After closing the theory section by assigning each Raven component an analytical role, the chunk opens Section 3 and shows how Raven composes heterogeneous agents through a typed dependency graph that is checked by five groups of admission checks before any worker starts, then executed with dependency-ready scheduling and an independent completion judge.

## Key points
- For grammars with bounded expanded node and edge counts, the appendix derives uniform resource and error envelopes. These are sufficient conditions for the corollary and do not assume that arbitrary composition preserves a fixed budget or reliability level. A per-task finite budget Bt can give pSH(t; Bt) ≥ 1 − δ for every t ∈ T⋆ without one finite budget valid for the whole family.
- The theory makes no computability distinction between an orchestrated system and a single program that simulates it with the same interfaces and resources. Measured average success rates alone do not establish the conditional reliability premises.
- Raven composes heterogeneous harnesses (built-in specialists plus independent agents such as Claude Code and Codex via execution adapters), unlike AutoGen and MetaGPT, which organize collaborators inside one shared framework.
- Collaboration has five stages: guided graph composition, admission, dispatch with per-node judging, a run report for synthesis, and reuse of completed nodes by reference. Handoffs always pass through a recorded artifact.
- The registry binds each agent name to one of four backends (in-process Raven loop, command-line process, ACP connection, OpenAI-compatible API) and records three capabilities: stateful, file-capable, progress-reporting. The host model picks agents from the roster without a trained routing classifier.
- Orchestration guidance is disclosed in stages: every turn carries only a short guide description, and the full guide is loaded on demand and then pinned. Rejected graphs return the first error plus a pointer to the guide.
- Admission runs five groups of checks (format, graph structure, agent capability, agent status, environment) and stops at the first failure, so a rejected graph costs a host turn but never starts a partial execution.
- Each finished node is judged by an independent model call (accomplished / not accomplished); an unaccomplished node loses its output reference, but the verdict does not certify objective correctness, and if the judge fails or times out a normally returned call counts as accomplished.

---

## Closing of the Theory Section (Section 2)
- Uniform resource and error envelopes for grammars with bounded expanded node and edge counts; explicit sufficient conditions, no assumption that composition preserves a fixed budget or reliability.
- A finite budget Bt chosen per task can establish pSH(t; Bt) ≥ 1 − δ for every t ∈ T⋆ without a single finite budget for the family.
- No computability distinction between an orchestrated system and a single program simulating it with the same interfaces and resources.

### Analytical roles of components
| Component | Role |
|---|---|
| Agent Orchestration (Section 3) | constructs and executes plans |
| Built-in and connected agents (Section 3.1) | candidate contract realizers |
| EverOS Memory (Section 5) and Skill Forge (Section 6) | help construct context and configure skills |
| Harness Self-Evolution (Section 4) | changes the policies being compared |

Effects on capability, cost, and conditional reliability require evaluation.

### Evaluation implications
- Prior routing results support considering collaboration modes, roles, and model assignments jointly [75]. Controlled scaling experiments find coordination benefits depend on task structure and may be outweighed by overhead [30].
- Graph agreement measures (Section 7.1) should be complemented by semantic contract checks, end-to-end outcomes, cost accounting, and failure attribution.
- Individual-agent evaluations (Section 7) characterize candidate providers; matched comparisons test new-task coverage.

## 3 Multi-Agent Collaboration
- AutoGen and MetaGPT [69, 22]: role prompts distinguish agents within a shared message interface and control loop; the builder maintains roles within a common harness architecture.
- Raven's roster joins execution capabilities that differ in tools, context handling, and control policy, giving the complementary local capabilities of Definition 3.
- Coordination problems: agents differ in input interfaces, local-file access, conversation continuity, failure reporting. Free-form relays consume context and may omit details; without artifact references, outputs are hard to trace.
- Raven's answer: the Host Agent submits a typed dependency graph, the runtime checks it before any worker starts, every handoff passes through a recorded artifact.

### Five stages
1. Host loads orchestration guidance on demand and composes a graph.
2. Runtime admits the graph after structural, capability, and environment checks.
3. Executor dispatches nodes as dependencies settle, judges each result, returns exceptions and clarification requests to the host.
4. A run report returns file locations and terminal outputs for synthesis.
5. Later graphs and single delegations reuse completed nodes by reference.

Sections: 3.1 covers stages 1–2 (Figure 4); 3.2 stages 3–4 (Figure 5); 3.3 artifact and memory flow for reuse (Figure 6); 3.4 optional shared group memory, where the host assesses each agent after a round and returns the assessment at later dispatches. These implement the assignment, input assembly, and scheduling components of the plan in Eq. (4).

### Running example
A survey of recent progress in AI for AI research, a reproduction of leading algorithms in one environment, and a web page reporting results. Plan: {valg, vbench} → vcode → vdesign. Two research nodes run independently; coding needs both; design needs reproduction results. The same agent identity may execute several nodes, but each node is a distinct invocation.

## 3.1 Task Decomposition and Agent Orchestration

### A Heterogeneous Agent Registry
- Entry = registered name + capability description, bound to one of four backends: in-process Raven agent loop, command-line process, Agent Client Protocol (ACP) connection, OpenAI-compatible model API.
- Three capabilities constrain planning: stateful (continues a conversation), file-capable (reads local paths), progress-reporting (streams intermediate activity).
- Default roster: general Raven agent plus Raven-Research, Raven-Code, Raven-Design, Raven-Oncall. ACP presets connect Claude Code, Codex, OpenCode, Hermes Agent, OpenClaw.
- The host model chooses using current context, "without a separately trained routing classifier or assumed oracle capability scores."

### Staged Orchestration Guidance
- A tool schema alone does not convey placeholder syntax, identifier rules, backend capabilities, or whether a graph is needed.
- Every turn carries only a short description; the full guide (node wiring, placeholder syntax, concurrency limit, when a single delegation is better) is loaded when several agents are needed, then stays pinned.
- The runtime does not block submission if the guide is absent; every rejected graph returns the validation error with a pointer to the guide. Section 7.1 measures graphs produced under this guidance.

### Graph Construction
Work backward from the deliverable: each node needs an identifiable output and a capable executor; add a dependency when one node's input requires another's output. A request needing one specialist uses the single-node spawn interface, which shares the backend abstraction and session node namespace.

### Executable Node Specification
Submitted DAG Grt = (Vrt, Ert); node record (Eq. 29):

nv = (idv, σ(v), Tplv, Dep(v), Bindv, instv, Cfgv), Ert = {(u, v) : v ∈ Vrt, u ∈ Dep(v) ∩ Vrt}

| Field | Meaning |
|---|---|
| idv | node identifier (session-unique) |
| σ(v) | selects the registered executor |
| Tplv | prompt template |
| Dep(v) | dependencies |
| Bindv | binds template slots to literal text, a file, or a previous node's output |
| instv | optional handle continuing a stateful conversation; nodes sharing a handle run sequentially in one session |
| Cfgv | optional skill/MCP overrides (not advertised in the model-facing schema); omitted = inherit, empty list = none |

Each node also has a short summary for progress reporting (fields in Appendix B.2). A submission adds a task summary and two flags: **background** (default on; control returns as soon as the run starts, results arrive as later messages) and **confirmation** (default off; if on, user approval is requested before dispatch, and denial means no node runs).

### Prompt Construction and Artifact Binding
- Eq. (30): xtask_v = Render(Tplv, Bindv, (yu)u∈Dep(v), d), where d is the authorized request packet (objective and constraints) and yu the recorded output of node u. The indexed family keeps node identity even when two outputs are identical.
- The host must carry relevant context into the prompt because the executor cannot see the host's private conversation.
- Placeholders: `{{ id.output }}`, `{{ id.output_path }}`, `{{ inputs.k }}`, `{{ inputs.k.path }}`, `{{ ref:path }}`, `{{ ref_path:path }}`. Example: `{{ research_alg.output_path }}` gives a file-capable coding agent the survey.
- Path references avoid duplicating long reports; agents without local-file access need the content. Long host-drafted specs are written to a file and referenced. Substituted contents are marked as untrusted data.

### Admission Validation (Table 1)
| Group | Checks |
|---|---|
| Format | Arguments parse as complete JSON; fields have required types and values; no unknown field; identifiers and instance handles match patterns; required node fields nonblank |
| Graph structure | Identifiers unique in graph and unused in session; dependencies name a graph node or a completed earlier node with output; every output placeholder backed by a dependency; inputs well formed, declared and referenced inputs agree; path forms only for file or node inputs; paths within permitted roots; graph acyclic |
| Agent capability | Shared instances use stateful agents; skill overrides only at head of an instance chain; path forms not sent to agents without local-file access |
| Agent status | Each named agent registered and enabled |
| Environment | Call not from inside a sub-agent run; delegation not paused and dispatch budget available; user approves when confirmation requested |

- Validation stops at the first failure and names the offending node or field; several messages state the repair (e.g. replace a path reference with the content form).
- Recursive delegation from inside a sub-agent run is refused; the dispatch budget is shared by graphs and single delegations.
- The runner repeats checks while reserving node identifiers, so concurrent submissions cannot claim the same identifier.
- Admission shows the graph can be interpreted consistently; semantic validation (do research assignments address the question, does coding have an adequate completion criterion) is separate.

## 3.2 Host-Mediated Graph Execution

### Node Lifecycle
- Statuses zjrt(v): pending, running, completed, exception, failed, skipped, cancelled (jrt indexes scheduler events).
- A node runs once every in-graph predecessor has completed and settled. Output or error goes to a completion judge. Positive verdict → completed. Negative → exception if continuations remain and the host is reachable, otherwise failed.
- A failed or skipped predecessor marks pending successors skipped. An exception does not propagate, because the host may repair the node. Stopping a run cancels running and suspended nodes and skips pending ones.
- Figure 5a (partial in the chunk): host decisions on an exception include continue (back to pending with a message), replan, abandon; completed nodes feed an async memory record.

### Dependency-Ready Scheduling
Ready set (Eq. 31): nodes with zjrt(v) = pending, v ∉ Submittedjrt, and for all u ∈ Dep(v) ∩ Vrt: zjrt(u) = completed and u ∉ Unsettledjrt.
- Submitted = calls assigned to an execution task (including queued for a slot); excluding it prevents double submission.
- Unsettled = outcomes awaiting adjudication; excluding it prevents consumers reading output whose judgment may be rejected.
- Earlier-session dependencies were checked at admission.
- Ready nodes run under a shared concurrency semaphore across all graph runs and single delegations in the session. Nodes sharing an instance handle run sequentially; independent instances run concurrently. A settled node wakes the scheduler immediately. In the example, coding becomes eligible only after both research outcomes settle.

### Completion Adjudication
- A returned response does not establish completion: an agent may explain why it could not proceed, stop at an output limit, or claim success without the artifact.
- An independent model call judges each node, reading the rendered prompt, the output, and the tail of the execution transcript, plus two flags (transcript evidence complete? output cut short?). It answers through a constrained tool: accomplished or not accomplished.
- A negative verdict names a category (missing user input, missing credential, tool failure, unusable dependency output, output limit), states what is missing, and cites evidence. A supported negative answer to a research question counts as accomplished; a report that research could not be performed does not.
- An unaccomplished node loses its output reference, so no successor can consume it.
- Caveat: the verdict does not certify objective correctness. Under the availability fallback, a normally returned call is treated as accomplished if the judge fails or times out. Domain tests and final artifact checks remain needed (text breaks off here).

**Covers:** end of Section 2 (resource/error envelopes, component roles, evaluation implications) through Section 3 introduction, 3.1 (registry, staged guidance, node spec, prompt binding, admission, Table 1, Figure 4) and the start of 3.2 (node lifecycle, scheduling, completion adjudication; Figure 5a), pages 12–17.
