# **a** **Strategy assignments** **b** Retrieve Rewrite

**a** **Strategy assignments** **b** Retrieve Rewrite Rerank Compress Decompose Verify

**b**

Deployed nonterminal action

Query repair

Multi-hop completion

Evidence denoising

Contradiction resolution

Lightweight confirmation

No intervention

Query repair

Multi-hop completion

Evidence denoising

Contradiction resolution

Lightweight confirmation

![](../images/source-p46-1.png)

0 10 20
Share of test queries (%)

![](../images/source-p46-2.png)

|on|on|Col3|Col4|Col5|on|
|---|---|---|---|---|---|
|**on**||||**on**|**on**|
|||**on**|**on**||**on**|
|**on**||**on**|||**on**|
|**on**|||||**on**|

Figure 10: **Learned strategy profiles.** **(a)** Assignment proportions of no intervention and the five
verified strategies. **(b)** Deployed nonterminal action masks. Each marked cell denotes one operation
exposed to that workflow. The common initial probe and terminal actions are excluded. Assignment
proportions are macro-averaged over NQ, HotpotQA, and 2WikiMultiHopQA.

C.7 RL EXECUTION UNDER VERIFIED STRATEGIES

We freeze the library, tree, certified assignments, and per-question routing, and train only the executor.
Development-trace diagnostics are excluded from rewards, tree construction, and certification. An
episode adheres if it uses only exposed actions and satisfies at least one assigned dependency. An
evidence-responsive action reduces its targeted deficiency by at least 0.05 in the next measured state
or directly produces a supported terminal answer. Termination is evidence-dependent if the executor

46

Under review as a conference paper at ICLR 2027

Table 34: **Execution quality under fixed verified assignments.** Action and termination statistics are
macro-averaged over NQ and HotpotQA development traces. F1 is the mean over NQ, HotpotQA,
and 2WikiMultiHopQA test questions.

Metric Frozen +RL

Strategy adherence _↑_ 91.4% 96.8%
Evidence-responsive actions _↑_ 74.8% 82.6%
Evidence-dependent termination _↑_ 79.6% 87.1%
Test F1 _↑_ 0.528 0.551

answers after the last useful evidence update or abstains when no available operation improves the
audited continuation return. GRPO improves adherence by 5.4 points, evidence responsiveness by 7.8
points, and appropriate termination by 7.5 points. F1 rises from 0.528 to 0.551 under fixed routing.

C.8 ADDITIONAL CROSS-MODEL TRANSFER DETAILS

The Qwen3-8B library, evidence encoder, E5 index, tree, thresholds, and leaf actions are frozen
when the executor changes; only Conf is recomputed. Discovery and verification both use the frozen
Qwen3-8B checkpoint; the resulting workflows and assignments are reused directly in the transfer
rows. Qwen3-32B tests transfer to a larger executor within the same family, while GPT-5.4 tests
cross-family transfer. Neither target executor contributes to construction of the transferred map.
GPT-5.4 exposes first-token log probabilities for the same closed-book confidence computation.

These rows measure gains over each target executor’s bare protocol. They establish empirical reuse
benefits, without establishing superiority over external methods on those executors or transferring
source certificates. The deployment rule therefore separates transferable workflow structure from
admission validity: material executor or domain changes retain the workflow library and recertify its
assignments on the target distribution.

**Common evaluation and aggregation.** Tables 35 and 36 use the same 3,000 fixed evaluation IDs,
comprising 1,000 questions each from NQ, HotpotQA, and 2WikiMultiHopQA. They use the primary
run, the frozen _P_ 1 map, and one matched continuation per arm and question under temperature 0.2
and top- _p_ = 0 _._ 95. A no-intervention decision reuses the identical bare-control trajectory, so its paired
utility difference is zero. Scores and costs are first averaged within each benchmark and then equally
across benchmarks. Routing shares and conditional gains use the same weights. These are single-run
summaries; Table 16’s seed-averaged tests retain their separate three-seed protocol.

For a fixed executor, let _ai_ = **1** _{M_ ( _ei_ ) = ∅ _}_, _ωi_ = 1 _/_ (3 _nd_ ( _i_ )), and _δui_ = F1 _[M]_ _i_

