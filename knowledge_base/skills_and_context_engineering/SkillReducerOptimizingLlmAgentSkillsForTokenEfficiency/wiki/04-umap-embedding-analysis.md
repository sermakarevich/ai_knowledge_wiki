[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# UMAP Embedding Analysis and Poorly Calibrated Skill Descriptions
**In one sentence:** Skill descriptions are poorly calibrated (26.4% missing, many overly verbose), only 38.5% of body content is actionable core rules, and UMAP+GMM clustering (k=5, silhouette 0.393) confirms the content taxonomy, motivating SkillReducer's three-stage debloating framework.
## Key points
- 26.4% of 55,315 Wild skills have no description at all, and 44.1% are either missing or under 20 tokens, yet these descriptions are loaded into the router's candidate pool on every invocation so the tokens are wasted on every call.
- SkillHub descriptions average 47.78 tokens but manual inspection reveals substantial non-routing content such as exhaustive feature lists, redundant trigger phrase enumerations, and usage examples that do not help the router distinguish the skill from competitors.
- From a stratified sample of 90 skills (30 per source, exceeding the 12–30 saturation threshold) yielding n=15,107 paragraph-level items, only 38.5% are core rules while 40.7% are background and 12.9% are examples.
- UMAP projection with GMM clustering (k=5, selected by silhouette score) yields five well-separated clusters aligning with LLM-assigned categories, with silhouette = 0.393 indicating moderate separation and structural grounding rather than pure classifier artifact.
- Among 55,315 Wild skills, 67.5% consist of a single SKILL.md, but 14.8% include reference files and 8.3% include scripts; for SkillHub skills with references, 100 skills contain 505 files totaling 1.67M tokens injectable regardless of task relevance.
- The three findings share a common root cause — absence of separation of concerns, mixing specification (core rules), documentation (background and examples), and data (templates and references) into monolithic files with no layered architecture.
- SkillReducer formalizes total invocation cost as Cost(s) = |s.d| + |s.b| + sum_{r in s.R} |r| (Eq. 1) and requires Cost(s') << Cost(s) subject to (1) routing equivalence and (2) functional retention, addressed by three targeted stages (description minimization, taxonomy-driven compression, cross-file dedup plus reference annotation).
- Stage 1 Phase 1 uses a simulated routing oracle O(d, Q, C) → {0,1} over test queries Q and candidate pool C (target + four TF-IDF cosine-similarity distractors + one LLM-generated adversarial shadow skill s_adv, order randomized per query), with DDMIN over semantic clauses requiring O(n log n) oracle calls to reach a 1-minimal set, followed by per-unit paraphrase and polish, plus Phase 2 real-environment validation.
---
## Descriptions are poorly calibrated
**Covers:** Section III-A finding (tail end of UMAP Dim 2 context)

| Metric | Value |
|---|---|
| Wild skills with no description | 26.4% of 55,315 |
| Missing or under 20 tokens | 44.1% |
| SkillHub mean description length | 47.78 tokens |
| Verbose non-routing content | exhaustive feature lists, redundant trigger phrase enumerations, usage examples |

> "Finding: Descriptions are poorly calibrated: 26.4% are missing or too short, causing routing failure and wasted token budget; many others contain verbose non-routing content that can be trimmed without affecting routing accuracy."

Short/missing descriptions can never match relevant user requests but still consume router candidate-pool tokens every call.

## Body content taxonomy
**Covers:** Section III-B

Stratified sample of 90 skills (30 per source) yields n=15,107 paragraph-level items classified into five categories — core rule, background, example, template, redundant — via LLM classifier (DeepSeek-V3 at temperature 0) with structured output plus cross-validation re-evaluation against neighbors' labels (up to 2 rounds).

| Category | Share |
|---|---|
| Core rules (actionable instructions) | 38.5% |
| Background (explanations, rationale) | 40.7% |
| Examples (code snippets, I/O pairs) | 12.9% |

> "Finding: Only 38.5% of skill body content is actionable core rules. Over 60% is background, examples, or templates that is injected into the context window regardless of task relevance."

## UMAP embedding validation (Fig. 2)
**Covers:** Fig. 2 with GMM clustering

All 15,107 items embedded with GMM clustering (k=5, selected by silhouette score; model selection in Appendix B). UMAP projection shows five well-separated clusters aligning with LLM-assigned categories.

> "Fig. 2. UMAP projection of skill body items with GMM clustering (k = 5). Five content clusters emerge, suggesting that body content naturally separates into the taxonomy categories (silhouette = 0.393)."

Silhouette 0.393 indicates moderate separation; distinction is structurally grounded in text rather than purely a classifier artifact.

## File composition
**Covers:** Section III-C

| Metric | Value |
|---|---|
| Single SKILL.md only | 67.5% of 55,315 Wild skills |
| Include reference files | 14.8% |
| Include scripts | 8.3% |
| SkillHub reference cost (100 skills) | 505 files totaling 1.67M tokens |

> "Finding: While most skills are single-file, the 14.8% with references can inject massive token volumes (1.67M tokens across 100 skills) regardless of whether the current task needs them."

A single invocation can inject tens of thousands of reference tokens even when only a fraction is relevant.

## Approach framing and cost model
**Covers:** Section IV intro through Eq. (1), Table II header

Guided by the three Section III findings, SkillReducer is a skill debloating framework inspired by software debloating [3]: remove non-essential content to reduce token cost. Table II maps each finding to a design requirement.

A skill s consists of description s.d, body s.b, and references s.R = {r1, ..., rm}:

Cost(s) = |s.d| + |s.b| + sum_{r in s.R} |r| (1)

where |·| is token count. Optimized skill s' requires Cost(s') << Cost(s) subject to (1) routing equivalence (selected for same queries) and (2) functional retention (same task performance).

Three stages: (1) delta-debugging description minimization (IV-A); (2) taxonomy-driven classification and type-specific compression (IV-B); (3) cross-file deduplication and reference annotation for task-dependent loading (IV-B). Natural-language Markdown interleaves rules, examples, and explanations, unlike code where syntax enables precise slicing.

## Stage 1 routing-layer optimization (Phase 1 detail)
**Covers:** Section IV-A, Phase 1 simulated oracle and DDMIN

Stage 1 addresses Finding 1's bimodal problem (too-short/missing vs. verbose) via two phases: fast simulated-oracle delta debugging, then real-environment validation with selective recovery (Algorithm 1).

Simulated oracle O(d, Q, C) → {0,1} tests whether description d selects the target for queries Q = {q1, ..., qk} against pool C with four TF-IDF cosine-similarity distractors (name + description) plus one adversarial s_adv — an LLM-generated topically similar but functionally distinct shadow skill (e.g., "OAuth 2.0 token refresh" vs. "JWT authentication") designed to be confusable when vague. Only semantically close skills challenge the router. Oracle returns 1 iff the routing model consistently selects the target for every query in Q, with candidate order randomized per query to avoid positional bias.

DDMIN operates over semantic clauses U = {u1, ..., un} (one coherent routing concept each, e.g., "JWT authentication"), coarser than words but finer than sentences, recursively splitting and testing subsets until 1-minimal U* ⊆ U where every clause is individually necessary — O(n log n) vs. O(2^n) exhaustive. Each retained unit is paraphrased shorter (accepted only if routing still passes), then polished. Simulated oracle limitation: controlled pool, ~2s per call, possibly overly optimistic; Phase 2 catches this via Claude Code CLI deployment parsing stream events, establishing Qval baseline from original-description triggers.
