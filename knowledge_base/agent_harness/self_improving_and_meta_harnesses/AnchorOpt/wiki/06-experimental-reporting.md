> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Experimental reporting: improvement relative to each method's own native harness
**In one sentence:** Each method's improvement is reported relative to its corresponding recorded native harness 𝐻0 on matched within-host queries — not as a fully paired four-way experiment — because baselines differ in what they change, how they select and promote candidates, and how much optimization and inference they cost.

## Key points
- Granite and Gemma share a split of 211 TRAIN, 92 DEV (303 TRAIN+DEV), and 84 TEST queries, while MiniMax and Qwen use different splits; methods compared on each host are evaluated on matching queries, and TEST queries are never used for controller discovery or selection.
- AppWorld reports task-goal completion (TGC) — the fraction of individual tasks passing programmatic checks across 90 tasks in 30 scenarios per pass — not scenario-goal completion (SGC), and the present results do not establish an SGC improvement.
- On AppWorld, MiniMax AnchorOpt reaches 60.6% test success against its 55.2% native reference (GEPA and Self-Harness use a separately pooled 54.4% reference), Granite improves from 26.7% to 30.0%, and for Qwen AnchorOpt retains 𝐻0.
- GEPA deploys a globally injected preamble chosen on its internal validation criterion (a negative subsequent test change is not automatically screened out), whereas Self-Harness and AnchorOpt may retain the incumbent after a failed promotion check — so "𝐻0 retained" is not a measured zero treatment effect.
- Tables 2 and 3 are not fully paired, identically initialized four-way experiments in every row: Granite BFCL methods have separately recorded native harness configurations and training surfaces, so comparing absolute test percentages does not isolate a method-only treatment effect.
- Full-run optimization cost counts student plus optimization-model tokens until the final portfolio is frozen (Table 7); normalizing repeated evaluations to one repetition gives approximately 67.5M tokens for Self-Harness, 157M for AnchorOpt, and 257M for GEPA, and lower token expenditure does not necessarily yield effective harness changes.
- At deployment, learned controllers need no optimization-model calls: activation checks use local runtime signals at approximately 4 μs per decision, with extra inference only from host-model actions such as retrieval and verification when an intervention fires.
- Under a shared GEPA preamble on Qwen BFCL training, aggregate success is nearly unchanged (84 → 83 on 211 cases) while backend-level changes have different signs: Key–value 26/73 → 13/73 (−13 cases), Recursive-summary 41/76 → 51/76 (+10), and Vector 17/62 → 19/62 (+2).

---
## Matched within-host reporting

"We report each method's improvement relative to its corresponding native harness (𝐻0)." All gains are measured against the corresponding recorded 𝐻0.

- The Granite models and Gemma experiments share the same split of 211 TRAIN, 92 DEV (303 TRAIN+DEV), and 84 TEST queries.
- MiniMax and Qwen use different splits, but methods compared on each host are evaluated on matching queries, ensuring within-host comparability.
- Table 2 reports five matched TEST executions for Gemma 𝐻0 and AnchorOpt (Table 12) and one execution per configuration for other scores.
- The cross-host portability study uses identical query IDs across all four target hosts, including MiniMax and Qwen; Table 5 reports the matched controls for that study.
- For Gemma TEST, both tables use the same native-harness mean.
- TEST queries are never used for controller discovery or selection.

### AppWorld

Each evaluation pass contains 90 tasks arranged in 30 scenarios. The reported metric is task-goal completion (TGC): "the fraction of individual tasks whose goals pass the benchmark's programmatic checks."

- Scenario-goal completion (SGC) requires all tasks in a scenario to succeed and is therefore a different, less granular estimand.
- "The present results do not establish an SGC improvement; the main table reports TGC throughout."
- MiniMax AnchorOpt achieves 60.6% test success against its 55.2% native reference, while GEPA and Self-Harness use a separately pooled 54.4% reference.
- Granite improves from 26.7% to 30.0% on test tasks.
- For Qwen, AnchorOpt retains 𝐻0.

### Other studies

- The 𝜏-bench experiment uses the official airline, retail, and telecom train/test splits (respectively 30/20, 74/40, and 74/40 tasks), with repeated executions to compute pass [𝑘].
- The CCTU ablation uses Qwen3.6-35B, 140 training and 60 test tasks, each evaluated twice, with a single state-conditioned controller.
- CCTU violations are counted from validator outputs; task accuracy, solve rate (SR), and perfect solve rate (PSR) are separate outcomes.

## B.2 What the Baselines Change and How Their Results Are Read

What each baseline changes:

- **GEPA** optimizes a shared instruction/preamble surface, selecting a prompt using its internal validation criterion. A selected prompt can contain backend-specific instructions, but the preamble is injected globally and its effect is mediated by host-model behavior. "𝐻0 returned" denotes selection of the original prompt.
- **Self-Harness** searches a broader space of source-level harness edits, potentially including conditional behavior, and uses its own proposal and promotion pathway. "𝐻0 retained" denotes that no candidate change was deployed; it need not mean that a zero-effect candidate was measured.
- **AnchorOpt** proposes explicitly located, executable local controllers and evaluates their marginal value against its evolving incumbent.

