> [[index|Wiki]] | [[summary|Summary]]
# Representation Affects Retrieval: A Case Study of Skill Discovery and Routing in a Multimodal Agent Harness — Digest
## 1. [[wiki/01-in-context-skill-selection|In-Context Skill Selection]]
**In one sentence:** At small scale (13 skills in the system prompt) the LLM planner performs in-context selection among skill representations without an explicit embedding retriever, and partial exposure can route worse than full or no exposure because of lexical competition.
- At small scale selection happens in context: the LLM planner chooses among skill representations exposed in its system prompt, without an explicit embedding-based retrieval step.
- In-context selection is framed as the small-N counterpart to embedding-based skill retrieval at scale: same problem of picking the right capability, different mechanism of in-context attention versus learned ranking.
- Tinycloud, a production multimodal video agent harness, is the case study vehicle, exposing skills via two surfaces: an inlined-body surface (full SKILL.md body, scripts, templates) for autoloaded skills and a one-line-listing surface (name + short description) for on-demand skills.
- Skills cluster into two recurring categories mapping onto the two surfaces: tool-skills that wrap a single external API or system tool as primitive vocabulary (autoloaded), and workflow-skills that orchestrate tool-skill calls plus a template render to produce one named deliverable (on-demand, full body injected only when invoked).
- A six-task selection ablation across three exposure regimes (all-on, default, all-off) measures tool-selection correctness, wall-clock cost, and tool-call count per cell.
- Headline result is non-monotonicity: full autoload selects the gold skill on every task, all-off slows execution and produces hard discovery failures, and the production default misroutes one task because its lexical signal collides with an autoloaded tool-skill.
- Concurrent large-scale work is cited as contrast: retrieval-based routing at ~80k-skill scale with a reported 31–44 percentage-point drop in routing accuracy when the skill body is hidden.
- The contribution is explicitly framed as a case study rather than a benchmark: one harness with thirteen skills and six fixture tasks, with source and catalogued skills at https://tinycloud.sh.
## 2. [[wiki/02-background-and-skill-system|Background and Skill System: HTML Deliverable, Artifact Agent]]
**In one sentence:** Tinycloud's skill system splits atomic autoloaded tool-skills from on-demand workflow-skills that orchestrate tool-skills plus a template render into one user-facing HTML deliverable, against a background of large-scale skill/tool retrieval and composable-skill prior work.
- Skill/tool retrieval is the closest prior work: SkillRouter [13] routes over ~80k skills and reports the same body-vs-listing asymmetry observed here at within-harness scale.
- Tool-scale priors include ToolLLM [8] cataloguing 16k+ real-world APIs for tool selection at scale, Toolformer [9] establishing tool-use pattern, and ReAct [12] providing the interleaved reasoning-and-acting loop.
- Other background: SkillsBench [6] benchmarks skill efficacy across domains, multimodal-retrieval routing is studied in [4], SKILL.md plus autoload traces to Anthropic's Agent Skills launch [2] adopted in harnesses including Claude Code [1] with survey in [11].
- Composition/memory priors: Voyager [10] framed skills as composable code chunks via automatic curriculum while Tinycloud workflow-skills are author-curated, deliverable-shaped, and template-emitting; MemGPT [7] frames context window as managed memory with autoload as a static design-time analog of runtime paging.
- A Tinycloud skill is a directory with SKILL.md (YAML frontmatter: name, description, optional autoload default true, plus free-form procedural body), optional scripts/ (.ts/.sh invoked via bash tool), and optional templates/ (HTML, JSON schemas, Markdown read then customized).
- Autoload controls system-prompt surface: autoload:true skills appear in a Skills block with full detail (name, description, script/template paths, per-skill guidelines), autoload:false appear in Additional Skills with name+description only and full instructions injected on /skills:<name>; full bodies cost hundreds to thousands of tokens each so loading all every turn is deliberately avoided.
- Two emergent production categories: tool-skills are atomic primitives (transcription, semantic search, file management, structured extraction, ffmpeg-style media manipulation) always autoloaded as composable vocabulary; workflow-skills are domain-specific deliverable recipes (meeting breakdown, sales-coaching report, blog post, YouTube publishing package) loaded on-demand because each is long, narrow, and fires only on its specific deliverable.
- Templates are a structural fingerprint: workflow-skills contain exactly one template (the deliverable shape), tool-skills contain zero or — for a primitive-library tool-skill — multiple templates consumed by other skills via a template-name flag.
## 3. [[wiki/03-skill-catalogue-and-token-budget|Skill Catalogue and Token Budget]]
**In one sentence:** The 12-skill catalogue splits autoloaded tool-skills from on-demand workflow-skills, and the autoload split adds only ~378 tokens for the whole workflow bundle because ~6.4k tokens of static-rule overhead dominate the total prompt, leaving routing behavior rather than token savings as the larger practical effect.
- The catalogue holds 7 tool-skills (atomic primitives) and 5 workflow-skills (deliverable recipes) with columns Cat., Auto., Sc/Tp, and Role.
- All 7 tool-skills are autoloaded (`✓`) and all 5 workflow-skills are on-demand (`✗`) in the Default production configuration.
- Tool-skills vary in script count (7/0, 7/0, 6/0, 4/0, 2/0, 1/0) but carry no deliverable template, except media-artifact at 2/7.
- All five workflow-skills share an identical 2/1 fingerprint — two scripts plus one deliverable template — reflecting the same orchestrate, synthesize, render recipe.
- Media-artifact is the one tool-skill carrying templates: a reusable library of seven primitives that workflow-skills consume by name.
- The skills block varies ~4× (1,789 vs 1,411 vs 457 tokens) but the total prompt varies only 1.19× / 1.14× vs All-off because 6,379 static-rule tokens dominate.
- The absolute autoload tax is modest: the entire workflow-skill bundle adds ~378 tokens vs Default, and even All-on stays the same order of magnitude as All-off.
- The ablation setup is 18 cells (6 tasks × 3 loading conditions), n=1 per pair, single headless Tinycloud v0.2.1 runs with Claude Opus 4.6 emitting JSON tool-call traces, with ~30 unrelated videos as distractors.
## 4. [[wiki/04-selection-ablation-results|Selection Ablation Results (Table 3)]]
**In one sentence:** Across six fixtures (q1–q3 workflow-skills, q4–q6 tool-skills) routing accuracy was 5/6 under Default, 6/6 under All-on and 4/6 under All-off, with mean cost tied between Default (201 s / 10.2 calls) and All-on (200 s / 10.7 calls) but ~1.8× higher under All-off (357 s / 25.0 calls), and q3 failing only under Default.
- Fixture design splits q1–q3 (workflow-skills) versus q4–q6 (tool-skills), with ✓/✗ marking whether the agent invoked the gold skill.
- Canonical deliverable was produced in every ✓ cell and in no ✗ cell, tying routing correctness to task success.
- Per-condition accuracy was 5/6 Default, 6/6 All-on, 4/6 All-off; with n=6 per condition the 95% binomial CI spans ±0.30 (Default 5/6 = 0.833±0.298), so Default-vs-All-on is not statistically significant in isolation.
- Mean wall-clock was 201 s Default, 200 s All-on, 357 s All-off (~1.8× higher under All-off); mean tool calls were 10.2, 10.7 and 25.0 respectively.
- The All-off premium is driven by filesystem search for skill scripts when no skill body is in the prompt, with surviving All-off cells paying a 35–170% wall-clock premium.
- q5/All-off is the extreme cost cell at 1038 s / 83 tool calls, escalating to subagent-delegation over raw cached describe-JSON files.
- q3 is the non-monotonic cell: it fails under Default (✗ 231/13) but recovers under both All-on (✓ 157/13) and All-off (✓ 192/12).
- All-off fails outright in two qualitatively different ways: q2 produces no deliverable after searching seven disk locations and asking the user to manually run `/skills:sales-coaching`, while q5 bypasses the gold tool entirely.
## 5. [[wiki/05-lexical-competition-and-future-work|Scaling Future Work: Three Extensions]]
**In one sentence:** Three extensions — scale to hundreds-or-thousands of skills, test on real production prompts, and learn a per-prompt autoload policy — would strengthen the present case study without changing its scope.
- The chunk proposes three extensions that would strengthen the present case study without changing its scope.
- Extension 1 asks whether the lexical-competition mechanism persists as skill libraries grow toward the hundreds-or-thousands of skills SkillRouter [13] considers, or whether it dissolves into the retriever's noise floor.
- Extension 2 asks whether production user task logs (real prompts, not fixture prompts) surface the same partial-exposure failure mode at higher rates.
- Extension 3 asks whether a learned autoload policy — treating the static design-time autoload flag as a learned per-prompt decision — can close the q3-style gap without paying the All-on token cost.
- Each of the three extensions is described as straightforward to instrument but out of scope for the present case study.
## The argument in five moves
1. At small scale there is no separate retriever: the planner selects in context among skill representations already in the system prompt.
2. Tinycloud exposes skills on two surfaces — full inlined bodies for autoloaded atomic tool-skills versus one-line listings for on-demand workflow-skills that orchestrate tools plus a template render.
3. The catalogue and token budget show the autoload split is cheap (~378 tokens for the workflow bundle against ~6.4k static tokens), so its main effect must be on routing rather than context savings.
4. The six-task ablation finds non-monotonic routing (6/6 All-on, 5/6 Default, 4/6 All-off) with All-off ~1.8× costlier, and q3 failing only under partial exposure — evidence for lexical competition.
5. Because n=6 makes the accuracy gap non-significant in isolation, the claim rests on the q3 mechanism plus the large-scale body-vs-listing parallel, motivating scale, production-prompt, and learned-autoload extensions.
