[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Qval Trigger Mechanism and Selective Restore
**In one sentence:** Stage 1 validates compressed descriptions with a real-agent Qval trigger check and restores up to three deleted units (falling back to the original on failure), generates descriptions for the 26.4% of skills with missing/short descriptions, and Stage 2 restructures monolithic bodies into an always-loaded core plus on-demand references.
## Key points
- `REALTRIGGER(q, d)` returns 1 iff deploying description `d` as a skill and issuing query `q` through the Claude Code CLI causes the agent to invoke the skill, detected via stream event parsing.
- Phase 2 builds `Qval = {q in Q | REALTRIGGER(q, s.d) = 1}` and accepts `dfast` only if every `q` in Qval also triggers under `dfast`; otherwise selective restore runs a maximum of three steps, and if restore fails the original description is used as fallback.
- Each restore step adds `u+ = arg max TRIGGER RATE(U* union {u}, Qval)` from deleted units `D = U \ U*` and returns `JOIN(U*)` as soon as all Qval trigger.
- Section V-C evaluates the two-phase design on 600 skills, where the selective restore mechanism achieves 100% routing preservation across all non-obsolete skills.
- For the 26.4% of skills with missing or short descriptions (≤40 tokens), the LLM extracts three routing signals from the body — (1) primary capability, (2) trigger condition, (3) unique identifiers — each in 20–40 tokens, validated through Phase 1's simulated oracle with Phase 2 real-trigger validation on a sampled subset.
- Stage 2 restructures each skill from a monolithic document into a core module `b*` (always loaded) and on-demand reference modules `R* = {r1*, ..., rn*}`, motivated by the taxonomy finding that only 38.5% of body content is actionable.
- The optimized cost is `Cost'(s) = |s'.d| + |b*| + sum_{r in Rused} |r|`, where `Rused ⊆ R*` are only the references the agent actually loads for a given task.
- Content classification segments the body into paragraph-level items in five categories — core rule, background, example, template, redundant — keeping only core rules always loaded, separating the rest into `examples.md`, `templates.md`, `background.md`, and discarding redundant items; if the LLM fails to produce a valid classification after three retries, the item defaults to core rule.
---
## Phase 2 validation and selective restore (Algorithm 1)
Algorithm 1 Phase 1 compresses via `U <- SEGMENT(s.d)`, `U* <- DDMIN(U, Osim, Q)`, selective rewriting of each `ui in U*`, and `dfast <- POLISH(JOIN(U*))`. Phase 2 then tests:

> `Qval <- {q in Q | REALTRIGGER(q, s.d) = 1}`
> `if forall q in Qval : REALTRIGGER(q, dfast) = 1 then return dfast`

Otherwise (lines 11–19):

| Step | Operation |
|---|---|
| 1 | `D <- U \ U*` (deleted units) |
| 2 | For `i = 1 to 3`: `u+ <- arg max TRIGGER RATE(U* union {u}, Qval)`; `U* <- U* union {u+}` |
| 3 | If all Qval trigger, `return JOIN(U*)` |
| 4 | `return s.d` (fallback to original) |

Verbatim anchor from the chunk:

> "in Qval trigger (or a maximum of three restore steps). If restore fails, the original description is used as fallback."

> "Algorithm 1, REALTRIGGER(q, d) returns 1 iff deploying description d as a skill and issuing query q through the Claude Code CLI causes the agent to invoke the skill (detected via stream event parsing)."

> "Section V-C evaluates this two-phase design on 600 skills, where the selective restore mechanism achieves 100% routing preservation across all non-obsolete skills."

## Description generation for missing or short descriptions
Handles skills with existing descriptions above, plus a separate path for missing/short cases:

> "For the 26.4% of skills with missing or short descriptions (≤40 tokens), we instead generate a description from the skill body."

Mechanism: the LLM extracts three routing signals from the body, each in 20–40 tokens: "(1) primary capability, (2) trigger condition, and (3) unique identifiers (library names, API endpoints, etc.)."

Validation: "The generated description is validated through Phase 1's simulated oracle before acceptance; Phase 2 real-trigger validation is applied to a sampled subset (Section V-C)."

## Stage 2: body restructuring via progressive disclosure (Algorithm 2)
Motivation stated verbatim:

> "Even after routing optimization, the full skill body is injected into the agent's context upon invocation."

> "Our taxonomy analysis (Section III-B) shows that only 38.5% of body content is actionable."

> "In practice, most skills follow the monolithic pattern: authors embed reference-like content (examples, templates, background documentation) directly in the body rather than separating it into dedicated reference files."

> "Stage 2 restructures each skill from a monolithic document into a core module b* (always loaded) and on-demand reference modules R* = {r1*, ..., rn*} (loaded only when the agent explicitly requests them via a read_file tool call)."

Cost equation (2):

> `Cost'(s) = |s'.d| + |b*| + sum_{r in Rused} |r| where Rused ⊆ R* are only the references the agent actually loads for a given task.`

Algorithm 2 steps present in the chunk:

| Algo 2 step | Operation in chunk |
|---|---|
| Step 1: Content Classification | `I <- CLASSIFY(s.b)`; `Icore <- {x in I \| x.type = core rule}`; split `Iex, Itp, Ibg` by type |
| Step 2: Type-Specific Compression | `b* <- COMPRESS CORE(Icore)`; `rex <- DEDUP(Iex)` ("1 best example/concept"); `rtp <- DEDUP(Itp)`; `rbg <- SUMMARIZE(Ibg)` |
| Step 3: Cross-File Deduplication | For each `r in s.R`: `r' <- REMOVE OVERLAP(r, s.b)`; if `\|r'\| >= 30` add `COMPRESS(r')` to `R*` |
| Step 4: Annotate References | For each `r in R*`: `r.when <- GEN WHEN(r)`, `r.topics <- GEN TOPICS(r)` (3–5 keywords) |
| Step 5: Quality Gates | `if not GATE 1(s.b, b*)` rollback failed content types; `for i = 1 to 2`: `ret <- GATE 2(s, b*, R*)`, break if `ret = 1.0`, else `P <- ANALYZE(failed tasks)`, promote `Icore <- Icore union P` and recompress |

Supporting verbatim details:
- "Only core rules remain in the always-loaded module; the other categories are separated into on-demand reference modules (examples.md, templates.md, background.md), and redundant items are discarded."
- "This separation is analogous to program slicing [10]: we identify which content items directly affect task execution and defer the rest."
- "If the LLM fails to produce a valid classification after three retries, the item defaults to core rule as a conservative fallback."
- "Core rules are merged by semantic similarity and tightened into concise bullet points, with the constraint that the compressed core must be strictly shorter than the input."
- "Examples are grouped by concept, retaining only the most representative example per concept and stripping comments and boilerplate, which typically reduces example count by 60–70%."
- "Background content is summarized into a concise paragraph while preserving all unique factual claims such as numbers, thresholds, and API endpoints."
- "For skills with external reference files s.R (14.8% of skills; Section III-C), we perform overlap detection between each reference r and the full original body s.b (lines 8–12)."
- "References that shrink below 30 tokens are discarded as fully redundant."
- Gate 1: "an LLM is given the original body and the compressed core, and checks whether all key operational concepts are preserved" per content type, rolling back only failing types. Formally `forall tau : C_tau(s.b) subseteq C_tau(b*) union Union_{r in R*} C_tau(r)` (3).

**Covers:** Qval trigger mechanism and threshold detail (chunk 06-in-qval-trigger-or-a-maximum; Algorithm 1 Phase 2 / selective restore plus adjoining Stage 2 restructuring context)
