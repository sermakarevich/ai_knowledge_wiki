[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Skill Definition and Formalization
**In one sentence:** An agentic skill is formalized as the minimal 4-tuple S = (C, π, T, R) — applicability gate, executable policy, termination condition, and callable interface — that distinguishes skills from tools, plans, memory, and prompt templates.
## Key points
- An agentic skill is defined as S = (C, π, T, R) over action space A, observation space O, goal space G, and history H = (o1, a1, ..., ot−1, at−1).
- C : O × G → {0, 1} gates whether the skill applies to the current observation and goal; implementations often use soft scores C : O × G → [0, 1] with a threshold, presented as binary as a simplifying convention.
- π : O × H → A ∪ Σ maps observations and history to primitive actions or skill invocations from library Σ, enabling hierarchical composition when π selects s ∈ Σ rather than a ∈ A.
- T : O × H × G → {0, 1} specifies when the skill has completed (successfully or not) relative to the goal, letting callers know when to resume.
- R = (name, params, returns) is the reusable callable interface specifying name, parameter schema, and return type for programmatic invocation by agent, other skills, or external orchestrators.
- The four components are claimed minimal: removing C yields a policy that cannot self-select; removing T yields a policy that cannot compose; removing R yields internal knowledge that cannot be invoked programmatically; removing π leaves metadata without executability.
- The formalization parallels Sutton et al.'s options framework (I, π, β) [10], where C corresponds to initiation set I and T to termination condition β, while R adds explicit invocability for runtime composition that RL options chosen implicitly by a meta-policy do not address.
---
## Definition 1 (Agentic skills)
> "Let an agent interact with environment E via action space A, observation space O, and goal space G. Let H = (o1, a1, ..., ot−1, at−1) denote the interaction history up to the current step. An agentic skill is a tuple S = (C, π, T, R) (1)"
- C : O × G → {0, 1} is the applicability condition, a predicate over observations and the agent's current goal.
- π : O × H → A ∪ Σ is the executable policy, implementable as natural-language instructions, executable code, a learned controller, or a hybrid thereof.
- T : O × H × G → {0, 1} is the termination condition.
- R = (name, params, returns) is the reusable callable interface.
- G may be encoded within O (e.g., as a task prompt in the observation) or passed as an explicit parameter; made explicit here for clarity.
- In orchestrator-managed architectures, C and T may be externally provided rather than skill-internal; the 4-tuple then describes the logical interface regardless of where each function is implemented.
- The formalization is deliberately representation-agnostic: "π can be a prompt template, a Python function, a reinforcement-learning policy, or a combination."

## Internal anatomy (Figure 1)
- Observations O enter the applicability gate C; the policy π produces actions A; the termination condition T determines whether to continue or halt.
- The interface R wraps the entire module as a callable API boundary.
- Goal G is typically encoded in observations O or passed as a separate task parameter; for visual simplicity, O is shown as the single input.

## Relation to options framework
- Parallels the options framework (I, π, β) of Sutton et al. [10], where C corresponds to I and T to β.
- "The interface R builds on the options framework by making skills explicitly invocable, which is necessary for runtime composition."
- "RL options are instead chosen implicitly by a meta-policy, so they do not address this requirement."

## Skills versus related abstractions (start)
- The chunk compares agentic skills with four related concepts across five dimensions: unit of reuse, execution semantics, verification surface, composability, and governance surface.
- Tools: "A tool is an atomic primitive (e.g., a web-search API or a file-write function) with a fixed interface and no internal decision-making." Prior work such as Toolformer [22] shows LLMs can learn to invoke tools autonomously, but typically at single-call level; a skill may invoke tools but adds applicability logic, multi-step sequencing, and explicit termination criteria — "the distinction resembles that between a system call and a library routine in software engineering."
- Plans: "A plan is a reasoning artifact produced by the agent to decompose a task into sub-goals." Plans are typically one-time, session-scoped, and not directly executable without further interpretation; skills persist across sessions, carry executable policies, and expose callable interfaces. "A plan may select skills, but a skill is not a plan."
- Memory: "Episodic and semantic memory systems store observations and facts for later retrieval [24], [25], [26]." Skills are a form of procedural memory: "they encode how to act, not what happened," mirroring cognitive psychology's knowing-that vs knowing-how distinction [8].

## Table 1. Concept unification: agentic skills versus related abstractions

| Abstraction | Unit of Reuse | Execution Semantics | Verification Surface | Composability | Governance Surface |
|---|---|---|---|---|---|
| Tool | Single API call | Stateless, single invocation | Input/output schema | Sequential chaining | Permission per tool |
| Plan | Task decomposition | One-time reasoning scaffold | Step consistency | Hierarchical decomposition | N/A (ephemeral) |
| Episodic memory | Stored observation | Retrieval, no direct execution | Relevance, recency | Indirect (informs reasoning) | Access control on store |
| Prompt template | Text fragment | Injected into context window | Output quality | String concatenation | Template authorship |
| Agentic skill | Procedural module | Callable workflow with termination | Outcome correctness, safety | Hierarchical, DAG, recursive | Trust tier, sandboxing, provenance |

**Covers:** Formal skill definition S=(C,π,T,R) and skill anatomy.
