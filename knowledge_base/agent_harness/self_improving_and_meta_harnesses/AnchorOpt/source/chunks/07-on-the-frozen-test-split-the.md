# On the frozen test split, the

On the frozen test split, the corresponding backend outcomes are key–value 3/24 →2/24, recursivesummary 7/20 →17/20, and vector 6/40 →11/40. The overall test result, 19.1% →35.7%, is reported
in Table 2. These observations motivate state-specific intervention rather than implying that global
prompt optimization is ineffective or that backend-specific instructions cannot be written into a global
prompt.

AnchorOpt: Structured Runtime Optimization 21

Example Local condition Boundary Intervention

Vector no-tool-call Vector query without a tool call Query / pre-execution Targeted Reprompt
Key–value capacity Rejected or capacity-blocked Compatible capacity- Re-address or
write, with available recovery recovery gate the write
state

Compatible capacityrecovery gate

Re-address or recover
the write

Granite thincontent

Successful vector retrieval returns insufficient usable content

Post-execution Selective crosscontainer merge

Table 11. Illustrative BFCL conditional controllers. Exact signal implementations and executable actions depend on
the adapter and host.

C.2 Examples of Located, Conditional Control

Table 11 illustrates the location–signal–action structure. Conditions must use information visible at
the specified boundary; the action must be executable there. The examples describe observed controller structures rather than a claim that the same policy transfers unchanged across all hosts and
memory backends.

The activation condition is part of the learned decision. In the MiniMax BFCL controller-screening
comparisons, the same read-side recovery instruction was accepted with its vector-memory condition (A1) but rejected under a key–value condition (K2). Conversely, the capacity-recovery instruction
was accepted for key–value memory (K1) but rejected with a vector-memory condition (V3). These
comparisons hold intervention text fixed while changing the targeted backend; they are screening outcomes on different eligible populations, not an independent test experiment that isolates the condition’s causal effect. They illustrate why a local intervention cannot be validated by optimizing its text
without its activation condition.

C.3 Backward Localization and Signal Expansion in BFCL

Locating the consequential decision. An incorrect final answer can arise from different earlier decisions, which call for interventions at different boundaries. For example, a fact missing at retrieval
may never have entered memory because an earlier key–value write was rejected at capacity. Recovery must then address the write or its available capacity-recovery action, using information observable
at that boundary; changing only the later retrieval response cannot create the missing stored fact. In
the Granite thin-content example in Table 11, the retrieval itself succeeds, but its returned content is
insufficient for answering. The learner instead identifies a post-execution decision where an existing
cross-container merge can be dispatched before the answer. In its accepted round, this thin-content
controller adds three successful training tasks and two successful vector-development tasks, without
observed paired losses; execution records confirm additional merges in treatment. The development
slice participated in selection and is not a separate frozen test. Unlike an error-code trigger, this condition evaluates the adequacy of a successful retrieval. These examples illustrate why failure visibility
does not by itself specify the intervention boundary. The proposed boundary and action still require
execution and downstream evaluation; an earlier capacity-recovery prototype triggered but requested
an action unavailable at its declared boundary, so its apparent null was not a test of an executed repair.

Expanding signals after policy search stalls. The human-guided progression in Table 17 records an
explicit representation-expansion step. After capacity, missing-identifier, and duplicate-identifier interventions, the incumbent reaches 38.61% training and 22.62% development success at T3. At T4, no
policy over the then-available signals passes the acceptance checks; the controller portfolio and both
scores remain unchanged while the signal representation is expanded. Subsequent rounds include
no-tool-call recovery (T5: 42.24% train, 26.19% development) and eventually a weak-retrieval condition (T9: 52.48% train, 48.81% development). These are sequential incumbent scores, not isolated

AnchorOpt: Structured Runtime Optimization 22

causal effects of signal expansion. T4 belongs to the human-guided progression; the separate blind
autonomous results do not establish that the learner independently performed this same expansion
step.

C.4 Complementarity with GEPA

We distinguish two questions: whether independently optimized, _frozen_ GEPA and AnchorOpt portfolios compose, and whether a local controller can address residual failures under an existing GEPA
prompt. The former is tested on Granite, Gemma, and other hosts; the latter is examined through
focused MiniMax studies.

Frozen-portfolio composition: protocol. For each host, we install the selected GEPA preamble alongside a previously learned AnchorOpt portfolio, without re-mining failures, changing controllers, or
selecting on the composed outcomes. On Granite 4.2-30B, the portfolio contains 11 controllers: two
key–value, six vector, and three recursive-summary. Key–value controllers act only at query time, allowing the composed arm to reuse GEPA’s memory store; vector and recursive-summary include upstream controllers and therefore rebuild their stores under the GEPA preamble. All six composed runs
pass execution and integrity checks. On Gemma 4 12B, all six controllers are query-time (three key–
value, three vector), so the composed arm reuses the GEPA-built stores, with four valid runs. Each
composition uses one execution per split; native, GEPA-only, and AnchorOpt-only results are archived
references, not reruns.

