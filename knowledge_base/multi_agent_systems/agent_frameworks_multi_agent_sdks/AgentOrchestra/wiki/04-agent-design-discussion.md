> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]

# Agent Design Discussion: Why Agents, Tools, and Their Transformations Are Core to TEA

**In one sentence:** The chunk argues agents must be a core TEA pillar because they mediate internalizable versus non-internalizable tools, supply memory, grounding, and autonomy, while tools extend and hierarchize action and all six agent/tool/environment transformations plus self-evolution make the system modular, governable, and general-purpose.

## Key points

- Some symbolic tools (math reasoning, structured text formatting, code generation/debugging, JSON formatting, logical inference, grammar correction) can be internalized into LLM parameters via RL/SFT, while tools tied to physical devices (keyboards, mice, robotic arms), external infrastructures (databases, APIs), or proprietary rigid-protocol software remain non-internalizable.
- VLA (Black et al., 2025) mapping perception to actions and post-GPT-5 CFG-constrained function calling (OpenAI, 2025) are compromises/syntactic constraints adapting outputs to environmental action spaces, not true internalization.
- In TEA, memory is placed at the infrastructure layer rather than as a core protocol component, on the expectation LLMs may internalize memory mechanisms, so external memory is a transitional solution for continuity and experiential learning across sessions.
- Agents bridge the LLM "virtual world" into grounded execution by translating abstract reasoning into concrete actions and validating against environmental feedback, and add autonomy via subgoals, planned sequences, and adaptive replanning.
- Tools extend the operational boundary (from hammers, keyboards, robotic arms to databases, APIs, code execution engines), form a hierarchy from atomic actions ("clicking a button", "moving one step") to compound tools ("opening a file", "conducting a search") to strategy-like constructs ("writing a report", "planning a trip", "completing a financial transaction"), and shift along a fluid tool/ability boundary into a "core capability layer" plus an "extended layer".
- Six transformations are motivated: A2T (agent folded into black-box tool, e.g. "deep research agent" into "research tool"), T2A (tools as operational actuators, e.g. SQL query and visualization tools executing "analyze the database and generate a report"), E2T (raw actions into typed plannable toolkit with pre/postconditions), T2E (scattered tools into stateful environment, e.g. code editing/compilation/debugging), A2E (agent as environment, e.g. "market agent", navigation agent, human edits as feedback), and E2A (environment as agent, e.g. opponent traffic, smart-city manager, dungeon opponent).
- Self-evolution is motivated because static prompts, tools, and coordination policies grow brittle under shifting tasks and evolving environments, so TEA couples refinement from execution feedback with version management, tracing, lineage, reproducibility, audit, and rollback, amortizing cost by reusing evolved components.

---

## Agents: internalizable vs non-internalizable tools

Some tools "can indeed be absorbed into LLMs, particularly those whose logic can be fully simulated in symbolic space, whose inputs and outputs are representable in language or code, and whose patterns fall within the training distribution (for example, mathematical reasoning, structured text formatting, code generation, and debugging)."

> "For example, early LLMs struggled with JSON output formatting and code reasoning, often requiring external correction or checking tools, but reinforcement learning (RL) and supervised fine-tuning (SFT) have progressively enabled such capabilities to be internalized."

In contrast, many tools "remain non-internalizable because they are intrinsically tied to environmental properties," including physical devices (keyboards, mice, robotic arms), external infrastructures (databases, APIs), and proprietary software with rigid protocols. Two illustrations:

- Vision-language-action (VLA) (Black et al., 2025) maps perceptual inputs directly into actions, but actions "must still be aligned with the discrete action spaces of environments," which is "not a fundamental internalization but a compromise."
- The upgraded function calling after GPT-5 with context-free grammar (CFG) (OpenAI, 2025) outputs structured rule-based actions conforming to external requirements, but "remains a syntactic constraint on model outputs, effectively providing a standardized interface to external systems rather than a truly internalized ability."