How selection rules affect interpretation:

- GEPA deploys the prompt chosen on its internal validation criterion; a negative change on a subsequent test evaluation is not automatically screened out.
- Self-Harness and AnchorOpt may retain the incumbent after a candidate fails their respective promotion checks.
- "𝐻0 retained" can therefore mean either that no deployable candidate was found or that an evaluated candidate was rejected; it is not a measured zero treatment effect or a direct measure of proposal quality.
- Selection surfaces and promotion criteria differ across the reported campaigns and are not interchangeable.

Interpretation of Tables 2 and 3:

- Tables 2 and 3 "should not be interpreted as fully paired, identically initialized four-way experiments in every row."
- Granite BFCL methods have separately recorded native harness configurations and training surfaces; comparing their absolute test percentages does not isolate a method-only treatment effect.
- MiniMax AppWorld native values also differ with the number of pooled baseline passes.
- The authors retain the main paper's results and present method-specific changes relative to each recorded native reference, "rather than importing figures from older, separate campaigns."

## B.3 Evaluation and Measurement Qualifications

- The TEST queries are never used for anchor discovery or selection; final portfolios are evaluated only after freezing.
- Granite evaluations were reproducible under greedy decoding.
- For Gemma and MiniMax, controller selection averages five repetitions to mitigate inference variability.
- Controllers are promoted on their specified selection surfaces, followed by frozen test evaluation where available.
- A development slice used for acceptance is not an independent test, and rejected or unexecuted candidates do not establish a measured null.
- On AppWorld and 𝜏-bench, identical configurations can vary across executions even when the model temperature is zero; the number of baseline and treatment passes therefore matters to the precision of small differences.
- In interpreting a local controller, firing and actual action execution are separated from the whole-task result, and a trigger-filtered gain is not used in place of test task success.

## B.4 Optimization Cost and Deployment Overhead

### Full-run optimization cost

Cost is counted as student-model and optimization-model input and output tokens spent proposing and evaluating candidates until each final portfolio is frozen. The accounting excludes initial native-harness evaluation, final test scoring, smoke tests, infrastructure-lost work where separately identifiable, and earlier abandoned attempts. Totals reflect actual completed search procedures, including repeated candidate evaluation where used; tokens are a shared accounting unit, not an identical hardware-cost measure across hosts.

| Host | Method | 𝐻0 (%) | TEST (%) | Opt. tokens |
|---|---|---:|---:|---:|
| Granite 4.2-8B | AnchorOpt | 19.0 | **28.6** | 337.7M |
| Granite 4.2-8B | GEPA | 19.0 | 19.0 | 442.7M |
| Granite 4.2-8B | Self-Harness | 19.0 | 19.0 | 94.1M |
| Granite 4.2-30B | AnchorOpt | 25.0 | 34.5 | 585.9M |
| Granite 4.2-30B | GEPA | 25.0 | 35.7 | 457.6M |
| Granite 4.2-30B | Self-Harness | 25.0 | **38.1** | 237.1M |
| Gemma 4 12B | AnchorOpt | 14.3 | 32.7 | 778.1M |
| Gemma 4 12B | GEPA | 14.3 | 25.6 | 257.4M |
| Gemma 4 12B | Self-Harness | 14.3 | 16.7 | 135.0M |

Table 7. BFCL full-run optimization tokens (student plus optimizer) and test success. Gemma scores use the archived evaluations for this cost study, averaging two TEST executions where available. Self-Harness uses one. The Granite 4.2-30B GEPA token count is estimated from deduplicated server logs and includes inseparable interrupted work.

### Evaluation repetitions and normalized cost

- AnchorOpt evaluates candidates over five repetitions for models like Gemma and MiniMax, which exhibit greater run-to-run variability, versus one for greedily decoded Granite.
- Baselines retain their default repetition settings: two for Self-Harness and one for GEPA.
- These differences contribute substantially to Gemma's full-run costs.
- As a sensitivity analysis, normalizing repeated evaluations to one repetition while retaining fixed optimization overhead gives approximately 67.5M, 157M, and 257M tokens for Self-Harness, AnchorOpt, and GEPA, respectively.
- These are cost-equivalent estimates, not rerun searches with identical selection outcomes.
- Across the six BFCL hosts in Table 2 (three original and three additional), Self-Harness yields deployed improvements on two; the other four retain 𝐻0 or have an ineffective modification.
- "Lower token expenditure therefore does not necessarily yield effective harness changes."

### Comparison at a common optimization budget

For each pair, the smaller method's total optimization-token budget is taken and the other method's recorded incumbent at that cutoff is identified. The resulting TRAIN+DEV success rates are shown in Table 8. These are selection-stage comparisons, not test measurements of the intermediate portfolios; no test score was used to choose a budget cutoff or incumbent. For Granite 4.2-30B GEPA, the estimated budget is close to AnchorOpt's round-8 cost (457.2M tokens); its preceding incumbent scores 48.5%, versus 48.8% at round 8.

