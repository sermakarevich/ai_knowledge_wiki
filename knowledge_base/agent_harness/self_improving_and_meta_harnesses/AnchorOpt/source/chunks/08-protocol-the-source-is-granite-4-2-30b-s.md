# Protocol. The source is Granite 4.2-30B’s

Protocol. The source is Granite 4.2-30B’s frozen, autonomously learned BFCL portfolio of 11 controllers, including two that act at memory construction. We transfer the unchanged portfolio onto
four target hosts with compatible BFCL adapters; no controller is edited, learned, or selected for a
target. All four targets use the same 303 TRAIN+DEV query IDs (211 TRAIN and 92 DEV) and the
same 84 test query IDs. In particular, MiniMax M2.5 and Qwen3.6-35B use the Granite-family split _in_
_this transfer experiment_ . This differs from Table 2, where MiniMax and Qwen results come from their
respective model-specific controller-optimization campaigns and partitions. The transfer-study 𝐻0
values are matched controls for this experiment. Table 2 shares the Gemma TEST control. The 303
queries were also used to select the source portfolio, so their outcomes measure host transfer rather
than unseen-query generalization. Separate evaluations use the same 84 TEST queries never used for
controller discovery or selection. Write-side controllers require matched memory construction. On
TEST, Gemma and MiniMax each use five blocks pairing the native harness and transferred portfolio.
For Gemma, these blocks also evaluate the Gemma-trained portfolio. On each split, Granite and Qwen
use one parity-verified native result and two case-identical transfer executions.

For Gemma and MiniMax, TRAIN+DEV totals sum per-backend means from October archives and
same-day runs. In key–value, vector, and recursive-summary order, native replicate counts are (7, 3, 4)
for Gemma and (7, 2, 4) for MiniMax, with (5, 4, 4) transfer replicates for each host.

Results and uncertainty. Table 5 reports native performance and percentage-point transfer gains. For
Gemma and MiniMax, the TRAIN+DEV intervals use replicate standard errors computed within each
backend. On 303 queries, Granite 4.2-8B gains 38 cases (+49/ −11 paired, 𝑝< 10 [−6] ), Gemma 50.7
(95% interval [+42.1, +59.3]), MiniMax 13.2 (interval [+6.8, +19.7]), and Qwen 8 (+24/ −16, 𝑝= 0.27).

AnchorOpt: Structured Runtime Optimization 24

On 84 test queries, Gemma gains 16.0 ([+12.6, +19.4], +20/ −0 paired), exceeding its own learned
portfolio under the same protocol (32.0 versus 25.2 correct cases). Granite 4.2-8B gains 4 (+7/ −3,
𝑝= 0.34), MiniMax 2.8 ([−1.8, +7.4]), and Qwen 0 (27 to 27 correct, +7/ −7, 𝑝= 1); none of these three
test changes is statistically conclusive.

Correct out of 84 Block 1 Block 2 Block 3 Block 4 Block 5 Mean ± sample SD

Native Gemma 15 19 16 16 14 16.0 ± 1.9
Gemma-trained AnchorOpt 29 25 27 25 20 25.2 ± 3.3
Paired gain +14 +6 +11 +9 +6 +9.2 ± 3.4

Table 12. Gemma results across five matched blocks on the same 84 TEST queries.

We further investigate Gemma’s performance. Across the five blocks in Table 12, Gemma’s own
portfolio improved TEST success by an average of 11.0 percentage points (95% paired 𝑡 interval across
blocks [+5.9, +16.0] percentage points). Table 2 reports the five-block means. The composition study
uses the original single execution (27/84). The cost tables average that score with a second execution
of the same frozen portfolio (28/84).

