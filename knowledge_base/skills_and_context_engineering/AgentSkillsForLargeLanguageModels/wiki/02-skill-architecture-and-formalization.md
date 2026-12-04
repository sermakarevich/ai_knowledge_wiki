> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Skill Architecture and Formalization
**In one sentence:** Anthropic formalized Agent Skills in October 2025 and released it as an open standard in December 2025, defining a portable skill-package abstraction with SKILL.md plus progressive disclosure that complements MCP connectivity as the emerging agentic stack.
## Key points
- Anthropic launched Agent Skills across Claude's product surface in October 2025 [7] and released it as an open standard in December 2025 [3].
- Within four months, the anthropics/skills repository accumulated over 62,000 GitHub stars, with partner-built skills from Atlassian, Figma, Canva, Stripe, and Notion entering a curated directory.
- Structurally identical architectures were independently adopted by other frontier model providers, reflecting industry need for standardized packaging, distribution, and governance of procedural expertise.
- MCP, donated to the Linux Foundation's Agentic AI Foundation in December 2025 [5], provides the complementary infrastructure layer: skills supply the "what to do" and MCP supplies the "how to connect."
- Skill engineering (2025–present) replaces ephemeral prompts (2022–2023) and atomic single-function tools (2023–2024) with bundles of instructions, workflow guidance, executable scripts, reference documentation, and metadata dynamically loaded when relevant.
- A skill is a directory containing SKILL.md with YAML frontmatter (name and description); only metadata of typically a few dozen tokens (~30 tokens / skill) is pre-loaded, with full instructions (200–2k tokens) and subdirectory resources loaded on demand [37].
- Skills and MCP are orthogonal layers: a skill may instruct use of a particular MCP server, specify output interpretation, and define fallback strategies, while MCP exposes tools, resources, and prompts via JSON-RPC 2.0 [19].
---
## Formalization and convergence
Anthropic formalized this concept in October 2025 with the launch of Agent Skills across Claude's product surface [7], followed by its release as an open standard in December 2025 [3].

> "Within four months, the anthropics/skills repository accumulated over 62,000 GitHub stars, partner-built skills from Atlassian, Figma, Canva, Stripe, and Notion entered a curated directory, and structurally identical architectures were independently adopted by other frontier model providers."

This rapid convergence reflects:

> "as agents move from research prototypes to production deployments, the industry needs standardized mechanisms for packaging, distributing, and governing procedural expertise."

## Survey contributions
The chunk states this survey is the first focused treatment of the agent skills paradigm, distinct from surveys of LLM agents broadly [18, 20], tool use [23], and GUI agents [12, 38]. Contributions:

| # | Contribution | Section |
|---|---|---|
| 1 | Systematic analysis of the Agent Skills architecture, including progressive disclosure, the SKILL.md specification, and its relationship to MCP | Section 3 |
| 2 | Taxonomy of skill acquisition methods spanning reinforcement learning, autonomous exploration, compositional synthesis, and human-authored knowledge packaging | Section 4 |
| 3 | Critical assessment of deployment settings, emphasizing the computer-use agent (CUA) stack while situating it within broader software-engineering, web, function-calling, and embodied-agent evaluation contexts | Section 5 |
| 4 | First consolidated treatment of agent skill security, synthesizing three concurrent empirical studies, plus an original Skill Trust and Lifecycle Governance Framework mapping acquisition provenance through verification gates to graduated deployment permissions | Section 6 |
| 5 | Articulation of seven open challenges and a research agenda | Section 7 |

## From Prompt Engineering to Skill Engineering
The evolution is presented as three paradigms:

| Paradigm | Period | Mechanism / limit |
|---|---|---|
| Prompt engineering | 2022–2023 | Carefully crafted instructions could elicit zero-shot and few-shot behaviors, but prompts are "ephemeral, non-modular, and difficult to version or share" |
| Tool use and function calling | 2023–2024 | Models invoke external APIs, but "each tool is atomic — a single function with defined inputs and outputs. Tools execute and return; they do not reshape the agent's understanding of a task." |
| Skill engineering | 2025–present | Higher-order abstraction: "a bundle that can include instructions, workflow guidance, executable scripts, reference documentation, and metadata, all organized to be dynamically loaded when relevant" |