Agents therefore mediate the boundary: internalize symbolic tools to enhance reasoning/self-correction while orchestrating non-internalizable tools externally.

**Covers:** pp. 13–14, tool internalization boundary (VLA, CFG function calling).

## Agents: memory and learning extension

> "Memory and learning extension. Another crucial motivation for agents lies in their capacity to overcome the intrinsic memory limitations of LLMs."

Due to restricted context windows, LLMs struggle with continuity and cross-session accumulation; agents add external memory systems storing, retrieving, and contextualizing past experiences to simulate long-term memory and refine strategies. However, "in the TEA Protocol, memory is not defined as a core protocol component but is instead positioned at the infrastructure layer," anticipating LLMs may internalize memory into parameters, so "while memory expansion is indispensable for today's agents, it may represent a transitional solution rather than a permanent defining element of agency."

**Covers:** pp. 13–14, memory and learning extension.

## Agents: bridging virtual and external worlds, autonomy and goal-directedness

LLMs encode a "virtual world" in parameters for internal simulation, but without an external interface simulations stay "trapped in closed loops of self-referential inference." Agents "translate the abstract reasoning of LLMs into concrete actions, validate outcomes against environmental feedback, and close the loop between perception, reasoning, and execution," turning "purely linguistic engines into operationally grounded components."

On autonomy: LLMs are reactive to prompts, while agents are proactive — formulating subgoals, planning sequences, adapting to environmental change and task progress — which "elevates agents from passive tools into active participants in problem solving" and is essential for multi-agent collaboration on open-ended tasks.

> "Taken together, these motivations highlight why agents must be modeled as a core pillar of the TEA Protocol. ... it is agents that integrate reasoning, memory, tool usage, and autonomy into cohesive systems of action."

**Covers:** pp. 13–14, bridging worlds and autonomy motivations; agents-as-pillar summary.

## A.1.3 Tool: extending the operational boundary

> "Within the TEA Protocol, the decision to treat tools as a core component alongside environments and agents extends far beyond a matter of convenience in terminology."

Tools encapsulate/operationalize environment action spaces and extend agent capabilities; without them agents are confined to abstract planning or primitive actions and environments remain passive backdrops. The primary function is expanding operational scope beyond model parameters and primitive environment actions: "From physical devices such as hammers, keyboards, and robotic arms to virtual infrastructures such as databases, APIs, and code execution engines, tools multiply the modes through which agents can influence their environments." Complex objectives decompose into modular reusable operations, making solving more efficient and adaptable; tools "act as multipliers of agency."

**Covers:** A.1.3 opening and extending-the-boundary (p. 14).

## A.1.3 Tool: hierarchy and abstraction

Tools are hierarchical: lowest level atomic environmental actions ("clicking a button", "moving one step"); combined into higher-level compound tools ("opening a file", "conducting a search"); further into strategy-like constructs ("writing a report", "planning a trip", "completing a financial transaction"). Each level reuses the previous; higher-level semantic labels aid interpretability, transparency to humans, predictability to other agents, and reduce planning load since one high-level invocation "can encapsulate dozens or hundreds of low-level steps." In multi-agent systems, high-level tools serve "as a lingua franca, facilitating coordination and collaboration."

**Covers:** A.1.3 hierarchy and abstraction (pp. 14–15).

## A.1.3 Tool: boundary, evolution, portability, intelligent tools

Boundary between tools and agent capabilities is dynamic: logical inference, grammar correction, structured text formatting, and code generation once needed external support but were subsumed into intrinsic skills, so the tool/ability line is "fluid and shaped by the trajectory of model development," while robotic-arm manipulation, database queries, and API interactions stay external. This yields a "core capability layer" (internalized skills) and an "extended layer" (external tool use).