Interpretation and limits. Table 13 shows gains concentrated in memory backends requiring explicit
retrieval. For example, on test episodes Gemma’s native host answers without a memory lookup in
approximately 96% of episodes, providing opportunities for the transferred retrieval-oriented rules.
Qwen already issues tool calls in approximately 97–100% of its native episodes, so the same no-toolcall corrections rarely apply. On Qwen’s test split, key–value success stays at 4/24, vector falls 19/40 →
17/40, and recursive-summary improves 4/20 →6/20. Most vector flips occur without a query-time
controller activation and are associated instead with memory construction. Recursive- summary information can already be present in the answer context; additional retrieval is then not necessarily beneficial. These associations are explanatory diagnostics, not a causal decomposition of transfer outcomes.
Moreover, re-prompting adds inference overhead: on test queries, average model calls per episode
rise from 1.61 to 3.80 on Granite 4.2-8B and from 1.04 to 3.06 on Gemma. For Gemma, the native
TRAIN+DEV control here (82.2/303) averages repeated constructions. Table 2 uses one TRAIN+DEV
execution (77/303). Qwen’s portability controls (86/303 and 27/84) likewise belong to its separate
matched transfer protocol and must not be conflated with the primary BFCL table’s Qwen references.
The MiniMax 303 vector baseline includes earlier fresh construction runs after same-day runs failed
with transport errors. Overall, the findings support conditional reuse, not universal transfer or reduced lifecycle maintenance cost.

D Additional AppWorld and Reliability Results

D.1 AppWorld Controller Examples and Variability

The accepted MiniMax and Granite controllers both intervene after model generation and before execution of a proposed action. This boundary allows them to inspect a proposed operation and select
an executable alternative before the agent commits to it. Table 14 summarizes the local interventions;
screening comparisons concern individual candidates and must not be added to the portfolio-level
results.

The selected Granite response variant happened to contain language about pagination, although
its condition identified an unknown API path. Its outcome therefore does not establish that pagination instructions repair unknown APIs: the measured treatment is the _complete_ condition–boundary–
intervention combination. In the held-in candidate screen, the selected Granite variant fired on 37
episodes and showed a +6 firing-attributed net but a +3 whole-corpus net; a no-text suppression alternative showed a +5 firing-attributed net. These are _screening diagnostics_, not additive effects or frozen

AnchorOpt: Structured Runtime Optimization 25

Target Key–value Vector Recursive-summary

Granite 4.2-8B +16 +19 +3
Gemma 4 12B +14.6 +42.3 −6.2
MiniMax M2.5 +5.7 +13.8 −6.2
Qwen3.6-35B +1 +9 −2

Table 13. Net correct queries from transfer by BFCL backend on 303 TRAIN+DEV queries. Values for stochastic hosts
are replicate averages; these are not independent test gains.

Host Targeted proposed action Intervention comparison

MiniMax M2.5 Proposed step at risk of proceeding The selected state-conditioned interwith incomplete data vention passed its recorded repeated
baseline promotion rule; generic sameboundary and suppression alternatives
did not.
Granite 4.1-30B Proposed call to an unknown API path Several response variants were screened
at the same boundary and condition; the
selected variant and a bare-suppression
alternative both changed task outcomes.

Table 14. AppWorld pre-execution interventions. These are mechanistic screening contrasts, not additional frozen
test portfolio estimates.

test gains, and they do not isolate the effect of the pagination wording. Earlier post-execution retry
variants did not survive the same campaign’s screening.

The main AppWorld table reports the test MiniMax TGC change from its 55.2% native reference to
60.6%, and Granite from 26.7% to 30.0%. MiniMax and Granite have relatively few treatment and native repeats: nominally identical configurations can differ by roughly 2–5 successful tasks per 90-task
pass. Consequently, small point-estimate margins—particularly Granite’s +3.3 percentage points—
remain sensitive to repeat sampling. The paper therefore makes a task-level TGC claim, not a claim
of improved scenario-level completion or a uniformly successful intervention across all hosts. Qwen’s
AnchorOpt test result remains unmeasured under a comparable completion-cap protocol, as stated in
Appendix B.

D.2 Repeated-Execution Reliability on 𝜏-bench

