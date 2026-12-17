> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Implementation of AnchorOpt (Appendix A)

**In one sentence:** Appendix A specifies AnchorOpt as a search over mechanically admissible, boundary-conditioned local controllers `A = (ℓ, ϕ, μ)` installed into a native harness `H = H₀ ⊕ 𝒫`, where an environment adapter grounds five operator classes to executable interventions, candidates are promoted only on whole-corpus marginal task-success gains (improve on TRAIN, maintain-or-improve on DEV, TEST frozen), and Algorithm 1 alternates residual diagnosis under a fixed signal representation with signal expansion under a fixed portfolio.

## Key points
- The formal objective (Eq. 3) maximizes expected realized task reward `J(𝒫) = 𝔼[ R(τ) ]` over mechanically admissible portfolios `𝒫 ∈ 𝔓(H₀)`, subject to safety and resource constraints; experiments primarily use task success as reward, while latency, execution cost, and intervention frequency can also enter the objective (Appendix A.5).
- The feasible local controller space (Eq. 4), `𝒞_ℓ(H, Φ) = {(ℓ, ϕ, μ) : ϕ ∈ Φ_ℓ, μ(ϕ(o)) ∈ 𝒰_ℓᴴ(o) ∀o ∈ 𝒪_ℓᴴ}`, restricts search to feasible local controllers before empirical evaluation, because selecting a boundary jointly restricts what a controller can observe and what it can still change — in particular, an upstream controller cannot read a future tool error.
- The adapter implements exactly five operator classes — NoOp, Reprompt, Suppress, Substitute, Transform — executes installed controllers in portfolio order with adapter-defined conflict resolution, falls back to NoOp when no permitted intervention applies, and cannot undo a completed call; the runtime (not the host model) evaluates the condition and dispatches the action, which guarantees issuance but not host compliance with a natural-language Reprompt.
- Adapter implementations are substantial and benchmark-specific: BFCL ≈3.3K lines exposing tool calls, container identity, retrieval results and similarity, capacity, and error signals, and AppWorld ≈1.9K lines exposing proposed code and API targets, execution results, errors, and pagination indicators, both developed with coding-agent assistance.
- Promotion uses the whole-corpus marginal value `Δ_d(A∣𝒫_k)` (Eq. 2) computed against the incumbent on the same evaluation tasks, requires improved net task success on TRAIN with maintained-or-improved DEV for the targeted backend (`Gemma` and `MiniMax` candidates are averaged over five evaluations), selects on TRAIN and DEV, and evaluates the final TEST portfolio frozen — trigger-filtered outcomes are diagnostic only and are not a substitute for whole-corpus evaluation.
- Algorithm 1 loops: diagnose residuals under the current incumbent, localize consequential boundaries, search feasible policies with signals fixed (`Φ` fixed), evaluate/select, and on acceptance append the controller, re-execute, and re-mine residuals; only when no candidate is accepted does it expand signals with the portfolio fixed, stopping if `Φ′ = Φ`, if no residuals remain (`Stop(ℱ)`), or if the budget `B` is exhausted.
- In a Granite 4.2-8B recursive-summary ablation on BFCL, two individually rejected controllers jointly raised TRAIN success from 33/76 to 41/76 but lowered DEV from 23/33 to 22/33 on the recursive-summary slice of the 92 DEV queries, so the pair failed the DEV gate — illustrating that a strict DEV gate prevents observed DEV regressions at the cost of rejecting combinations with complementary TRAIN gains.
- The interface is not restricted to one Boolean rule per failure type: conjunctions such as `backend=rec_sum ∧ error_kind=blob_would_overflow` are allowed within one signal representation, and Eq. (5)'s blended context/text signal is an admissible extension only — explicitly "not an additional accepted controller in the reported BFCL results" — while signal construction and policy-parameter search remain separate operations.

---
## References fragment at chunk head (p. 14)

The chunk opens mid-bibliography:

- Xin Cheng, Sirui Hong, Jinlin Wang, Bingnan Zheng, Bang Liu, Yuyu Luo, and Chenglin Wu. *AFlow: Automating agentic workflow generation.* International Conference on Learning Representations (ICLR), 2025a.
- Qizheng Zhang, Changran Hu, Shubhangi Upasani, Boyuan Ma, Fenglu Hong, Vamsidhar Kamanuru, Jay Rainton, Chen Wu, Mengmeng Ji, Hanchen Li, Urmish Thakker, James Zou, and Kunle Olukotun. *Agentic context engineering: Evolving contexts for self-improving language models.* arXiv:2510.04618, 2025b.
- Mingchen Zhuge, Changsheng Zhao, Dylan Ashley, Wenyi Wang, Dmitrii Khizbullin, Yunyang Xiong, Zechun Liu, Ernie Chang, Raghuraman Krishnamoorthi, Yuandong Tian, Yangyang Shi, Vikas Chandra, and Jürgen Schmidhuber. *Agent-as-a-judge: Evaluate agents with agents.* arXiv:2410.10934, 2024.

## A.1 Formal Objective and Feasible Controller Space

Let `H₀` denote the native harness for a fixed host model. An execution generates a trajectory `τ` with realized task reward `R(τ)`. A portfolio `𝒫 = (A₁, …, A_K)` is an ordered collection of local controllers, with `H₀ ⊕ 𝒫` denoting the resulting execution system, and `𝔓(H₀)` the set of mechanically admissible controller portfolios. The portfolio optimization problem (Eq. 3) is:

> maximize `J(𝒫)`, where `J(𝒫) = 𝔼_{τ∼H₀⊕𝒫} [ R(τ) ]`, over `𝒫 ∈ 𝔓(H₀)`, subject to applicable safety and resource constraints.

The expectation is over the task distribution and stochastic execution under the installed portfolio. Experiments primarily use task success as reward; latency, execution cost, and intervention frequency can also enter the objective (Appendix A.5).

Let `H` denote the current harness, including previously installed controllers, and `ℒ(H)` its exposed runtime decision boundaries. At boundary `ℓ ∈ ℒ(H)`, `𝒪_ℓᴴ` denotes the set of possible local observations, containing only information available when control is exercised; for a realized observation `o ∈ 𝒪_ℓᴴ`, `𝒰_ℓᴴ(o)` denotes the set of executable runtime actions. Thus, selecting a boundary jointly restricts what a controller can observe and what it can still change.

Let `Φ_ℓ` denote the currently available signal extractors at boundary `ℓ`, with `Φ = {Φ_ℓ}_{ℓ∈ℒ(H)}`. The feasible local controller space (Eq. 4) is:

> `𝒞_ℓ(H, Φ) = {(ℓ, ϕ, μ) : ϕ ∈ Φ_ℓ, μ(ϕ(o)) ∈ 𝒰_ℓᴴ(o), ∀o ∈ 𝒪_ℓᴴ }`

Verbatim: "This restricts search to feasible local controllers, eliminating invalid observation–action combinations before empirical evaluation."

## A.2 Adapter Contract and Executed Interventions

The environment adapter exposes the boundary types `ℒ(H)`, locally available observations `𝒪_ℓᴴ`, and executable actions `𝒰_ℓᴴ(o)`. A boundary type can recur at multiple points in an execution. A controller may use current context, persistent state, a proposed call, or a realized tool result only when that information exists at its declared boundary; signals may combine structured metadata, text, history, and estimated quantities, provided their inputs are locally observable.

The adapter implements five operator classes:

| Operator | Meaning |
|---|---|
| NoOp | Continues native execution |
| Reprompt | Requests a new host-model response with feedback |
| Suppress | Prevents a pending call |
| Substitute | Replaces a pending call or its arguments |
| Transform | Modifies admissible context, observations, or persistent state passed downstream |

A completed call cannot be undone by later suppression or substitution. The adapter must check the availability of the requested action at the declared boundary and fall back to NoOp when no permitted intervention applies. Installed controllers execute in portfolio order, with adapter-defined conflict resolution when more than one applies.

> "The runtime, rather than the host model, evaluates the condition and dispatches the action. This guarantees that an executable intervention is issued when its condition holds; it does _not_ guarantee that the host complies with a natural-language Reprompt."

The optimization model can propose a controller offline without participating in ordinary execution of the accepted portfolio.

### Adapter implementation and scope

The authors developed the adapters with coding-agent assistance:

| Adapter | Approx. lines | Exposed signals |
|---|---|---|
| BFCL | ≈3.3K | Tool calls, container identity, retrieval results and similarity, capacity, and error signals |
| AppWorld | ≈1.9K | Proposed code and API targets, execution results, errors, and pagination indicators |

Both bind the available operators to executable interventions at their respective decision boundaries.

BFCL's native memory tools include insertion, retrieval, removal, and clear. Cross-container retrieval merge and capacity recovery were implemented as additional mechanisms composed from these tools; they are not native benchmark operations or mechanisms synthesized by AnchorOpt. The adapter specifies executable capabilities, while the learned controller (also called an *anchor*) specifies their conditional deployment. The paper uses *operator* for the intervention type and *executor* for its concrete implementation.

### Integration overhead

Unlike global prompt optimization, local control requires instrumentation inside the agent loop. Some integration effort reflects benchmark runtimes whose agent loops are embedded in specialized evaluators and sandboxes. Modular agent runtimes such as Pi, which expose lifecycle and tool-call hooks (https://pi.dev/docs/latest/extensions), may allow lighter adapters, although the authors have not evaluated that integration. Common signal-handling and action-grounding code can also migrate into the shared core; automated adapter construction and verification remain future work.

## A.3 Candidate Evaluation and Acceptance

A failure attributor identifies candidate consequential boundaries from residual trajectories under the *current* incumbent. Its hypotheses focus search; they do not establish that a repair works. Proposal, executability, actual non-NoOp intervention, and downstream success are separate observations. For each evaluated candidate, the authors record its declared boundary, signal, and action; whether the condition is eligible; whether the action executes; and gains and regressions against the current portfolio.

The promotion quantity is the whole-corpus marginal value `Δ_d(A∣𝒫_k)` from Eq. (2), computed against the incumbent on the same evaluation tasks. Verbatim: "Trigger-filtered outcomes are useful for diagnosing the mechanism, but are not a substitute for whole-corpus evaluation: changed state can affect later episodes or decisions without an additional firing at the affected point." Promotion also requires execution validity and prespecified resource checks. Candidate selection uses TRAIN and, where applicable, DEV; final TEST evaluation uses a frozen portfolio.

Acceptance detail: a candidate must improve net task success on TRAIN and maintain or improve it on DEV relative to the incumbent, using the TRAIN and DEV slices for the targeted backend. For Gemma and MiniMax, five evaluations per candidate are averaged to reduce run-to-run variability.

The DEV-gate trade-off is illustrated by the Granite 4.2-8B recursive-summary ablation on BFCL:

| Split | Incumbent | With the pair | Gate |
|---|---|---|---|
| TRAIN | 33/76 | 41/76 | Gains jointly (both individually rejected) |
| DEV (recursive-summary slice of 92 DEV queries) | 23/33 | 22/33 | Fails — pair rejected |

> "This illustrates the trade-off of a strict DEV gate: it prevents observed DEV regressions at the cost of rejecting some combinations with complementary TRAIN gains."

Prefix caching: if an intervention begins after a reusable trajectory prefix, an evaluator may cache that prefix only if the candidate cannot affect it and the complete resumption state can be restored; otherwise the candidate is executed under its own harness. An upstream persistent-state change can alter the entire continuation, including opportunities for later controllers to fire.

## A.4 Full Optimization Procedure

Algorithm 1 (AnchorOpt: residual-driven optimization) — **Require:** native harness `H₀`, initial signals `Φ₀`, budget `B`:

| Step | Operation |
|---|---|
| 1–2 | `𝒫 ← ∅`, `Φ ← Φ₀`; `𝒯 ← Execute(H₀)` |
| 4–5 | `H ← H₀ ⊕ 𝒫`; `ℱ ← DiagnoseResiduals(𝒯)` |
| 6–7 | If `Stop(ℱ)`, return `𝒫` |
| 8 | `ℒ_c ← ConsequentialBoundaries(ℱ, H)` |
| 9 | `𝒜_c ← SearchFeasiblePolicies(ℒ_c, Φ, H)` — fix `Φ` |
| 10 | `A* ← EvaluateAndSelect(𝒜_c, H)` (accepted controller or `∅`) |
| 11–14 | If `A* ≠ ∅`: `𝒫 ← 𝒫 ⊕ A*`; `𝒯 ← Execute(H₀ ⊕ 𝒫)`; continue — re-mine residuals |
| 15–16 | If budget exhausted, return `𝒫` |
| 17–20 | `Φ′ ← ExpandSignals(ℱ, ℒ_c, Φ)` — fix `𝒫`; if `Φ′ = Φ`, return `𝒫`; else `Φ ← Φ′` |
| 21 | Return `𝒫` |

Let `𝒯` be trajectories under the incumbent, `ℱ` its diagnosed residual failures with supporting evidence, and `ℒ_c ⊆ ℒ(H)` the consequential boundaries localized from those failures. Policy search proposes a set `𝒜_c` of feasible controllers from `𝒞_ℓ(H, Φ)` at these boundaries; `EvaluateAndSelect` returns an accepted controller `A*` or `∅` when no evaluated candidate meets the promotion criteria. The budget `B` bounds optimization effort; the reported experimental arms use different budgets and portfolio sizes as identified in their protocols.

Search under a fixed signal representation can accept multiple controllers before representation expansion. After each acceptance, the portfolio changes, trajectories are regenerated, and residual failures are re-mined. Changing the runtime boundary and enriching a signal at the same boundary are distinct operations: the former changes observable information and feasible actions, whereas the latter changes the representations searched within that space.

## A.5 Richer Signals, Policies, and Objectives

The interface is not restricted to one Boolean rule per failure type. For example, the condition `backend=rec_sum ∧ error_kind=blob_would_overflow` is a conjunction within one signal representation. Contextual and textual estimates could also be combined, as in the decision-centric formulation of Sun (Sun, 2026) (Eq. 5):

> `s_α(o) = α·s_context(o) + (1 − α)·s_text(o)`, `α ∈ [0, 1]`

Given such a signal, the policy could choose an available recovery action only when `backend=vector` and `ŝ_α(o) < θ`, and choose NoOp otherwise. Signal construction and policy-parameter search are separate optimization operations. Verbatim: "This equation illustrates an admissible extension, not an additional accepted controller in the reported BFCL results."

The reported task-performance experiments primarily optimize success. Constraint violations, intervention frequency, latency, or tool/model cost can instead enter the objective or acceptance constraints. The focused CCTU study in Appendix E illustrates why minimizing a local violation count alone is insufficient to establish improved task utility.

## B.1 Benchmarks, Measures, and Splits (opening only)

BFCL v4 Agent Memory uses strict task success: an episode must satisfy the benchmark's official validity requirements without an exception. The three memory backends are key–value, recursive-summary, and vector. The chunk ends here, mid-section, immediately after listing the backends.

**Covers:** References fragment (p. 14) through Appendix A (A–A.5, pp. 14–17) and the opening of Appendix B.1 (BFCL v4 Agent Memory) — chunk ends after listing the three memory backends.
