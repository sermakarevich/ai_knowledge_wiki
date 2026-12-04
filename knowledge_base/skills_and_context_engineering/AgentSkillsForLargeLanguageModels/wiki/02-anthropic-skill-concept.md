[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Anthropic Formalized the Skill Concept
**In one sentence:** Anthropic formalized Agent Skills in October 2025 and released them as an open standard in December 2025, triggering rapid adoption (62,000+ stars in four months) and defining skills plus MCP as the emerging agentic stack where skills supply the "what to do" and MCP supplies the "how to connect."
## Key points
- Anthropic launched Agent Skills across Claude's product surface in October 2025 [7] and released it as an open standard in December 2025 [3].
- Within four months, the anthropics/skills repository accumulated over 62,000 GitHub stars, with partner-built skills from Atlassian, Figma, Canva, Stripe, and Notion in a curated directory.
- Structurally identical architectures were independently adopted by other frontier model providers, reflecting convergence on standardized packaging, distribution, and governance of procedural expertise.
- The Model Context Protocol (MCP), donated to the Linux Foundation's Agentic AI Foundation in December 2025 [5], provides the complementary infrastructure layer for connecting agents to external data and tools.
- Skill engineering (2025–present) is a higher-order abstraction over prompt engineering (2022–2023) and tool use / function calling (2023–2024): a dynamically loaded bundle of instructions, workflow guidance, scripts, reference docs, and metadata, not a single atomic function.
- Prior works (Voyager [29], CREATOR [21], Large Language Models as Tool Makers [9], Toolformer [24]) focused on model-generated skills in constrained environments, whereas Agent Skills emphasizes human-authored, portable, governed packages for production across heterogeneous platforms.
- At its core a skill is a directory containing SKILL.md with YAML frontmatter (name + description); only metadata (~30 tokens / skill, typically a few dozen tokens) is pre-loaded, with the full body (200–2k tokens) loaded on trigger and scripts/docs/assets loaded on demand.
---
## Formalization and rapid convergence
**Covers:** Anthropic's formalization of the skill concept (October)

Anthropic formalized this concept in October 2025 with the launch of Agent Skills across Claude's product surface [7], followed by its release as an open standard in December 2025 [3].

| Signal | Detail |
|---|---|
| Launch | Agent Skills across Claude's product surface, October 2025 |
| Open standard | December 2025 |
| Adoption | anthropics/skills repo: over 62,000 GitHub stars within four months |
| Partners | Atlassian, Figma, Canva, Stripe, Notion (curated directory) |
| Convergence | Structurally identical architectures independently adopted by other frontier model providers |

> "as agents move from research prototypes to production deployments, the industry needs standardized mechanisms for packaging, distributing, and governing procedural expertise."

## From prompt engineering to skill engineering
Three paradigms of LLM capability extension:

| Paradigm | Period | Mechanism |
|---|---|---|
| Prompt engineering | 2022–2023 | Carefully crafted instructions elicit zero-shot/few-shot behaviors, but prompts are "ephemeral, non-modular, and difficult to version or share" |
| Tool use and function calling | 2023–2024 | Models invoke external APIs, but "each tool is atomic — a single function with defined inputs and outputs. Tools execute and return; they do not reshape the agent's understanding of a task." |
| Skill engineering | 2025–present | Higher-order abstraction: "a bundle that can include instructions, workflow guidance, executable scripts, reference documentation, and metadata, all organized to be dynamically loaded when relevant" |

> "many real-world tasks require not a single tool call but a coordinated sequence of decisions informed by domain-specific procedural knowledge."

Example given [37]: a PDF-processing skill "does not merely expose a 'fill form' function; it teaches the agent how to approach PDF manipulation, which libraries to use, what edge cases to handle, and what code to execute."

## Relationship to prior work
Several foundational works anticipated the skill paradigm:

- Voyager [29]: skill library for embodied agents in Minecraft, where LLM-generated programs were stored and composed for increasingly complex tasks.
- CREATOR [21] and Large Language Models as Tool Makers [9]: LLMs could create their own tools.
- Toolformer [24]: self-taught tool use.

Distinction: "these works focused on model-generated skills in constrained environments. The Agent Skills paradigm, by contrast, emphasizes human-authored, portable, and governed skill packages designed for production deployment across heterogeneous agent platforms."

## Scope and methodology
The survey searched arXiv, ACL Anthology, NeurIPS/ICML/ICLR proceedings, and official technical publications using queries centered on "agent skills," "skill library," "LLM tool use," "computer-use agent," and "Model Context Protocol."

It explicitly excludes earlier surveys' coverage of general LLM agent architectures and broad tool-use taxonomies, focusing on the skill abstraction layer and its immediate ecosystem. Because skill packaging first matured in software-facing agent environments, the deployment section gives computer-use agents (CUAs) extended treatment — treated "as a representative stress case rather than the full boundary of the paradigm."

The survey claims to be "the first to provide a focused treatment of the agent skills paradigm" (vs. surveys on LLM agents broadly [18, 20], tool use [23], GUI agents [12, 38]), with contributions: (1) architecture incl. progressive disclosure, SKILL.md, MCP relation (Section 3); (2) taxonomy of acquisition (RL, autonomous exploration, compositional synthesis, human-authored packaging) (Section 4); (3) deployment settings emphasizing CUA stack (Section 5); (4) first consolidated treatment of skill security plus Skill Trust and Lifecycle Governance Framework (Section 6); (5) seven open challenges and research agenda (Section 7).

## Architectural foundations: the SKILL.md specification
"At its core, a skill is a directory containing a SKILL.md file with YAML frontmatter that specifies a name and description."

- Level 1 — Metadata (always loaded): YAML frontmatter pre-loaded in system prompt; "typically a few dozen tokens"; figure labels "~30 tokens / skill". Example: `name: pdf-processing`, `description: Extract text and fill forms...`; user query example: "Fill out this PDF" → skill router semantic match → trigger.
- Level 2 — Instructions (loaded on trigger): full SKILL.md body, "200 - 2k tokens", "injects full SKILL.md body and modifies execution context."
- Additional resources (scripts, reference docs, assets) reside in subdirectories and "are loaded on demand [37]."

Effect: "large skill libraries without context penalty."

## Skills and MCP: orthogonal layers
MCP connects agents to external data and tools "via a JSON-RPC 2.0 protocol with three primitives: tools (model-invoked functions), resources (application-controlled data), and prompts (user-invoked templates) [19]."

> "Skills and MCP are not competing standards but orthogonal layers of an emerging agentic stack (Table 1)."

> "A skill might instruct the agent to use a particular MCP server, specify how to interpret its outputs, and define fallback strategies if the connection fails. Skills provide the procedural intelligence; MCP provides the connectivity."

Summary formula from the chunk: "skills supply the 'what to do' and MCP supplies the 'how to connect.'"

## Advanced tool use integration
"Anthropic's November 2025 release of Advanced Tool Use features [6] introduced three mechanisms that deepen the skill–tool integration: (1) a Tool Search Tool that enables pro-" [chunk truncates here].

**Covers:** Anthropic's formalization of the skill concept (October)
