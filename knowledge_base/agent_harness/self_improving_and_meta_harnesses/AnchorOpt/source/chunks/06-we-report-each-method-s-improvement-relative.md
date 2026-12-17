# We report each method’s improvement relative

We report each method’s improvement relative to its corresponding native harness (𝐻0). The Granite models and Gemma experiments share the same split of 211 TRAIN, 92 DEV (303 TRAIN+DEV),
and 84 TEST queries. MiniMax and Qwen use different splits, but methods compared on each host are
evaluated on matching queries, ensuring within-host comparability. All gains are measured against
the corresponding recorded 𝐻0. Table 2 reports five matched TEST executions for Gemma 𝐻0 and
AnchorOpt (Table 12) and one execution per configuration for other scores.

The cross-host portability study uses identical query IDs across all four target hosts, including MiniMax and Qwen. Table 5 reports the matched controls for that study. For Gemma TEST, both tables use
the same native-harness mean. TEST queries are never used for controller discovery or selection.

AppWorld. Each evaluation pass contains 90 tasks arranged in 30 scenarios. We report task-goal completion (TGC): the fraction of individual tasks whose goals pass the benchmark’s programmatic checks.
Scenario-goal completion (SGC) requires all tasks in a scenario to succeed and is therefore a different,
less granular estimand. The present results do not establish an SGC improvement; the main table
reports TGC throughout.

For AppWorld, we report each method’s improvement relative to its corresponding native harness
under the recorded evaluation protocol. MiniMax AnchorOpt achieves 60.6% test success against its
55.2% native reference, while GEPA and Self-Harness use a separately pooled 54.4% reference. Granite improves from 26.7% to 30.0% on test tasks. For Qwen, AnchorOpt retains 𝐻0.

Other studies. The 𝜏-bench experiment uses the official airline, retail, and telecom train/test splits
(respectively 30/20, 74/40, and 74/40 tasks), with repeated executions to compute pass [𝑘] . The CCTU
ablation uses Qwen3.6-35B, 140 training and 60 test tasks, each evaluated twice, with a single stateconditioned controller. CCTU violations are counted from validator outputs; task accuracy, solve rate
(SR), and perfect solve rate (PSR) are separate outcomes.

AnchorOpt: Structured Runtime Optimization 18

B.2 What the Baselines Change and How Their Results Are Read

GEPA optimizes a shared instruction/preamble surface, selecting a prompt using its internal validation
criterion. A selected prompt can contain backend-specific instructions, but the preamble is injected
globally and its effect is mediated by host-model behavior. “𝐻0 returned” denotes selection of the original prompt. Self-Harness searches a broader space of source-level harness edits, potentially including
conditional behavior, and uses its own proposal and promotion pathway. “𝐻0 retained” denotes that
no candidate change was deployed; it need not mean that a zero-effect candidate was measured. AnchorOpt proposes explicitly located, executable local controllers and evaluates their marginal value
against its evolving incumbent.

The selection rules also affect how outcomes are read. GEPA deploys the prompt chosen on its
internal validation criterion; a negative change on a subsequent test evaluation is not automatically
screened out. By contrast, Self-Harness and AnchorOpt may retain the incumbent after a candidate
fails their respective promotion checks. Thus, “𝐻0 retained” can mean either that no deployable candidate was found or that an evaluated candidate was rejected; it is not a measured zero treatment effect
or a direct measure of proposal quality. Selection surfaces and promotion criteria differ across the
reported campaigns and are not interchangeable.

Tables 2 and 3 summarize the reported outcomes but should not be interpreted as fully paired,
identically initialized four-way experiments in every row. In particular, Granite BFCL methods have
separately recorded native harness configurations and training surfaces; comparing their absolute test
percentages does not isolate a method-only treatment effect. MiniMax AppWorld native values also differ with the number of pooled baseline passes. We retain the main paper’s results and present methodspecific changes relative to each recorded native reference, rather than importing figures from older,
separate campaigns.

