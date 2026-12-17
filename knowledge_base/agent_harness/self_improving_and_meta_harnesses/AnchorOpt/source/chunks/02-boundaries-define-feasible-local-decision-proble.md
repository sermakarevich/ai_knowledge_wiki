# Boundaries define feasible local decision problems.

Boundaries define feasible local decision problems. At each exposed runtime boundary, an anchor can
use only information available at that point and actions executable in the current state. Thus, selecting
a boundary jointly restricts what an anchor can observe and what it can still change. Table 1 illustrates
three generic boundaries; their formal observation and action spaces are defined in Appendix A.1.

Boundary-conditioned anchors. An anchor is a local controller

𝐴= (ℓ, 𝜙, 𝜇), 𝑧= 𝜙(𝑜), 𝑢= 𝜇(𝑧), (1)

where ℓ specifies the runtime boundary, 𝜙 extracts a decision-relevant representation 𝑧 from the local
observation, and 𝜇 maps that representation to a runtime action executable at that boundary. The
representation may include both triggering conditions and typed information needed to parameterize
the intervention.

Typical operator types preserve native execution (NoOp), reprompt the model (Reprompt), suppress a pending call (Suppress), substitute a pending call (Substitute), or transform intermediate information (Transform). These denote executed behavior rather than instructions or telemetry labels.
Their feasibility depends on the boundary and realized local state; we assume NoOp is always feasible.

The constrained controller space. At each boundary, the available signal extractors and executable
actions delimit which anchors can be proposed. This boundary-conditioned representation eliminates
invalid observation–action combinations before empirical evaluation. The formal feasible controller
space is defined in Appendix A.1.

The remaining optimization challenge. Feasibility pruning alone does not solve the runtime-control optimization problem. Even within the constrained space, signal representations and intervention policies are coupled, controllers interact through downstream execution, and their effects must be evaluated over stochastic trajectories. Jointly optimizing these choices and the resulting portfolio remains
computationally challenging. AnchorOpt therefore combines boundary-conditioned search with alternating signal–policy optimization and sequential portfolio improvement, as developed next.

3.2 Decomposing Harness Search

Runtime harness optimization couples intervention placement, signal representation, local policy design, and controller interactions. AnchorOpt makes this search more tractable through three complementary decompositions.

1. Boundary-conditioned search and backward localization. AnchorOpt restricts search to a small operator vocabulary at three types of runtime boundary: pre-generation, post-generation/pre-execution,
and post-execution. Each boundary jointly constrains observable information and executable actions,

AnchorOpt: Structured Runtime Optimization 5

eliminating infeasible signal–action combinations before evaluation. Backward localization further focuses search on consequential decisions implicated by residual failures, rather than every possible intervention point. Together, these restrictions replace open-ended harness modifications with smaller,
mechanically feasible local decision problems. Each candidate specifies executable conditional control, allowing its activation, downstream value, and interactions with the incumbent portfolio to be
evaluated explicitly.

2. Alternating signal and policy search. Even at a fixed boundary, controller design couples the representation 𝜙 with the response policy 𝜇. Searching over all representations and policies jointly can
require evaluating many combinations.

AnchorOpt instead searches feasible policies using the currently available signals. If completed,
budgeted search yields no accepted controller while consequential residuals remain, it holds the portfolio fixed and expands the set of checkable signals. This separates policy improvement from representational expansion, rather than repeatedly restarting an unrestricted joint search.

Changing the boundary and expanding signals are distinct: the former changes the feasible local decision problem, whereas the latter changes what can be represented within it. We use “blockcoordinate-style” to describe this discrete alternating search, not continuous coordinate descent.

3. Sequential portfolio optimization and counterfactual evaluation. Local controllers interact through
trajectories and persistent state, so their effects depend on the installed portfolio. AnchorOpt builds
the portfolio one controller at a time. Backward localization identifies intervention points implicated
in residual failures. Forward evaluation estimates the marginal value of adding candidate 𝐴 to the
incumbent 𝒫𝑘 as

Δ𝑑(𝐴∣𝒫𝑘) =̂ 𝐽𝑑(𝒫𝑘 ⊕𝐴) −̂ 𝐽𝑑(𝒫𝑘), 𝑑∈{train, dev}, (2)

where 𝐽𝑑 estimates 𝐽 on split 𝑑. In our experiments, for models which exhibit high run-to-run variability, we average five evaluations per candidate to obtain more stable estimates of candidate performance. Promotion of a candidate requires passing the validity checks (Appendix A.3) and satisfying

Δtrain(𝐴∣𝒫𝑘) > 0,̂ Δdev(𝐴∣𝒫𝑘) ≥0.

After accepting 𝐴, AnchorOpt sets 𝒫𝑘+1 = 𝒫𝑘 ⊕𝐴, regenerates trajectories under the updated portfolio,
and re-mines residual failures. This makes runtime harness optimization more tractable by limiting
each round to evaluating single-controller additions to the current portfolio.

Optimization procedure. Starting from the native harness, AnchorOpt executes the agent, examines
residual failures, localizes consequential boundaries, and proposes candidate anchors. It evaluates
each candidate against the current portfolio and, upon acceptance, regenerates trajectories and remines residual failures. When no candidate is accepted, it can expand the checkable signals within
the remaining budget. Full pseudocode is in Appendix A.4 (Algorithm 1).

3.3 Autonomous Learning Architecture and Deployment

