[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# H Normalized Runtime Accounting and Controlled Lockstep Validation
**In one sentence:** Because the full 191-round evaluation spans multiple dates, host hardware generations, concurrency levels, and API endpoints, the authors normalize historical runtimes onto a shared reference scale and confirm the ranking with a fresh same-machine, same-API 5-way lockstep rerun in which Freehand is fastest overall.
## Key points
- The full 191-round evaluation spans multiple dates, host hardware generations, concurrency levels, and API endpoints, so raw wall-clock durations conflate harness speed with infrastructure noise.
- Four external confounders are identified from request-level and host-level telemetry: transient API queueing spikes, cross-date/cross-route API throughput drift, host CPU/IO generational gaps, and host concurrency contention.
- API drift examples: newer direct GPT-6-astra endpoints serve ~35% faster than earlier proxy routes, while mid-November Claude Opus 5.5 throughput slowed by ~25%.
- Host generational gaps: 64-core Zen 4/Zen 5/Granite Rapids nodes execute 1.3–2.6× faster locally than 32-core Zen 3 hosts.
- Normalization preserves every harness design choice — including token volume, turn count, local command complexity, and concurrent sub-agent API calls — by partitioning net duration into model-wait time (union of overlapping request intervals) and local execution time, then rescaling with empirical API and host×concurrency multipliers.
- Self-consistency checks: identical harness versions one month apart on AutomationBench shrink from 25%–56% gaps to 0.6%–5.2% after normalization, while already-concurrent matched-host comparisons shift by less than 1% in relative ratio.
- Controlled 5-way lockstep rerun over 44 common tasks (440 trials) gives macro-average 6.25 min and 69.1% score for Freehand (1.00×), ahead of Pi (7.24 min, 1.17×), Codex/Claude Code (7.18 min, 1.22×), DeepSeek Harness (6.89 min, 1.28×), and OpenCode (8.70 min, 1.62×).
---
## H Normalized Runtime Accounting and Controlled Lockstep Validation
**Covers:** Appendix H (H.1 Normalized Runtime Accounting; H.2 Controlled 5-Way Lockstep Validation; Tables 15–16)

> "Because the full 191-round evaluation spans multiple dates, host hardware generations, concurrency levels, and API endpoints, comparing raw wall-clock durations directly conflates harness speed with external infrastructure noise."

The appendix describes (i) how historical trial runtimes are normalized onto a shared environment scale for Table 2 and Figure 3, and (ii) a fresh controlled same-machine, same-API, 5-way lockstep rerun that independently verifies Freehand's speed advantage without any post-hoc adjustment.

## H.1 Normalized Runtime Accounting
**Covers:** Appendix H.1

Auditing request-level and host-level telemetry reveals four main external confounders: transient API queueing spikes, cross-date/cross-route API throughput drift (e.g., newer direct GPT-6-astra endpoints serving ~35% faster than earlier proxy routes, while mid-November Claude Opus 5.5 throughput slowed by ~25%), host CPU/IO generational gaps (64-core Zen 4/Zen 5/Granite Rapids nodes executing 1.3–2.6× faster locally than 32-core Zen 3 hosts), and host concurrency contention.

To isolate external infrastructure variance while "strictly preserving every harness design choice including token volume, turn count, local command complexity, and concurrent sub-agent API calls", each trial is normalized in two steps:

1. Model-wait vs. local-execution decomposition. Using request-level timestamps, each trial's net duration T_net (wall-clock minus upstream HTTP 429/5xx backoff) is partitioned into wall-clock model wait time T_llm and local execution time T_exec = T_net − T_llm. When a harness issues overlapping concurrent API calls (such as DeepSeek Harness sub-agents), T_llm takes the union of request timestamp intervals rather than their sum, avoiding double-counting and fully preserving real concurrency speedups.

2. Empirical dual-factor calibration and rescaling. Clean single-stream API latency and decode speed per model are measured via controlled probes (linear fit R² = 0.89–0.996), and local CPU, compilation, and disk slowdown curves across all 8 host hardware tiers and concurrency levels are measured via standardized microbenchmarks anchored to a reference 32-core Zen 3 host at concurrency C = 4. For each historical trial, its contemporaneous API speed multiplier ρ_api (using hierarchical 15-minute, hourly, 3-hour, and daily windows against the clean probe baseline) and host × concurrency multiplier ρ_exec are computed, both components are rescaled onto the shared reference host, and the API term is anchored back to each model's historical median API speed ρ̄_api[m] so magnitudes remain directly interpretable on each model's typical scale:

T_aligned = (T_llm / ρ_api) · ρ̄_api[m] + (T_exec / ρ_exec).

**Consistency verification.** Self-consistency checks confirm normalization removes infrastructure drift without over-correcting paired runs: for identical harness versions evaluated one month apart on AutomationBench, cross-round mean runtime gaps shrink from 25%–56% before normalization to 0.6%–5.2% afterward, while comparisons already executed concurrently on matched hosts (e.g., Gemini 4 Carbon, Claude Sonnet 5.5, and GPT-6 Sol on Terminal-Bench 4) shift in relative ratio by less than 1%.

## H.2 Controlled 5-Way Lockstep Validation
**Covers:** Appendix H.2

To validate the runtime ranking directly without relying on any post-hoc calibration, a fresh controlled rerun is conducted across all five benchmarks on both GPT-6-astra and Claude Opus 5.5 (`high` reasoning effort):

- Same machine, same API, same time window. For every task, all five harnesses (Freehand, Codex / Claude Code, Pi, OpenCode, and DeepSeek Harness, using the identical pinned versions and configurations from Table 4) launch simultaneously in 5-way lockstep on identical or homogeneous host hardware, sharing the same API endpoint and time window.
- Representative subset and pure agent runtime. On each benchmark, representative non-long-tail tasks covering multiple domains are drawn and pure net agent execution time is measured (excluding container image build, environment setup, and post-run grading).
- Common completed tasks. Results are reported over the common task set completed normally across both models and all five harnesses: 20 AutomationBench, 9 Agents' Last Exam, 9 OSWorld 2.1, 4 Terminal-Bench 4, and 2 Terminal-Bench Science tasks (44 common tasks, 440 trials total).

> "Across equal-weight macro averages of all 10 benchmark–model cells, **Freehand** is the fastest harness overall (6.25 min, 1.00×) while simultaneously achieving the highest average score (69.1%), ahead of Pi (7.24 min, 1.17×), first-party Codex/Claude Code (7.18 min, 1.22×), DeepSeek Harness (6.89 min, 1.28×), and OpenCode (8.70 min, 1.62×)."

> "The resulting speed hierarchy closely mirrors our normalized main-table rankings, confirming under strictly matched execution conditions that Freehand is not only more accurate and far cheaper, but also genuinely faster."

### Table 15 — Controlled 5-way lockstep validation summary
**Covers:** Table 15 (44 tasks: 20 AutomationBench, 9 ALE, 9 OSWorld 2.1, 4 TB4, 2 TB-Science; 440 trials; equal-weight macro averages across all 10 benchmark–model cells; GPT-6-astra and Claude Opus 5.5, `high` effort)

| Harness | Mean Time (min) ↓ | Mean Rel. Time ↓ | Mean Score (%) ↑ |
|---|---|---|---|
| **Freehand** (Ours) | 6.25 | 1.00× | 69.1 |
| Pi | 7.24 | 1.17× | 59.3 |
| Codex / Claude Code | 7.18 | 1.22× | 59.3 |
| DeepSeek Harness | 6.89 | 1.28× | 61.2 |
| OpenCode | 8.70 | 1.62× | 68.6 |

### Table 16 — Per-setting controlled 5-way lockstep runtimes (strict common-task subset)
**Covers:** Table 16 (mean net agent execution time in minutes and relative ratio vs. Freehand in parentheses; bold denotes fastest per row)

| Benchmark | Model | N | **Freehand** (Ours) | Codex / CC | Pi | OpenCode | DeepSeek Harness |
|---|---|---|---|---|---|---|---|
| AutomationBench | GPT-6-astra | 20 | 1.97 (1.00×) | 1.94 (0.98×) | 1.63 (0.83×) | 2.45 (1.24×) | 2.50 (1.26×) |
| AutomationBench | Claude Opus 5.5 | 20 | 0.77 (1.00×) | 0.80 (1.04×) | 0.87 (1.13×) | 0.84 (1.10×) | 0.86 (1.11×) |
| Agents' Last Exam | GPT-6-astra | 9 | 2.81 (1.00×) | 3.15 (1.12×) | 2.33 (0.83×) | 4.39 (1.56×) | 3.34 (1.19×) |
| Agents' Last Exam | Claude Opus 5.5 | 9 | 1.04 (1.00×) | 2.03 (1.95×) | 2.04 (1.96×) | 2.30 (2.21×) | 2.22 (2.14×) |
| OSWorld 2.1 | GPT-6-astra | 9 | 3.62 (1.00×) | 5.97 (1.65×) | 5.01 (1.38×) | 12.13 (3.35×) | 5.99 (1.66×) |
| OSWorld 2.1 | Claude Opus 5.5 | 9 | 4.24 (1.00×) | 7.75 (1.83×) | 6.33 (1.49×) | 7.26 (1.71×) | 4.56 (1.08×) |
| Terminal-Bench 4 | GPT-6-astra | 4 | 6.28 (1.00×) | 4.59 (0.73×) | 5.01 (0.80×) | 8.78 (1.40×) | 7.71 (1.23×) |
| Terminal-Bench 4 | Claude Opus 5.5 | 4 | 5.73 (1.00×) | 4.73 (0.83×) | 5.32 (0.93×) | 7.47 (1.30×) | 6.66 (1.16×) |
| TB-Science | GPT-6-astra | 2 | 12.45 (1.00×) | 9.32 (0.75×) | 11.83 (0.95×) | 15.38 (1.24×) | 13.87 (1.11×) |
| TB-Science | Claude Opus 5.5 | 2 | 23.61 (1.00×) | 31.50 (1.33×) | 32.02 (1.36×) | 25.99 (1.10×) | 21.21 (0.90×) |
| Macro Average (10 cells, Mean Time) | — | 44 | 6.25 min | 7.18 min | 7.24 min | 8.70 min | 6.89 min |
| Macro Average (10 cells, Rel. Ratio) | — | 44 | 1.00× | 1.22× | 1.17× | 1.62× | 1.28× |
| Main-Paper Normalized Rel. Ratio (Ref.) | — | — | 1.00× | 1.18× | 1.16× | 1.20× | 1.43× |