Granite 4.2-30B: overlap and residual gains. On TRAIN+DEV, 𝐻0, GEPA, AnchorOpt, and their combination solve 108, 145, 148, and 150 of 303 queries. On the test set, the respective scores are 21, 30,
29, and 36 of 84. The combined test result is +6 versus GEPA (+11/ −5 paired success changes, exact
sign-test 𝑝= 0.21), with a paired-query bootstrap 95% interval of [−2, +14] cases. It is therefore an
observed improvement, not a statistically distinguishable incremental gain.

The interaction 𝐽both −𝐽GEPA −𝐽AnchorOpt +𝐽𝐻0 is −35 cases on TRAIN+DEV (substantial overlap) and −2
on the test set (approximately additive in the observed sample). The GEPA preamble changes the states
in which local rules operate: pre-execution controller firings on TRAIN+DEV fall from 35 to 0 for key–
value, 43 to 4 for vector, and 61 to 15 for recursive-summary. GEPA’s instruction to inspect memory
before answering plausibly reduces no-tool-call failures. Post-execution activity persists, but these
telemetry shifts alone do not isolate the causal contribution of individual controllers or constructiontime changes.

Gemma 4 12B: frozen composition under variable execution. On TRAIN+DEV, the native, GEPA-only,
AnchorOpt-only, and composed configurations solve 77, 109, 137, and 133 of 303 queries. On the test
set, they solve 11, 25, 27, and 38 of 84 queries. Thus, the combination is +13 test cases over GEPA
(paired-query bootstrap 95% interval [+7, +20]) and +11 over AnchorOpt, despite falling four cases
short of AnchorOpt on TRAIN+DEV. The observed additivity interaction is −36 cases on TRAIN+DEV
and −3 on the test set.

On the test set, six of the 11 cases gained over AnchorOpt alone come from recursive-summary,
where GEPA operates but no AnchorOpt controller is installed; the +13 over GEPA comes from key–
value and vector. GEPA also shifts activation: Gemma’s key–value zero-call controller fires on 93/105
native queries but on only 38/105 with GEPA. These findings are consistent with both distinct backend contributions and overlapping query-time actions. The comparison with GEPA holds constructed
stores fixed, not query-time sampling; comparison with AnchorOpt alone uses separately constructed
stores. Moreover, GEPA-only executions score 109 and 128 on TRAIN+DEV and 25 and 18 on the test
set, while AnchorOpt-only scores 137/139 and 27/28. These differences expose run-to-run variability
not captured by the single-block query bootstrap.

Other frozen-portfolio outcomes. MiniMax M2.5 gives mean test success of 30.0/84 for GEPA and
33.2/84 when its frozen AnchorOpt portfolio is added (five blocks; incremental +3.2, paired-query

AnchorOpt: Structured Runtime Optimization 23

interval [−0.6, +7.0]). This store-matched comparison does not match query-time sampling; a
between-run comparison is also consistent with no incremental gain. On Sonnet, test means over
three repetitions are 69.0/84 for GEPA and 69.3/84 for the combination (difference +0.3 cases; interval

[−3.5, +4.1] cases). Thus, composition need not improve an already strong global-prompt incumbent.
On Qwen3.6-35B, frozen composition scores 122/303 versus GEPA’s 123/303, but 42/84 versus 25/84
on the test set. A subsequent store ablation indicates that much of the test vector gain comes from an
upstream write-side controller, not simply a fresh GEPA store. Given the different construction paths
and opposing split-level patterns, we treat this as mechanism evidence rather than a clean query-time
incremental comparison.

MiniMax: overlapping versus distinct local mechanisms. In focused experiments, we freeze GEPA’s
prompt, inspect remaining failures, and test candidate local actions against that incumbent. A vector read-side controller helps the unoptimized host, but adds no net success to GEPA in a store-fixed
comparison (29/104 with or without the controller, with verified firings), consistent with overlapping
retrieval-verification behavior. In contrast, a key–value capacity controller addresses rejected writes
and adds nine successful cases on its targeted backend against the frozen GEPA incumbent.

A separate exploratory vector _write-side_ intervention acts on fact storage rather than retrieval. In
two fresh-build comparisons with fixed GEPA, the combination moves 29/104 →47/104 and 25/104 →
48/104 (+18 and +23 cases). A store audit finds more needed facts available (34 →55), consistent with
changing what can later be retrieved. In a separate native-host comparison, increased fact availability
alone did not improve task success. This controller was not part of the final accepted portfolio, and
these focused results are not frozen test portfolio gains.

Together, the positive, overlapping, and near-null results suggest a mechanism-dependent interaction: local actions can address residual bottlenecks left by a global prompt but may be redundant
when both methods alter the same stage of execution. They motivate testing and, where appropriate,
re-mining controllers against the current incumbent rather than assuming independently optimized
components will compose additively.

C.5 Zero-Shot Cross-Host Portfolio Transfer