| Host | Comparator | Budget (M tokens) | 𝐻0 (%) | AnchorOpt (%) | Comparator (%) |
|---|---|---:|---:|---:|---:|
| Granite 4.2-8B | GEPA | 337.7 | 38.9 | **49.8** | 38.9 |
| Granite 4.2-8B | Self-Harness | 94.1 | 38.9 | **47.9** | 38.9 |
| Granite 4.2-30B | GEPA | 457.6 | 35.6 | **48.8** | 47.9 |
| Granite 4.2-30B | Self-Harness | 237.1 | 35.6 | 42.9 | **48.2** |
| Gemma 4 12B | GEPA | 257.4 | 25.4 | **45.4** | 39.1 |
| Gemma 4 12B | Self-Harness | 135.0 | 25.4 | **45.4** | 29.0 |

Table 8. TRAIN+DEV success at a common within-host optimization-token budget, using archived incumbents. AnchorOpt uses five candidate-evaluation repetitions on fixed stores, Self-Harness uses two on freshly built stores, and GEPA uses one during search.

### Deployment inference cost

The optimization model is not needed to run the learned controllers. Their activation checks use local runtime signals, issue no model calls, and take approximately 4 μs per decision in the authors' microbenchmark. Additional inference comes from subsequent host-model actions, such as retrieval and verification, when an intervention fires.

| Host | Method | Success (%) | Calls / query | Input tok. / query |
|---|---|---:|---:|---:|
| Granite 4.2-8B | 𝐻0 / GEPA | 19.0 | 1.61 | 5.1k |
| Granite 4.2-8B | AnchorOpt | **28.6** | 3.17 | 10.8k |
| Granite 4.2-30B | 𝐻0 | 25.0 | 3.08 | 10.4k |
| Granite 4.2-30B | GEPA | 35.7 | 3.45 | 14.6k |
| Granite 4.2-30B | Self-Harness | **38.1** | 3.93 | 16.7k |
| Granite 4.2-30B | AnchorOpt | 34.5 | 5.20 | 24.7k |
| Gemma 4 12B | 𝐻0 | 14.3 | 1.13 | 3.8k |
| Gemma 4 12B | GEPA | 25.6 | 1.58 | 6.3k |
| Gemma 4 12B | AnchorOpt | 32.7 | 2.67 | 10.2k |

Table 9. Query-time inference cost on 84 TEST BFCL questions. Gemma success rates average two archived TEST executions where available. Its cost figures refer to one recorded execution per configuration.

- On Granite 4.2-8B, AnchorOpt scores 9.5 percentage points higher than GEPA and uses about 1.6 more model calls per question.
- On Gemma, AnchorOpt uses about 1.1 more calls per question than GEPA in the recorded execution.
- On Granite 4.2-30B, GEPA achieves slightly higher test success than AnchorOpt (35.7% versus 34.5%) with fewer calls (3.45 versus 5.20).
- Query-time cost increases more sharply than the cost of the complete BFCL workflow, which also includes processing earlier conversations into persistent memory.
- Across these three hosts, including that earlier work yields a measured 18–43% increase in total input tokens for AnchorOpt relative to 𝐻0.
- On Granite 4.2-30B, Self-Harness has lower query-time cost than AnchorOpt but raises full-workflow input tokens by 135%, compared with 43% for AnchorOpt, because its instructions recur while earlier conversations are processed.
- GEPA's estimated full-workflow input-token increase on this host is 77% relative to 𝐻0.
- These workload-specific ratios depend on how many later queries reuse previously constructed memory; the 4 μs check time should not be confused with end-to-end response latency, which also includes extra model calls.

## C. BFCL: Runtime Mechanisms, Complementarity, and Portability

### C.1 Backend Heterogeneity Under a Shared Prompt

The Qwen GEPA experiment makes the distinction between aggregate and backend-level improvement concrete. Its selected preamble identifies the backend, recommends backend-specific retrieval, and requests verification of tool results; it is not a backend-agnostic instruction. Nonetheless, it is applied as one shared prompt rather than dispatched at selected runtime boundaries.

| BFCL backend | Native | GEPA | Net cases |
|---|---:|---:|---:|
| Key–value | 26/73 | 13/73 | −13 |
| Recursive-summary | 41/76 | 51/76 | +10 |
| Vector | 17/62 | 19/62 | +2 |

Table 10. Qwen BFCL training results under the shared GEPA preamble. The near-zero aggregate change conceals backend-specific gains and losses; this table is not the frozen test comparison.

On the 211-case training evaluation, aggregate success is nearly unchanged (84 → 83), while the backend changes have different signs.

**Covers:** Opening reporting-protocol paragraphs ("We report each method's improvement relative…", AppWorld and other-study splits), B.2 "What the Baselines Change and How Their Results Are Read", B.3 "Evaluation and Measurement Qualifications", B.4 "Optimization Cost and Deployment Overhead" (Tables 7–9), and the opening of C–C.1 "Backend Heterogeneity Under a Shared Prompt" (Table 10).
