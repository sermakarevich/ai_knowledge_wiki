[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Naive Baseline, Token Cost and Preselection Recall
**In one sentence:** Explicit preselection (LLM, RAG, hybrid) beats naive implicit routing on recall and token cost at scale, with hybrid preselection giving the best recall-precision trade-off at 1,000–10,000 irrelevant skills.
## Key points
- Table 3 reports per-model Pass@3 (%) by routing strategy and number of added irrelevant skills, with a w/o column disabling skills entirely and "–" marking omitted infeasible settings.
- Table 4 reports preselected-skill recall (%), where LLM scores 98.4 / 91.5 / 88.7 / 73.9 / – across 0 / 10 / 100 / 1k / 10k added skills.
- RAG recall is 98.6 / 95.9 / 90.0 / 74.1 / 62.0 and Hybrid recall is 98.2 / 91.4 / 87.9 / 81.9 / 72.2 across the same 0 / 10 / 100 / 1k / 10k scale.
- RAG has the highest recall at 10 and 100 added skills partly because it always returns five skills, but its precision is much lower (47.6% and 43.9%, vs. 99.8% and 84.5% for hybrid preselection).
- At large scale hybrid preselection is preferable: it has the highest recall at 1,000 and improves over RAG at 10,000 (62.0 to 72.2) while raising precision from 30.1% to 52.6%.
- At 1,000 irrelevant skills implicit routing consumes 1952k agent-input tokens, whereas LLM preselection spends 36k input tokens on routing and reduces agent input to 497k, for 547k in total.
- RAG is cheapest at 10,000 skills (469k total) because it makes no LLM call, but it also performs worst at that scale; hybrid preselection costs 547k (including 8k for preselection) and generalizes better.
---
## Table 3: Per-model Pass@3 by routing strategy
**Covers:** Table 3 fragment

Table 3 reports per-model Pass@3 (%) by routing strategy and number of added irrelevant skills, including GLM-5, Kimi K2.5, and MiniMax M2.5 rows under Naive, LLM preselect, RAG, and Hybrid preselection groupings.

Verbatim caption fragment:

> "Table 3: Per-model Pass@3 (%) by routing strategy and number of added irrelevant skills. The w/o column disables skills entirely; "–" marks omitted infeasible settings."

## Table 4: Preselected-skill recall
**Covers:** Table 4 and accompanying text

| Method | 0 | 10 | 100 | 1k | 10k |
|---|---|---|---|---|---|
| LLM | 98.4 | 91.5 | 88.7 | 73.9 | – |
| RAG | 98.6 | 95.9 | 90.0 | 74.1 | 62.0 |
| Hybrid | 98.2 | 91.4 | 87.9 | 81.9 | 72.2 |

Verbatim:

> "Table 4 reports selected-skill recall, which concerns the preselector's choice rather than whether the executor later opens the skills, and should be read with selected precision (Table 25)."
> "RAG has the highest recall at 10 and 100 added skills, partly because it always returns five skills, but its precision is much lower (47.6% and 43.9%, vs. 99.8% and 84.5% for hybrid preselection)."
> "At large scale, hybrid preselection is preferable: it has the highest recall at 1,000 and improves over RAG at 10,000 (62.0 to 72.2) while also raising precision from 30.1% to 52.6%."

## Table 5 / Token cost of routing
**Covers:** Section 3.3.2 and Table 5 fragment

Table 5 separates LLM input and output tokens for execution and preselection; columns are skill-pool size and strategy with A/P denoting execution-agent/preselection tokens and In/Out denoting input/output tokens.

Selected Table 5 rows from chunk:

| Pool | Strategy | Agent-In | Agent-Out (?) | Presel-In (?) | Presel-Out (?) | Total |
|---|---|---|---|---|---|---|
| 0 | Naive | 485k | 13k | 0k | 0k | 498k |
| 0 | LLM | 481k | 13k | 0k | 0k | 494k |
| 0 | RAG | 494k | 13k | 0k | 0k | 507k |
| 0 | Hybrid | 499k | 13k | 0k | 0k | 513k |
| 1000 | Naive | 1952k | 13k | 0k | 0k | 1966k |
| 1000 | LLM | 497k | 13k | 36k | 1k | 547k |
| 1000 | RAG | 490k | 13k | 0k | 0k | 503k |
| 1000 | Hybrid | 533k | 14k | 6k | 2k | 554k |
| 10000 | RAG | 456k | 13k | 0k | 0k | 469k |
| 10000 | Hybrid | 525k | 14k | 6k | 2k | 547k |

Verbatim:

> "Table 5 separates LLM input and output tokens for execution and preselection; embedding cost is excluded because it is negligible (below $1 in total)."
> "Preselection adds a routing call but can sharply shrink the execution context in large libraries."
> "At 1,000 irrelevant skills, implicit routing consumes 1952k agent-input tokens, whereas LLM preselection spends 36k input tokens on routing and reduces agent input to 497k, for 547k in total."
> "RAG is cheapest at 10,000 skills (469k) because it makes no LLM call, but it also performs worst at that scale (Figure 4)."
> "Hybrid preselection costs modestly more (547k, including 8k for preselection) and generalizes better."

## Why hybrid preselection helps at 10k
**Covers:** Section 3.3.3 fragment

Verbatim:

> "A single RAG query built from the task instruction can over-focus on one part of a multi-step task and miss other required capabilities."
> "Hybrid preselection instead has an LLM write several task-focused"

(The chunk truncates after "several task-focused".)

**Covers:** Tables 3–5; Sections 3.3.2–3.3.3
