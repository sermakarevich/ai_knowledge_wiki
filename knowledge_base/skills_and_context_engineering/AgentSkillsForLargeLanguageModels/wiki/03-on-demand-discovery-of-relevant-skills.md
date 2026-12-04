[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# On-Demand Discovery of Relevant Skills
**In one sentence:** As skill and tool registries grow unbounded, agents need on-demand/programmatic discovery and invocation mechanisms — reported as up to 85% token-overhead reduction and accuracy improving from 79.5% to 88.1% on Opus 4.5 — supported by a three-level progressive-disclosure architecture, a two-phase skill execution lifecycle, and the complementary Skills/MCP stack with multiple skill-acquisition modalities.
## Key points
- On-demand grammatic discovery of relevant tools from large registries addresses unbounded cost, with the cited technical report reporting token-overhead reductions of up to 85% relative to pre-loading tool definitions.
- Programmatic Tool Calling, where the model executes tools via code rather than structured JSON, is reported to improve accuracy from 79.5% to 88.1% on Opus 4.5 in the reported benchmark.
- Tool Learning allows the model to study tool documentation and improve invocation quality, addressing the bottleneck of discovering and invoking the right tools within a skill's workflow as skill libraries grow.
- The defining architectural innovation is three-level progressive disclosure: Level 1 serves as a table of contents, Level 2 provides the chapter content, and Level 3 supplies the technical appendices, with Level 3 resources (scripts `.py` / `.sh`, reference docs/pdfs, assets/templates) only loaded if explicitly called by Level 2 instructions.
- Skill execution is a two-phase lifecycle: on matching a skill description, the skill's instructions and required resources are injected as a hidden (meta) message visible to the model but not rendered in the UI, then the execution context is modified to activate pre-approved tools (e.g., specific bash commands, file read/write permissions).
- Critically, skill execution modifies the agent's preparation, not its output directly — distinguishing skills from function calls where the tool produces a result — by reshaping what the agent knows and can do before it generates its response.
- The Model Context Protocol (MCP), launched in November 2024 [2] and donated to the Agentic AI Foundation in December 2025 [5], provides a complementary layer to skills (procedural knowledge vs. tool connectivity), while skills are acquired via modalities including human authoring, RL with skill libraries, autonomous exploration, structured bases, compositional synthesis, and compilation (see tables below).
---
## Progressive disclosure architecture
Figure 1. Progressive disclosure architecture of Agent Skills. Information is loaded in three stages to minimize context window consumption while maintaining access to arbitrarily deep procedural knowledge. Token estimates are approximate per-skill averages; adapted from Zhang, Lazuka, and Murag [37].

- LEVEL 3: RESOURCES (Dynamic Loading) — Scripts (`.py` / `.sh`), Reference (docs / pdfs), Assets (templates) — Only loaded if explicitly called by Level 2 instructions.
- Verbatim: building a skill is "like putting together an onboarding guide for a new hire" [37].
- Level 1 serves as a table of contents; Level 2 provides the chapter content; Level 3 supplies the technical appendices.

## Skill Execution Lifecycle
When a user request matches a skill's description, the agent triggers a two-phase execution. First, the skill's instructions and any required resources are injected into the conversation context as a hidden (meta) message — visible to the model but not rendered in the user interface. Second, the agent's execution context is modified: pre-approved tools (e.g., specific bash commands, file read/write permissions) are activated, and the agent proceeds with the enriched context to complete the task.

Critically, skill execution modifies the agent's preparation, not its output directly. This distinguishes skills from function calls, where the tool produces a result. A skill reshapes what the agent knows and can do before it generates its response.

## The Agentic Stack: Skills and MCP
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

## Skill Acquisition and Learning
A central question in the skills paradigm is how skills are created, refined, and composed. The chunk identifies four distinct acquisition modalities, summarized in Table 2 (table body lists six rows).

Table 2. Taxonomy of skill acquisition methods for LLM agents (2025–2026). Performance metrics are from the original papers on their respective benchmarks.

| Method | Representative Work | Mechanism | Benchmark | Key Result |
|---|---|---|---|---|
| Human-authored | Anthropic Skills [37] | Manual SKILL.md | Claude products | 62k+ GitHub stars |
| RL with skill library | SAGE [31] | GRPO + sequential rollout | AppWorld | +8.9% SGC, −59% tokens |
| Autonomous exploration | SEAgent [28] | Curriculum + world model | OSWorld (5 apps) | 11.3%→34.5% success |
| Structured skill base | CUA-Skill [10] | Parameterized exec. graphs | WindowsAgentArena | 57.5% SOTA |
| Compositional synthesis | Agentic Proposing [13] | Skill library + GoT agent | AIME 2025 | 91.6% (30B solver) |
| Skill compilation | Li 2026 [15] | Multi-agent → single-agent | Multiple | Phase transition found |

### Human-Authored Skills
The most immediately impactful acquisition modality is direct human authoring. The framework is deliberately designed to make this accessible: a skill can be as simple as a Markdown file with a few dozen lines of instructions [37]. The skill-creator meta-skill within Claude Code can scaffold a new skill from a natural-language description, generating the directory structure, SKILL.md, and bundled scripts. Enterprise deployments at companies such as Atlassian, Canva, and Sentry have produced production-grade skills that encode proprietary workflows. The December 2025 partner directory launch [7] established a curation pipeline: partners submit skills that are reviewed for security and quality before inclusion. This model mirrors app store governance but with significantly lower barrier to entry, since skills are essentially structured documents rather than executable applications.

### Reinforcement Learning with Skill Libraries
SAGE (Skill Augmented GRPO for self-Evolution) [31] represents the most rigorous approach to learning skills through reinforcement. The key innovation is Sequential Rollout.

**Covers:** On-demand/programmatic discovery of relevant skills