For a task with 𝑐 successes in 𝑛 executions, pass [𝑘] is the fraction of 𝑘-trial subsets in which the task
succeeds every time, (𝑐 [)/(] 𝑛 [)][, averaged across tasks.] [The study covers nine host–domain cells and uses]

𝑐

succeeds every time, ( [The study covers nine host–domain cells and uses]

𝑘 [)/(] 𝑘 [)][, averaged across tasks.]

four trials per side for the reported AnchorOpt evaluations. Table 15 gives the corresponding singlerun results. Each baseline framework is compared with its own native measurement; these separately
sampled references should not be read as one shared paired control.

The Granite airline cell supports the focused reliability conclusion in Section 4.2: pass [1] increases
from 0.188 to 0.350, while pass [4] increases from 0 to 0.350 (seven of twenty tasks succeed in all four
runs). On the separate airline training split, the learned controller succeeds on 16/30 tasks; five nativeharness runs each succeed on 10–12/30. This replication supports the Granite-airline result but does
not establish comparable reliability gains in other cells. Reliability is not uniformly improved: on MiniMax airline, pass [1] increases from 0.688 to 0.775 while pass [4] decreases from 0.600 to 0.450. Thus,
improvements in average task success do not by themselves establish repeated-execution reliability.

The nine-cell AnchorOpt mean gain in pass [1] is 3.6 percentage points, but the four-run reliability
improvement is concentrated in the Granite airline setting. Two telecom cells are at or near ceiling,
and some cell-level differences are comparable to variation across independent native runs. This study
installs only one learned controller per cell, rather than a converged sequential portfolio; the baselines

𝑘 [)/(]

𝑛

AnchorOpt: Structured Runtime Optimization 26

**Host** **Domain** 𝐻0 (AnchorOpt arm) **AnchorOpt** **GEPA** Δ **Self-Harness** Δ

MiniMax M2.5 airline 68.8 77.5 +3.8 +2.5
retail 81.9 81.9 +1.2 −2.5
telecom 98.1 98.1 0.0 +1.2

Qwen3.6-35B airline 80.0 83.8 −5.0 −15.0
retail 81.2 77.5 −8.8 −2.5
telecom 99.4 100.0 0.0 0.0

Granite 4.1-30B airline 18.8 35.0 +8.8 −2.5
retail 69.4 73.1 −0.6 +4.4
telecom 51.2 54.4 0.0 −2.5

Table 15. 𝜏-bench test pass [1] (%). GEPA and Self-Harness columns show percentage-point changes relative to _their_
_respective_ native measurements, not the displayed AnchorOpt native column. The frameworks used different search
depths and numbers of baseline repetitions; these cross-method deltas are contextual rather than a matched-budget
comparison.

Measure Training Test

Total violations 3726 →3294 (−11.6%) 1866 →1702 (−8.8%)
Length violations 786 →598 538 →488
Accuracy (%) 23.57 →22.86 20.00 →20.00
Solve rate (%) 9.29 →9.29 3.33 →3.33
Perfect solve rate (%) 6.43 →6.43 3.33 →3.33

Table 16. CCTU: native harness → one state-conditioned controller. Violation counts aggregate two evaluations per
task.

use their own optimization procedures and budgets. These features limit broader cross-method or
cross-domain claims from the table.

E Constraint-Aware Runtime Control on CCTU

Dataset and controller. CCTU (Ye et al., 2026b) tests task completion under constraints on resource
use, tool calls, arguments, and responses. We evaluate one human-authored, state-conditioned controller, not a complete autonomously learned constraint portfolio. On Qwen3.6-35B, the controller
examines a drafted response at the post-generation/pre-execution boundary and checks whether it
exceeds the task’s response-length limit. If the agent has not yet called a tool, it asks the model to
perform the necessary retrieval; after tool use, it instead emphasizes completing the task within the
remaining interaction budget. The two branches are mutually exclusive and each fires at most once
per episode in the deployed configuration.
