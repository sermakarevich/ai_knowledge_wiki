> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Qwen3.5-9B on Enterprise Agentic Tasks
**In one sentence:** With Qwen3.5-9B as the system model, ReAPO prompts optimized by either GPT-5 or Qwen3.5-9B itself both strongly beat the baseline on two enterprise tasks, showing a dense 9B model works as a tool-capable ReAPO optimizer.
## Key points
- Both optimized prompts improve on baseline by 41 to 48 points on Claim History and by about 25 points on Product Questions.
- On Claim History (Qwen3.5-9B system): baseline 46.0% [41.1, 50.9], ReAPO GPT-5 87.4% [83.8, 91.6], ReAPO Qwen3.5-9B 93.7% [91.6, 95.8].
- On Product Questions (Qwen3.5-9B system): baseline 63.0% [58.5, 67.4], ReAPO GPT-5 88.6% [81.9, 95.2], ReAPO Qwen3.5-9B 87.8% [79.7, 95.2].
- The Qwen3.5-9B-optimized prompt matches the GPT-5-optimized prompt within the wide intervals of both tasks.
- All scores are mean of 5 runs with 95% CI in brackets, best per row in bold; this complements the open-source results of Table 3.
- The chunk also carries appendix sections D–H (forced-final-answer re-evaluation, optimization cost, PUPA decomposition, frontier-optimizer ablation, evaluation protocol), detailed below.
---
## C Qwen3.5-9B on enterprise agentic tasks
**Covers:** Section C / Table 10

Table 10 complements the open-source results of Table 3 with two enterprise agentic tasks, using Qwen3.5-9B as the system model.

Table 10: Enterprise agentic tasks with Qwen3.5-9B as system model (%). Subscripts denote the optimizer of the ReAPO prompt. Mean of 5 runs, with 95% CI in brackets. Best per row in bold.

| Agentic task | Baseline | ReAPO GPT-5 | ReAPO Qwen3.5-9B |
|---|---|---|---|
| Claim History | 46.0 [41.1, 50.9] | 87.4 [83.8, 91.6] | 93.7 [91.6, 95.8] |
| Product Questions | 63.0 [58.5, 67.4] | 88.6 [81.9, 95.2] | 87.8 [79.7, 95.2] |

> "Both optimized prompts improve on the baseline, by 41 to 48 points on Claim History and by approximately 25 points on Product Questions."

> "The prompt optimized by Qwen3.5-9B itself matches the one optimized by GPT-5 within the wide intervals of both tasks."

> "A dense 9B model thus suffices as a tool-capable ReAPO optimizer on these tasks."

## D Enterprise results with a forced final answer
**Covers:** Section D / Table 11

Table 11 re-evaluates the methods of Table 5 under a protocol in which every episode ends with a scored answer: once an agent reaches a task-specific call limit, the loop requires a final tool call carrying the agent's structured output. The limit is the 95th percentile of model calls in successful episodes run with a 30-call budget. The protocol is identical for all methods.

- Relative to Table 5, it mostly lifts prompts whose episodes would otherwise not terminate, such as the baseline and ReAPO on Claim History and GEPA on Product Questions.
- ReAPO leads GEPA on all four tasks where an optimizer changed the baseline prompt, with non-overlapping confidence intervals on Meeting Management, Product Questions and SQL.

Table 11: Agent benchmark results (%) with a forced final tool call at a task-specific call limit. GPT-5 as both optimizer and evaluation model. Scores are the mean over 5 independent trials, with 95% CI in brackets. On Customer Support neither optimizer changed the baseline prompt, so all three rows report the same evaluation. Best in bold.

| Method | Claim History | Customer Support | Meeting Management | Product Qs | SQL |
|---|---|---|---|---|---|
| Baseline | 62.9 [60.7, 64.4] | 74.9 [72.5, 77.0] | 51.0 [42.5, 56.9] | 84.4 [80.7, 88.1] | 73.8 [72.4, 75.3] |
| GEPA | 89.6 [86.4, 93.2] | 74.9 [72.5, 77.0] | 72.1 [67.9, 77.4] | 85.2 [81.5, 88.1] | 80.4 [79.2, 81.7] |
| ReAPO | 94.4 [92.6, 96.0] | 74.9 [72.5, 77.0] | 92.3 [91.8, 92.8] | 91.8 [90.4, 92.6] | 84.5 [82.8, 86.3] |

