> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Boundaries define feasible local decision problems
**In one sentence:** At each exposed runtime boundary, an anchor can use only information available at that point and actions executable in the current state, so choosing the boundary jointly restricts what can be observed and what can still be changed, turning open-ended harness search into smaller, feasible local decision problems.

## Key points
- A boundary jointly restricts observables and executable actions: "selecting a boundary jointly restricts what an anchor can observe and what it can still change," eliminating invalid observation–action combinations before empirical evaluation.
- An anchor is a local controller \(A=(\ell,\phi,\mu)\) with \(z=\phi(o)\) and \(u=\mu(z)\), where \(\ell\) specifies the runtime boundary, \(\phi\) extracts a decision-relevant representation \(z\) from the local observation \(o\), and \(\mu\) maps \(z\) to an executable action \(u\).
- Five typical operator types preserve native execution (NoOp), reprompt the model (Reprompt), suppress a pending call (Suppress), substitute a pending call (Substitute), or transform intermediate information (Transform); they denote executed behavior, not instructions or telemetry labels, and NoOp is assumed always feasible.
- AnchorOpt searches at three boundary types — pre-generation, post-generation/pre-execution, and post-execution — and uses backward localization to focus on consequential decisions implicated by residual failures rather than every possible intervention point.
- Signal \(\phi\) and policy \(\mu\) search is alternating (block-coordinate-style, not continuous coordinate descent): search feasible policies on current signals first, and only if budgeted search yields no accepted controller while residuals remain, hold the portfolio fixed and expand checkable signals.
- Portfolio building is sequential and counterfactual: a candidate \(A\) is promoted only if it passes validity checks (Appendix A.3) and satisfies \(\Delta_{\mathrm{train}}(A\mid\mathcal{P}_k)>0\) and \(\Delta_{\mathrm{dev}}(A\mid\mathcal{P}_k)\ge 0\); for high-variability models, five evaluations per candidate are averaged.
- Deployment overhead is small per decision — approximately 4 μs per decision for evaluating activation conditions — but end-to-end input-token consumption rose 18–43% relative to the native harness across the three BFCL hosts studied, mainly when interventions trigger retrieval or verification calls.

---
## Boundaries define feasible local decision problems

> "Boundaries define feasible local decision problems. At each exposed runtime boundary, an anchor can use only information available at that point and actions executable in the current state. Thus, selecting a boundary jointly restricts what an anchor can observe and what it can still change."

Table 1 (referenced but not reproduced in this chunk) illustrates three generic boundaries; their formal observation and action spaces are defined in Appendix A.1.

### Boundary-conditioned anchors

> "An anchor is a local controller \(A=(\ell,\phi,\mu)\), \(z=\phi(o)\), \(u=\mu(z)\), (1) where \(\ell\) specifies the runtime boundary, \(\phi\) extracts a decision-relevant representation \(z\) from the local observation, and \(\mu\) maps that representation to a runtime action executable at that boundary."

The representation \(z\) may include both triggering conditions and typed information needed to parameterize the intervention.

Typical operator types:

| Operator | Executed behavior |
|---|---|
| NoOp | preserve native execution |
| Reprompt | reprompt the model |
| Suppress | suppress a pending call |
| Substitute | substitute a pending call |
| Transform | transform intermediate information |

"These denote executed behavior rather than instructions or telemetry labels. Their feasibility depends on the boundary and realized local state; we assume NoOp is always feasible."

### The constrained controller space

At each boundary, the available signal extractors and executable actions delimit which anchors can be proposed. This boundary-conditioned representation eliminates invalid observation–action combinations before empirical evaluation. The formal feasible controller space is defined in Appendix A.1.

### The remaining optimization challenge

Feasibility pruning alone does not solve the problem: even within the constrained space, signal representations and intervention policies are coupled, controllers interact through downstream execution, and effects must be evaluated over stochastic trajectories. Jointly optimizing these choices and the resulting portfolio remains computationally challenging, which motivates the decompositions in §3.2.

## 3.2 Decomposing Harness Search

Runtime harness optimization couples intervention placement, signal representation, local policy design, and controller interactions. AnchorOpt makes this search more tractable through three complementary decompositions.

### 1. Boundary-conditioned search and backward localization

