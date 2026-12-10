> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Skill Catalogue and Token Budget
**In one sentence:** The 12-skill catalogue splits autoloaded tool-skills from on-demand workflow-skills, and the autoload split adds only ~378 tokens for the whole workflow bundle because ~6.4k tokens of static-rule overhead dominate the total prompt, leaving routing behavior rather than token savings as the larger practical effect.
## Key points
- The catalogue holds 7 tool-skills (atomic primitives) and 5 workflow-skills (deliverable recipes) with columns Cat., Auto., Sc/Tp, and Role.
- All 7 tool-skills are autoloaded (`✓`) and all 5 workflow-skills are on-demand (`✗`) in the Default production configuration.
- Tool-skills vary in script count (7/0, 7/0, 6/0, 4/0, 2/0, 1/0) but carry no deliverable template, except media-artifact at 2/7.
- All five workflow-skills share an identical 2/1 fingerprint — two scripts plus one deliverable template — reflecting the same orchestrate, synthesize, render recipe.
- Media-artifact is the one tool-skill carrying templates: a reusable library of seven primitives that workflow-skills consume by name.
- The skills block varies ~4× (1,789 vs 1,411 vs 457 tokens) but the total prompt varies only 1.19× / 1.14× vs All-off because 6,379 static-rule tokens dominate.
- The absolute autoload tax is modest: the entire workflow-skill bundle adds ~378 tokens vs Default, and even All-on stays the same order of magnitude as All-off.
- The ablation setup is 18 cells (6 tasks × 3 loading conditions), n=1 per pair, single headless Tinycloud v0.2.1 runs with Claude Opus 4.6 emitting JSON tool-call traces, with ~30 unrelated videos as distractors.
---
## Skill catalogue (Table 1)
| Skill | Cat. | Auto. | Sc/Tp | Role |
|---|---|---|---|---|
| video-analyze | T | ✓ | 7/0 | VLM describe + extract |
| cloudglue-files | T | ✓ | 7/0 | Fetch / describe by ID |
| data-connectors | T | ✓ | 6/0 | Connector ingestion |
| collection-search | T | ✓ | 4/0 | Semantic search + Q&A |
| captions | T | ✓ | 2/0 | SRT / VTT / transcripts |
| local-search | T | ✓ | 1/0 | Grep cached enrichments |
| media-artifact | T | ✓ | 2/7 | Render template library |
| meeting-breakdown | W | ✗ | 2/1 | Timeline + chapters |
| sales-coaching | W | ✗ | 2/1 | Coaching dashboard |
| ad-analysis | W | ✗ | 2/1 | Hook + pacing + CTA |
| blog-post | W | ✗ | 2/1 | Long-form post |
| youtube-publish | W | ✗ | 2/1 | Title / desc / chapters |

> "Two patterns are worth highlighting. Tool-skills vary in script complexity but uniformly carry no deliverable template (they are vocabulary, not output), while all five workflow-skills share an identical fingerprint — two scripts (an orchestrator and a renderer) plus one deliverable template — because the recipe is the same: orchestrate tool-skill calls, synthesize, render."

> "The one tool-skill carrying templates (media-artifact) holds a reusable library of seven primitives that other workflow-skills consume by name; the same artifact directory thus plays two distinct roles, and the per-skill template count helps signal which."

## Token budget: what does the autoload split cost (Table 2)
Empirical question:

> "Question. What does the autoload split cost? We measure the system-prompt token budget under three loading conditions, decomposing the cost into (a) the static-rule overhead the harness emits regardless of skill set and (b) the marginal cost of each skill that surfaces as autoloaded."

Conditions:

- "All-on: every skill has autoload: true (the full Skills block lists every skill at full detail, including its scripts and template paths)."
- "Default: the production configuration (tool-skills autoloaded, workflow-skills on-demand)."
- "All-off: every skill has autoload: false (the entire skill set surfaces in the lightweight Additional Skills block as name and description only; full bodies and per-skill paths inject only via `/skills:<name>`)."

| Budget line | All-on | Default | All-off |
|---|---|---|---|
| Skills block (tokens) | 1,789 | 1,411 | 457 |
| Static rules + tools (tokens) | 6,379 | 6,379 | 6,379 |
| Total system prompt (tokens) | 8,168 | 7,790 | 6,836 |
| Skills-block ratio vs. All-off | 3.91 × | 3.09 × | 1.00 × |
| Total prompt ratio vs. All-off | 1.19 × | 1.14 × | 1.00 × |

> "Token-budget findings. The absolute autoload tax is modest: the entire workflow-skill bundle adds ∼378 tokens to the prompt vs. Default, and even All-on sits within the same order of magnitude as All-off. The skills block itself varies ∼4×, but static-rule overhead (∼6.4k tokens) dominates the total prompt. The autoload split modestly reduces prompt surface area; the larger practical effect, we will show next, appears in routing behavior rather than raw token savings."

Tokenizer note: token counts use a public-tokenizer proxy for Claude Opus's tokenizer, "which is not publicly distributable. Token ratios across conditions are insensitive to the tokenizer choice."

## Tool selection and task success (ablation setup; routing preview)
> "Tool selection and task success. We complement the budget measurement with a six-task ablation under each loading condition. Each cell is a single headless run of Tinycloud v0.2.1 (with Claude Opus 4.6 as the planner) that emits a structured JSON trace of the planner's tool calls; 𝑛=1 per condition–task pair, no paraphrase or seed sweep. The working directory contained ∼30 unrelated videos beyond the fixture targets. Per cell we record (a) which skill the agent invokes to do the task's work and (b) whether the canonical deliverable is produced."

Fixtures:

- q1 "meeting breakdown for [meeting].mp4" (gold: meeting-breakdown)
- q2 "coach the rep in [meeting].mp4" (sales-coaching)
- q3 "analyze [video].mp4 ad: hook structure, pacing, CTA" (ad-analysis)
- q4 "describe [clip].mp4" (video-analyze)
- q5 "find every moment across the 4 sales meetings where pricing or fees are discussed" (collection-search)
- q6 "make a video player for [meeting].mp4" (media-artifact)
- q1–q3 target workflow-skills, q4–q6 target tool-skills.

> "We treat this as a small in-house complement to larger skill benchmarks [6]; Table 3 summarizes the eighteen-cell result."

Routing preview (continued in next page): "Routing findings. Three observations. First, All-on is the only condition that hits gold-skill selection on every cell; Default misses q3 and All-off misses q2 and q5. Second, mean wall-clock is roughly" — truncated in this chunk.

**Covers:** Table 1 skill catalogue, template-count fingerprint, and Table 2 token-budget regimes.
