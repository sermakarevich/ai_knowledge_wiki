> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Context Effects on Skill Usefulness
**In one sentence:** Skill utility is context-dependent — modulated by the base model, the agent scaffold, the skill's form and abstraction level, and retrieval/composition in realistic multi-skill settings — so the single-configuration result (Claude Code with Claude Haiku 4.5) must be extended across models and scaffolds.
## Key points
- All experiments in this work use a single agent configuration — Claude Code with Claude Haiku 4.5 — so reported skill utility is conditional on that model–scaffold pairing.
- Skill utility is likely modulated by the base model's existing knowledge and reasoning: a stronger model may already internalize the procedural knowledge in a skill (making it redundant), while a weaker model may lack capacity to leverage the injected context.
- The agent scaffold mediates how a skill is consumed via context-budget allocation, retrieval strategies for long skill documents, and structure imposed on the reasoning trace.
- Skill form, not just content, determines utility: concrete opinionated templates with hard-coded parameter values risk anchoring the agent on non-transferable specifics, while abstract guidance patterns may offer more robust benefits.
- The current evaluation assumes a one-skill-per-task setting with the relevant skill pre-placed in the project, unlike realistic deployments requiring selection from a large library or composition of multiple skills at inference time.
- Planned extensions are multi-model evaluation across scale, training-data composition and architecture; benchmarking across scaffolds (e.g., SWE-agent, OpenHands, Aider); studying granularity, abstraction level and organization (modular vs. monolithic); and evaluating retrieval accuracy, multi-skill interactions, and robustness under ambiguity.
---
## Multi-model evaluation
**Covers:** future-work direction — model dependence (chunk lines 4–11)

All experiments use "Claude Code with Claude Haiku 4.5". The chunk states skill utility "is likely modulated by the base model's existing knowledge and reasoning capabilities," with the mechanism:

> "A stronger model may already internalize the procedural knowledge encoded in a skill, rendering the skill redundant, while a weaker model may lack the capacity to effectively leverage the injected context."

Planned work: "evaluate SWE-Skills-Bench across a diverse set of foundation models — varying in scale, training data composition, and architecture — to disentangle model-intrinsic capability from skill-induced improvement and to identify which model–skill pairings yield the most favorable cost–performance trade-offs."

No numeric results for this comparison are present in this chunk.

## Diverse agent scaffolds
**Covers:** future-work direction — scaffold dependence (chunk lines 12–18)

The scaffold is defined as "the orchestration framework that governs tool use, planning, and context management" and "can significantly mediate how a skill is consumed." Mediation channels named:

| Channel | Wording in source |
|---|---|
| Context budget | "allocate context budgets differently" |
| Retrieval | "employ distinct retrieval strategies for long skill documents" |
| Reasoning structure | "impose varying levels of structure on the agent's reasoning trace" |

Planned work: "benchmark skill utility across multiple open-source and proprietary agent frameworks (e.g., SWE-agent, OpenHands, Aider) to assess whether our findings generalize beyond the specific scaffold used in this study."

## Skill design principles
**Covers:** future-work direction — form of skill and context interference, Finding 4 (chunk lines 19–25)

The chunk links this direction to "Our analysis of context interference (Finding 4)" and states "the form of a skill, not just its content, plays a critical role in determining utility." Contrast given verbatim:

> "Skills that rely on concrete, opinionated templates with hard-coded parameter values risk anchoring the agent on specifics that may not transfer to the target task, whereas skills that encode abstract guidance patterns may offer more robust benefits."

Planned work: "study how skill granularity, abstraction level, and structural organization (e.g., modular sections vs. monolithic documents) affect downstream performance, with the goal of deriving empirically grounded guidelines for skill authors."

## Dynamic skill selection and composition
**Covers:** future-work direction — retrieval and multi-skill use (chunk lines 26–30)

Current assumption stated verbatim: "The current evaluation framework assumes a one-skill-per-task setting in which the relevant skill is pre-placed in the project." Realistic deployment instead requires agents to "select from a large skill library or compose multiple skills at inference time."

Planned extension: "Evaluating skill retrieval accuracy, multi-skill interaction effects, and the robustness of skill selection under ambiguity constitutes an important extension of our benchmark."

## Appendix artifacts in this chunk
**Covers:** references and prompt figures included in chunk (chunk lines 32–267)

This chunk also contains, without additional results claims:

- References [1]–[16] (SWE-bench, SWE-agent, MCP-augmented LLMs, Anthropic Agent Skills blog, Memp, Voyager, LLM-agent survey, agent-skills architecture, SkillsBench, Terminal-bench, code-LLM evaluation, BigCodeBench, Sommerville, Zave, Pohl, Claude Code), spanning chunk pages 10–11.
- Figure 6 prompt: requirement-driven verification-generation system prompt ("You are a professional test engineer…") with Core Principles (discriminative power, behavioral verification, completeness, non-trivial assertions), Required Strategies (run and verify; structural validation; edge-case testing), Prohibited Patterns (keyword-only, overly permissive, file-existence-only, trivially passable assertions), and Output Requirements (≥ 10 test cases per task, docstring per test, executable test code only).
- Figure 7 prompt: Task Requirement Document Generator template with Required Sections table (Background; artifact paths; Requirements; Acceptance Criteria), Specificity Rules, Anti-Patterns, Self-Check, and Template Variables table (`{{task_executor}}`, `{{target_context}}`, `{{skill_reference}}`, `{{tech_constraints}}`, `{{artifact_type}}`, `{{artifact_section_name}}`, `{{path_format}}`, `{{domain_specifics}}`, `{{vague_example}}`, `{{config_source}}`, `{{task_scope}}`, `{{information_sources}}`).
- Truncated task example beginning "# Task: Extend Unsigned Integer Type Coverage in PyTorch Operators" (Background on missing `uint16`/`uint32`/`uint64` support and dispatch errors), cut off mid-sentence in this chunk.

**Covers:** 07-context — context-related effects on skill usefulness (model, scaffold, skill form, retrieval/composition); source chunk pages 9–13, Figures 6–7 and Refs [1]–[16] as included
