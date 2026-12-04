> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Related Work: Orchestration, Harness Evolution, Memory, Skills, and Conclusion

**In one sentence:** Raven's related-work section argues that multi-agent orchestration, harness self-evolution, long-term memory and skill acquisition are four complementary research lines, which Raven combines while keeping explicit boundaries between them (memory records vs. graph edges, skill selection vs. tool permission, harness updates vs. host routing), and the paper closes with results and a future "All-Domain Collaboration Network".

## Key points
- Multi-agent collaboration can be organized around conversation, a fixed workflow, a dynamically revised task state, or an executable dependency graph; the choice decides what can be inspected before execution, how intermediate results move, and where failures show up.
- Raven's Host Agent can delegate directly or submit a DAG whose nodes name an executor, a prompt template, dependencies, input bindings and optional stateful handles. The runtime checks identifiers, acyclicity, path scope, backend capabilities, registration status, recursion and the shared dispatch budget before starting any worker.
- Every completed node produces a recorded artifact that later nodes reference by content or path, so one interface covers a one-agent delegation and a multi-stage workflow.
- Harness self-evolution has a credit-assignment problem (a candidate may change a recovery branch, a memory instruction or a tool policy while one score reflects all of them); Raven factors the harness into Memory, Planning, Capability and Action strategy interfaces so the evaluator can attribute a change to an edit category, and the selected harness is frozen before service use.
- Memory work varies by record type, time scale, retrieval index, provenance and asynchronous maintenance; Raven uses EverOS (separate user and agent tracks), marks retrieved text as untrusted context, and keeps predecessor artifacts explicit in the artifact ledger.
- Skill selection in Raven is one task-aware path over three sources (local skills, memory-derived skills, SkillHub), fused by name with provenance, bounded retrieval and body budgets, and a compatibility gate before injection.
- On MAOB, Raven ranks first on all four planning metrics under both tested backbones, improving Exact Match over the strongest baseline by 10.4 and 10.5 percentage points.
- Future work: one Raven instance per device or environment, linked by agent-to-agent (A2A) protocols into an All-Domain Collaboration Network acting as a persistent assistant.

---

## 8.1 (end) Multi-agent collaboration

**Framework families**

| Family | Systems | Limitation noted |
|---|---|---|
| Conversation-oriented | AutoGen (configurable message exchanges) [69]; MetaGPT (software roles and a development procedure in prompts and artifacts) [22] | No typed graph that can be validated before execution |
| Prescribed sequence of agent calls | (unnamed) | Inspectable, but adapting to a new task often means editing the workflow itself |
| Explicit DAG | MacNet [52] | Agents drawn from a comparatively homogeneous collaboration pool |
| Dynamic task state | Magentic-One (task ledger, agents assigned as the ledger changes) [17] | Assumes a stable roster |
| Learned routing / evolved orchestration | MasRouter [75], Dang et al. [12] | Assume a stable roster and a training or evaluation distribution; executor selection alone does not specify the artifact contract for a handoff |

**Scaling and failure studies**
- Agent count alone does not predict performance; Kim et al. report that coordination gains depend on the interaction between task structure and system architecture [30].
- More agents add coverage when capabilities are complementary; redundant messages and extra handoffs can consume the budget without improving results.
- AgentBench shows tool use, state tracking and recovery stay coupled in long-horizon tasks [38]; MAST is an empirical taxonomy of multi-agent failures (coordination, message, execution effects) [6].
- Motivation: evaluate the structure of a collaboration plan separately from final artifact quality.

**Formal-methods vocabulary:** Hoare logic (preconditions, commands, postconditions) [20]; separation logic (local reasoning over disjoint resources) [45]; assume–guarantee reasoning and probabilistic variants [32]; contracts for LLM agents needing "several layers of probabilistic guarantees" [3]. These motivate explicit executor identities, input scopes, output conditions and resource limits, though verifying open-ended LLM execution "remains unresolved".

**Raven's contract perspective:** the runtime validates a submitted DAG (identifiers, acyclicity, path scope, backend capabilities, registration status, recursion, shared dispatch budget). The host picks a model–harness pair at invocation time from a heterogeneous registry, while the graph fixes the predecessor relation and handoff representation. This separates planning from execution.

## 8.2 Agent Harnesses and Self-Evolution

- A harness is "the execution policy around a language model": initial context, reasoning and action loop, tool interfaces, memory access, iteration limits, verification rules, recovery behavior. ReAct [74] and SWE-agent [73] show the loop and the agent–computer interface matter; harness engineering covers both [67].
- Partial methods: GEPA evolves prompts with the agent program fixed [1]; ADAS searches agent designs [24]; AFlow generates workflow programs before deployment [78]; AgentSquare recombines four modules (planning, reasoning, tool use, memory) [56]. Improvements do not imply a reusable representation across harnesses or agent families.
- Open-ended evolution: Darwin Gödel Machine edits its own implementation [77]. Growing Harness keeps the model and tools frozen and uses an offline optimizer on execution traces and diagnostic artifacts (evaluator feedback, errors unavailable to the deployed harness) [34]; development and service run in separate loops, and specialist harnesses are reused. Remaining problem: credit assignment, and without a stable edit vocabulary and fixed screening protocol a patch may have unclear causal effect or not transfer.
- MAP-Elites keeps elites across behavior cells [43]. HarnessBank applies it with a semantic gene bank, diagnosed failure categories, recombination and gated verification [39]; screening checks that the intervention activates, that score comparison is paired on the same tasks, and that the gain passes an operational threshold.
- Raven: the harness is split into Memory, Planning, Capability and Action strategy interfaces; the dev loop searches and screens, then freezes the harness; the Host Agent still chooses and composes model–harness pairs. This distinguishes Raven from prompt-only optimization, workflow synthesis and unrestricted self-editing.