Key insight:

> "many real-world tasks require not a single tool call but a coordinated sequence of decisions informed by domain-specific procedural knowledge."

Example given:

> "A PDF-processing skill, for example, does not merely expose a 'fill form' function; it teaches the agent how to approach PDF manipulation, which libraries to use, what edge cases to handle, and what code to execute [37]."

## Relationship to Prior Work
Foundational works that anticipated the paradigm:

| Work | Contribution per chunk |
|---|---|
| Voyager [29] | Introduced a skill library for embodied agents in Minecraft, where LLM-generated programs were stored and composed to solve increasingly complex tasks |
| CREATOR [21] and Large Language Models as Tool Makers [9] | Explored the idea that LLMs could create their own tools |
| Toolformer [24] | Demonstrated self-taught tool use |

Contrast stated in chunk:

> "these works focused on model-generated skills in constrained environments. The Agent Skills paradigm, by contrast, emphasizes human-authored, portable, and governed skill packages designed for production deployment across heterogeneous agent platforms."

## Scope and Methodology
Search covered arXiv, ACL Anthology, NeurIPS/ICML/ICLR proceedings, and official technical publications using queries centered on:

- "agent skills"
- "skill library"
- "LLM tool use"
- "computer-use agent"
- "Model Context Protocol"

Scope exclusions and focus:

> "We explicitly exclude earlier surveys' coverage of general LLM agent architectures and broad tool-use taxonomies, focusing instead on the skill abstraction layer and its immediate ecosystem."

> "Because skill packaging has first matured in software-facing agent environments, our deployment section gives CUAs extended treatment; nevertheless, we treat this as a representative stress case rather than the full boundary of the paradigm."

## The SKILL.md Specification
Per Section 3.1:

> "At its core, a skill is a directory containing a SKILL.md file with YAML frontmatter that specifies a name and description."

Loading model:

| Level | What loads | When | Size |
|---|---|---|---|
| Level 1: Metadata | YAML frontmatter (`name: pdf-processing`, `description: Extract text and fill forms...`) pre-loaded in system prompt | Always loaded at startup | Typically a few dozen tokens; figure labels "~30 tokens / skill" |
| Level 2: Instructions | Full SKILL.md body with procedural instructions; injects body and modifies execution context | Only when skill is triggered (example: user query "Fill out this PDF" matched by Skill Router via semantic match) | 200–2k tokens |
| Level 3: Resources | Scripts, reference docs, assets in subdirectories | Loaded on demand | Not quantified in chunk |

Enabling claim: pre-loading only metadata enables "large skill libraries without context penalty" [37].

## Skills and MCP
MCP is described as an open standard for connecting agents to external data and tools, exposing connectivity via JSON-RPC 2.0 with three primitives [19]:

| Primitive | Control per chunk |
|---|---|
| tools | model-invoked functions |
| resources | application-controlled data |
| prompts | user-invoked templates |

Relationship:

> "Skills and MCP are not competing standards but orthogonal layers of an emerging agentic stack (Table 1)."

> "A skill might instruct the agent to use a particular MCP server, specify how to interpret its outputs, and define fallback strategies if the connection fails. Skills provide the procedural intelligence; MCP provides the connectivity."

Summary formula from chunk: "skills supply the 'what to do' and MCP supplies the 'how to connect.'"

## Advanced Tool Use Integration
Per Section 3.4, Anthropic's November 2025 release of Advanced Tool Use features [6]:

> "introduced three mechanisms that deepen the skill–tool integration: (1) a Tool Search Tool that enables pro-"

The chunk body ends mid-sentence at this point, so mechanisms (2) and (3) and further details are not present in the provided source.

**Covers:** Covers architectural foundations: SKILL.md formalization and progressive disclosure (chunk Sections 2–3.4, October 2025 formalization through Advanced Tool Use integration)
