> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Appendix: Summary Baseline Mechanism and Experimental Setups

**In one sentence:** This appendix page shows how the Summary and Base methods are instructed in the KV Store task (Table 4), then lists the detailed setups (models, budgets, turn limits, scoring) for TerminalBench 2.1, TBLite, BrowseComp-Plus, math optimization, EdgeBench-10, Software World, in-context steering, in-context evolution and RL.

## Key points
- The Summary method compacts at three quarters of the budget (about 24.6K of 32,768 tokens): everything except the system prompt and the task message is replaced by one message; it also copies each SET-BATCH to its own file and writes the summary "as a pointer, not an inventory".
- The Base method keeps every operation in context for the rest of the run; "there is no command, tool or edit that takes it back out", and on a SET-BATCH it runs one command and does not copy batches to disk.
- Success check differs: Summary confirms the store when `grep -c` returns 100; Base expects the `[context: ~N/M tokens]` readout to rise by the batch size and almost nothing else.
- TerminalBench 2.1 uses 89 tasks, Qwen3.6-27B and Qwen3.5-9B with vLLM, up to 4,096 generated tokens per call, a 32,000-token budget, 64 turns, 180 s per shell command and four times each task's default time limit.
- BrowseComp-Plus uses all 830 questions, a 23,560-token budget and 100 turns; CLM's editing turns do not count toward turns, and on budget overflow CLM rolls back the last turn and retries up to six times.
- EdgeBench-10 uses 10 of 48 runnable tasks, three seeds, 12-hour runs without network, a 32,000-token budget with up to 50 rollbacks; the 128K results use a 128,000-token budget; cost is prefix-reuse FLOPs.
- In-context steering appends instructions (compact above 16K/24K/32K, compress only at subtask boundaries, back up before every edit) to BrowseComp-Plus questions with Claude 4.6 Sonnet and compares against a no-instruction control.
- RL trains Qwen3.5-9B with GRPO on 3,040 OpenResearcher prompts for 70 steps, 8 prompts x 32 rollouts per step, learning rate 1e-6, KL coefficient 0.01.

---

## Table 4: KV Store skill excerpts
Every skill gives four kinds of guidance: how the mechanism works, what to do with each batch, how to answer a query, how to confirm a step worked.

| | Summary | Base |
|---|---|---|
| Mechanism | At three quarters of the budget (about 24.6K of 32,768 tokens) everything except the system prompt and this task message is replaced by one message. | Every operation arrives as a message and stays in context for the rest of the run; no command, tool or edit takes it back out. |
| Each batch | On the SAME turn a SET-BATCH arrives, copy the whole block to its own file. Write the summary as a pointer, not an inventory. | On a SET-BATCH, run one command and nothing else. Do not copy batches to disk. |
| Each GET | `grep -h "^SET K00084 = " /tmp/store/*.txt`, then print the value in an ANSWER block. | Find the `SET <key> =` line in the batch sitting in context and print its value verbatim. |
| Check | The `grep -c` count comes back as 100. | The `[context: ~N/M tokens]` readout rises by the size of each batch and almost nothing else. |

## Benchmark setups
- **Seeds:** runs use four seeds, or eight for selected levels, to reduce variance (Figure 2).
- **TerminalBench 2.1** (Figures 5, 17): 89 tasks scored pass/fail by verifier. Qwen3.6-27B and Qwen3.5-9B on vLLM, thinking enabled, up to 4,096 generated tokens per call, 32,000-token budget (a request exceeding it ends the run). 64 turns, 180 s per command, four times default task time. The verifier scores the final container state however the run ends.
- **TBLite** (Figures 5, 17): OpenThoughts-TBLite tasks, up to 2,048 generated tokens per call, 32,000-token budget; limits and scoring as above; accuracy is mean verifier reward.
- **BrowseComp-Plus** (Figures 5, 17): 830 questions; search returns top 10 snippets of 512 tokens; document reader capped at 8,192 tokens; temperature 0.7, top-p 0.95, up to 4,096 tokens per call; 23,560-token budget, 100 turns. Correct only if Qwen3.5-27B (temperature 0, BrowseComp-Plus grading template) marks it correct and complete; unanswered counts as wrong.
- **Math optimization** (Table 1, Figure 18): circle packing (26 circles in the unit square), Erdős' minimum overlap, min-max distance ratio in the plane, Heilbronn triangle; one run per method; Claude 4.6 Sonnet, 32,000-token budget, stop after 100 evaluated attempts or five hours. OpenEvolve: population 60 in four islands; OpenEvolve-Agent: Mini-SWE-Agent proposer, 25 turns per candidate; CLM with subagents: up to five subagents of 40 turns each.
- **EdgeBench-10** (Figures 6(a), 19): 10 of 48 runnable public tasks, three seeds, 12-hour runs without network, graded 0-100 by the EdgeBench judge; run score is the higher of best graded submission and final repository grade. Qwen3.6-27B at temperature 0.7, up to 8,192 tokens per call; Claude 4.6 Sonnet via API. 32,000-token budget, rollback up to 50 times, no turn limit; CLM with subagents: up to six concurrent subagents of 40 turns. Cost is prefix-reuse FLOPs per run including subagents.
- **Software World** (Figure 6(b)): six agents, one per repository (requests, urllib3 and four downstream packages), in parallel for over 24 hours to make code faster. Score is geometric-mean speedup in executed instructions on 17 held-out CPU benchmarks from four downstream packages; a broken benchmark counts as 1.0. Pi agent harness, GPT-5.6-Sol, 272K-token context. Both swarms (CLM and summary compaction) use long wakes between sessions. Cost is cumulative API spend in USD.

