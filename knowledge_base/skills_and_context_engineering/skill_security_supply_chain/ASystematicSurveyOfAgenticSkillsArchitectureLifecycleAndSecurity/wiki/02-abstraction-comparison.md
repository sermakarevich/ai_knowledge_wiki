> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Skill vs Prompt, Memory, Workflow, and Tool Abstractions
**In one sentence:** Agentic skills formalized as the six-tuple `s = (A, I, C, T, π, E)` are externalized non-parametric procedural memory distinct from always-on system prompts, retrieval-only episodic memory, fixed-graph workflows, and stateless tool calls, reached through four evolution phases and organized into a nine-phase lifecycle.
## Key points
- Agentic skills are formalized as `s = (A, I, C, T, π, E)`: activation conditions (A), procedural instructions (I), execution constraints (C), tool interfaces (T), execution policy (π), and intended effects (E).
- Unlike the system prompt (`I`, always-on, `full, every turn`), skills load conditionally on state as `metadata, then body`, implementing progressive disclosure.
- Unlike episodic memory (`E traces only`, similarity match, `retrieval only`), skills carry `A, I, C, T, π, E` and execute procedural mechanics rather than returning traces.
- Unlike Workflow/DAG (`I, π` with `A fixed at authoring`, scheduler-routed, `per node`), skills activate via `A(xt, g) → {0, 1}` with planner-guided dynamic routing.
- Unlike Tool/API calls (`T, E`, model-emits-call, stateless, `per call`, server-side), skills add constraints, policies, and activation gating over the declared tool set.
- Skill activation is permission-constrained by `A(xt, g) = 1 ⇒ Ts ⊆ Tpermitted(xt)`: a skill may fire only if its declared tool set is a strict subset of context-permitted tools.
- Externalization avoids feeding extensive procedural instructions into the context window, which `inflates inference latency and degrades accuracy`, and allows plain-text updates without expensive model retraining loops.
## Abstraction comparison (Table 1 fragment)
| Paradigm | Components | Conditional | Routing / trigger | Loading scope |
|---|---|---|---|---|
| System prompt | `I` × always-on × | × | ✓ | `full, every turn` — Yao et al. (2023b); Wei et al. (2022); Sumers et al. (2024) |
| Episodic memory | `E (traces only)` | similarity match | ✓ | `retrieval only` — Packer et al. (2023); Park et al. (2023); Zhou et al. (2026) |
| Workflow / DAG | `I, π (A fixed at authoring)` | scheduler, partial, fixed graph | ✓ | `per node` — Hong et al. (2024); Wu et al. (2024); Qian et al. (2024) |
| Tool / API | `T, E`, model emits call, stateless, server-side, schema | ✓, ✓ | ✓ (schema) | `per call` — Schick et al. (2023); Patil et al. (2024); Yuan et al. (2024) |
| Agentic skill | `A, I, C, T, π, E`, conditional on state | ✓, ✓, ✓, partial | metadata, then body | Wang et al. (2024); Yang et al. (2026b); Lu et al. (2026b); Ling et al. (2026) |
## Origins of Skill-Based Agent Design
Four phases:
1. Static prompting paradigms like ReAct, SayCan, and Inner Monologue, demonstrating that models could perform multi-step reasoning — Sumers et al. (2024).
2. Atomic tool-calling frameworks such as Toolformer, Gorilla, MRKL, APIBank, HuggingGPT, and ViperGPT, prompting language models to emit tokens representing single API calls — Schick et al. (2023); Patil et al. (2024).
3. Programmatic loops and persistent state-tracking, as seen in Voyager, MemGPT, Generative Agents, Reflexion, and Self-Refine — Wang et al. (2024); Packer et al. (2023).
4. Packaged agent skills as abstraction for SWE-Agent, MetaGPT, AutoGPT, WebArena, and Mind2Web, enabling the `secure deployment of pre-compiled directories` — Shen et al. (2024).
## Summary of Contributions
Four contributions:
1. `Formal Foundations and Mathematical Abstraction: We formalize agentic skills under a unified six-tuple abstraction s = (A, I, C, T, π, E), establishing a clear conceptual boundary that separates externalized procedural knowledge from static prompting, episodic memories, and stateless API calls (Table 1).`
2. `Procedural Skill Reference Architecture: We synthesize the procedural lifecycle across nine core phases (Discovery, Representation, Memory Storage, Dynamic Routing, Orchestration, Execution/Repair, Adaptation, Evaluation, and Security Governance), supported by ten comprehensive architectural comparison tables.`
3. `Taxonomy of Capabilities and Domains: We classify skill implementations across functional categories (Instructional SOPs, Tool Calling, Latent Reasoning, Meta-Skills) and four operational environments: Software Engineering, GUI/OS Navigation, Embodied Robotics, and Scientific Discovery (Table 9).`
4. `Ecosystems, Marketplaces, and Threat Modeling: We analyze real-world marketplace dynamics, public skill registries, empirical execution suites, and an adversarial threat taxonomy with corresponding runtime defenses.`
## Cognitive Architectures and Procedural Memory
- Memory is `broadly divided into declarative memory, which handles semantic facts, and procedural memory, which governs the procedural mechanics of task execution` — Sumers et al. (2024).
- Computational cognitive architectures model problem-solving as `a tight, iterative loop where declarative knowledge is compiled into procedural rules over time` — Sumers et al. (2024).
- Agentic skills serve as `the non-parametric procedural memory of the autonomous system`.
- `While parametric model weights represent a static semantic memory, and vector databases represent a transient episodic memory, skills provide the modular execution substrate required for repeatable tasks` — Packer et al. (2023).
- `When faced with a familiar problem, the agent retrieves the corresponding procedural skill and executes it directly, bypassing slow reasoning steps` — Sumers et al. (2024).
## Skills as Externalized Procedural Knowledge and Formal Definitions
- `Attempting to feed extensive procedural instructions directly into the context window inflates inference latency and degrades accuracy` — Chacko et al. (2026).
- Externalization enables `progressive disclosure, where the agent reads only the lightweight metadata first, loading full implementation code only during active execution` — Yuan et al. (2024).
- `Because these skills are stored as plain-text assets, they can be updated without requiring expensive model retraining loops` — Zhuang et al. (2026).
- Definition 1 (Skill): `A skill s is a reusable procedural abstraction consisting of activation conditions (A), procedural instructions (I), execution constraints (C), tool interfaces (T), execution policy (π), and intended effects (E)` — Yuan et al. (2024):
- `s = (A, I, C, T, π, E)` (2)
- Definition 2 (Agent State): `The agent state at time t is denoted as xt ∈ X, capturing conversation history, internal memory, environment observations, tool outputs, active goals g ∈ G, and retrieved documents` — Packer et al. (2023).
- Definition 3 (Skill Activation): `A skill activates conditionally based on the agent state xt and the active task goal g:` `A(xt, g) → {0, 1}` (3), `where A(xt, g) = 1 indicates that the skill should trigger, formalizing dynamic routing, contextual applicability, and planner-guided invocation` — Zheng et al. (2026).
- Capability constraint: `A(xt, g) = 1 ⇒ Ts ⊆ Tpermitted(xt)` (4); `A skill may fire only if its declared tool set Ts is a strict subset of the tools permitted by the active execution context Tpermitted(xt)` — Li et al. (2026g).
**Covers:** Covers skill vs prompt/memory/workflow/tool abstraction comparison