AnchorOpt separates a reusable optimization core from an environment-specific runtime adapter.
The core orchestrates failure attribution, signal–policy search, counterfactual evaluation, and sequential portfolio construction. The adapter exposes the host agent’s runtime boundaries, observable
information, feasible actions, and executable intervention semantics. This separation allows the same
optimization procedure to operate within different agent environments while constraining proposals
to feasible local controllers. The adapter defines available capabilities, whereas AnchorOpt learns
their conditional use; implementation and integration details appear in Appendix A.2.

Structured failure attribution and proposal. An optimization model supports autonomous learning in
two roles. As a failure attributor, it analyzes residual trajectories and identifies consequential runtime
decisions, including earlier decisions implicated in downstream failures. As a controller proposer, it

AnchorOpt: Structured Runtime Optimization 6

constructs candidate anchors 𝐴= (ℓ, 𝜙, 𝜇) subject to the feasibility constraints at the localized runtime
boundaries. The same model may perform both roles.

Unlike open-ended harness-edit proposals, each candidate must specify where control is exercised,
which locally observable conditions determine its activation, and what executable intervention follows.
The optimization model proposes these conditional controllers, but the runtime evaluates their conditions and enforces their control flow. Their downstream value is established through empirical evaluation, not the optimization model’s assessment.

Host model and deployment. The host model is the fixed language model whose agent behavior is
being optimized; it may be identical to or different from the optimization model. After learning, the
deployed system consists of the host model, runtime adapter, and accepted controller portfolio. The
optimization core and optimization model are not required during ordinary inference unless explicitly
invoked by a deployed controller.

4 Experiments

We first evaluate end-to-end task performance on BFCL Agent Memory (Patil et al., 2025) and AppWorld
(Trivedi et al., 2024), using BFCL as a running example to examine learned controllers and their relationship to global prompt and harness optimization. We also test zero-shot transfer of learned BFCL
controllers across host models. We then investigate repeated-execution reliability on 𝜏-bench (Yao
et al., 2024), constraint compliance and intervention cost on CCTU (Ye et al., 2026b), and autonomous
versus human-guided controller discovery.

Experimental setup. We compare the native harness 𝐻0, GEPA (Agrawal et al., 2025) (global prompt optimization), Self-Harness (Zhang et al., 2026) (open-ended harness edits), and AnchorOpt (structured
local controllers).

We study MiniMax M2.5 (Chen et al., 2026), Qwen3.6-35B-A3B (Qwen Team, 2026), Gemma 4 12B
(Gemma, 2026), and Granite 4.1-8B and 4.1-30B (IBM Research, 2026a) and 4.2-8B and 4.2-30B (IBM
Research, 2026b). The host model executes the agent, while the optimization model diagnoses failures
and proposes modifications. Unless otherwise specified, the same model serves both roles; “Opus →
Granite 4.1-8B” denotes Claude Opus 5 (Anthropic, 2026) as the optimization model and Granite as the
host.

4.1 End-to-End Task Performance on BFCL and AppWorld

Tables 2 and 3 compare AnchorOpt with the native harness 𝐻0, GEPA, and Self-Harness on BFCL
Agent Memory and AppWorld. We report task success and percentage-point changes relative to each
method’s own native reference, emphasizing frozen test evaluation. “𝐻0 retained” means that no candidate modification was deployed, while “𝐻0 returned” means that GEPA selected its original prompt
unchanged. Experimental configurations and per-arm provenance are detailed in Appendix B.

Optimization cost and deployment overhead. We compare AnchorOpt, GEPA, and Self-Harness by
total student and optimizer tokens. Full-run costs partly reflect repeated candidate evaluations
on Gemma and MiniMax, whose generations are more variable than Granite’s greedy outputs. At
matched optimization-token budgets, AnchorOpt achieves higher TRAIN+DEV success in five of six
comparisons. Self-Harness scores higher in its Granite 4.2-30B comparison. TEST scores evaluate
the final frozen harnesses at their full-run costs.

We also measure the inference cost of deploying learned controllers. Evaluating their activation
conditions introduces negligible overhead (approximately 4 𝜇s per decision), while additional model
calls primarily arise when interventions trigger retrieval or verification. Across the three BFCL hosts
studied, end-to-end input-token consumption increases by 18–43% relative to the native harness, accounting for both processing prior conversations into memory and answering subsequent queries.

AnchorOpt: Structured Runtime Optimization 7

**Model** **Split** 𝐻0 **GEPA** **Self-Harness** **AnchorOpt**

Table 2. BFCL v4 Agent Memory strict task success (%). We report means over five matched runs for Gemma TEST 𝐻0
and AnchorOpt (Table 12) and single-run scores for all other configurations. Full provenance is in Appendix B.1.

**Model** **Split** 𝐻0 **GEPA** **Self-Harness** **AnchorOpt**

Table 3. AppWorld task-goal completion (TGC, %). Further details appear in Appendix D.1.

These results characterize the trade-off between improved task success and additional inference expenditure. Detailed comparisons and cost accounting appear in Appendix B.4.

Comparison with Self-Harness: Why structured runtime optimization matters. Self-Harness is our closest conceptual comparison: both methods optimize the execution harness around a fixed language
model. However, Self-Harness searches open-ended source-level modifications, whereas AnchorOpt
restricts search to boundary-conditioned controllers with explicitly observable signals and feasible
actions.