[∅] _i_ _[−]_ [0] _[.]_ [1(] _[C]_ _i_ _[M]_

_i_ _[−]_ [F1] _i_ [∅]

For a fixed executor, let _ai_ = **1** _{M_ ( _ei_ ) = ∅ _}_, _ωi_ = 1 _/_ (3 _nd_ ( _i_ )), and _δui_ = F1 _i_ _[−]_ [F1] _i_ [∅] _[−]_ [0] _[.]_ [1(] _[C]_ _i_ _[M]_ _[−]_

_C_ [∅][)][, where] _[ n][d]_ [(] _[i]_ [)] [= 1] _[,]_ [000][.] [For the paired question records,]

_i_ [)][, where] _[ n][d]_ [(] _[i]_ [)] [= 1] _[,]_ [000][.] [For the paired question records,]

_i_ _[ω][i][a][i][δu][i]_

_,_ ∆ _U_ =
_ρ_

_i_

_ωiδui_ = _ρg_ + _._ (16)

_ρ_ =

_i_

_ωiai,_ _g_ + =

For Qwen3-8B, the primary-run bare and mapped means are (0 _._ 4481 _,_ 0 _._ 7740) and (0 _._ 5284 _,_ 0 _._ 5890)
for (F1,cost). They give utilities 0.3707 and 0.4695, and an overall utility gain of 0.0988, matching
Table 36. F1 gains are 8.0, 6.2, and 5.3 points on Qwen3-8B, Qwen3-32B, and GPT-5.4; cost
reductions range from 23.9% to 34.9%. As mean Conf rises from 0.41 to 0.60, no-intervention
routing rises from 24.3% to 34.0% through Conf-gated regions. Evidence-gated share stays at 47.5%,
because SNR, Cov, and Con remain fixed (Table 36).

Qwen3 provides next-token Yes/No logits without token generation; GPT-5.4 uses the one-token
diagnostic in Appendix A.1. The Qwen3-8B timing conversion applies only to that local serving
configuration. GPT-5.4 accounting includes the diagnostic request, its full input prompt, and its
output token in both matched arms; the bare arm does not use the score.

47

Under review as a conference paper at ICLR 2027

Table 35: **Cross-executor** **transfer** **of** **a** **source-certified** **workflow** **map.** The library, encoder,
tree, thresholds, and certified leaf actions are frozen from the Qwen3-8B construction; only Conf 0
is recomputed. Results are macro-averaged over NQ, HotpotQA, and 2WikiMultiHopQA under
matched budgets. Every target-executor row uses the 8B-derived map; no row uses RL. ∆ is measured
against the same backbone’s bare protocol. Scores, costs, routing shares, and conditional gains follow
Eq. 16.

Executor Control F1 _↑_ _C_ _↓_ _U_ �F1 _↑_ ∆F1 ∆ _C_

Qwen3-8B Bare protocol 0.4481 0.7740 0.3707 0 _._ 0 0 _._ 0%
REMEDY-RAG (in-domain) 0.5284 0.5890 0.4695 +8 _._ 0 _−_ 23 _._ 9%

Qwen3-32B Bare protocol 0.5122 0.8614 0.4261 0 _._ 0 0 _._ 0%
REMEDY-RAG (map from 8B) 0.5738 0.6086 0.5129 +6 _._ 2 _−_ 29 _._ 3%

GPT-5.4 Bare protocol 0.5478 0.8257 0.4652 0 _._ 0 0 _._ 0%
REMEDY-RAG (map from 8B) 0.6012 0.5375 0.5474 +5 _._ 3 _−_ 34 _._ 9%

Table 36: **Routing under the frozen 8B-derived map.** Intervened Conf 0-gated regions are _R_ 5 and
_R_ 8; evidence-gated regions are _R_ 2, _R_ 3, _R_ 6, and _R_ 7. The final column is conditional mean paired
utility gain _g_ + from Eq. 16, using the same primary-run outputs as Table 35. Overall and conditional
gains are aggregated from the same paired records and reported to four decimals.

Conditional

Executor ∅ Conf 0-gated Evidence-gated Mean Conf 0 ∆ _U_

gain _g_ +

Qwen3-8B 24.3% 28.2% 47.5% 0.41 0.0988 0.1305
Qwen3-32B 30.0% 22.5% 47.5% 0.53 0.0869 0.1241
GPT-5.4 34.0% 18.5% 47.5% 0.60 0.0822 0.1246