B.3 Evaluation and Measurement Qualifications

The TEST queries are never used for anchor discovery or selection; final portfolios are evaluated only
after freezing. Granite evaluations were reproducible under greedy decoding. For Gemma and MiniMax, controller selection averages five repetitions to mitigate inference variability.

Controllers are promoted on their specified selection surfaces, followed by frozen test evaluation
where available. A development slice used for acceptance is not an independent test, and rejected or
unexecuted candidates do not establish a measured null. On AppWorld and 𝜏-bench, identical configurations can vary across executions even when the model temperature is zero; the number of baseline
and treatment passes therefore matters to the precision of small differences. In interpreting a local
controller, we separate its firing and actual action execution from the whole-task result, and do not
use a trigger-filtered gain in place of test task success.

B.4 Optimization Cost and Deployment Overhead

Full-run optimization cost. We count student-model and optimization-model input and output tokens
spent proposing and evaluating candidates until each final portfolio is frozen. The accounting excludes
initial native-harness evaluation, final test scoring, smoke tests, infrastructure-lost work where separately identifiable, and earlier abandoned attempts. The totals reflect actual completed search procedures, including repeated candidate evaluation where used; tokens are a shared accounting unit, not
an identical hardware-cost measure across hosts. Table 7 reports full-run costs alongside final test
accuracy.

Evaluation repetitions and normalized cost. For models like Gemma and MiniMax, which exhibit
greater run-to-run variability, AnchorOpt evaluates candidates over five repetitions, versus one for
greedily decoded Granite. We retain the baselines’ default repetition settings: two for Self-Harness
and one for GEPA. These differences contribute substantially to Gemma’s full-run costs. As a sensitivity analysis, normalizing repeated evaluations to one repetition while retaining fixed optimization

AnchorOpt: Structured Runtime Optimization 19

Host Method 𝐻0 (%) TEST (%) Opt. tokens

Granite 4.2-8B AnchorOpt 19.0 **28.6** 337.7M
GEPA 19.0 19.0 442.7M
Self-Harness 19.0 19.0 94.1M

Granite 4.2-30B AnchorOpt 25.0 34.5 585.9M
GEPA 25.0 35.7 457.6M
Self-Harness 25.0 **38.1** 237.1M

Gemma 4 12B AnchorOpt 14.3 32.7 778.1M
GEPA 14.3 25.6 257.4M
Self-Harness 14.3 16.7 135.0M

Table 7. BFCL full-run optimization tokens (student plus optimizer) and test success. Gemma scores use the archived
evaluations for this cost study, averaging two TEST executions where available. Self-Harness uses one. The Granite
4.2-30B GEPA token count is estimated from deduplicated server logs and includes inseparable interrupted work.

Host Comparator Budget 𝐻0 AnchorOpt Comparator
(M tokens) (%) (%) (%)

Granite 4.2-8B GEPA 337.7 38.9 **49.8** 38.9
Self-Harness 94.1 38.9 **47.9** 38.9

Granite 4.2-30B GEPA 457.6 35.6 **48.8** 47.9
Self-Harness 237.1 35.6 42.9 **48.2**

Gemma 4 12B GEPA 257.4 25.4 **45.4** 39.1
Self-Harness 135.0 25.4 **45.4** 29.0

Table 8. TRAIN+DEV success at a common within-host optimization-token budget, using archived incumbents.
AnchorOpt uses five candidate-evaluation repetitions on fixed stores, Self-Harness uses two on freshly built stores,
and GEPA uses one during search.

overhead gives approximately 67.5M, 157M, and 257M tokens for Self-Harness, AnchorOpt, and
GEPA, respectively. These are cost-equivalent estimates, not rerun searches with identical selection
outcomes. Across the six BFCL hosts in Table 2 (three original and three additional), Self-Harness
yields deployed improvements on two; the other four retain 𝐻0 or have an ineffective modification.
Lower token expenditure therefore does not necessarily yield effective harness changes.