Evolution and portability: tools evolve (code execution into "static code analysis," "automated test generation," "continuous deployment"; rudimentary tools into pipelines) and are portable (a summarization tool reused from news articles to literature reviews), so TEA emphasizes modularization and standardization.

Toward intelligent tools: traditional tools are passive and invoked-only, but advanced tools gain perception, analysis, and limited decision-making — e.g. "an advanced debugging tool may not only check code upon request but also proactively scan for hidden vulnerabilities, propose optimizations, and even prioritize issues based on estimated risk" — becoming semi-agentic collaborative partners that "blur the line between tools and agents."

> "In summary, tools serve as both encapsulations of environmental action spaces and as extensions of agent capabilities."

**Covers:** A.1.3 boundary, evolution/portability, intelligent tools and summary (pp. 15–16).

## A.2 Transformation relationships: A2T and T2A

Boundaries are fluid: "one entity temporarily assume the role of another in order to achieve modularity, scalability, and seamless collaboration," beginning with bidirectional agent–tool conversions.

Agent-to-Tool (A2T) compresses complex agent reasoning into reusable tool interfaces, folding internal logic "into a black-box tool interface" with clear input/output, trading autonomous identity for modularity, interoperability, and scalability. Three perspectives: modularization/encapsulation of the perception–reasoning–execution chain; role semantics (autonomous entity perceiving, goal-setting, adapting vs functional unit performing only when invoked, avoiding overhead/conflict by keeping "autonomous cores" plus "functional components"); and composability/reusability (a "deep research agent" planning searches and summarizing becomes a "research tool" receiving a query and returning results).

