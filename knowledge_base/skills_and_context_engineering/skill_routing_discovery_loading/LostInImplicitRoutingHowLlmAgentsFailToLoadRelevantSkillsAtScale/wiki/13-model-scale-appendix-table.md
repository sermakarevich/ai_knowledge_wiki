[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Model-scale appendix tables at 0/10/100/1k (and 10k)
**In one sentence:** Open-weight and proprietary loaded-skill precision, preselected-skill precision, and Pass@3 plus loaded-skill recall broken down by golden-skill count all fall as irrelevant skills scale to 1k–10k, with naive exposure collapsing most while quota-aggregated hybrid and RAG explicit routing retain recall, and non-golden loading stays rare so the failure is under-loading rather than substitution.
## Key points
- Table 23 runtime loaded-skill precision for open-weight models falls at 1k irrelevant skills, with naive exposure at 88.6% (GLM-5), 87.2% (Kimi K2.5), and 76.4% (MiniMax M2.5), versus RAG at 91.9%, 91.0%, and 90.2%.
- Table 24 proprietary-model precision under implicit routing on the validation subset at 1k is 95.2% for Claude Opus 4.6, 100.0% for Gemini 3.1 Pro, and 82.7% for GPT-5.4, down from 100.0% at 0 for all three.
- Table 25 preselected-skill precision collapses unevenly by method: at 1k it is 63.0% for LLM preselect, 37.1% for RAG, and 72.0% for hybrid preselection, and at 10k it is 30.1% for RAG and 52.6% for hybrid.
- Table 26 shows naive Pass@3 and loaded-skill recall at s=1000 fall to 38.5% and 38.0% for single-golden tasks, 37.0% and 26.8% for 2–3 goldens, and 41.7% and 14.8% for ≥4 goldens, while hybrid retains 55.1%/89.3%, 50.9%/59.0%, and 53.3%/53.0%.
- Quota aggregation takes "a fixed number of top unseen skills from each query," versus max keeping the best score and mean averaging scores, and gives the strongest all-gold coverage at 10,000 irrelevant skills.
- Non-golden loads occur in only 2.32% of evaluations and above-threshold potential alternatives in 0.95%, concentrated at s=1000, with examples such as pdf-reader and pdf, or excel and xlsx.
- The chunk concludes routing collapse "primarily reflects under-loading, not substitution," and therefore emphasizes all-gold coverage, loaded-skill recall, and trace analysis in addition to Pass@3.
---
## Table 23 — Runtime loaded-skill precision, open-weight models
**Covers:** Table 23: 0 / 10 / 100 / 1k (plus 10k column)

Runtime loaded-skill precision (%) by routing strategy and number of added irrelevant skills. Naive and LLM-preselect rows show – at 10k.

| Routing | Model | 0 | 10 | 100 | 1k | 10k |
|---|---|---:|---:|---:|---:|---:|
| Naive | GLM-5 | 99.6 | 99.5 | 97.1 | 88.6 | – |
| Naive | Kimi K2.5 | 99.6 | 99.0 | 97.7 | 87.2 | – |
| Naive | MiniMax M2.5 | 99.7 | 99.1 | 95.2 | 76.4 | – |
| LLM preselect | GLM-5 | 99.6 | 99.6 | 97.7 | 90.8 | – |
| LLM preselect | Kimi K2.5 | 99.5 | 99.4 | 96.6 | 84.9 | – |
| LLM preselect | MiniMax M2.5 | 99.7 | 99.5 | 97.2 | 78.6 | – |
| RAG | GLM-5 | 99.7 | 99.2 | 99.2 | 91.9 | 83.6 |
| RAG | Kimi K2.5 | 99.7 | 99.2 | 99.5 | 91.0 | 80.7 |
| RAG | MiniMax M2.5 | 99.7 | 98.7 | 98.8 | 90.2 | 75.3 |
| Hybrid preselection | GLM-5 | 99.4 | 99.3 | 97.7 | 90.7 | 82.6 |
| Hybrid preselection | Kimi K2.5 | 99.6 | 99.6 | 98.3 | 92.0 | 76.8 |
| Hybrid preselection | MiniMax M2.5 | 99.3 | 99.6 | 97.2 | 86.1 | 70.3 |

## Table 24 — Runtime loaded-skill precision, proprietary models
**Covers:** Table 24: 0 / 10 / 100 / 1k, validation subset, implicit routing

| Model | 0 | 10 | 100 | 1k |
|---|---:|---:|---:|---:|
| Claude Opus 4.6 | 100.0 | 100.0 | 100.0 | 95.2 |
| Gemini 3.1 Pro† | 100.0 | 100.0 | 100.0 | 100.0 |
| GPT-5.4† | 100.0 | 97.3 | 90.5 | 82.7 |

## Table 25 — Preselected-skill precision by method
**Covers:** Table 25: 0 / 10 / 100 / 1k / 10k

| Method | 0 | 10 | 100 | 1k | 10k |
|---|---:|---:|---:|---:|---:|
| LLM preselect | 100.0 | 99.7 | 80.0 | 63.0 | – |
| RAG | 100.0 | 47.6 | 43.9 | 37.1 | 30.1 |
| Hybrid preselection | 100.0 | 99.8 | 84.5 | 72.0 | 52.6 |

## Table 26 — Pass@3 and loaded-skill recall by golden-skill count
**Covers:** Table 26: s = 0 / 10 / 100 / 1000 / 10000 by |G| bins

> "At 1,000 irrelevant skills, Naive exposure drops for both single-skill and multi-skill groups, showing that routing collapse is not limited to the hardest tasks."

> "with 1,000 irrelevant skills, Naive exposure loads far fewer golden skills than the explicit-routing strategies across all three demand bins."

> "partial retrieval can find one useful skill but still miss another workflow needed for a passing solution."

> "This is why the paper emphasizes all-gold coverage, loaded-skill recall, and trace analysis in addition to Pass@3."

Load is loaded-skill recall (%). s is added irrelevant skills; |G| bins tasks by number of golden skills. Naive and LLM columns show – at s=10000.

| s | \|G\| | Tasks | Naive P3 | Naive Load | LLM P3 | LLM Load | RAG P3 | RAG Load | Hybrid P3 | Hybrid Load |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 1 | 26 | 53.8 | 91.9 | 52.6 | 93.6 | 52.6 | 95.7 | 56.4 | 95.7 |
| 0 | 2-3 | 36 | 52.8 | 68.7 | 55.6 | 68.1 | 55.6 | 68.7 | 50.0 | 67.2 |
| 0 | ≥4 | 20 | 46.7 | 58.8 | 56.7 | 59.3 | 46.7 | 57.8 | 53.3 | 58.0 |
| 10 | 1 | 26 | 51.9 | 91.8 | 53.8 | 94.9 | 48.7 | 89.3 | 57.7 | 94.9 |
| 10 | 2-3 | 36 | 58.3 | 60.9 | 52.8 | 67.6 | 49.1 | 63.3 | 53.7 | 66.6 |
| 10 | ≥4 | 20 | 50.0 | 51.2 | 50.0 | 56.6 | 45.0 | 57.3 | 48.3 | 55.6 |
| 100 | 1 | 26 | 51.9 | 73.2 | 55.1 | 94.4 | 50.0 | 88.9 | 55.1 | 92.3 |
| 100 | 2-3 | 36 | 49.1 | 47.5 | 57.4 | 65.7 | 51.9 | 61.7 | 45.4 | 63.1 |
| 100 | ≥4 | 20 | 46.7 | 38.4 | 50.0 | 58.3 | 45.0 | 57.5 | 51.7 | 55.6 |
| 1000 | 1 | 26 | 38.5 | 38.0 | 52.6 | 79.5 | 42.3 | 72.0 | 55.1 | 89.3 |
| 1000 | 2-3 | 36 | 37.0 | 26.8 | 51.9 | 54.8 | 47.2 | 52.8 | 50.9 | 59.0 |
| 1000 | ≥4 | 20 | 41.7 | 14.8 | 50.0 | 52.4 | 50.9 | 51.5 | 53.3 | 53.0 |
| 10000 | 1 | 26 | – | – | – | – | 38.5 | 64.1 | 47.4 | 70.1 |
| 10000 | 2-3 | 36 | – | – | – | – | 43.5 | 42.4 | 54.6 | 48.3 |
| 10000 | ≥4 | 20 | – | – | – | – | 41.7 | 39.1 | 46.7 | 48.4 |

## H — Hybrid candidate aggregation details
**Covers:** Section H: Max / Mean / Quota merging of multi-query lists

> "Using multiple queries raises a design question: how should the retrieved lists be merged into one candidate pool?"

- "Max keeps the best similarity score that any query gives a skill."
- "Mean averages scores across queries."
- "Quota takes a fixed number of top unseen skills from each query, encouraging coverage of different sub-procedures."
- "Quota is the default in this paper, and Algorithm 2 in Appendix K gives the corresponding procedure."
- "Quota gives the strongest all-gold coverage at 10,000 irrelevant skills, which is important for multi-skill tasks where missing one required workflow can break execution."

## I — Non-golden skill loading
**Covers:** Section I: GLM-5 / Kimi K2.5 / MiniMax M2.5 at s in {0, 10, 100, 1000}, 86 tasks

- Scope: "We examine skill loading for GLM-5, Kimi K2.5, and MiniMax M2.5 at s ∈ {0, 10, 100, 1000} across all three runs."
- "This analysis covers 86 tasks, whereas the main task-success study uses the adopted 82-task subset."
- Loaded definition: "A skill counts as loaded if the agent calls load_skill on it or reads its SKILL.md file; references to skills outside the exposed library do not count."
- Golden-set restriction: "Each task's golden set is restricted to golden skills present in the library."
- Similarity test: "let N = L \ G be the loaded non-golden skills and M = G \ L the missed golden skills"; "using the RAG embedding model on the full skill name and description, formatted as name: description"; an evaluation counts when "any pair has cosine similarity strictly greater than 0.8."
- "We neither match across tasks nor compare against golden skills already loaded."
- "The threshold screens semantic overlap; it does not certify functional equivalence."
- Rates: "Non-golden loads occur in 2.32% of evaluations across scales, and potential alternatives above the threshold occur in 0.95%."
- "They concentrate at s = 1000 (Table 28) and include clear semantic neighbors such as pdf-reader and pdf, or excel and xlsx."
- "Table 29 lists all above-threshold task–model–skill-pair groups, combining repeated runs."
- "Although non-golden loading increases at the largest scale, it remains far less common than the decline in skill use."
- "Thus, routing collapse primarily reflects under-loading, not substitution of other" [chunk truncates here].

**Covers:** Tables 23–26 and Sections H–I of chunk 13-14-model-0-10-100-1k (appendix model results across 0/10/100/1k scale, plus 10k where given)
