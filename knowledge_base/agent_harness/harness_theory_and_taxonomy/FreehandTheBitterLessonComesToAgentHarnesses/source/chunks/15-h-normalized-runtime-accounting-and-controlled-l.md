# **H Normalized Runtime Accounting and Controlled Lockstep** **Validation**

### **H Normalized Runtime Accounting and Controlled Lockstep** **Validation**


Because the full 191-round evaluation spans multiple dates, host hardware generations, concurrency
levels, and API endpoints, comparing raw wall-clock durations directly conflates harness speed
with external infrastructure noise. This appendix describes (i) how we normalize historical trial
runtimes onto a shared environment scale for Table 2 and Figure 3, and (ii) a fresh controlled
same-machine, same-API, 5-way lockstep rerun that independently verifies Freehand’s speed
advantage without any post-hoc adjustment.


**H.1** **Normalized Runtime Accounting**


Auditing request-level and host-level telemetry across all runs reveals four main external confounders: transient API queueing spikes, cross-date/cross-route API throughput drift (e.g.,
newer direct GPT-6-astra endpoints serving _∼_ 35% faster than earlier proxy routes, while midNovember Claude Opus 5.5 throughput slowed by _∼_ 25%), host CPU/IO generational gaps (64-core
Zen 4/Zen 5/Granite Rapids nodes executing 1.3–2.6 _×_ faster locally than 32-core Zen 3 hosts),
and host concurrency contention.

To isolate external infrastructure variance while _strictly_ _preserving_ _every_ _harness_ _design_ _choice_  including token volume, turn count, local command complexity, and concurrent sub-agent API
calls—we normalize each trial in two steps:


30

1. Model-wait vs. local-execution decomposition. Using request-level timestamps, we partition
each trial’s net duration _T_ net (wall-clock minus upstream HTTP 429/5xx backoff) into wallclock model wait time _T_ llm and local execution time _T_ exec = _T_ net _−_ _T_ llm. Whenever a harness
issues overlapping concurrent API calls (such as DeepSeek Harness sub-agents), _T_ llm takes the
_union_ of request timestamp intervals rather than their sum, avoiding double-counting and fully

preserving real concurrency speedups.


2. Empirical dual-factor calibration and rescaling. We measure clean single-stream API latency
and decode speed per model via controlled probes (linear fit _R_ [2] = 0 _._ 89–0 _._ 996) and measure
local CPU, compilation, and disk slowdown curves across all 8 host hardware tiers and
concurrency levels via standardized microbenchmarks anchored to a reference 32-core Zen 3
host at concurrency _C_ = 4. For each historical trial, we compute its contemporaneous API
speed multiplier _ρ_ api (using hierarchical 15-minute, hourly, 3-hour, and daily windows against
the clean probe baseline) and host _×_ concurrency multiplier _ρ_ exec, rescale both components onto
the shared reference host, and anchor the API term back to each model’s historical median
API speed _ρ_ ¯ [(] api _[m]_ [)] [so] [magnitudes] [remain] [directly] [interpretable] [on] [each] [model’s] [typical] [scale:]



_T_ aligned = _[T]_ [llm]

_ρ_ api




_·_ _ρ_ ¯ [(] api _[m]_ [)] [+] _[T]_ [exec]

_ρ_ exec



_._



**Consistency verification.** Self-consistency checks confirm that the normalization removes infrastructure drift without over-correcting paired runs: for identical harness versions evaluated
one month apart on AutomationBench, cross-round mean runtime gaps shrink from 25%–56%
before normalization to 0.6%–5.2% afterward, while comparisons that were already executed
concurrently on matched hosts (e.g., Gemini 4 Carbon, Claude Sonnet 5.5, and GPT-6 Sol on
Terminal-Bench 4) shift in relative ratio by less than 1%.


**H.2** **Controlled 5-Way Lockstep Validation**


To validate the runtime ranking directly without relying on any post-hoc calibration, we conduct
a fresh controlled rerun across all five benchmarks on both GPT-6-astra and Claude Opus 5.5
( `high` reasoning effort):


- Same machine, same API, same time window. For every task, all five harnesses (Freehand,
Codex / Claude Code, Pi, OpenCode, and DeepSeek Harness, using the identical pinned
versions and configurations from Table 4) launch simultaneously in 5-way lockstep on identical
or homogeneous host hardware, sharing the same API endpoint and time window.


- Representative subset and pure agent runtime. On each benchmark, we draw representative
non-long-tail tasks covering multiple domains and measure pure net agent execution time
(excluding container image build, environment setup, and post-run grading).


- Common completed tasks. For strictly paired apples-to-apples comparison, we report results
over the common task set completed normally across both models and all five harnesses:
20 AutomationBench, 9 Agents’ Last Exam, 9 OSWorld 2.1, 4 Terminal-Bench 4, and 2
Terminal-Bench Science tasks (44 common tasks, 440 trials total).


