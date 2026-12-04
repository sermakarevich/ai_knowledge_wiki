---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: Representation Affects Retrieval: A Case Study of Skill Discovery and Routing in a Multimodal Agent Harness

### Q1. What is in-context skill selection and how does it differ from embedding-based retrieval?

> [!tip]- Answer
> At small scale (13 skills in the system prompt) the LLM planner selects among skill representations already in context, with no explicit embedding-based retrieval step. It is framed as the small-N counterpart to large-scale retrieval routing: the same problem of picking the right capability, solved by in-context attention rather than learned ranking. The exposure-surface choice is therefore a representation choice for selection, not just a context-budget decision. See [[wiki/01-in-context-skill-selection|In-Context Skill Selection]].

### Q2. What are the two exposure surfaces in Tinycloud and what headline non-monotonicity do they produce?

> [!tip]- Answer
> Autoloaded skills use an inlined-body surface with full SKILL.md body, scripts, and templates always in the prompt, while on-demand skills use a one-line-listing surface with name plus short description only. Full autoload selects the gold skill on every task and all-off slows execution with hard discovery failures, yet the production default misroutes one task. Partial exposure can thus route worse than full or no exposure because an autoloaded tool-skill lexically dominates a listed workflow-skill. See [[wiki/01-in-context-skill-selection|In-Context Skill Selection]].

### Q3. What prior work does the paper position itself against?

> [!tip]- Answer
> The closest prior work is skill and tool retrieval, led by SkillRouter routing over ~80k skills with the same body-vs-listing asymmetry, plus ToolLLM cataloguing 16k+ APIs, Toolformer on tool use, and ReAct on reasoning-and-acting. SkillsBench benchmarks skill efficacy, multimodal-retrieval routing is studied separately, and SKILL.md plus autoload trace to Anthropic's Agent Skills launch. Voyager frames composable skill chunks while MemGPT frames the context window as managed memory. See [[wiki/02-background-and-skill-system|Background and Skill System: HTML Deliverable, Artifact Agent]].

### Q4. How is a Tinycloud skill structured, and how do tool-skills differ from workflow-skills?

> [!tip]- Answer
> A skill is a directory with SKILL.md (YAML frontmatter with name, description, and optional autoload defaulting true), optional scripts invoked via the bash tool, and optional templates the agent reads then customizes. Tool-skills are atomic autoloaded primitives such as transcription, semantic search, or media manipulation that form a composable vocabulary, while workflow-skills are on-demand deliverable recipes such as meeting breakdowns or sales-coaching reports that orchestrate tool-skills plus a template render. Templates fingerprint the split: workflow-skills carry exactly one deliverable template, while tool-skills carry zero except the media-artifact primitive library with seven. See [[wiki/02-background-and-skill-system|Background and Skill System: HTML Deliverable, Artifact Agent]].

### Q5. What does the 12-skill catalogue show about the autoload split and the template fingerprint?

> [!tip]- Answer
> The catalogue holds 7 autoloaded tool-skills and 5 on-demand workflow-skills in the Default production configuration. Tool-skills vary in script count but carry no deliverable template except media-artifact at 2 scripts and 7 templates, a reusable library consumed by name. All five workflow-skills share an identical 2/1 fingerprint of two scripts plus one template, reflecting the same orchestrate, synthesize, and render recipe. See [[wiki/03-skill-catalogue-and-token-budget|Skill Catalogue and Token Budget]].

### Q6. What does the autoload split cost in tokens, and why does routing matter more than savings?

> [!tip]- Answer
> The skills block varies about 4x (1,789 All-on vs 1,411 Default vs 457 All-off tokens), but the total prompt varies only 1.19x/1.14x versus All-off because 6,379 static-rule tokens dominate. The whole workflow bundle adds only ~378 tokens versus Default, so even All-on stays the same order of magnitude as All-off. The autoload split therefore modestly reduces prompt surface, with its larger practical effect appearing in routing behavior rather than raw token savings. See [[wiki/03-skill-catalogue-and-token-budget|Skill Catalogue and Token Budget]].

### Q7. What was the six-task ablation design and what routing accuracy did each condition achieve?

> [!tip]- Answer
> Eighteen cells (6 tasks x 3 loading conditions, n=1 per pair) ran headless Tinycloud v0.2.1 with Claude Opus 4.6 emitting JSON tool-call traces, with q1-q3 targeting workflow-skills and q4-q6 targeting tool-skills. Routing accuracy was 5/6 under Default, 6/6 under All-on, and 4/6 under All-off, with the canonical deliverable produced in every correct cell and none of the incorrect ones. The q3 ad-analysis task is the non-monotonic cell: it fails under Default but recovers under both All-on and All-off. See [[wiki/04-selection-ablation-results|Selection Ablation Results (Table 3)]].

### Q8. How did cost and failure modes differ across conditions, and what statistical caveat applies?

> [!tip]- Answer
> Mean wall-clock and tool calls were tied between Default (201 s / 10.2 calls) and All-on (200 s / 10.7 calls) but ~1.8x higher under All-off (357 s / 25.0 calls), driven by filesystem search for skill scripts. The q5 All-off cell escalated to subagent delegation over cached describe-JSON files at 1038 s and 83 calls, while q2 All-off produced no deliverable and asked the user to run /skills:sales-coaching manually. With n=6 per condition the 95% binomial CI spans ±0.30, so the Default-vs-All-on gap is not significant in isolation and rests on the q3 mechanism evidence. See [[wiki/04-selection-ablation-results|Selection Ablation Results (Table 3)]].

### Q9. Should a team adopt a learned per-prompt autoload policy to close the q3-style gap?

> [!tip]- Answer
> Yes, a learned per-prompt autoload policy is the recommended next step because it treats the static design-time flag as a per-prompt decision and targets the q3-style lexical-competition failure without paying the full All-on token cost. It should be validated against scale tests toward hundreds or thousands of skills and against real production prompts before broad deployment. The case study alone cannot justify the change since n=6 leaves the accuracy gap non-significant, so the policy must prove it removes partial-exposure misrouting at acceptable cost. See [[wiki/05-lexical-competition-and-future-work|Scaling Future Work: Three Extensions]].
