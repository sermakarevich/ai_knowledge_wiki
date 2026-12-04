[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Systematic Survey Overview: Agentic Skills Architecture, Lifecycle, and Security
**In one sentence:** The survey frames agentic skills as modular, externalized procedural abstractions — formalized as a six-tuple — that bridge high-level planning with deterministic execution, organized across a nine-stage lifecycle, to fix LLM agents' reliability and reusability bottlenecks on complex long-horizon tasks.
## Key points
- LLM agents are stateful systems interleaving reasoning with tool calls whose performance degrades sharply as task horizons lengthen, with losses concentrated in early-stage execution and path-resolution errors that propagate downstream (Wang et al., 2026i; Liu et al., 2026i).
- Agents rarely detect early-step errors and enter a no-recovery regime of looping or exhausting recursion limits rather than revisiting the faulty premise (Pushkin & Abbe, 2026).
- Successfully completed tasks yield no durable advantage because procedural knowledge stays locked in transcripts discarded at session boundaries, forcing re-derivation each episode.
- Neither standard remedy closes the gap: full context-window procedures incur token cost growing with the instruction set with no selective loading (Yuan et al., 2024; Gao et al., 2026), while fine-tuning writes knowledge into weights that cannot track tooling, API, and organizational changes (Zhuang et al., 2026).
- Externalized executable skills bundle activation conditions, procedural instructions, tool declarations, and executable assets into modular artifacts stored outside the model, separating high-level planning from deterministic execution (Liu et al., 2024), persisting across sessions, loading only when relevant, and revisable without retraining.
- A skill is formalized as the six-tuple s = (A, I, C, T, π, E): activation condition, procedural instructions, applicability constraints/preconditions, tools/interfaces, execution policy/control flow, and intended state transitions/post-condition effects.
- Membership requires the triad of encapsulated modularity, late-binding dynamic invocation via A(xt, g) → {0, 1} over state xt and goal g, and procedural state transformation via policy π rather than declarative facts or chronological histories.
---
## Abstract: survey scope and contribution
**Covers:** Abstract

The paper "establishes a unified systems foundation and reference architecture for the agentic skills ecosystem" (arXiv:2608.29596v2 [cs.AI] 28 Sep 2026, by Sanket Badhe, Deep Shah, Priyanka Tiwari, Nehal Kathrotia).

Quoted framing:

> "modular procedural abstractions that externalize execution knowledge into reusable, executable, and portable artifacts"

> "We formalize skills as externalized procedural knowledge bridging high-level cognitive planning with deterministic execution environments, and systematically delineate the architecture across a nine-stage lifecycle: autonomous discovery, authoring and representation formats, memory storage, dynamic retrieval and routing, composition and orchestration, execution and repair, lifelong adaptation, empirical evaluation, and security governance."

Further scope stated in the chunk:

- Examines "marketplace dynamics, public registries, and emerging adversarial threat vectors, alongside runtime verification and defense mechanisms."
- Categorizes "system implementations across software engineering, operating system navigation, embodied robotics, and scientific discovery, while highlighting critical open challenges in continual learning and benchmark realism."
- Closing claim: "This work establishes agentic skills as a foundational paradigm for building scalable, robust, and verifiable autonomous language agents."

## 1.1 Motivation: reliability and reusability bottlenecks
**Covers:** §1–§1.1

- LLM agents are defined as "stateful systems that pursue goals over many steps by interleaving reasoning with tool calls" and "a dominant approach to automating open-ended workflows (Luo et al., 2025)."
- Two bottlenecks: (1) reliability — disproportionate vulnerability to early-stage execution/path-resolution errors that contaminate subsequent reasoning; (2) reusability — "nothing accumulates" across sessions, motivating lifelong-learning frameworks (Yang et al., 2026b; Cao et al., 2026; Hu et al., 2026b).
- Paper's stated contribution: "establishes a systems framework for how that abstraction is formalized, authored, retrieved, executed, and secured."

## 1.2 What is an agentic skill: six-tuple, triad, borderline cases
**Covers:** §1.2 (through Table 1 caption)

Formalization (Eq. 1):

| Symbol | Meaning per chunk |
|---|---|
| s = (A, I, C, T, π, E) | agentic skill six-tuple |
| A | activation condition |
| I | procedural instructions or guidance |
| C | applicability constraints and environment preconditions |
| T | accessible tools and interfaces |
| π | execution policy or procedural control flow |
| E | intended state transitions or post-condition effects |

Triad membership criteria (all three required):

1. **Encapsulated Modularity:** "a discrete, externalized asset that bundles procedural logic, interface declarations T, and constraints C into an independent package" — authorable, versionable, validatable, and updatable "without altering foundation model weights or modifying global agent harness code."
2. **Late-Binding Dynamic Invocation:** unlike static runtime components permanently in the context prompt, the skill is "externalized and loaded on-demand" with inclusion in active memory "governed by the dynamic evaluation of its activation function A(xt, g) → {0, 1} over the agent's current state xt and active goal g."
3. **Procedural State Transformation:** encodes "reusable operational knowledge, dictating how to execute a task and handle potential errors through policy π, rather than recording declarative facts or logging chronological histories."

Disambiguating borderline cases (verbatim examples):

- **Prompts vs. Skills:** "A monolithic system prompt injected globally at session initialization, such as a general directive to format all responses in structured JSON, provides static agent parameterization; because it lacks modular encapsulation and late-binding retrieval, it is not a skill." By contrast, "a task-specific standard operating procedure for refactoring React components, stored in a procedural library and injected into the prompt only when frontend source code is encountered, satisfies all three criteria and represents an Instructional Skill (Ling et al., 2026)."
- **Atomic Tools vs. Skills:** "a basic web search endpoint, is a stateless functional primitive T functioning simply as an atomic tool." By contrast, "an execution wrapper that bundles this API with multi-step orchestration, state tracking, and recovery logic (such as inspecting HTTP status codes, falling back to cached archive endpoints upon request timeouts, and parsing DOM trees) autonomously manages procedural control flow, elevating it to a Tool-Execution Skill (Yuan et al., 2024; Chen et al., 2026c)."
- **Workflows and Frameworks vs. Skills:** "a hardcoded ReAct or Plan-and-Solve control loop, constitutes runtime infrastructure." But "when a composite Directed Acyclic Graph of sub-actions (such as compiling code, running unit test suites, parsing execution tracebacks, and formatting patch diffs) is serialized as an external asset, stored in a repository, and retrieved dynamically to solve a sub-goal, it functions as a modular Composite Skill (Shen et al., 2024; Xia et al., 2026c)."
- **Episodic Memory and Plans vs. Skills:** "Episodic memory acts as a passive historical log of past trajectory observations E without active execution logic, whereas transient plans represent ephemeral, single-use scratch-pads generated for the current context. Skills, by contrast, are persistent, generalized, and reusable procedural templates that endure across multi-session lifetimes (Packer et al., 2023; Sumers et al., 2024)."

Table 1 (as captioned in chunk; full table body truncated in chunk at header row):

> "Table 1: Comparison of Computational Abstractions (§1.2). Skills are the only abstraction that combines persistence, external execution, runtime composition, and modification without retraining; however, unlike workflows and typed tools, they cannot be fully verified before invocation, which is the source of the security properties analyzed in §3.9."

Header columns present in chunk: Abstraction; Components Instantiated; Persists across resets; Invoked by; Executes outside; Composable at runtime; Modifiable w/o retrain; Verifiable before use; Cost per invocation; Reference. The chunk text states: "skills represent the unique abstraction that unites persistence across resets, modular external execution, runtime composability, and non-parametric modifiability."

**Covers:** Abstract through §1.2 / Table 1 caption (chunk pp. 1–2)
