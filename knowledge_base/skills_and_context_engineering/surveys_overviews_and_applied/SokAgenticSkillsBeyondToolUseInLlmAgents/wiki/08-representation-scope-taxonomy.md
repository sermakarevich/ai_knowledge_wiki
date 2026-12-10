[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Representation × Scope Taxonomy — Scope Axis
**In one sentence:** The chunk defines a Scope Axis of six scope categories based on environment and task domain, detailing single-tool skills, multi-tool orchestration, and web-interaction skills including UI fragility, alongside a Table 5 master-table excerpt mapping representative systems to pattern, representation, scope, acquisition, execution, evaluation, and governance.
## Key points
- The Scope Axis identifies six scope categories based on the environment and task domain.
- Single-tool skills orchestrate a single tool with sophisticated parameterization, error handling, and retry logic, and are the simplest scope but can exhibit non-trivial procedural complexity.
- A database query skill that handles schema variation is given as an example of non-trivial procedural complexity within a single-tool skill.
- Multi-tool orchestration skills coordinate multiple tools in sequence or parallel to accomplish a composite task, exemplified by search → extract → summarize → store.
- Web-interaction skills cover navigating web interfaces, filling forms, extracting information from web pages, and completing web-based workflows.
- Web skills are benchmarked by WebArena [1] and Mind2Web [61].
- A challenge unique to web skills is UI fragility: interfaces change frequently, breaking skills that depend on specific element selectors or page layouts, while skills encoding high-level intent ("fill in the departure field") are presented as the contrast.
- The chunk tail contains a garbled Table 5 master-table excerpt and a bleed fragment from Section 6 / 6.1 on acquisition and human-authored skills, reproduced verbatim without added interpretation.
---
## Single-tool skills
**Covers:** 5.10.2 Scope Axis — single-tool skills

> "Skills that orchestrate a single tool with sophisticated parameterization, error handling, and retry logic. These are the simplest scope but can still exhibit non-trivial procedural complexity (e.g., a database query skill that handles schema variation)."

## Multi-tool orchestration
**Covers:** 5.10.2 Scope Axis — multi-tool orchestration

> "Skills that coordinate multiple tools in sequence or parallel to accomplish a composite task (e.g., search → extract → summarize → store)."

## Web interaction
**Covers:** 5.10.2 Scope Axis — web interaction

> "Skills for navigating web interfaces, filling forms, extracting information from web pages, and completing web-based workflows. Benchmarked by WebArena [1] and Mind2Web [61]. A challenge unique to web skills is UI fragility: interfaces change frequently, breaking skills that depend on specific element selectors or page layouts. Skills encoding high-level intent ("fill in the departure field") are"

The final clause is truncated in the chunk source after "are".

## Table 5 excerpt (as present in chunk, garbled / interleaved)
**Covers:** TABLE 5. TAXONOMY MASTER TABLE : REPRESENTATIVE SYSTEMS MAPPED TO DESIGN PATTERN , REPRESENTATION , SCOPE , AND KEY CHARACTERISTICS .

The chunk interleaves this table with the scope text; reproduced here verbatim:

| System | Pattern(s) | Representation | Scope | Acquisition | Execution | Evaluation | Governance |
|---|---|---|---|---|---|---|---|
| Voyager [33] | 2, 4 | Code | Game/Robotics | Self-practice | Sandbox | Self-verify | None |
| SWE-agent [2] | 2, 3 | Code | SWE | Pre-defined | Shell exec | SWE-bench | Sandboxed |
| CodeAct [42] | 2 | Code | Multi | Pre-defined | Python exec | AgentBench | Sandboxed |
| CRADLE [40] | 4, 5 | Hybrid | Game | Self-evolving | Multi-source | Task reward | None |
| AppAgent [39] | 1, 5 | Hybrid | Mobile | Demonstrations | UI actions | Task success | None |
| WebArena agents [1] | 2, 3 | Code/NL | Web | Pre-defined | Browser | Task reward | Sandboxed |
| HuggingGPT [4] | 1, 7 | Hybrid | Multi | Pre-registered | API routing | Task output | API auth |
| TaskWeaver [44] | 2, 5 | Code | SWE | Human + gen | Python exec | Output verify | Plugin sys |
| Claude Code1 | 1, 3, 5, 7 | Hybrid | SWE/Multi | Human-authored | Multi-mode | User verify | Trust tiers |
| MemGPT [24] | 1 | NL | Multi | Human-defined | Context mgmt | N/A | Access ctrl |
| AgentTuning [41] | 4 | Policy | Multi | Distillation | Fine-tuned | AgentBench | None |
| LATS [54] | 3 | NL + rules | Multi | Pre-defined | Tree search | Task reward | None |
| Reflexion [35] | 3† | NL | Multi | Self-practice | Verbal RL | Task reward | None |
| MetaGPT [6] | 1, 7 | Code | Multi | Role generation | Multi-agent | Task output | Role-based |
| SayCan [45] | 1, 2 | Hybrid | Robotics | Affordance grounding | Grounded exec | Task success | None |
| AutoGen [7] | 1, 7 | Hybrid | Multi | Pre-defined + gen | Multi-agent | Conversation | Protocol |
| Generative Agents [46]‡ | 1, 4 | NL | Social | Self-observed | Memory retrieval | Behavioral | None |
| ToolLLM [58] | 1, 7 | Hybrid | Multi | API crawling | API routing | ToolEval | API auth |
| OpenClaw [59] | 2, 4, 6, 7 | Code/Hybrid | Multi | Self-generated + community | Bash/code exec | User verify | ClawHub + VirusTotal |

Verbatim notes in chunk:

> "† Reflexion performs transient in-context refinement without persistent library updates; we classify it under Pattern-3 only."

> "‡ Generative Agents' behavioral patterns are closer to episodic memory than to skills as formally defined; included as an illustrative boundary case."

## Trailing bleed fragment (Section 6 / 6.1 text present in chunk)
**Covers:** Chunk tail beyond 5.10.2 — reproduced only, not interpreted

> "6. Acquisition, Composition, Orchestration"

> "We address two complementary questions: how agents acquire skills, and how they compose and orchestrate acquired skills at runtime. We begin with five acquisition modes, ordered from most to least human involvement."

> "6.1. Human-Authored Skills"

> "The simplest acquisition mode is human authorship. A domain expert writes a skill specification (e.g., a standard operating procedure, a code function, or a hybrid document) and registers it in the agent's skill library. Many production systems (e.g., Claude Code and enterprise automation platforms) rely on human-authored skills because they are easier to validate and assign accountability for."

> "Human authorship scales poorly but produces high-reliability skills. The trade-off is explicit: each skill requires"

The final sentence is truncated in the chunk source. Only three of the stated six scope categories are legible in the provided chunk text; the remaining three are not present.

**Covers:** Representation × scope taxonomy and environment scope axis.
