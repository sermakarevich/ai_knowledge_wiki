> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Background and Skill System: HTML Deliverable, Artifact Agent
**In one sentence:** Tinycloud's skill system splits atomic autoloaded tool-skills from on-demand workflow-skills that orchestrate tool-skills plus a template render into one user-facing HTML deliverable, against a background of large-scale skill/tool retrieval and composable-skill prior work.
## Key points
- Skill/tool retrieval is the closest prior work: SkillRouter [13] routes over ~80k skills and reports the same body-vs-listing asymmetry observed here at within-harness scale.
- Tool-scale priors include ToolLLM [8] cataloguing 16k+ real-world APIs for tool selection at scale, Toolformer [9] establishing tool-use pattern, and ReAct [12] providing the interleaved reasoning-and-acting loop.
- Other background: SkillsBench [6] benchmarks skill efficacy across domains, multimodal-retrieval routing is studied in [4], SKILL.md plus autoload traces to Anthropic's Agent Skills launch [2] adopted in harnesses including Claude Code [1] with survey in [11].
- Composition/memory priors: Voyager [10] framed skills as composable code chunks via automatic curriculum while Tinycloud workflow-skills are author-curated, deliverable-shaped, and template-emitting; MemGPT [7] frames context window as managed memory with autoload as a static design-time analog of runtime paging.
- A Tinycloud skill is a directory with SKILL.md (YAML frontmatter: name, description, optional autoload default true, plus free-form procedural body), optional scripts/ (.ts/.sh invoked via bash tool), and optional templates/ (HTML, JSON schemas, Markdown read then customized).
- Autoload controls system-prompt surface: autoload:true skills appear in a Skills block with full detail (name, description, script/template paths, per-skill guidelines), autoload:false appear in Additional Skills with name+description only and full instructions injected on /skills:<name>; full bodies cost hundreds to thousands of tokens each so loading all every turn is deliberately avoided.
- Two emergent production categories: tool-skills are atomic primitives (transcription, semantic search, file management, structured extraction, ffmpeg-style media manipulation) always autoloaded as composable vocabulary; workflow-skills are domain-specific deliverable recipes (meeting breakdown, sales-coaching report, blog post, YouTube publishing package) loaded on-demand because each is long, narrow, and fires only on its specific deliverable.
- Templates are a structural fingerprint: workflow-skills contain exactly one template (the deliverable shape), tool-skills contain zero or — for a primitive-library tool-skill — multiple templates consumed by other skills via a template-name flag.
---
## Agent and tool retrieval
Skill and tool retrieval is identified as the closest concurrent line of work:
- SkillRouter [13] learns retrieval-based routing over ~80k skills and reports the same body-vs-listing asymmetry observed at within-harness scale.
- ToolLLM [8] catalogues over 16k real-world APIs as agent tools and argues for tool selection at scale.
- Toolformer [9] establishes the foundational tool-use pattern; ReAct [12] provides the canonical interleaved reasoning-and-acting loop.
- SkillsBench [6] benchmarks skill efficacy across domains; multimodal-retrieval routing more broadly is studied in [4].

**Covers:** Section 2, agent and tool retrieval paragraph
## Skill format, composition, and memory
- The SKILL.md convention and autoload mechanism trace to Anthropic's Agent Skills launch [2], adopted across multiple harnesses including Claude Code [1]; [11] provides a recent survey.
- Voyager [10] framed skills as composable code chunks discovered via automatic curriculum; Tinycloud workflow-skills resemble these but are "author-curated, deliverable-shaped, and template-emitting."
- MemGPT [7] frames the context window as managed memory; the autoload flag is described as "a static, design-time analog of its runtime paging."

**Covers:** Section 2, skill format / composition / memory paragraph
## The skill system — format and loader
A skill in Tinycloud is a directory containing three artifacts:
| Artifact | Contents per chunk |
|---|---|
| SKILL.md | YAML frontmatter (name, description, optional autoload; default true) plus free-form body the agent reads as procedural knowledge |
| scripts/ (optional) | Executable .ts or .sh files invoked via the agent's bash tool |
| templates/ (optional) | Reference files (HTML, JSON schemas, Markdown) the agent reads then customizes |

**Covers:** Section 3–3.1, skill directory format
## Surface area in the system prompt
- Skills with `autoload: true` appear in a Skills block of the system prompt with full per-skill detail: name, description, paths to scripts, paths to templates, plus per-skill usage guidelines maintained by the harness.
- Skills with `autoload: false` appear in a separate Additional Skills block with name and description only; full instructions are injected on demand when the user (or agent) issues `/skills:<name>`.
- Verbatim rationale: "The asymmetry is deliberate: full skill bodies and per-skill guidelines can be hundreds to thousands of tokens each, so loading every skill at every turn would consume context budget on workflows that fire only a small subset."

**Covers:** Section 3.2, autoload surfacing and token rationale
## Two emergent categories and Figure 1 workflow
- Tool-skills are "atomic primitives that wrap an external API or system tool: speech transcription, semantic search, file management, structured extraction, ffmpeg-style media manipulation"; the agent treats them as "a vocabulary that composes" and they are autoloaded so always available.
- Workflow-skills are "domain-specific deliverable recipes that orchestrate multiple tool-skills, an LLM reasoning step, and a template render to produce something a user explicitly asked for: a meeting breakdown, a sales-coaching report, a blog post, a YouTube publishing package"; they are loaded on-demand "because each is long, narrow, and fires only when its specific deliverable is requested."
- Figure 1 (as captioned in chunk): "A workflow-skill (purple) orchestrates tool-skill calls (green): one or more VLM describe / extract jobs plus a template render, producing one user-facing deliverable (orange). The agent invokes the workflow-skill once via bash; the underlying tool-skills are orchestrated inside the skill's orchestration script, not step-by-step by the agent."
- Framing quote: "This frames the workflow-skill as a recipe over a tool-skill vocabulary."

**Covers:** Section 3.3 plus Figure 1 caption/description
## Templates as a structural fingerprint
- In this harness the templates/ directory serves as a category marker alongside the autoload flag.
- Workflow-skills consistently contain exactly one template: the deliverable shape (an HTML report, a publishing-metadata page, a blog-post layout).
- Tool-skills contain either zero templates or, in the special case of a primitive-library tool-skill, multiple templates that other skills consume via a template-name flag.
- Thus "the same artifact (templates/) plays two distinct roles (deliverable shape vs primitive library), and the per-skill template count helps distinguish them."

**Covers:** Section 3.4, template-count distinction
**Covers:** Sections 2–3.4: related work, SKILL.md format and autoload surfaces, tool-skill vs workflow-skill taxonomy with Figure 1 orchestration