Tool-to-Agent (T2A) incorporates tools as the "operational actuators" executing abstract plans, with agents setting goals and reasoning while tools handle concrete environment operations. Three dimensions: bridging reasoning and execution to close the task loop (planning agent's "analyze the database and generate a report" grounded by SQL query and chart-rendering tools, completing the perception–reasoning–execution–feedback loop); reducing cognitive/computational burden (data-analysis agent invokes SQL tools instead of implementing parsing/execution/optimization); and modularity/extensibility (writing agent adds grammar checkers, translation tools, image generators without altering core reasoning).

**Covers:** A.2 intro; A2T and T2A motivations (pp. 16–17).

## A.2 Transformations: E2T and T2E

Environment-to-Tool (E2T) abstracts raw environment action space into a structured standardized toolkit sharing context and causal constraints, enabling higher-level planning over fragmented primitives. Three dimensions: interaction consistency and planability (typed actions with preconditions/postconditions forming a "plannable interface layer"); semantic alignment and composability (standardized I/O, error handling, invariants enabling macro-tools and cross-domain transfer); and unified security/operability (permission control, compliance boundaries, execution logs, performance optimization for governability and observability).

Tool-to-Environment (T2E) elevates independent tools into an environment abstraction with shared state and contextual rules, enabling sequential decision-making and long-term planning — e.g. code editing, compilation, and debugging encapsulated as a programming environment preserving state consistency. Three aspects: from stateless function calls to stateful spaces preserving history and precondition–postcondition constraints; enhanced compositionality/planning (toolsets as interconnected action spaces building "design–implement–test–deploy" pipelines); and unified governance/scalability (access control, compliance, logging, monitoring).

**Covers:** E2T and T2E motivations (pp. 17–18).

## A.2 Transformations: A2E and E2A

Agent-to-Environment (A2E) redefines an agent as an interactive environment exposing states, rules, and feedback, turning internal reasoning into operational constraints for hierarchical modeling. Three dimensions: layered/modular design (a "market agent" abstracted as an environment with trading rules, asset states, dynamic pricing serving trader agents); training/transfer (well-trained agent, e.g. navigation agent exposing route planning and obstacle feedback, reused as a stable challenging environment); and human-in-the-loop/rule modeling (humans as environments whose preferences and constraints appear as feedback, e.g. human edits/suggestions guiding iterative writing refinement).

Environment-to-Agent (E2A) elevates passive state/action containers into reasoning, deciding, proactive components. Three dimensions: realism/challenge in training (passive traffic simulation upgraded into an opponent agent generating unpredictable vehicle behaviors); adaptive coordination/cooperation (smart-city simulation as an agent managing traffic, energy, policies with transportation/energy agents); and expanded functional scope (passive dungeon maps/rewards becoming an opponent agent strategizing, adapting difficulty, tailoring to player behavior).

**Covers:** A2E and E2A motivations (pp. 18–19).

## A.3 Motivation for the self-evolution module

> "General purpose agents operate under shifting task distributions, evolving environments, and expanding tool ecosystems. In this setting, treating prompts, tools, and coordination policies as static assets can lead to accumulated brittleness, where small interface changes, unseen task patterns, or environment specific constraints cause cascading failures."

This motivates a protocol-level self-evolution mechanism refining agent-associated components from execution feedback while governed. In TEA it is "coupled with version management and tracing so that each update is recorded with explicit version lineage, enabling reproducibility, audit, and rollback when an update degrades performance," with explicit boundaries/constraints as a safety and permission layer; extra computation is amortized by reusing evolved components and synthesized tools across tasks.

**Covers:** A.3 self-evolution motivation (pp. 19–20).

## A.4 Other relationships and B Comparison (basic info; agent features)

Tool typology and roles: tools vary in statefulness, contextual awareness, adaptivity, autonomy — ordinary tools (MCP-style: stateless callable functions with weak inter-tool relations, no environment-bound context); A2T (agent exposed as callable tool preserving policies/memory/coordination, with task adaptivity and limited autonomy for on-the-fly decomposition); E2T (environment action space lifted into context-aware toolkit with shared state and pre/postconditions, stronger intra-tool structure than standalone MCP tools).

Scaling selection: as ecosystems grow, TCP delegates tool families/toolkitts to agent or environment managers, inducing a tree index (category → toolkit → primitive tool) that reduces search cost and lets managers prune branches. Embedding-based retrieval assigns each tool a vector embedding from name, description, schema, and usage signals; vector similarity plus keyword filtering and hierarchical routing (tree walk + ANN search) improves recall under proliferation while reducing latency and planner load.

B Comparison (Table 6 dimensions): B.1 Basic Information — Proposer (Google's A2A for agent communication; Anthropic's MCP standardizing LLM–tool/resource interaction; TEA proposed here unifying tools, environments, agents); Core Component (TEA uniquely treats Tools, Environments, Agents as co-equal first-class components with TCP, ECP, ACP lifecycle/version management enabling self-evolution such as code evolution or prompt refinement, versus A2A's agent-messaging focus with dispersed state and tight reasoning–execution coupling, and MCP's passive stateless tools lacking state semantics, versioning, dependency models, and context inheritance); Protocol Focus (TEA's TCP for tools, ECP for environments, ACP for agents with lifecycle tracking, version histories, and evolution support such as tool/prompt/capability evolution, versus A2A messaging/coordination primitives and MCP static tool invocation without lifecycle/version management). B.2 Agent & System Features — Agent First-Class (TEA ACP full first-class agents with roles/competencies/objectives for registration/discovery/orchestration; A2A partial, agents as opaque RPC endpoints with service identifiers; MCP no agents as protocol components).

**Covers:** A.4 tool typology, hierarchical management, embedding retrieval (p. 20); B intro, B.1 proposer/core-component/protocol-focus, B.2 agent first-class up to p. 21 table header (Dimension | TEA (Ours) | A2A | MCP).

**Covers:** chunk 04-13-agents-lies-in-whether-they (pp. 13–21: agent motivations tail; A.1.3 Tool; A.2 six transformations A2T/T2A/E2T/T2E/A2E/E2A; A.3 self-evolution; A.4 tool typology and retrieval; B–B.2 comparison fragment).