C.8.1 GPT-5.4 COST ACCOUNTING

**Cost accounting.** At standard uncached prices of US$2.50/M input and US$15/M output tokens [1],
_B_ api = (2 _._ 5 _N_ in + 15 _N_ gen) _/_ 10 [6] and _C_ bill = _B_ api _/B_ bare. The bare/map means are 6,200/5,465
input tokens, 846/549 generated tokens, 3.18/2.44 retrievals, and 5.2/4.1 API requests. Input totals
sum the complete serialized prompt of every request, including repeated evidence and history. Each
arm’s totals already include one confidence request and one diagnostic output token per query. Thus
continuation-only means are 845/548 output tokens and 4.2/3.1 requests. The diagnostic is charged
once per arm, including when a routed policy returns no intervention; no separate confidence surcharge
is added. These totals give US$28.19/21.90 per 1,000 queries. Component-based latency is computed
from the reported resource counts. The displayed model uses _α_ model = 0 _._ 32 seconds/request and
_β_ model = 0 _._ 016 seconds/token. Calibration fits _Ti_ = _α_ - + _βN_ [�] gen _,i_ jointly by nonnegative least
squares. The reporting convention is _α_ model = round( _α,_ - 2) and _β_ model = round( _β,_ [�] 3). All modeled
times, including _T_ ref, use these displayed coefficients.

**Calibration record and protocol.** Joint fitting over 660 timed requests gives _α_ = 0 _._ 32365428 sec
                             onds/request and _β_ = 0 _._ 01632580 seconds/token, with residual RMSE 0.18843 seconds. Rounding

[�]
to two and three decimal places, respectively, gives the 0.32 and 0.016 coefficients used in every
latency calculation below.

We used /v1/chat/completions, snapshot gpt-5.4-2026-03-05, standard service tier,
reasoning ~~e~~ ffort=none, temperature 0.2, and top- _p_ = 0 _._ 95. The first 30 questions in each
fixed NQ/HotpotQA development set provided 60 questions. Bare and map prompts at output caps
_{_ 32 _,_ 64 _,_ 128 _,_ 256 _,_ 512 _}_ provided 600 task requests; one confidence request per question added 60
under Appendix A.1’s diagnostic settings. The fitting sample comprises 660 successful timed requests
and excludes all 50 warm-up requests. Timing used a persistent client, concurrency 1, streaming, and
returned usage enabled. Failed attempts were recorded separately. We fitted dispatch-to-final-content
time against actual output-token counts, with equal weight per successful request. The per-request
output-token counts and timings form the calibration record.

[1https://developers.openai.com/api/docs/models/gpt-5.4](https://developers.openai.com/api/docs/models/gpt-5.4)

48

Under review as a conference paper at ICLR 2027

The request term represents transport, queueing, and prefill; generation, retrieval, and encoder time
are counted separately. Client-side idle time is excluded. The following component model computes
end-to-end latency:

_T_ e2e = 0 _._ 32 _N_ req + 0 _._ 016 _N_ gen + 0 _._ 041 _N_ ret + 0 _._ 0061 _I_ enc seconds _._
Here _I_ enc = 0 for the bare comparator and 1 for routed policies, including routed no-intervention
decisions. Thus the bare/map latencies are 15.33038/10.20214 seconds, respectively. The accounting

Table 37: **Reported GPT-5.4 reference results and accounting.** F1 is retained from Table 35; costs
use the reported mean counts and standard uncached text-token rates. Latency is computed from the
displayed component coeffcients and resource counts.

System F1 _C_ _C_ bill API US$/1k E2E latency (s)

Bare protocol 0.548 0.826 1.000 28.19 15.330
REMEDY-RAG 0.601 0.538 0.777 21.90 10.202

gives 22.3% lower API expenditure and 33.5% lower latency under the stated component-based
model. The reported three-benchmark test contains 3,000 questions, while Table 16 reports the
seed-averaged GPT-5.4 gain of 4.78 F1 points with 95% CI [3 _._ 92 _,_ 5 _._ 66] points.

C.8.2 ROUTING-MATCHED EVALUATION OF CERTIFICATION CRITERIA