Tables 15 and 16 summarize the controlled lockstep results. Across equal-weight macro averages
of all 10 benchmark–model cells, **Freehand** is the fastest harness overall (6.25 min, 1.00 _×_ )
while simultaneously achieving the highest average score (69.1%), ahead of Pi (7.24 min, 1.17 _×_ ),
first-party Codex/Claude Code (7.18 min, 1.22 _×_ ), DeepSeek Harness (6.89 min, 1.28 _×_ ), and
OpenCode (8.70 min, 1.62 _×_ ). The resulting speed hierarchy closely mirrors our normalized
main-table rankings, confirming under strictly matched execution conditions that Freehand is
not only more accurate and far cheaper, but also genuinely faster.


31

**Table 15** Controlled 5-way lockstep validation summary across all five benchmarks. All five harnesses run
concurrently on identical/homogeneous hardware, identical API endpoints, and the same time window over
the common task set completed normally across both models ( `GPT-6-astra` and `Claude` `Opus` `5.5`, `high`
effort) and all five harnesses (44 tasks: 20 AutomationBench, 9 ALE, 9 OSWorld 2.1, 4 TB4, 2 TB-Science;
440 trials total). Values are equal-weight macro averages across all 10 benchmark–model cells.


Harness Mean Time (min) _↓_ Mean Rel. Time _↓_ Mean Score (%) _↑_


**Freehand** (Ours) 6.25 1.00 _×_ 69.1
Pi 7.24 1.17 _×_ 59.3
Codex / Claude Code 7.18 1.22 _×_ 59.3
DeepSeek Harness 6.89 1.28 _×_ 61.2
OpenCode 8.70 1.62 _×_ 68.6


**Table 16** Per-setting controlled 5-way lockstep runtimes (strict common-task subset). Entries report mean
net agent execution time in minutes and relative ratio vs. Freehand in parentheses; bold denotes the
fastest harness per row. Across all 10 cells, Freehand achieves the lowest macro-average runtime and
relative ratio, closely matching the normalized main-paper hierarchy.


Benchmark Model _N_ **Freehand** (Ours) Codex / CC Pi OpenCode DeepSeek Harness


AutomationBench GPT-6-astra 20 1.97 (1.00 _×_ ) 1.94 (0.98 _×_ ) 1.63 (0.83 _×_ ) 2.45 (1.24 _×_ ) 2.50 (1.26 _×_ )
AutomationBench Claude Opus 5.5 20 0.77 (1.00 _×_ ) 0.80 (1.04 _×_ ) 0.87 (1.13 _×_ ) 0.84 (1.10 _×_ ) 0.86 (1.11 _×_ )


Agents’ Last Exam GPT-6-astra 9 2.81 (1.00 _×_ ) 3.15 (1.12 _×_ ) 2.33 (0.83 _×_ ) 4.39 (1.56 _×_ ) 3.34 (1.19 _×_ )
Agents’ Last Exam Claude Opus 5.5 9 1.04 (1.00 _×_ ) 2.03 (1.95 _×_ ) 2.04 (1.96 _×_ ) 2.30 (2.21 _×_ ) 2.22 (2.14 _×_ )


OSWorld 2.1 GPT-6-astra 9 3.62 (1.00 _×_ ) 5.97 (1.65 _×_ ) 5.01 (1.38 _×_ ) 12.13 (3.35 _×_ ) 5.99 (1.66 _×_ )
OSWorld 2.1 Claude Opus 5.5 9 4.24 (1.00 _×_ ) 7.75 (1.83 _×_ ) 6.33 (1.49 _×_ ) 7.26 (1.71 _×_ ) 4.56 (1.08 _×_ )


Terminal-Bench 4 GPT-6-astra 4 6.28 (1.00 _×_ ) 4.59 (0.73 _×_ ) 5.01 (0.80 _×_ ) 8.78 (1.40 _×_ ) 7.71 (1.23 _×_ )
Terminal-Bench 4 Claude Opus 5.5 4 5.73 (1.00 _×_ ) 4.73 (0.83 _×_ ) 5.32 (0.93 _×_ ) 7.47 (1.30 _×_ ) 6.66 (1.16 _×_ )


TB-Science GPT-6-astra 2 12.45 (1.00 _×_ ) 9.32 (0.75 _×_ ) 11.83 (0.95 _×_ ) 15.38 (1.24 _×_ ) 13.87 (1.11 _×_ )
TB-Science Claude Opus 5.5 2 23.61 (1.00 _×_ ) 31.50 (1.33 _×_ ) 32.02 (1.36 _×_ ) 25.99 (1.10 _×_ ) 21.21 (0.90 _×_ )


Macro Average (10 cells, Mean Time) 44 6.25 min 7.18 min 7.24 min 8.70 min 6.89 min
Macro Average (10 cells, Rel. Ratio) 44 1.00 _×_ 1.22 _×_ 1.17 _×_ 1.62 _×_ 1.28 _×_
_Main-Paper_ _Normalized_ _Rel._ _Ratio_ _(Ref.)_  - 1.00 _×_ 1.18 _×_ 1.16 _×_ 1.20 _×_ 1.43 _×_
