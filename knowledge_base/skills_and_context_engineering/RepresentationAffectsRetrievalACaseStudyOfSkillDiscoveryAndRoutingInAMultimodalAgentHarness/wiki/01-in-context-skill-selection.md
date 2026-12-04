> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# In-Context Skill Selection
**In one sentence:** At small scale (13 skills in the system prompt) the LLM planner performs in-context selection among skill representations without an explicit embedding retriever, and partial exposure can route worse than full or no exposure because of lexical competition.
## Key points
- At small scale selection happens in context: the LLM planner chooses among skill representations exposed in its system prompt, without an explicit embedding-based retrieval step.
- In-context selection is framed as the small-N counterpart to embedding-based skill retrieval at scale: same problem of picking the right capability, different mechanism of in-context attention versus learned ranking.
- Tinycloud, a production multimodal video agent harness, is the case study vehicle, exposing skills via two surfaces: an inlined-body surface (full SKILL.md body, scripts, templates) for autoloaded skills and a one-line-listing surface (name + short description) for on-demand skills.
- Skills cluster into two recurring categories mapping onto the two surfaces: tool-skills that wrap a single external API or system tool as primitive vocabulary (autoloaded), and workflow-skills that orchestrate tool-skill calls plus a template render to produce one named deliverable (on-demand, full body injected only when invoked).
- A six-task selection ablation across three exposure regimes (all-on, default, all-off) measures tool-selection correctness, wall-clock cost, and tool-call count per cell.
- Headline result is non-monotonicity: full autoload selects the gold skill on every task, all-off slows execution and produces hard discovery failures, and the production default misroutes one task because its lexical signal collides with an autoloaded tool-skill.
- Concurrent large-scale work is cited as contrast: retrieval-based routing at ~80k-skill scale with a reported 31–44 percentage-point drop in routing accuracy when the skill body is hidden.
- The contribution is explicitly framed as a case study rather than a benchmark: one harness with thirteen skills and six fixture tasks, with source and catalogued skills at https://tinycloud.sh.
---
## Abstract
**Covers:** abstract section (lines 11–44 of chunk)

The harness must discover and rank, from a growing library of skills, the one most appropriate for a user's task. Tool-skills wrap a single external API or system tool and serve as primitive vocabulary; workflow-skills orchestrate tool-skill calls plus a template render to produce one named deliverable.

Exposure surfaces in the system prompt:

| Surface | Content | When used |
|---|---|---|
| Inlined-body (autoloaded) | Full instructions, scripts, templates | Always in prompt |
| One-line listing (on-demand) | Name + short description only | Full body injected only when invoked |

Ablation headline from abstract: full autoload selects the gold skill on every task; all-off slows execution and produces hard discovery failures; production default misroutes one task because its lexical signal collides with an autoloaded tool-skill that pulls planner attention away from a listed workflow-skill.

Verbatim finding:

> "in-prompt exposure of skills is not monotonically helpful: partial exposure can create lexical competition that suppresses correct selection."

## Introduction: every harness is a small skill-search engine
**Covers:** introduction section (lines 48–78 of chunk)

When a user asks "coach the rep in this meeting," the planner must find, rank, and select from among many candidate skills the one whose capability matches the task. The design question is posed as:

> "design choice is not which retriever to train but which surface to expose each skill on?"

Key framing claims:

- "We use retrieval in the broad sense of selection among candidates."
- "At our scale (13 skills exposed in the system prompt) there is no explicit embedding-based retrieval step; the LLM planner performs in-context selection, attending to skill representations already in the prompt."
- The SKILL.md format "has become a community-wide convention"; the exposure-surface choice is conventionally framed as a context-budget decision but is treated here instead as "a representation choice for in-context selection."
- Observed non-monotonicity: "partial exposure (the production default) can route worse than either full exposure or none, because an autoloaded tool-skill can lexically dominate a listed workflow-skill on prompts whose surface form matches both."

Contributions listed in this chunk:

- A taxonomy of skills-as-representations in a production multimodal agent, with template count as a useful structural marker.
- A six-task selection ablation measuring how exposure surface affects in-context selection accuracy, latency, and tool-call cost.
- An observation that in-prompt exposure is not monotonically helpful, with a lexical-competition failure mode, a minimal falsification attempt, and connection to retrieval-based skill-routing at large scale.

Scope limit stated verbatim in intent: "We frame this as a case study, not a benchmark or scaling study" with "one harness with thirteen skills and six fixture tasks."

**Covers:** abstract, small-N in-context selection framing, and the non-monotonic exposure headline finding.
