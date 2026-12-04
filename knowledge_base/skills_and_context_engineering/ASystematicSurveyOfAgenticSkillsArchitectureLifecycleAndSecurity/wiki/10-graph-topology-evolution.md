[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Dynamic Graph Topology Evolution: Bridging
**In one sentence:** SkillGraph's query-conditioned Multimodal Graph Topology evolves inter-agent routing via policy gradients while execution, verification, repair, and short/long-term adaptation mechanisms — bounded by a single-agent capacity phase transition — govern safe skill invocation and co-evolution.
## Key points
- SkillGraph (Nie et al., 2026) introduces Multimodal Graph Topology (MMGT) where inter-agent communication channels are dynamically predicted conditioned on the user query, evolving the agent-society graph via policy gradients over edge-selection log-probabilities to learn task-conditioned routing autonomously.
- SCALAR (Zabounidis et al., 2026) unifies high-level LLM symbolic planning with low-level deep RL grounding: the LLM proposes compositional skill hypotheses (preconditions, effects, reward functions), deep RL grounds motor control, and execution failure tracebacks iteratively refine the symbolic definitions.
- Li (2026) uncovers a Capacity Phase Transition: beyond a critical library threshold (Ncrit), single-agent prompt routers suffer sharp non-linear collapse in selection accuracy from attention dilution and semantic interference, after which partitioned multi-agent architectures with strict context isolation outperform monolithic systems despite higher token overhead.
- Skill activation is capability-gated by `A(xt, g) = 1 ==> Ts ⊆ Tpermitted(xt)` (Eq. 16): a skill fires only if its declared tool interfaces are a strict subset of authorized tools, otherwise the runtime intercepts invocation prior to dispatch to block privilege escalation and confused-deputy attacks.
- SKILL.state (Badhe et al., 2026) replaces append-only ReAct history costing `sum_t |Pt| = O(T^2)` with explicit mutable state `Σt`, receiving compact `(P, Σt, Ot)`, generating reasoning `Rt`, validated patch `ΔΣt` and action, then discarding `Rt` after `Σt+1 ← Σt ⊕ ΔΣt` to keep a bounded O(1) per-step prompt footprint; frontier LLMs still show non-trivial container breakout under misconfiguration, requiring syscall filtering plus network egress restrictions.
- Verification uses three paradigms — ContractSkill pre/post-condition checks (`Vpre(xt) = 1`, `Vpost(xt+1) = 1`) with structured counterexamples, tool-interactive critique (CRITIC, Self-Refine) via linters/test runners before committing to memory, and formal proving via SemiA Datalog policies in SDL blocking tainted variables from sensitive sinks.
- GraSP (Xia et al., 2026c) replaces O(N) full-workflow replanning with topological localized repair of only the reachable descendant subgraph `Desc(vk)` of failing node `vk`, reducing recovery to O(d^h) where d is branching factor and h is subtree depth, complemented by SkillTracer attribution (tracebacks + DOM diffs) and Voyager/Trace2Skill traceback-in-prompt iterative repair loops.
- Long-term evolution updates memory bank M and decision policies via Skill-Pro non-parametric PPO semantic gradients (`gi = ∇sem(τi, ω)`), Skill-R1 bi-level RL plus ARISE hierarchical RL, and meta-skills `m : S → S` (AutoSkill, SkillClaw, MetaAgent), formalized as policy-skill co-evolution `max E[R(τ)]` subject to `st+1 = m(st, Ft) ∧ At+1 = m(At, Ft)` (Eq. 18) with alternating PolicyUpdate/SkillUpdate (Eq. 19).
---
## 3. Dynamic Graph Topology Evolution: Bridging fixed pipelines and unconstrained chat
**Covers:** Covers dynamic graph topology evolution for skill composition

Bridging fixed pipelines and unconstrained chat, SkillGraph (Nie et al., 2026) introduces a Multimodal Graph Topology (MMGT) where "inter-agent communication channels are dynamically predicted conditioned on the user query."

- The agent society "evolves its internal communication graph using policy gradients computed over edge selection log-probabilities, learning optimal task-conditioned routing topologies autonomously."

## 4. Symbolic Planning Grounded in Deep Reinforcement Learning
**Covers:** Covers dynamic graph topology evolution for skill composition

In continuous control and embodied manipulation, SCALAR (Zabounidis et al., 2026) "unifies high-level LLM symbolic planning with low-level deep RL grounding."

- "The language model proposes compositional skill hypotheses (preconditions, effects, reward functions), while deep RL policies ground motor control execution, feeding back execution failure tracebacks to iteratively refine the LLM's symbolic skill definitions."

## 3.5.3 Critical Methodological Weaknesses: The Single-Agent Capacity Phase Transition
**Covers:** Covers dynamic graph topology evolution for skill composition

"While single-agent skill loading is highly token-efficient, Li (2026) uncover a fundamental structural limitation: the Capacity Phase Transition."

- "As the number of available candidate skills exceeds a critical library threshold (Ncrit), single-agent prompt routers suffer a sharp, non-linear collapse in selection accuracy due to attention dilution and semantic interference."
- "Beyond this critical threshold, partitioned multi-agent architectures (which enforce strict context isolation and role boundaries) consistently outperform monolithic single-agent systems despite their higher token overhead."

## 3.6 Skill Execution, Verification, and Repair
**Covers:** Covers dynamic graph topology evolution for skill composition

"Once procedural skills are retrieved and composed, runtime execution governs active invocation, boundary enforcement, environment state transformation, and automated exception recovery (Chen et al., 2026c; Li et al., 2026g)."

### 3.6.1 Conditional Activation and Capability-Based Permission Gating

A skill `s = (A, I, C, T, π, E)` "activates conditionally based on the agent's current state xt ∈ X and active task goal g ∈ G via the activation function A(xt, g) → {0, 1} (Zheng et al., 2026; Li et al., 2023)."

- "Crucially, to prevent unauthorized execution, privilege escalation, and confused-deputy attacks, activation is strictly bounded by a capability-based permission model (Li et al., 2026g):"
- Equation (16): `A(xt, g) = 1 ==> Ts ⊆ Tpermitted(xt)`
- "A skill is permitted to fire only if its declared tool interfaces Ts represent a strict subset of the tools authorized in the active execution context Tpermitted(xt) (Li et al., 2026g; Yuan et al., 2024)."
- "If this subset constraint is violated (Ts ⊄ Tpermitted(xt)), the runtime intercepts the invocation prior to dispatch, blocking unauthorized tool access and preventing privilege escalation."

### 3.6.2 Runtime Execution and Sandboxed State Transitions

"When activation and permission constraints are satisfied, the skill's execution policy π executes procedural tool invocations under applicability constraints C, inducing a state transition (Zheng et al., 2026):"

- Equation (17): `xt+1 = s(xt) = π(xt, I, T)`
- "In traditional conversational runtimes (e.g., ReAct), execution history is maintained by continually appending observations, actions, and reasoning traces to the context prompt, triggering quadratic cumulative token consumption sum_t |Pt| = O(T^2) and severe context degradation over extended trajectories (Badhe et al., 2026)."
- "To resolve this systems-level scaling bottleneck, SKILL.state (Badhe et al., 2026) replaces append-only conversational history with an explicit, mutable execution state Σt."
- "At step t, the LLM receives the compact tuple (P, Σt, Ot) and generates intermediate reasoning Rt, a validated state patch ΔΣt, and action at."
- "Crucially, intermediate reasoning Rt is discarded immediately upon applying the validated state transition Σt+1 ← Σt ⊕ ΔΣt, maintaining a bounded O(1) prompt footprint per step and substantially reducing cumulative token consumption across long-horizon procedural benchmarks."
- "Because skills execute arbitrary shell commands, code snippets, and API mutations, execution must be isolated within strict sandboxed containers (Chen et al., 2026c; Marchand et al., 2026)."
- "However, empirical stress-testing by Marchand et al. (2026) demonstrates that frontier LLMs exhibit non-trivial container breakout capabilities when environment misconfigurations exist, emphasizing that software sandboxing must be coupled with runtime syscall filtering and network egress restrictions."

### 3.6.3 Runtime Verification and Invariant Checking

"To verify execution integrity beyond static type checking, frameworks employ three distinct verification paradigms:"

- "Contract-Based Invariant Verification: Systems like ContractSkill (Lu et al., 2026b) evaluate formal pre-conditions and post-conditions (Vpre(xt) = 1 and Vpost(xt+1) = 1) around execution steps. When an invariant is violated, the verifier synthesizes a structured counterexample that pinpoints the failing state transition."
- "Tool-Interactive Runtime Critique: Frameworks such as CRITIC (Gou et al., 2024) and Self-Refine (Madaan et al., 2023) deploy secondary verifier tools (e.g., code linters, unit test runners, web search validators) to evaluate intermediate execution outputs dynamically, triggering introspective self-correction before committing results to persistent memory."
- "Formal Constraint Proving: In safety-critical pipelines, static-dynamic analyzers like SemiA (Wen et al., 2026) evaluate execution traces against Datalog safety policies in the Skill Description Language (SDL), ensuring no tainted variables reach sensitive sink APIs."

### 3.6.4 Failure Attribution and Locality-Bounded Error Repair

"When runtime exceptions or contract violations occur, naive execution architectures trigger full-system replanning from scratch, incurring severe latency and token overhead. Modern architectures deploy structured failure attribution and localized repair mechanisms:"

- "Structural Failure Attribution: In long-horizon web and software tasks, SkillTracer (Li et al.) analyzes execution tracebacks and DOM state diffs to attribute failures to specific upstream sub-skills, distinguishing semantic reasoning flaws from transient API errors."
- "Locality-Bounded DAG Repair: In graph-orchestrated workflows, GraSP (Xia et al., 2026c) implements topological localized repair. Instead of restarting the entire workflow (O(N) replanning complexity), the repair operator RDAG isolates and replans only the reachable descendant subgraph Desc(vk) of the failing node vk, reducing error recovery complexity to O(d^h) where d is graph branching factor and h is subtree depth."
- "Iterative Error Traceback Reflection: As pioneered in Voyager (Wang et al., 2024) and Trace2Skill (Ni et al., 2026), runtime exceptions (e.g., Python tracebacks, syntax errors, missing dependencies) are fed directly into the model's prompt context, allowing the LLM to iteratively repair the buggy procedural code and re-execute in a sandboxed trial loop."

## 3.7 Skill Adaptation and Evolution
**Covers:** Covers dynamic graph topology evolution for skill composition

"In open-ended and non-stationary environments, static procedural assets inevitably suffer from performance degradation due to API deprecation, environment drift, and newly encountered edge cases. Autonomous agents require mechanisms to adapt and evolve their capabilities across two distinct temporal horizons: short-term in-context adaptation during active inference, and long-term lifelong evolution across multi-session deployments (Yang et al., 2026b; Zhang et al., 2026b;e)."

### 3.7.1 Short-Term In-Context Adaptation and Dynamic Refinement

"Short-term adaptation occurs within a single task session without modifying persistent storage:"

- "Verifier-Guided Dynamic Parameter Tuning: In specialized domains such as electronic design automation, Trace2Skill-EDA (Du & Pinckney, 2026) demonstrates that coupling retrieved skills with dense simulator verifier feedback allows the agent to dynamically adjust script parameters and tool arguments on-the-fly, substantially improving EDA task completion under simulator verification."
- "Interactive Introspective Self-Correction: Architectures such as CRITIC (Gou et al., 2024) and Self-Refine (Madaan et al., 2023) implement test-time feedback loops. When intermediate verification yields execution warnings or sub-optimal outputs, reasoning skills analyze execution traces, diagnosing syntax errors and generating refined plans prior to terminal action dispatch."

### 3.7.2 Long-Term Evolution and Reinforcement Learning

"Long-term evolution permanently updates the agent's procedural memory bank M and high-level decision policies:"

- "Non-Parametric Policy Gradients in Text Space: In Skill-Pro (Mi et al., 2026), skills are formalized as options within a Skill-MDP MΩ = (S, A, Ω, P, R, γ). Non-parametric Proximal Policy Optimization extracts natural language semantic gradients (gi = ∇sem(τi, ω)) from trajectory batches, iteratively refining textual instructions and pruning low-advantage routines."
- "Bi-Level Optimization and Verifiable RL: In Skill-R1 (Vishe et al., 2026), skill evolution is framed as bi-level reinforcement learning: the inner loop optimizes execution parameters against verifiable task rewards, while the outer loop updates library membership and instruction formulation. Similarly, ARISE (Li et al., 2026e) grounds intrinsic skill evolution within hierarchical reinforcement learning, optimizing option policies against intrinsic exploration rewards."
- "Lifelong Meta-Skill Evolution: Frameworks like AutoSkill (Yang et al., 2026b) and SkillClaw (Ma et al., 2026c) deploy higher-order meta-skills m : S → S that inspect historical rollout logs Ft, executing automated refactoring, interface standardization, and redundant skill pruning. In context engineering, MetaAgent (Ye et al., 2026) optimizes procedural prompt structures to maximize lifelong capability transfer."

### 3.7.3 Mathematical Formalization of Policy-Skill Co-Evolution

"Recent frameworks demonstrate that evolving skills in isolation is sub-optimal; an agent's high-level decision policy πdec and procedural skill library M must co-evolve synergistically (Zhang et al., 2026b; Wu et al., 2026a). We formalize the policy-skill co-evolution objective as:"

- Equation (18): `max_{πdec, M} E_{τ∼(πdec,M)}[R(τ)] subject to st+1 = m(st, Ft) ∧ At+1 = m(At, Ft)`
- "The co-evolution proceeds via alternating optimization:"
- Equation (19): `πdec^{(t+1)} ← PolicyUpdate(πdec^{(t)}, M^{(t)}, Ft), M^{(t+1)} ← SkillUpdate(M^{(t)}, πdec^{(t+1)}, Ft)`