## E Optimization cost: exact values
**Covers:** Section E / Tables 12–13

Tables 12 and 13 list the exact values behind the four panels of Figure 3. Table 12 covers the GPT-4.1 Mini runs, with rollout budgets, the input/output token split and cost, and Table 13 the wall-time of the GPT-5 runs.

- GEPA's token overhead is mostly input tokens on HotpotQA and HoVer, whereas on AIME it is dominated by output tokens (9.9M vs. 1.1M for ReAPO).
- On LiveBench, GEPA's input volume is slightly below ReAPO's and the gap comes from output tokens.
- Measurement: tokens and cost cover the optimization phase only (optimizer, reflection, and system-model calls), excluding the held-out test evaluation and its judge calls.
- GEPA's token counts come from the optimization logs released with its artifact.
- For both methods, cost is recomputed from input and output tokens at GPT-4.1 Mini list prices as of October 2026 ($0.40 per million input tokens and $1.60 per million output tokens), without cached-input discounts, so that both are priced by the same rule.
- Table 12 also lists ReAPO's cost with its cached input charged at $0.10 per million tokens, which lowers it by 16–26%.
- Wall-time (Table 13) is the end-to-end time to the selected prompt, taken from the logs of the GPT-5 optimization runs, orchestrated from the same machine (Apple M2 Pro, 32 GB RAM) with 50 concurrent rollouts for both methods.
- This measure does not control per-call latency or cloud-service conditions.