Comparison at a common optimization budget. For each pair, we take the smaller method’s total
optimization-token budget and identify the other method’s recorded incumbent by that cutoff. The
resulting TRAIN+DEV success rates, expressed as percentages, are shown in Table 8. These are
selection-stage comparisons, not test measurements of the intermediate portfolios; no test score was
used to choose a budget cutoff or incumbent. For Granite 4.2-30B GEPA, the estimated budget is close
to AnchorOpt’s round-8 cost (457.2M tokens); its preceding incumbent scores 48.5%, versus 48.8% at
round 8.

Deployment inference cost. The optimization model is not needed to run the learned controllers.
Their activation checks use local runtime signals, issue no model calls, and take approximately 4 𝜇s
per decision in our microbenchmark. Additional inference comes from subsequent host-model
actions, such as retrieval and verification, when an intervention fires. Table 9 measures model calls
and input tokens per test question.

On Granite 4.2-8B, AnchorOpt scores 9.5 percentage points higher than GEPA and uses about 1.6
more model calls per question. On Gemma, AnchorOpt uses about 1.1 more calls per question than
GEPA in the recorded execution. On Granite 4.2-30B, GEPA achieves slightly higher test success than

AnchorOpt: Structured Runtime Optimization 20

Host Method Success (%) Calls / query Input tok. / query

Granite 4.2-8B 𝐻0 / GEPA 19.0 1.61 5.1k
AnchorOpt **28.6** 3.17 10.8k

Granite 4.2-30B 𝐻0 25.0 3.08 10.4k
GEPA 35.7 3.45 14.6k
Self-Harness **38.1** 3.93 16.7k
AnchorOpt 34.5 5.20 24.7k

Gemma 4 12B 𝐻0 14.3 1.13 3.8k
GEPA 25.6 1.58 6.3k
AnchorOpt 32.7 2.67 10.2k

Table 9. Query-time inference cost on 84 TEST BFCL questions. Gemma success rates average two archived TEST
executions where available. Its cost figures refer to one recorded execution per configuration.

BFCL backend Native GEPA Net cases

Key–value 26/73 13/73 −13
Recursive-summary 41/76 51/76 +10
Vector 17/62 19/62 +2

Table 10. Qwen BFCL training results under the shared GEPA preamble. The near-zero aggregate change conceals
backend-specific gains and losses; this table is not the frozen test comparison.

AnchorOpt (35.7% versus 34.5%) with fewer calls (3.45 versus 5.20). Query-time cost increases more
sharply than the cost of the complete BFCL workflow, which also includes processing earlier conversations into persistent memory. Across these three hosts, including that earlier work yields a measured 18–43% increase in total input tokens for AnchorOpt relative to 𝐻0. On Granite 4.2-30B, SelfHarness has lower query-time cost than AnchorOpt but raises full-workflow input tokens by 135%,
compared with 43% for AnchorOpt, because its instructions recur while earlier conversations are processed. GEPA’s estimated full-workflow input-token increase on this host is 77% relative to 𝐻0. These
workload-specific ratios depend on how many later queries reuse previously constructed memory; the
4 𝜇s check time should not be confused with end-to-end response latency, which also includes extra
model calls.

C BFCL: Runtime Mechanisms, Complementarity, and Portability

C.1 Backend Heterogeneity Under a Shared Prompt

The Qwen GEPA experiment makes the distinction between aggregate and backend-level improvement
concrete. Its selected preamble identifies the backend, recommends backend-specific retrieval, and
requests verification of tool results; it is not a backend-agnostic instruction. Nonetheless, it is applied
as one shared prompt rather than dispatched at selected runtime boundaries. On the 211-case training evaluation, aggregate success is nearly unchanged (84 →83), while the backend changes have
different signs:
