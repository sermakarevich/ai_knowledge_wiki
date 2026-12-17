# Xin Cheng, Sirui Hong, Jinlin Wang,

Xin Cheng, Sirui Hong, Jinlin Wang, Bingnan Zheng, Bang Liu, Yuyu Luo, and Chenglin Wu. AFlow:
Automating agentic workflow generation. In _International Conference on Learning Representations (ICLR)_,
2025a.

AnchorOpt: Structured Runtime Optimization 14

Qizheng Zhang, Changran Hu, Shubhangi Upasani, Boyuan Ma, Fenglu Hong, Vamsidhar Kamanuru,

Jay Rainton, Chen Wu, Mengmeng Ji, Hanchen Li, Urmish Thakker, James Zou, and Kunle Olukotun.
Agentic context engineering: Evolving contexts for self-improving language models. _arXiv preprint_
_arXiv:2510.04618_, 2025b.

Mingchen Zhuge, Changsheng Zhao, Dylan Ashley, Wenyi Wang, Dmitrii Khizbullin, Yunyang Xiong,

Zechun Liu, Ernie Chang, Raghuraman Krishnamoorthi, Yuandong Tian, Yangyang Shi, Vikas Chandra, and Jürgen Schmidhuber. Agent-as-a-judge: Evaluate agents with agents. _arXiv_ _preprint_
_arXiv:2410.10934_, 2024.

A Implementation of AnchorOpt

This appendix specifies how the boundary-conditioned controller space in Section 3 is implemented.
The current harness is 𝐻= 𝐻0 ⊕𝒫, and a candidate controller is 𝐴= (ℓ, 𝜙, 𝜇). The pseudocode below
describes the general optimization procedure; the experimental sections distinguish complete portfolios from focused single-controller studies.

A.1 Formal Objective and Feasible Controller Space

Let 𝐻0 denote the native harness for a fixed host model. An execution generates a trajectory 𝜏 with
realized task reward 𝑅(𝜏). A portfolio 𝒫= (𝐴1, …, 𝐴𝐾) is an ordered collection of local controllers, with
𝐻0 ⊕𝒫 denoting the resulting execution system. Let 𝔓(𝐻0) be the set of mechanically admissible
controller portfolios. The portfolio optimization problem is

𝒫∈𝔓(𝐻max0) [𝐽(𝒫),] 𝐽(𝒫) = 𝔼𝜏∼𝐻0⊕𝒫 [𝑅(𝜏)], (3)

subject to applicable safety and resource constraints. The expectation is over the task distribution and
stochastic execution under the installed portfolio. Our experiments primarily use task success as reward; latency, execution cost, and intervention frequency can also enter the objective (Appendix A.5).

Let 𝐻 denote the current harness, including previously installed controllers, and let ℒ(𝐻) be its
exposed runtime decision boundaries. At boundary ℓ∈ℒ(𝐻), let 𝒪ℓ [𝐻] [denote the set of possible local]

observations, containing only information available when control is exercised. For a realized observation 𝑜∈𝒪ℓ [𝐻] [, let][ 𝒰][𝐻] ℓ [(𝑜)][ denote the set of executable runtime actions.] [Thus, selecting a boundary jointly]

restricts what a controller can observe and what it can still change.

Let Φℓ denote the currently available signal extractors at boundary ℓ. Collect these families as Φ =
{Φℓ}ℓ∈ℒ(𝐻). The feasible local controller space is

[𝐻] ℓ [(𝑜),] ∀𝑜∈𝒪ℓ [𝐻]

𝒞ℓ(𝐻, Φ) = {(ℓ, 𝜙, 𝜇) ∶𝜙∈Φℓ, 𝜇(𝜙(𝑜)) ∈𝒰 [𝐻] ℓ

ℓ } . (4)

This restricts search to feasible local controllers, eliminating invalid observation–action combinations
before empirical evaluation.

A.2 Adapter Contract and Executed Interventions

The environment adapter exposes the boundary types ℒ(𝐻), locally available observations 𝒪ℓ [𝐻] [, and ex-]

ecutable actions 𝒰 [𝐻] ℓ [(𝑜)][.] [A] [boundary] [type] [can] [recur] [at] [multiple] [points] [in] [an] [execution.] [A] [controller]

may use current context, persistent state, a proposed call, or a realized tool result only when that information exists at its declared boundary; in particular, an upstream controller cannot read a future
tool error. Signals may combine structured metadata, text, history, and estimated quantities, provided
their inputs are locally observable.

AnchorOpt: Structured Runtime Optimization 15

The adapter implements five operator classes. NoOp continues native execution; Reprompt requests a new host-model response with feedback; Suppress prevents a pending call; Substitute replaces a pending call or its arguments; and Transform modifies admissible context, observations, or
persistent state passed downstream. A completed call cannot be undone by later suppression or substitution. The adapter must check the availability of the requested action at the declared boundary and
fall back to NoOp when no permitted intervention applies. Installed controllers execute in portfolio
order, with adapter-defined conflict resolution when more than one applies.

The runtime, rather than the host model, evaluates the condition and dispatches the action. This
guarantees that an executable intervention is issued when its condition holds; it does _not_ guarantee
that the host complies with a natural-language Reprompt. The optimization model can propose a controller offline without participating in ordinary execution of the accepted portfolio.

Adapter implementation and scope. The authors developed the adapters with coding-agent assistance.
The BFCL adapter and integration code comprise approximately 3.3K lines; AppWorld uses approximately 1.9K lines. BFCL exposes tool calls, container identity, retrieval results and similarity, capacity, and error signals. AppWorld exposes proposed code and API targets, execution results, errors, and
pagination indicators. Both bind the available operators to executable interventions at their respective
decision boundaries.

BFCL’s native memory tools include insertion, retrieval, removal, and clear. Cross-container retrieval merge and capacity recovery were implemented as additional mechanisms composed from
these tools; they are not native benchmark operations or mechanisms synthesized by AnchorOpt. The
adapter specifies executable capabilities, while the learned controller (also called an _anchor_ ) specifies
their conditional deployment. We use _operator_ for the intervention type and _executor_ for its concrete
implementation.

Integration overhead. Unlike global prompt optimization, local control requires instrumentation inside the agent loop. Some of our integration effort reflects benchmark runtimes whose agent loops
are embedded in specialized evaluators and sandboxes. Modular agent runtimes such as Pi, which
expose lifecycle and tool-call hooks [1], may allow lighter adapters, although we have not evaluated that
integration. Common signal-handling and action-grounding code can also migrate into the shared
core; automated adapter construction and verification remain future work.

A.3 Candidate Evaluation and Acceptance

A failure attributor identifies candidate consequential boundaries from residual trajectories under the
_current_ incumbent. Its hypotheses focus search; they do not establish that a repair works. Proposal,
executability, actual non-NoOp intervention, and downstream success are separate observations. For
each evaluated candidate, we record its declared boundary, signal, and action; whether the condition
is eligible; whether the action executes; and gains and regressions against the current portfolio.

The promotion quantity is the whole-corpus marginal value Δ𝑑(𝐴∣𝒫𝑘) from Eq. (2), computed
against the incumbent on the same evaluation tasks. Trigger-filtered outcomes are useful for diagnosing the mechanism, but are not a substitute for whole-corpus evaluation: changed state can affect
later episodes or decisions without an additional firing at the affected point. Promotion also requires
execution validity and prespecified resource checks. Candidate selection uses TRAIN and, where applicable, DEV. Final TEST evaluation uses a frozen portfolio.

Acceptance and evaluation variability. A candidate must improve net task success on TRAIN and maintain or improve it on DEV relative to the incumbent, using the TRAIN and DEV slices for the targeted
backend. For Gemma and MiniMax, we average five evaluations per candidate to reduce run-to-run
variability in these estimates.

1 `[https://pi.dev/docs/latest/extensions](https://pi.dev/docs/latest/extensions)`

AnchorOpt: Structured Runtime Optimization 16

Algorithm 1 AnchorOpt: residual-driven optimization

**Require:** Native harness 𝐻0, initial signals Φ0, budget 𝐵

1 𝒫←∅, Φ ←Φ0
2 𝒯← Execute(𝐻0)

3 **while** budget remains **do**

4 𝐻←𝐻0 ⊕𝒫

5 ℱ← DiagnoseResiduals(𝒯)

6 **if** Stop(ℱ) **then**

7 **return** 𝒫

8 ℒ𝑐 ← ConsequentialBoundaries(ℱ, 𝐻)

9 𝒜𝑐 ← SearchFeasiblePolicies(ℒ𝑐, Φ, 𝐻) - _Fix_ Φ

10 𝐴 [∗] ← EvaluateAndSelect(𝒜𝑐, 𝐻)

11 **if** 𝐴 [∗] ≠∅ **then**

12 𝒫←𝒫⊕𝐴 [∗]

13 𝒯← Execute(𝐻0 ⊕𝒫)

14 **continue** - _Re-mine residuals_

15 **if** budget exhausted **then**

16 **return** 𝒫

17 Φ [′] ← ExpandSignals(ℱ, ℒ𝑐, Φ) - _Fix_ 𝒫

18 **if** Φ [′] = Φ **then**

19 **return** 𝒫

20 Φ ←Φ [′]

21 **return** 𝒫

In a Granite 4.2-8B recursive-summary ablation on BFCL, two individually rejected controllers
jointly increased TRAIN success from 33/76 to 41/76. DEV success fell from 23/33 to 22/33 on the
recursive-summary slice of the 92 DEV queries, so the pair failed the DEV gate. This illustrates the
trade-off of a strict DEV gate: it prevents observed DEV regressions at the cost of rejecting some
combinations with complementary TRAIN gains.

If an intervention begins after a reusable trajectory prefix, an evaluator may cache that prefix only
if the candidate cannot affect it and the complete resumption state can be restored. Otherwise, the
candidate is executed under its own harness. An upstream persistent-state change can alter the entire
continuation, including opportunities for later controllers to fire.

A.4 Full Optimization Procedure

Let 𝒯 be trajectories under the incumbent, ℱ its diagnosed residual failures with supporting evidence,
and ℒ𝑐 ⊆ℒ(𝐻) the consequential boundaries localized from those failures. The policy search proposes
a set 𝒜𝑐 of feasible controllers from 𝒞ℓ(𝐻, Φ) at these boundaries. EvaluateAndSelect returns an accepted controller 𝐴 [∗] or ∅ when no evaluated candidate meets the promotion criteria. The budget 𝐵
bounds optimization effort; the reported experimental arms use different budgets and portfolio sizes
as identified in their protocols.

Search under a fixed signal representation can accept multiple controllers before representation
expansion. After each acceptance, the portfolio changes, trajectories are regenerated, and residual
failures are re-mined. Changing the runtime boundary and enriching a signal at the same boundary
are distinct operations: the former changes observable information and feasible actions, whereas the
latter changes the representations searched within that space.

AnchorOpt: Structured Runtime Optimization 17

A.5 Richer Signals, Policies, and Objectives

The interface is not restricted to one Boolean rule per failure type. For example, the condition
`backend=rec_sum` ∧ `error_kind=blob_would_overflow` is a conjunction within one signal representation. Contextual and textual estimates could also be combined, as in the decision-centric
formulation of Sun (Sun, 2026):

𝑠𝛼(𝑜) = 𝛼𝑠context(𝑜) + (1 −𝛼)𝑠text(𝑜), 𝛼∈[0, 1]. (5)

Given such a signal, the policy could choose an available recovery action only when `backend=vector`
and̂ 𝑠𝛼(𝑜) < 𝜃, and choose NoOp otherwise. Signal construction and policy-parameter search are separate optimization operations. This equation illustrates an admissible extension, not an additional
accepted controller in the reported BFCL results.

The reported task-performance experiments primarily optimize success. Constraint violations, intervention frequency, latency, or tool/model cost can instead enter the objective or acceptance constraints. The focused CCTU study in Appendix E illustrates why minimizing a local violation count
alone is insufficient to establish improved task utility.

B Experimental Setup and Baseline Protocols

B.1 Benchmarks, Measures, and Splits

BFCL v4 Agent Memory. We use strict task success: an episode must satisfy the benchmark’s official
validity requirements without an exception. The three memory backends are key–value, recursivesummary, and vector.
