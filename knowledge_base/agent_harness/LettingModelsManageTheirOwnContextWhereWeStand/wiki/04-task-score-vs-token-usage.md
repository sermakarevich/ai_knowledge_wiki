[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Task Score vs Token Usage
**In one sentence:** This chunk plots task score against cumulative/total token usage for OfficeQA Pro v2 and MLE-bench Lite and shows why compacting forces recomputation after the edit.
## Key points
- Figure 10 plots Task score (%) against cumulative input tokens per run on OfficeQA Pro v2, split by harness-driven vs model-driven and by model, including DeepSeek V4 Pro and Claude Opus 5.5.
- In Figure 10, points at 8K–64K context budgets are labelled with their budget, and points are ordered by tokens so labels may not ascend.
- Cumulative input counts all input tokens, cached or not, at every turn, and runs below 95% trace coverage are excluded.
- Figure 11 plots Mean leaderboard percentile against total input + output tokens per run on MLE-bench Lite, split by harness-driven vs model-driven and by model, including GPT-6.1 Sol, Kimi K3, DeepSeek V4 Pro, and Claude Opus 5.5.
- In Figure 11, token usage includes repeated prompts, lines join increasing budgets and may turn back in token usage, and Kimi K3 points combine several context budgets using equal-weight averages.
- Figure 12 shows that compacting B shortens the prompt but the summary and everything after it must be computed again: A stays cached and reused from KV cache, while the fresh summary plus C needs fresh computation.
- The chunk tail also shows a comparison of model-driven (NOOA's context API) vs harness-driven (summarize, keep last 10 events) as reduction in prefill tokens per request and task reward delta of suffix KV reuse minus no KV reuse.
---
## Figure 10 — Score vs token usage, OfficeQA Pro v2
**Covers:** Figure 10 caption and axes as extracted

| Item | Exact text / value from chunk |
|---|---|
| Title | `Figure 10 \| Score vs. token usage, OfficeQA Pro v2, harness-driven vs. model-driven, by model.` |
| X-axis | `Cumulative input tokens per run` with ticks such as `0, 20M, 40M, 60M`, `0, 50M, 100M, 150M`, `0, 100M, 200M, 300M`, `0, 10M, 20M` across panels |
| Y-axis | `Task score (%)` with ticks `0, 20, 40` (and `60` in one panel) |
| Point labels | `points at 8K–64K are labelled with their context budget` |
| Token definition | `Cumulative input counts all input tokens, cached or not, at every turn.` |
| Ordering note | `Points are ordered by tokens, so labels may not ascend.` |
| Filter | `Runs below 95% trace coverage are excluded.` |
| Models named in panels | `DeepSeek V4 Pro`, `Claude Opus 5.5` |

> Verbatim caption: `Figure 10 | Score vs. token usage, OfficeQA Pro v2, harness-driven vs. model-driven, by model. Cumulative input tokens; points at 8K–64K are labelled with their context budget. Cumulative input counts all input tokens, cached or not, at every turn. Points are ordered by tokens, so labels may not ascend. Runs below 95% trace coverage are excluded.`

## Figure 11 — Score vs token usage, MLE-bench Lite
**Covers:** Figure 11 caption and axes as extracted

| Item | Exact text / value from chunk |
|---|---|
| Title | `Figure 11 \| Score vs. token usage, MLE-bench Lite, harness-driven vs. model-driven, by model.` |
| X-axis | `Total tokens per run, input + output` with ticks such as `0M, 20M, 40M, 60M, 80M`, `0M, 50M, 100M`, `0M, 5M, 10M` across panels |
| Y-axis | `Mean leaderboard percentile` with ticks `0, 20, 40, 60, 80, 100` |
| Point labels | `points labelled with their context budget` including `8K`, `16K`, `32K`, `64K`, `128K`, `256K`, `512K` in the garbled panel text |
| Token definition | `Total input + output tokens, points labelled with their context budget. Token usage is the total recorded input and output tokens per run, including repeated prompts.` |
| Line note | `Lines join increasing budgets and may turn back in token usage.` |
| Kimi K3 note | `Kimi K3 points combine several context budgets using equal-weight averages.` |
| Models named in panels | `GPT-6.1 Sol`, `Kimi K3`, `DeepSeek V4 Pro`, `Claude Opus 5.5` |
| Harness vs model labels | `harness-driven`, `model-driven` |

> Verbatim caption: `Figure 11 | Score vs. token usage, MLE-bench Lite, harness-driven vs. model-driven, by model. Total input + output tokens, points labelled with their context budget. Token usage is the total recorded input and output tokens per run, including repeated prompts. Lines join increasing budgets and may turn back in token usage. Kimi K3 points combine several context budgets using equal-weight averages.`

## Figure 12 — Compacting forces recomputation
**Covers:** Figure 12 diagram labels and caption as extracted

| Before edit | After compacting B |
|---|---|
| `A · cached` | `A · still cached` |
| `B · cached` | `Summary` |
| `C · cached` | `C · recomputed` |

| Item | Exact text from chunk |
|---|---|
| Reuse | `prefix reused`, `reused from KV cache` |
| Fresh work | `fresh computation: summary + everything after the edit`, `needs fresh computation` |

> Verbatim caption: `Figure 12 | Compacting B shortens the prompt, but the summary and everything after it must be computed again.`

## Trailing fragment in chunk — prefill reduction and reward delta
**Covers:** Lines 115–141 as extracted; appears to be the start of the next figure

| Item | Exact text / value from chunk |
|---|---|
| Left comparison | `Model-driven (NOOA's context API)` vs `Harness-driven (summarize, keep last 10 events)` |
| Left metric | `Reduction in prefill tokens per request`, `% vs. standard prefix caching, higher is better` |
| Right metric | `Task reward delta`, `suffix KV reuse minus no KV reuse, with ± error` |
| OfficeQA Pro values | `+15.1% ± 0.8`, `+12.6% ± 0.7`; `+0.000 ± 0.02`, `+0.000 ± 0.02` for `task score` |
| MLE-bench Lite values | `+5.6% ± 1.1`, `+5.3% ± 1.2`; `-0.011 ± 0.03` and `+0.081 ± 0.05` for `mean leaderboard %ile` |
| DeepSWE values | `+4.3% ± 0.3`, `+1.0% ± 0.2`; `+0.013 ± 0.02`, `-0.043 ± 0.04` for `fail-to-pass rate` |
| Axes | `Reduction in prefill tok/request (%)` with `30% 20% 10% 0%`; `Task reward delta vs no KV reuse` with `-0.2 -0.1 0.0 0.1 0.2` |

**Covers:** task-score vs cumulative/total token usage (accuracy-efficiency frontier); source chunk 04-task-score-task-score, Figures 10–12 plus trailing prefill/reward fragment.