AnchorOpt restricts search to a small operator vocabulary at three types of runtime boundary: pre-generation, post-generation/pre-execution, and post-execution. Each boundary jointly constrains observable information and executable actions, eliminating infeasible signal–action combinations before evaluation. Backward localization further focuses search on consequential decisions implicated by residual failures, rather than every possible intervention point. Together these restrictions replace open-ended harness modifications with smaller, mechanically feasible local decision problems, each specifying executable conditional control whose activation, downstream value, and interactions with the incumbent portfolio can be evaluated explicitly.

### 2. Alternating signal and policy search

Even at a fixed boundary, controller design couples the representation \(\phi\) with the response policy \(\mu\), and searching jointly can require evaluating many combinations. AnchorOpt instead searches feasible policies using the currently available signals. If completed, budgeted search yields no accepted controller while consequential residuals remain, it holds the portfolio fixed and expands the set of checkable signals. This separates policy improvement from representational expansion rather than repeatedly restarting an unrestricted joint search. Changing the boundary and expanding signals are distinct: the former changes the feasible local decision problem, whereas the latter changes what can be represented within it. The authors use "block coordinate-style" for this discrete alternating search, not continuous coordinate descent.

### 3. Sequential portfolio optimization and counterfactual evaluation

Local controllers interact through trajectories and persistent state, so their effects depend on the installed portfolio. AnchorOpt builds the portfolio one controller at a time. Backward localization identifies intervention points implicated in residual failures; forward evaluation estimates the marginal value of adding candidate \(A\) to incumbent \(\mathcal{P}_k\) as

\[
\Delta_d(A\mid\mathcal{P}_k)=\hat{J}_d(\mathcal{P}_k\oplus A)-\hat{J}_d(\mathcal{P}_k),\qquad d\in\{\mathrm{train},\mathrm{dev}\},\tag{2}
\]

where \(\hat{J}_d\) estimates \(J\) on split \(d\). For models with high run-to-run variability, the experiments average five evaluations per candidate for more stable estimates. Promotion requires passing the validity checks (Appendix A.3) and satisfying

\[
\hat{\Delta}_{\mathrm{train}}(A\mid\mathcal{P}_k)>0,\qquad \hat{\Delta}_{\mathrm{dev}}(A\mid\mathcal{P}_k)\ge 0.
\]

After accepting \(A\), AnchorOpt sets \(\mathcal{P}_{k+1}=\mathcal{P}_k\oplus A\), regenerates trajectories under the updated portfolio, and re-mines residual failures — limiting each round to evaluating single-controller additions to the current portfolio.

### Optimization procedure

Starting from the native harness, AnchorOpt executes the agent, examines residual failures, localizes consequential boundaries, and proposes candidate anchors. It evaluates each candidate against the current portfolio and, upon acceptance, regenerates trajectories and re-mines residual failures. When no candidate is accepted, it can expand the checkable signals within the remaining budget. Full pseudocode is in Appendix A.4 (Algorithm 1).

## 3.3 Autonomous Learning Architecture and Deployment

AnchorOpt separates a reusable optimization core from an environment-specific runtime adapter. The core orchestrates failure attribution, signal–policy search, counterfactual evaluation, and sequential portfolio construction. The adapter exposes the host agent's runtime boundaries, observable information, feasible actions, and executable intervention semantics. This separation allows the same optimization procedure to operate in different agent environments while constraining proposals to feasible local controllers: "The adapter defines available capabilities, whereas AnchorOpt learns their conditional use" (implementation and integration details appear in Appendix A.2).

### Structured failure attribution and proposal

An optimization model supports autonomous learning in two roles. As a failure attributor, it analyzes residual trajectories and identifies consequential runtime decisions, including earlier decisions implicated in downstream failures. As a controller proposer, it constructs candidate anchors \(A=(\ell,\phi,\mu)\) subject to the feasibility constraints at the localized runtime boundaries. The same model may perform both roles.

Unlike open-ended harness-edit proposals, each candidate must specify where control is exercised, which locally observable conditions determine its activation, and what executable intervention follows. The optimization model proposes these conditional controllers, but the runtime evaluates their conditions and enforces their control flow; downstream value is established through empirical evaluation, not the optimization model's assessment.

### Host model and deployment