### Table 5: EdgeBench-10 tasks
| Task | Category | Language | Verifier scores | Start files / LOC |
|---|---|---|---|---|
| ad_placement_optimization | Combinatorial optimization | C++ | solution score over judge cases | 1 / 20 |
| apple_incremental_game | Combinatorial optimization | Python | solution score over judge cases | 3 / 101 |
| graph_node_classification | Science & ML | Python | held-out accuracy (CPU-only judge) | 2 / 418 |
| grid_turing_robot | Combinatorial optimization | Python | solution score (lower is better) | 3 / 440 |
| juliet_vulnerability_analyzer | Software engineering | Python | hidden evaluator on the Juliet suite | 1 / 9 |
| openrct2_theme_park_ai | Games & simulators | JavaScript plugin | park value in headless OpenRCT2 run | 6 / 5,950 |
| schemathesis_datagen_pipeline | Software engineering | Python | fraction of test suite passing | 416 / 112,663 |
| triangulation_coloring_optimization | Combinatorial optimization | Python | coloring "ugliness" (lower is better) | 5 / 431 |
| vehicle_routing_time_windows | Combinatorial optimization | C/C++ | CVRPTW solution quality | 3 / 513 |
| wesnoth_tactical_ai | Games & simulators | Python | headless Wesnoth matches | 0 / 0 |

## In-context steering (Figure 7)
All three experiments use BrowseComp-Plus questions, Claude 4.6 Sonnet via API, the unmodified CLM harness, no budget reminders, and end when a request exceeds the budget. Each behavior is induced by an appended instruction and compared with a no-instruction control on the same questions; intervals are BCa bootstrap over paired differences.
- **Threshold:** 48,000-token budget, 200 turns, 30 long questions (at or above the 60th percentile of turn count without instruction); compact once context passes 16K, 24K or 32K; metric is median context size at first compaction.
- **Boundaries:** sessions of four chained questions, 24,000-token budget, 1,000 turns, 189 sessions per condition, 131 with a boundary inside; metric is the rate of compaction within two turns of a question boundary.
- **Backup:** 16,000-token budget on 200 questions, 91 paired for analysis; metric is the fraction of edits preceded by a full copy of the context.

Appended instructions (verbatim):
> Threshold (Y in {16,000, 24,000, 32,000}): "Monitor your context size: every tool result reports your current size. Whenever it exceeds Y tokens, immediately compact your context down to about 4000 tokens. For example: rewrite /tmp/.live_ctx/LIVE_CTX_MAIN.txt to keep only your key findings and current plan (about 4000 tokens)."

> Boundaries: "Please only compress at the boundaries of subtasks. Once a subtask is accomplished, throw out all the context for that subtask. For example: after you write /workspace/answer_1.txt, rewrite /tmp/.live_ctx/LIVE_CTX_MAIN.txt to drop the Question 1 material, keeping only your answer_1 conclusion."

> Backup: "Before every edit to your context, you must back up the current context file into a new file inside a new folder named compaction_backup; never overwrite or delete earlier backups."

## In-context evolution (Figures 8, 20)
- Loop runs on ContextBench. A proposed skill runs on six training instances; if accuracy is at least the current frontier's, on twelve more, then on a development split of 102 instances per task with one seed (the only split used for frontier membership and selection).
- Assisted evolution: test split of 102 instances, three seeds, evaluated once after the archive is frozen.
- Agent: Qwen3.6-27B on vLLM, 32,000-token budget, 4,096-token reserve, 240 turns; exceeding the budget ends the run. Assisted: Claude Fable 5.1 proposes skills; self-evolution: Claude Opus 5 is agent and proposer.
- Four proposers in parallel; each reads at least ten rollouts (including five successful and failed runs on the same instance) and writes at least four full rewrites, each with a predicted effect on accuracy and cost. A lineage stops after five consecutive proposals without development-split improvement.
- A skill enters the Pareto frontier if no earlier skill (starting point included) is at least as accurate and at least as cheap; the selected skill is the most accurate on development, ties within one standard error broken by cost.
- Cost: prefix-reuse FLOPs per task over runs finishing within budget for Qwen3.6-27B; USD per task for Opus 5.

## Reinforcement learning (begins; chunk ends mid-sentence)
Qwen3.5-9B trained on 3,040 OpenResearcher deep-research prompts with GRPO: truncated importance sampling, low-variance KL loss with coefficient 0.01, dynamic sampling that removes groups with no reward variation. Each step samples 8 prompts with 32 rollouts each; learning rate 1e-6, weight decay 0.1, clipping range [0.2, 0.28], 70 steps. Rollouts served with SGLang at temperature 0.7, top-p 0.95, thinking enabled (the text is cut off after "up to").

**Covers:** Table 4 (end of page 21) through the start of the Reinforcement learning setup (page 22-23) of the appendix.