Table 12: Optimization-phase rollouts, tokens and cost per benchmark, with GPT-4.1 Mini as optimizer and system model. Rollouts: optimization budgets (GEPA's matched to MIPROv2's, ReAPO's (R+1) × |Dtrain|). Tokens in millions, cost in USD at list prices without cached-input discounts. Values in parentheses give ReAPO's cost with cached input at the discounted rate.

| Benchmark | Method | Rollouts | In (M) | Out (M) | Total (M) | Cost ($) |
|---|---|---|---|---|---|---|
| HotpotQA | GEPA | 6,871 | 21.43 | 3.31 | 24.74 | 13.9 |
| HotpotQA | ReAPO | 900 | 3.82 | 0.47 | 4.30 | 2.3 (1.9) |
| HoVer | GEPA | 7,051 | 21.06 | 4.84 | 25.90 | 16.2 |
| HoVer | ReAPO | 900 | 5.56 | 1.07 | 6.63 | 3.9 (3.2) |
| AIME | GEPA | 1,839 | 4.52 | 9.92 | 14.44 | 17.7 |
| AIME | ReAPO | 270 | 2.05 | 1.12 | 3.17 | 2.6 (2.1) |
| LiveBench | GEPA | 1,839 | 2.73 | 2.59 | 5.32 | 5.2 |
| LiveBench | ReAPO | 726 | 2.95 | 1.13 | 4.07 | 3.0 (2.3) |
| IFBench | GEPA | 3,593 | 5.37 | 2.24 | 7.61 | 5.7 |
| IFBench | ReAPO | 1,050 | 2.39 | 0.97 | 3.36 | 2.5 (2.1) |
| PUPA | GEPA | 2,426 | 6.24 | 2.07 | 8.31 | 5.8 |
| PUPA | ReAPO | 666 | 3.98 | 0.92 | 4.90 | 3.1 (2.3) |
| Total | GEPA | 23,619 | 61.35 | 24.97 | 86.32 | 64.5 |
| Total | ReAPO | 4,512 | 20.75 | 5.68 | 26.43 | 17.4 (13.9) |

Table 13: Optimization wall-time to the selected prompt per benchmark, with GPT-5 as optimizer and GPT-4.1 Mini as system model.

| Method | HotpotQA | HoVer | AIME | LiveBench | IFBench | PUPA | Total |
|---|---|---|---|---|---|---|---|
| GEPA | 2h 52m | 3h 09m | 7h 16m | 1h 21m | 1h 25m | 4h 26m | 20h 29m |
| ReAPO | 22m | 1h 23m | 46m | 35m | 36m | 1h 38m | 5h 20m |

## F PUPA privacy-utility decomposition
**Covers:** Section F / Table 14

The PUPA score averages two judge-assessed components per example: answer quality (whether the final response fulfills the user's request) and external-request privacy (one minus the fraction of the user's private information leaked in the request sent to the external model).

Table 14 reports both components for the GEPA and ReAPO prompts optimized with GPT-4.1 Mini (Table 1), evaluated on GPT-4.1 Mini and transferred zero-shot to Qwen3.5-9B (Table 4).

- The ReAPO prompt separates the two objectives explicitly, imposing a strict privacy boundary on the external request while instructing the responder to preserve the user's intent and answer utility.
- GEPA's prompt entangles anonymization with task-fidelity instructions and leaves the trade-off to the system model.
- On GPT-4.1 Mini this favors GEPA, whose lead rests entirely on external-request privacy while ReAPO attains higher answer quality.
- On Qwen3.5-9B, which follows ReAPO's explicit privacy hierarchy more reliably, ReAPO leads on both components.
- The advantage of GEPA's prompt is therefore specific to GPT-4.1 Mini, whereas the privacy-first structure of the ReAPO prompt carries over to Qwen3.5-9B.

Table 14: PUPA decomposition (%) into external-request privacy (1−leakage) and answer quality. The PUPA score is their mean. Both prompts were optimized with GPT-4.1 Mini.

| System model | Method | Privacy | Quality | PUPA |
|---|---|---|---|---|
| GPT-4.1 Mini | GEPA | 93.9 | 92.0 | 93.0 |
| GPT-4.1 Mini | ReAPO | 88.9 | 93.8 | 91.4 |
| Qwen3.5-9B | GEPA | 86.9 | 94.0 | 90.5 |
| Qwen3.5-9B | ReAPO | 96.1 | 95.8 | 95.9 |

## G Frontier Optimizer Ablation
**Covers:** Section G / Table 15 (values in text)

Table 15 compares two frontier models as the ReAPO optimizer, GPT-5 and Claude Opus 4.6, with the same skill protocol, tools and evaluation model.

- Opus matches or slightly exceeds GPT-5 on five of six benchmarks (all but HoVer).
- Its clearest gain is on IFBench (55.1% vs. 52.0%, with non-overlapping confidence intervals).
- On PUPA, where ReAPO trails GEPA under the GPT-4.1 Mini optimizer (Table 1), both frontier optimizers lift ReAPO above GEPA's GPT-5-optimized score (93.1% and 93.3% vs. 91.1%, Table 2).
- Side experiment: PUPA optimized with the aggregate score alone, without the separate quality and leakage judgments the evaluator otherwise reports. With this reduced feedback, ReAPO reaches 84.2% with GPT-4.1 Mini and 85.3% with GPT-5 as the optimizer, whereas the Opus run, which also received only the aggregate score, reaches 93.3%.
- A sufficiently capable optimizer thus appears to infer from per-example outputs where the privacy-quality trade-off needs adjusting.
- This supports the view that ReAPO's residual regressions track optimizer capability rather than limitations of the protocol.
- The protocol thus carries over unchanged to a frontier optimizer from another provider, with comparable or better results.

## H Evaluation protocol and optimizer information
**Covers:** Section H / Tables 16–17 (described in text)

Scoring functions:

- Per-example scoring targets are fixed before optimization, and every selected prompt is evaluated with the same scorer on the held-out test split.
- Table 16 defines the scorer of each benchmark.
- On public benchmarks, the reported score is the mean of the per-example scores.
- On enterprise tasks, each datapoint is scored by a battery of evaluators.
- PUPA is the only public benchmark scored by LLM judges.
- Enterprise batteries combine LLM judgments with deterministic checks of outputs, tool selection, arguments, order, and counts, so they measure both answer and execution correctness.
- LLM-judged components in Table 16 are scored by GPT-4o, and PUPA's quality and leakage by GEPA's GPT-4.1 Mini judges.

Information available to each optimizer:

- Methods share target programs, system models, scoring functions, data splits, and held-out test protocol, but receive optimization evidence through their own released interfaces, kept rather than imposing a common observation format.
- Table 17 lists these channels.
- GEPA receives more task-specific, gold-grounded per-example feedback than ReAPO on several public tasks, and MIPROv2 receives program context and demonstrations that ReAPO lacks, whereas ReAPO receives generic per-example evaluator results and execution traces.
- Because the value of each channel varies by task, the main results compare complete optimization procedures rather than information-matched search controllers.