The host model is the fixed language model whose agent behavior is being optimized; it may be identical to or different from the optimization model. After learning, the deployed system consists of the host model, runtime adapter, and accepted controller portfolio. The optimization core and optimization model are not required during ordinary inference unless explicitly invoked by a deployed controller.

## 4 Experiments

The experiments first evaluate end-to-end task performance on BFCL Agent Memory (Patil et al., 2025) and AppWorld (Trivedi et al., 2024), using BFCL as a running example to examine learned controllers and their relationship to global prompt and harness optimization. They also test zero-shot transfer of learned BFCL controllers across host models, repeated-execution reliability on \(\tau\)-bench (Yao et al., 2024), constraint compliance and intervention cost on CCTU (Ye et al., 2026b), and autonomous versus human-guided controller discovery.

### Experimental setup

The comparison methods are the native harness \(H_0\), GEPA (Agrawal et al., 2025) (global prompt optimization), Self-Harness (Zhang et al., 2026) (open-ended harness edits), and AnchorOpt (structured local controllers). Models studied: MiniMax M2.5 (Chen et al., 2026), Qwen3.6-35B-A3B (Qwen Team, 2026), Gemma 4 12B (Gemma, 2026), and Granite 4.1-8B and 4.1-30B (IBM Research, 2026a) and 4.2-8B and 4.2-30B (IBM Research, 2026b). The host model executes the agent while the optimization model diagnoses failures and proposes modifications; unless otherwise specified the same model serves both roles, and "Opus → Granite 4.1-8B" denotes Claude Opus 5 (Anthropic, 2026) as optimization model and Granite as host.

## 4.1 End-to-End Task Performance on BFCL and AppWorld

Tables 2 and 3 compare AnchorOpt with \(H_0\), GEPA, and Self-Harness on BFCL Agent Memory and AppWorld, reporting task success and percentage-point changes relative to each method's own native reference, emphasizing frozen test evaluation. The table rows themselves are not present in this chunk text — only the headers below appear:

| Model | Split | \(H_0\) | GEPA | Self-Harness | AnchorOpt |
|---|---|---|---|---|---|
| | | | | | |

Table 2 is "BFCL v4 Agent Memory strict task success (%)" — means over five matched runs for Gemma TEST \(H_0\) and AnchorOpt (Table 12) and single-run scores for all other configurations (full provenance in Appendix B.1). Table 3 is "AppWorld task-goal completion (TGC, %)" (further details in Appendix D.1). "\(H_0\) retained" means no candidate modification was deployed, while "\(H_0\) returned" means GEPA selected its original prompt unchanged. Experimental configurations and per-arm provenance are detailed in Appendix B.

### Optimization cost and deployment overhead

AnchorOpt, GEPA, and Self-Harness are compared by total student and optimizer tokens. Full-run costs partly reflect repeated candidate evaluations on Gemma and MiniMax, whose generations are more variable than Granite's greedy outputs. At matched optimization-token budgets, AnchorOpt achieves higher TRAIN+DEV success in five of six comparisons; Self-Harness scores higher in its Granite 4.2-30B comparison. TEST scores evaluate the final frozen harnesses at their full-run costs.

For deployment, evaluating activation conditions introduces negligible overhead (approximately 4 μs per decision), while additional model calls primarily arise when interventions trigger retrieval or verification. Across the three BFCL hosts studied, end-to-end input-token consumption increases by 18–43% relative to the native harness, accounting for both processing prior conversations into memory and answering subsequent queries. These results characterize the trade-off between improved task success and additional inference expenditure (detailed comparisons and cost accounting in Appendix B.4).

### Comparison with Self-Harness: Why structured runtime optimization matters

Self-Harness is described as the closest conceptual comparison: both methods optimize the execution harness around a fixed language model. However, Self-Harness searches open-ended source-level modifications, whereas AnchorOpt restricts search to boundary-conditioned controllers with explicitly observable signals and feasible actions. (The chunk ends at this point, mid-section.)

**Covers:** Opening boundary discussion preceding §3.2; §3.2 Decomposing Harness Search (boundary-conditioned search and backward localization, alternating signal and policy search, sequential portfolio optimization and counterfactual evaluation, optimization procedure); §3.3 Autonomous Learning Architecture and Deployment; §4 Experiments (introduction and experimental setup); §4.1 End-to-End Task Performance on BFCL and AppWorld through the opening of the comparison with Self-Harness.
