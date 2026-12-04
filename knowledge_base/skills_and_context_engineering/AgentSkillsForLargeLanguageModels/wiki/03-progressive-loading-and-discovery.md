> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Progressive Loading and On-Demand Discovery of Relevant Skills
**In one sentence:** Agent Skills use three-level progressive disclosure plus on-demand tool discovery, programmatic tool calling, and a two-phase execution lifecycle to keep context small while keeping deep procedural knowledge available, with MCP as the complementary connectivity layer.
## Key points
- Level 3 (Resources: scripts `.py`/`.sh`, reference docs/pdfs, assets/templates) is only loaded if explicitly called by Level 2 instructions, enabling access to arbitrarily deep procedural knowledge.
- The defining innovation is three-level progressive disclosure: Level 1 is a table of contents, Level 2 is the chapter content, and Level 3 supplies the technical appendices.
- On-demand grammatic discovery of relevant tools from large registries reports token-overhead reductions of up to 85% relative to pre-loading tool definitions.
- Programmatic tool calling (executing tools via code rather than structured JSON) reports accuracy improving from 79.5% to 88.1% on Opus 4.5 in the reported benchmark.
- Tool Learning lets the model study tool documentation to improve invocation quality, addressing discovery/invocation as skill libraries grow.
- Skill execution is two-phase: (1) instructions plus required resources are injected as a hidden (meta) message visible to the model but not the UI, and (2) the execution context is modified with pre-approved tools/permissions before the agent proceeds.
- Skills modify the agent's preparation (context + permissions), not its output directly, which distinguishes them from function calls where the tool produces a result.
- MCP (launched November 2024, donated to the Agentic AI Foundation in December 2025) complements skills: skills provide procedural knowledge while MCP provides tool connectivity (see Table 1).
---
## Progressive disclosure architecture (Figure 1)
Figure 1, "Progressive disclosure architecture of Agent Skills," states that information is loaded in three stages to minimize context window consumption while maintaining access to arbitrarily deep procedural knowledge; token estimates are approximate per-skill averages, adapted from Zhang, Lazuka, and Murag [37].

| Level | Content | Loading rule |
|---|---|---|
| LEVEL 3: RESOURCES (Dynamic Loading) | Scripts (`.py` / `.sh`), Reference (docs / pdfs), Assets (templates) | Only loaded if explicitly called by Level 2 instructions |

As Zhang et al. articulate: building a skill is "like putting together an onboarding guide for a new hire" [37]. Level 1 serves as a table of contents; Level 2 provides the chapter content; Level 3 supplies the technical appendices.

## On-demand discovery and tool invocation
The chunk lists three features for efficient discovery and invocation as skill libraries grow:

1. Grammatic discovery of relevant tools from large registries, with unbounded cost noted in the fragment, and the cited technical report reporting token-overhead reductions of up to 85% relative to pre-loading tool definitions.
2. Programmatic Tool Calling, where the model executes tools via code rather than structured JSON, with reported accuracy improving from 79.5% to 88.1% on Opus 4.5 in the reported benchmark.
3. Tool Learning, which allows the model to study tool documentation and improve invocation quality.

## Skill execution lifecycle (§3.2)
When a user request matches a skill's description, the agent triggers a two-phase execution. First, the skill's instructions and any required resources are injected into the conversation context as a hidden (meta) message — visible to the model but not rendered in the user interface. Second, the agent's execution context is modified: pre-approved tools (e.g., specific bash commands, file read/write permissions) are activated, and the agent proceeds with the enriched context to complete the task.

Critically, skill execution modifies the agent's preparation, not its output directly. This distinguishes skills from function calls, where the tool produces a result. A skill reshapes what the agent knows and can do before it generates its response.

## The agentic stack: Skills and MCP (§3.3)
The Model Context Protocol (MCP), launched in November 2024 [2] and donated to the Agentic AI Foundation in December 2025 [5], provides a complementary layer. MCP standardizes how agents connect to external data sources and tools.

Table 1. Comparison of Agent Skills and MCP as complementary layers of the agentic stack.

| Dimension | Agent Skills | MCP |
|---|---|---|
| Primary role | Procedural knowledge | Tool connectivity |
| Unit | Directory w/ SKILL.md | Server w/ endpoints |
| Loaded by | Agent on trigger | Client on config |
| Modifies | Context + permissions | Available tools/data |
| Persistence | Filesystem-based | Session-based |
| Spec status | Open std (Dec 2025) | Linux Found. (Dec 2025) |

**Covers:** on-demand discovery and progressive context loading of relevant skills (Figure 1; §§3.2–3.3; Tables 1–2 context in chunk 03-on-demand-grammatic-discovery-of-relevant)
