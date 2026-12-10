> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Statistical Pooling
**In one sentence:** The chunk fits one common change in success rate pooled across comparisons with task-stratified weighting and joint bootstrap bands, finding a pooled change of −1.9% with no individually detectable variant effect and bounding the average effect rather than any single variant.
## Key points
- The pooled model fits one common change in success rate with a fixed effect for each task within each comparison (465 strata), as a weighted mean of within-task differences with weights *n₁n₀/(n₁+n₀)*.
- The pool excludes TB-Science, counts each TB2 tool set with Sol twice (three runs per task vs its own Codex runs, plus four runs per task vs the four-run study's Codex runs), and compares preview and Lowfat variants with unmodified Codex under the subscription login.
- Uncertainty uses 20,000 task-bootstrap draws that resample tasks within each benchmark jointly across comparisons, plus a conditional-logit model and an exact sign-flip test across tasks (subagents enabled: *p* = 0.055).
- Across all seven variants (25 comparisons, 2,940 runs), the pooled success-rate change is −1.9% [−5.0%, +1.0%] with a 90% interval of [−4.4%, +0.6%]; without subagents enabled it is −1.3% [−4.2%, +1.6%], 90% [−3.7%, +1.2%].
- No variant's pooled change is statistically detectable before or after Holm correction; the largest is subagents enabled at −7.3% [−14.6%, −1.3%] over 300 runs, resting on 8 of 30 tasks.
- The pooled bound limits the average, not individual variants: jointly the 90% bands still allow a single change of up to 15.5% (12.4% without subagents enabled), with smallest margins 4.11–4.81% whether each run, comparison, or variant is weighted equally.
- Enabling subagents multiplies cost by 3.0× at high effort on TB2 and by 10–24× at max effort on SWE-bench Lite and TB2 (about 20 subagents per run at max effort: 19.9 on SWE-bench Lite, 20.8 on TB2) without a statistically detectable success-rate gain, and raises wall time by 1.24×, 1.54×, and 1.28× respectively.
- The tool-output cap's saving comes mostly from fewer tool-output tokens per call (−21.5% of −25.8% total with Luna; −12.7% of −14.3% with Sol), cutting tokens per call 44% with Luna and 30% with Sol while call counts change little (−5% and +4%).
---
## Statistical pooling method
**Covers:** Appendix pooling paragraph (Table 32 setup)

> "**Statistical pooling.** We fit one common change in success rate with a fixed effect for each task within each comparison (465 strata), making the estimate a weighted mean of within-task differences with weights _n_1_n_0_/(_n_1 + _n_0) for _n_1 and _n_0 graded runs in the two configurations."

- The pool excludes TB-Science, includes each TB2 tool set with Sol twice (three runs per task compared with its own Codex runs, and four runs per task compared with the Codex runs of the four-run study), and compares the preview and Lowfat variants with unmodified Codex under the subscription login.
- "Bootstrap intervals, including for the conditional logit model, use 20,000 task-bootstrap draws that resample tasks within each benchmark jointly across comparisons because the studies share tasks and some comparisons share their Codex runs."

## Pooled results (Table 32)
**Covers:** Table 32 — change in success rate pooled within each Codex variant and across all seven

"_Table 32._ Change in success rate pooled within each Codex variant and across all seven. Brackets give 95% task-bootstrap intervals. The joint band is a simultaneous 90% band across the seven variants, whereas the pooled rows report their 90% interval. The exact sign-flip test across tasks determines whether a change is statistically detectable (subagents enabled: _p_ = 0.055), and the bootstrap intervals quantify its size. Runs: summed over each row's comparisons, so a control run shared by several comparisons counts once in each (2,580 distinct runs across all seven)."

| Variant | Benchmarks and models | Runs | Success-rate change (%) | Joint 90% band |
|---|---|---|---|---|
| Subagents enabled | SWE-bench Lite (max); TB2 (max, high); Sol | 300 | −7.3 [−14.6, −1.3] | [−15.5, +0.8] |
| Pi4 tool set | 3 benchmarks × 2 models; TB2, Sol twice | 660 | −1.2 [−8.3, +7.2] | [−10.7, +8.3] |
| Native4 tool set | 3 benchmarks × 2 models; TB2, Sol twice | 660 | −3.3 [−7.8, +1.0] | [−8.7, +2.0] |
| Concise tool descriptions | TB2 × 2 models | 240 | +5.0 [−0.9, +11.5] | [−2.5, +12.5] |
| Tool-output cap | TB2 × 2 models, paired control | 360 | −3.3 [−9.4, +2.8] | [−10.7, +4.1] |
| Preview | TB2 × 2 models, vs. subscription login | 360 | −1.7 [−5.0, +1.7] | [−5.6, +2.3] |
| Lowfat | TB2 × 2 models, vs. subscription login | 360 | +0.6 [−2.8, +4.4] | [−3.9, +5.0] |
| All seven, pooled | 25 comparisons | 2,940 | −1.9 [−5.0, +1.0] | 90%: [−4.4, +0.6] |
| Without subagents enabled | 22 comparisons | 2,640 | −1.3 [−4.2, +1.6] | 90%: [−3.7, +1.2] |

## Scope of the pooled bound
**Covers:** Scope paragraph following Table 32

> "**Scope of the pooled bound.** It bounds the average rather than individual variants. Jointly across the seven variants, the 90% bands still allow a single change of up to 15.5% (12.4% without subagents enabled)."

- "The bound holds whether each run, each comparison, or each variant is weighted equally (smallest margins 4.11–4.81%) and when the cap is compared with unmodified Codex under the subscription login (4.27–4.91%), though not when excluding the preview and Lowfat variants, which rarely trigger (5.02–5.47%)."

## Pooled within each variant
**Covers:** Pooled-within-variant paragraph

> "**Pooled within each variant.** No variant's change is statistically detectable, before or after Holm correction. The largest change, _−_7._3% [_−_14._6, _−_1._3] with subagents enabled across 300 runs, rests on 8 of 30 tasks (exact sign-flip _p_ = 0._055)."

## Subagent delegation (B.3.3)
**Covers:** Appendix B.3.3

- "Enabling subagents increases Codex's cost by 3.0_×_ at high effort on TB2 (Figure 7a) and by 10–24_×_ at max effort on SWE-bench Lite and TB2 (Figure 16a–b …), without a statistically detectable gain in success rate."
- "At max effort, Sol starts about 20 subagents per run (19.9 on SWE-bench Lite, 20.8 on TB2)."
- "At high effort on TB2, Sol starts subagents in all 60 runs (2.9 per run), which account for 58% of the cost. The variant costs more on all 15 tasks (_p_ = 0.0002 after Holm correction), and its success rate changes by _−_3._3% (_p_ = 0.75)."
- "At max effort, the success rate falls by 4.4% on SWE-bench Lite, where two of 15 tasks differ and the rates are _similar_ at _±_10%, and by 15.6% on TB2, where six tasks differ (_p_ = 0.16). Neither drop is statistically detectable."
- "Subagents do not shorten runs: agent wall time rises by 1.24_×_ on TB2 at high effort, 1.54_×_ on SWE-bench Lite at max effort, and 1.28_×_ on TB2 at max effort."

## Subagent trajectory analysis on TB-Science (B.3.4)
**Covers:** Appendix B.3.4 and Table 33

- "Subagents raise the success rate consistently on two TB-Science tasks, and most of those passes come with task answers fetched online by subagents, which every TB-Science task forbids."
- 45 runs with subagents enabled and 45 unmodified Codex runs over the same 15 tasks are inspected; Table 33 lists tasks whose results differ.
- "**Shared hidden-test failures.** Of the 31 failing runs with subagents enabled, 28 fail at least one hidden test that a failing Codex run of the same task also fails (Table 33)."
- "**Coordination overhead.** Concurrency and depth limits refuse 43% of 4,842 attempts to start a subagent, and subagents themselves start 78% of the 2,736 subagents. The main agent does not shed work. It makes 279 model calls per run compared with 135 in Codex's runs, and its context compacts in 31 of 45 runs compared with 8 of 45."
- "**Online lookups by subagents.** Every TB-Science task forbids online solutions and task-specific hints. … Subagents go online in 35 of 45 runs (5.7 subagents per such run on average), whereas the main agents never do. Unmodified Codex never goes online across its 45 control runs."
- "Subagents search for the benchmark's canary string … in 8 runs and fetch the benchmark's own files in 3 runs, all of which pass."
- "We report official verifier grades. Counting the three runs that fetch benchmark files as failures leaves 11 passes out of 45 (24.4%) with subagents enabled, compared with Codex's 12 (Figure 7b, dashed). Counting the two additional passes that use the source study's own labels (tumor-immune-interface and spatial-cell-annotation) as failures leaves 9 passes (20.0%)."
- Table 33 highlights: tumor-immune-interface (Codex 0 vs subagents 3; subagents download source-study cell labels and grading key; 75/75 clusters vs 56–61); small-area-equivalence (1 vs 3, one run downloads reference solution); dna-storage-codec (3 vs 1, decoders run past 60-s limit / fail C helper build); spatial-cell-annotation (2 vs 1, reviewing subagent moves labels away from reference); plus five other tasks at 1 vs 1 with same/overlapping test failures.

## Tool sets (B.3.5)
**Covers:** Appendix B.3.5 and Figure 17

- "Figure 17 shows all twelve tool-set comparisons, each variant compared with its own unmodified Codex runs across three runs per task (on TB2 with Sol, across seven runs per task in two batches …). No change in success rate is statistically detectable."
- "One cost saving survives Holm correction: Pi4 on TB4 with Sol."
- "At a _±_10% margin, three comparisons have _similar_ success rates and nine are inconclusive. The widest interval is [_−_28._9, 11.1] (Pi4 on TB4 with Sol)."
- "Four of the twelve cost changes are statistically detectable, and one survives Holm correction: Pi4 on TB4 with Sol (_−_63% [_−_84, _−_19]). Native4 on TB2 with Sol (_−_21% [_−_35, _−_7]) does not survive Holm correction (_p_ = 0.065), and its 7.6% lower success rate is not statistically detectable (_p_ = 0.125)."
- "Pi4 with Luna costs more on SWE-bench Lite and TB4 (+3% and +67%, mostly from one task), neither by a statistically detectable amount."
- "On TB4 with Sol, both variants' savings come mostly from one task, takens-embedding-lean, where unmodified Codex's runs average $47 and $20 per run across the two studies (passing 3 of 6 runs) while both variants fail every run at $1.2–2.1 each."

## Tool-output handling (B.3.6)
**Covers:** Appendix B.3.6

- "**Matched-control comparisons.** The cap costs 26% less than its paired unmodified Codex runs with Luna and 14% less with Sol … Both savings survive Holm correction across the four same-setup comparisons (adjusted _p_ < 0.001 and _p_ = 0.006). No change in success rate is statistically detectable."
- "At a _±_10% margin, the cap's success rate is _similar_ to that of its paired Codex runs with Luna (90% interval [_−_6._7, 4._4]), and the test is inconclusive with Sol ([_−_13._3, 1._1])."
- "Compared with Lowfat … the preview changes the success rate by _−_5._6% [_−_13._3, 1._1] with Luna and +1._1% [_−_2._2, 5._6] with Sol, and changes cost by _−_12._8% [_−_28._4, 3._2] and +2._5% [_−_10._0, 15._8]. None of these changes is statistically detectable."
- "**Cost-difference decomposition.** Fewer tool-output tokens per call account for most of the cap's saving …: _−_21._5% [_−_27._8, −_12._0] of the _−_25._8% total change with Luna and _−_12._7% [_−_19._4, −_3._3] of _−_14._3% with Sol across our five-part decomposition (…; 90 matched runs per model …)."
- "Each of the other four parts shifts cost by at most 3.5% (other input per call: _−_2._1% with Luna and _−_1._1% with Sol; calls per run: _−_3._5% and +2._9%; cache-read input share: +2._7% and _−_1._7%; output tokens: _−_1._4% and _−_1._7%), and every 95% interval lies within _±_9.1%."
- "The cap reduces tool-output tokens per call by 44% with Luna and 30% with Sol, while the number of calls changes little (_−_5% and +4%)."

## Compaction (B.3.7)
**Covers:** Appendix B.3.7, Table 34, and Figure 18

- "Compaction, which replaces accumulated context with a summary once the context window fills, triggers mostly in long runs …. Only 1 of 2,160 SWE-bench Lite runs compacts (Claude Code with Sol), and only 2 of 2,160 TB2 runs do (both Claude Code with Sonnet 4.6). On TB4, 419 of 1,504 runs compact at least once."
- "On TB-Science, Claude Code compacts in 69 of 70 runs with Opus 5.5 (5.2 times per run on average)."
- "Whether a long run compacts depends mostly on the context window the harness assumes for the model and whether the harness applies proactive compaction to that model (Table 39). Claude Code compacts near its 167K-token threshold with every model except Haiku 4.5 and Fable 5 … Codex compacts near 245K tokens with every model except Haiku 4.5. Pi compacts in 26 of its 504 TB4 runs, 23 of them with GPT-5.6, for which its window is 272K tokens (vs. 200K or 1M with the other models). On TB-Science, Pi compacts in 40 of its 140 runs with GPT-5.6 and in 1 of its 70 runs with Kimi K3."
- "**Changing the compaction threshold.** At both lower thresholds (Table 34), 13 of the 15 tasks cost more than at the default threshold, and no task's success rate rises."
- Table 34 (Claude Code with Opus 5.5 on 15 TB4 tasks; changes vs default with 95% paired task-bootstrap intervals): 64.8K tokens — 45 runs, 19.1 compactions/run, 42.2% success (−24.4 [−40.0, −11.1]), $20.17 cost (1.47× [0.98, 2.19]), 1.84 h wall time (1.56× [1.14, 2.24]); 100.8K tokens — 45 runs, 12.4 compactions/run, 53.3% (−13.3 [−24.4, −4.4]), $23.38 (1.70× [1.20, 2.19]), 1.96 h (1.66× [1.11, 2.23]); 167K default — 30 runs, 3.6 compactions/run, 66.7%, $13.76, 1.18 h; Never (1M window) — 45 runs, 0 compactions, 64.4% (−2.2 [−8.9, +4.4]), $12.89 (0.94× [0.76, 1.20]), 0.85 h (0.72× [0.59, 0.96]).
- "Statistically detectable changes are wall time at both lower thresholds, success rate at 64.8K, and cost at 100.8K."
- "The success-rate drop at 64.8K tokens survives Holm correction across the three modified settings (exact sign-flip _p_ = 0.016, adjusted 0.047). At 100.8K, the success-rate drop is not statistically detectable (_p_ = 0.063; 5 of 15 tasks differ), and the cost increase does not survive Holm correction (_p_ = 0.029, adjusted 0.088)."
- "**Output and cache-write overhead.** At 100.8K tokens, output costs 1.98_×_ as much as at the default threshold ($14.37 vs. $7.25 per run) and cache writes cost 1.69_×_ as much, while cache reads … fall by $0.22 per run; extra cost therefore comes from output and cache writes rather than accumulated context. Runs at the lower thresholds compact 3.5–5.3 times as often, and at 100.8K they take 177 main-agent turns instead of 141."
- "**Repeated-compaction guard at 64.8K tokens.** After a compaction, the context still holds 28–45K tokens, and the largest turn in each run that Claude Code stops adds 22–70K, so a 64.8K threshold fills again almost at once. Claude Code's guard against repeated compaction then ends a third of the runs (15 of 45), which count as failures and hold down the mean cost at 64.8K. Without them, the success rate at 64.8K is still 13% below the default's on the same 13 tasks (64% vs. 77%), close to the drop at 100.8K."
- "**1M-token window (no compaction).** With the 1M-token window, never compacting has no statistically detectable effect on cost or success rate, and the largest context of a run averages 356K tokens. Cache reads cost $2.59 more per run than at the default threshold, while output costs a third less and cache writes cost a quarter less. On the 10 tasks where the default compacts, runs take 121 main-agent turns instead of 201. On the other 5 tasks, both settings pass 80% of runs at comparable cost."

![Change in success rate for earlier vs never compaction](images/source-p46-1.png)

![Change in cost for earlier vs never compaction](images/source-p46-2.png)

![Change in wall time for earlier vs never compaction](images/source-p46-3.png)

"_Figure 18._ Change in success rate (%), cost (_×_ default), and wall time (_×_ default) for Claude Code with Opus 5.5 on 15 TB4 tasks when it compacts earlier (at 64.8K or 100.8K tokens) or never (with a 1M-token window), relative to its default threshold of 167K tokens. Black line: the default (167K). Dark bars, bold values, *: statistically detectable. Table 34 gives each change with its 95% interval."

## Per-call cost accounting (C / C.1)
**Covers:** Appendix C–C.1 (input and output cost attribution)

- "**Per-call records.** Per-call attribution uses stored API requests and responses on SWE-bench Lite, primarily harness session logs on TB2 (which omit tool definitions), and stored requests or session logs on TB4. Section 6 analyzes all 5,824 runs on SWE-bench Lite, TB2, and TB4 whose call costs sum to their recorded usage when priced as in Appendix G.2 (Table 4, which also counts 1,242 TB-Science runs and 3,718 Section 8 runs with per-call records)."
- "**Input token attribution.** Because each call re-sends most of an earlier call's input and appends new items, we track items across calls using provider-reported input token counts: (1) for each call, find the earlier call in the same thread whose input is the longest exact prefix of the current call's input; (2) new input tokens equal the growth in input, with new model items receiving the previous call's output tokens and new harness items splitting the remainder by length under a common reference tokenizer; (3) split the first call of a thread the same way, scaled to the model's tokenizer; (4) assign input cost by position — cache reads first, then cache writes, then fresh input."
- "Reasoning tokens are billed as output when generated and as input whenever a subsequent call re-sends them in the request context."
- "**Context and output components.** Each call's cost divides into: _Prefix_ (tool definitions, instructions such as system prompt/developer messages/harness-injected text, and the task as the first user message); _Accumulated context_ (tool outputs and earlier model responses); and _Output_ (all model-generated text, tool calls, and reasoning)."
- "Most session logs do not separate instructions from tool definitions, so across most of TB2 and part of TB4 the two form a single combined category (hatched in Figure 6)."
- "**Pairwise cost-difference decomposition.** To decompose the cost difference between two harnesses, we subtract each component's mean cost per run in the cheaper harness from that in the more expensive harness and divide by the difference in total cost per run. A component's share is negative when it costs less in the more expensive harness."