## 8.3 Long-Term Memory for Agents

| System | Principle |
|---|---|
| Survey [25] | Separates factual, experiential and working memory; memory is more than a vector store |
| MemGPT [48] | Model as operating system moving information between memory tiers |
| Generative Agents [49] | Record observations, retrieve episodes, periodically reflect |
| A-MEM [72] | Network of linked note cards |
| Zep [54] | Temporal knowledge graph with source and validity information |
| Mem0 [11] | Two-phase extraction and update pipeline; hierarchical memory left to future work |
| MemoryOS [27] | Short-term, mid-term and long-term personal memory by conversational time scale |
| MemOS [37] | By substrate: plaintext, activation, parameter memory |
| MIRIX [65] | Procedural memory alongside other types in one multi-agent system |
| Letta [33] | Sleep-time asynchronous consolidation so foreground requests do not wait |
| EverOS [23, 15] | Extraction, consolidation, retrieval; user track (profiles, episodes) and agent track (cases, experience-derived skills); asynchronous writes; host-selectable retrieval adapters |

- Observation: "a memory write and a task dependency remain different kinds of relation"; a record may describe a previous attempt without being a required predecessor.
- Raven usage: on a user-facing call the host may add a lexical profile slice and selected EverOS user memories; for a specialist, the adapter retrieves agent cases and skills within that agent's scope. The collaboration layer decides visibility per invocation, the prompt marks retrieved text as untrusted context, worker session records can be stored for later extraction, and predecessor artifacts stay in the artifact ledger.

## 8.4 Skill Acquisition, Retrieval, and Evolution

- Skills sit between one-off tool calls and general harness changes. Voyager learns executable code skills [62]; the Agent Skills spec standardizes a lightweight SKILL.md with name, description and on-demand loading [2]; ExpeL stores natural-language insights [79]; SkillWeaver refines web-interaction procedures [80]; LATM treats tool construction and selection as central [5].
- Open-skill corpus problems: duplicate names, near-duplicate bodies, malformed metadata, unsafe instructions, descriptions not matching implementation. SkillCorpus uses source collection, structural filtering, semantic deduplication, quality and safety judgments, release admission and retrieval artifacts [64]; its reference stack rewrites the request, retrieves and reranks, and lets an LLM pick a bounded number of full skill bodies. A high retrieval score alone does not show a procedure is executable or appropriate.
- Maintenance: Memp separates construction, retrieval and update [16]. Persistent skills need versioning, supporting cases and a policy for rejecting regressions.
- Raven: one task-aware selection path over local skills, memory-derived skills and SkillHub; fuse hits by name, keep provenance, bounded retrieval and body budgets, compatibility gate before injection. Updates are separate: an execution case enters EverOS, clustering and skill operators propose new or revised procedures, and persisted revisions become selectable after indexing; retrieval continues while revisions are pending.
- Synthesis: orchestration decides which executor runs and which artifacts it receives; harness evolution changes how it reasons, uses tools and recovers; memory preserves user context and agent experience; Skill Forge exposes procedures to future runs. Boundaries: "Memory records remain distinct from graph edges, skill selection remains distinct from tool permission, and harness updates remain distinct from the host's routing policy." Evaluation reports planning, harness adaptation, specialist execution and skill reuse as separate capability levels.

## 9 Conclusion and Future Work

- Raven is an open-source multi-agent ecosystem treating each executable model–harness pair as a unit of intelligence that can be constructed, improved through experience and composed. The Host Agent organizes native and third-party agents through explicit task dependencies.
- Theory: sufficient conditions under which composition expands reliable task coverage beyond the individual available agents under a shared resource budget, accounting for planning and coordination costs.
- Evaluation: on MAOB, Raven is first on all four planning metrics under both backbones; Exact Match improves over the strongest baseline by 10.4 and 10.5 points. Four native specialists are evaluated (research, software engineering, visual design, sustained operation). HarnessBank experiments show harness adaptation with a frozen backbone; SkillCorpus experiments show a curated skill library improves Raven on three benchmarks, with larger gains than OpenClaw on two.
- Future: a Raven instance per device or environment, coordinated via A2A protocols (exchange capabilities, delegate tasks, return results), each agent managed by its local instance. Connected, they form an "All-Domain Collaboration Network" working as a persistent AI assistant: connected memory systems, transferred task context, synchronized progress, user preferences informing coordination, harness evolution and skills supporting adaptation. End-to-end evaluation will measure task success, continuity of user experience and coordination cost.

(The chunk's tail is the start of the reference list, [1]–[19], not summarized here.)

**Covers:** end of Section 8.1 through 8.4, Section 9 (Conclusion and Future Work), and references [1]–[19] (paper pp. 56–60)
