> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Design Patterns Comparison: Context Cost, Determinism, Composability, Governance
**In one sentence:** Meta-skills (Pattern-6) generate new skills at runtime with high context cost and compounding-error risk while marketplace distribution (Pattern-7) enables versioned scale at supply-chain risk, and Table 4 plus co-occurrence data (median 2 patterns, no single winner) show production systems must combine patterns across a context-cost / determinism / composability / governance trade-off space.
## Key points
- Pattern-6 meta-skills create, modify, or compose other skills at runtime (e.g., analyzing task history, generating and testing candidates against held-out tasks), distinct from offline precursors Self-Instruct [55] and CREATOR [56].
- Meta-skills let a small seed set grow into a broad library without matching human work, but risk recursive error amplification when flawed generated skills become inputs for further generation, requiring quality gates at each step (§7).
- Pattern-7 marketplace treats skills as versioned, distributable packages with dependency, compatibility, and governance metadata, exemplified by GPT Store, MCP [57], ToolLLM [58] with 16,000+ APIs, and OpenClaw [59] / ClawHub with 10,700+ skills in weeks and 200,000+ GitHub stars.
- OpenClaw combines Pattern-4 + Pattern-6 (self-generated skills via code on a four-tool read/write/edit/bash core) with Pattern-7 community distribution, creating a dual-source library of human-authored community skills alongside agent-authored local skills with full system access.
- Table 4 trade-off: meta-skill is H context cost / L determinism / L composability / L governance, while code-as-skill is L / H / H / H and marketplace is L / varies / H / M–H; context cost is tokens during active use, determinism is predictability, composability is combinability, governance is audit/permission/provenance amenability.
- Pattern co-occurrence median is 2 patterns (range 1–4): most common is Patterns 1+7 in 4 systems (HuggingGPT, MetaGPT, AutoGen, ToolLLM); 5 systems use one pattern, 12 use exactly two, and Claude Code and OpenClaw use 4 patterns as outliers.
- Skill-layer overhead (retrieval latency, instruction token consumption, multiplied multi-level composition) is abstracted as "context cost" in Table 4, but quantifying the latency-accuracy trade-off of skill-based versus skill-free agents remains an open empirical question.
---
## Pattern-6: Meta-Skills
**Covers:** §5.7

Meta-skills are skills whose purpose is to create, modify, or compose other skills. Example mechanism from chunk: "analyze an agent's task history to identify recurring patterns, generate candidate skills from those patterns, and test them against held-out tasks."

Precursors cited:

- Self-Instruct [55]: "the LLM generates new instruction-following examples that serve as training data for skill acquisition."
- CREATOR [56]: "enabling LLMs to create new tools (i.e., code functions) on demand, disentangling abstract reasoning from concrete tool implementation."
- Eureka [47]: "generates reward functions that serve as parameterizations for robotic skills, effectively creating skill specifications through code."

Scope restriction: "We cite Self-Instruct and CREATOR as precursors: they show the training-time idea of meta-skills, but they are mostly offline. We reserve Pattern-6 in the strict sense for methods that act as runtime-callable generators."

Relation to lifecycle: "Discovery (§4.1) makes the procedural gap explicit; meta-skills are the generative mechanism that fills it. These sit at different levels (lifecycle stage vs. design pattern): a meta-skill automates what would otherwise be manual discovery."

Benefit and risk (verbatim):

> "Meta-skills let a small seed set of skills grow into a broad library without requiring a matching amount of human work. The risk is recursive error amplification: if the meta-skill produces a flawed skill that is subsequently used as input for further skill generation, errors compound. Quality gates at each generation step are essential (§7)."

## Pattern-7: Plugin / Marketplace Distribution
**Covers:** §5.8

Definition: "The marketplace pattern treats skills as versioned, distributable packages with explicit dependency, compatibility, and governance metadata."

Instances:

- "The OpenAI GPT Store distributes custom GPT configurations that function as packaged skills."
- "Anthropic's Model Context Protocol (MCP) [57] defines a standardized interface for tool and skill servers, enabling third-party skill distribution with authentication and permission boundaries."
- "ToolLLM [58] demonstrates integration with over 16,000 real-world APIs, illustrating the scale that marketplace-style distribution can achieve."

OpenClaw [59] as striking example:

- "a viral agent framework built on a four-tool core (read, write, edit, bash) that treats skills as the primary extensibility mechanism."
- "community skill registry, ClawHub, grew from zero to over 10,700 published skills within weeks of launch, while the project itself surpassed 200,000 GitHub stars faster than any software repository in history [60]."
- Design philosophy: "it embraces self-generated skills (Pattern-4 + Pattern-6) by encouraging agents to extend themselves through code rather than downloading pre-built extensions."
- Combined form: "When combined with community distribution (Pattern-7), this creates a dual-source skill library: human-authored community skills alongside agent-authored local skills, both executable with full system access."

Analogy and risk (verbatim):

> "In the software ecosystem, analogous patterns include npm packages for JavaScript, pip packages for Python, and plugin systems in IDEs. The marketplace pattern enables community-driven skill creation at scale but introduces supply-chain risk: a malicious or compromised skill package can execute arbitrary actions within the agent's permission scope. OpenClaw's explosive growth and the severity of its subsequent security incidents (§7.6) provide a stark illustration of this risk. We analyze these risks in detail in §7."

## Pattern Trade-offs (Table 4)
**Covers:** §5.9, Table 4

Dimension definitions (verbatim): "Table 4 summarizes the key dimensions: Context cost measures how many tokens a pattern consumes during active use. Determinism reflects the predictability of execution outcomes. Composability captures how easily skills following this pattern can be combined into larger workflows. Governance surface indicates how amenable the pattern is to auditing, permission control, and provenance tracking."

| Pattern | Context cost | Determinism | Composability | Governance |
|---|---|---|---|---|
| 1: Metadata | L | L | M | M |
| 2: Code-as-skill | L | H | H | H |
| 3: Workflow | M | H | M | H |
| 4: Self-evolving | M | M | M | L |
| 5: Hybrid macro | M | M | M | M |
| 6: Meta-skill | H | L | L | L |
| 7: Marketplace | L | varies | H | M–H |

## Pattern co-occurrence
**Covers:** §5.9

- "Systems in our corpus use a median of 2 patterns (range: 1–4)."
- "The most common combination is Patterns 1+7 (metadata + marketplace), appearing in 4 systems (HuggingGPT, MetaGPT, AutoGen, ToolLLM)."
- "Two systems (Claude Code and OpenClaw) use 4 patterns, representing outliers."
- "Five systems use a single pattern, while twelve use exactly two."
- Interpretation: "The modest co-occurrence rates suggest the patterns capture meaningfully distinct architectural choices rather than collapsing into a single cluster."

Combination principle (verbatim): "No single pattern dominates. Production systems typically combine patterns: a marketplace-distributed plugin (Pattern-7) might use metadata-driven loading (Pattern-1) with hybrid NL+code implementation (Pattern-5) and workflow enforcement for critical steps (Pattern-3)."

## Computational overhead
**Covers:** §5.9

Verbatim: "The skill layer imposes overhead: retrieval adds latency, instruction loading consumes context tokens, and multi-level composition multiplies both. Table 4 captures this abstractly as "context cost," but quantifying the latency-accuracy tradeoff of skill-based versus skill-free agents across deployment scenarios remains an open empirical question."

**Covers:** §§5.7–5.9, Table 4 (Pattern-6 meta-skills, Pattern-7 marketplace, pattern trade-offs, co-occurrence, and overhead)
