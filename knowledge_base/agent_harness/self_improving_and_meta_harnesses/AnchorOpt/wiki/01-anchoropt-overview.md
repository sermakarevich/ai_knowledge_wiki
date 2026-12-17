> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# AnchorOpt: Structured Runtime Optimization in Agent Harnesses

**In one sentence:** AnchorOpt makes harness optimization tractable by decomposing the coupled problem of where to intervene, what to observe, and how to act into a sequence of boundary-conditioned local decisions within a fixed agent loop, each accepted only if it improves downstream task value against the evolving incumbent harness.

## Key points

- Agent harnesses govern consequential runtime decisions around language models — tool invocation, persistent-state modification, and error recovery — and optimizing these decisions jointly is challenging because "intervention placement determines what can be observed and executed, signals and policies must be designed together, and local modifications interact through downstream trajectories."
- Runtime boundaries prune the search space before evaluation: each decision boundary restricts both observable information and feasible interventions, eliminating invalid signal–action combinations, so a proposed tool call can be modified before execution while its realized result is observable only afterward.
- AnchorOpt's controllers implement executable conditional control flow rather than merely modifying the host model's instructions: "the runtime evaluates locally observable conditions, dispatches the prescribed intervention when applicable, and otherwise preserves native execution."
- The framework retains the underlying agent loop and its components and optimizes conditional interventions only at exposed runtime decision boundaries, rather than performing open-ended harness architecture design.
- Backward localization traces residual failures to earlier consequential decisions, because "the point where a failure becomes visible need not be the most effective place to intervene."
- Search alternates between finding local intervention policies under a fixed signal representation and expanding that representation only when no further improvement can be found, and controllers are constructed sequentially against a moving incumbent rather than optimized jointly.
- Experiments on BFCL Agent Memory and AppWorld reportedly demonstrate improvements across multiple host models and environments, and local runtime optimization can complement global prompt optimization, yielding additional gains when composed with GEPA; the chunk also frames evaluations of optimization and deployment costs, cross-host transfer, repeated-execution reliability, and constraint-mitigation trade-offs.

---

## Abstract: the coupled runtime-control problem

Wei Sun (IBM Research), Tenzin Gyaltsen, Ruofeng Liu (MIT), and Linh Tran (IBM Research) introduce AnchorOpt, "a structured runtime optimization framework that decomposes this coupled runtime-control problem into tractable local decisions within a fixed agent loop."

The three-step mechanism stated in the abstract is:

1. **Backward localization** identifies consequential decisions from residual failures, while runtime boundaries constrain observable signals and feasible interventions.
2. **Alternating search**: the optimizer searches for local policies under available signals and expands the signal representation when search stalls.
3. **Sequential installation**: accepted controllers are installed sequentially, residuals are re-mined, and candidates are evaluated against the evolving incumbent by their downstream task value.

The resulting controllers have explicit runtime activation and execution semantics. The abstract further claims improvements on BFCL Agent Memory and AppWorld across multiple host models and environments, additional gains when composed with GEPA, and evaluation of optimization and deployment costs, cross-host transfer, repeated-execution reliability, and constraint-mitigation trade-offs. No numerical results are given in this chunk.

## 1 Introduction: why runtime decisions are interdependent

LLM agents repeatedly make consequential runtime decisions: whether to invoke tools, modify persistent state, retrieve information, recover from errors, or terminate. These decisions are interdependent:

> "an inappropriate memory write may cause a retrieval failure several steps later, while a locally sensible recovery action may degrade subsequent performance."

Hence, "Improving agent performance and reliability therefore requires optimizing not only the language model, but also the execution system governing its interactions with tools, state, and the environment."

Prior work has optimized prompts and compound LM programs, workflows, and increasingly the agent harness itself. Harness optimization remains a hard sequential decision problem because execution may involve stochastic generation, large action spaces, and long horizons; earlier actions change the states and decisions encountered later; and failures may become observable only long after the decisions responsible for them. Optimizing a harness thus requires jointly determining where to intervene, what to observe, how to act, and which interventions to deploy together, and the resulting search can become computationally prohibitive.

![Figure 1. Baseline agent execution (left) and AnchorOpt runtime control (right). Each runtime boundary constrains the observable signals and feasible interventions of its local controller.](images/source-p2-1.png)

AnchorOpt instead represents runtime control as constrained local decision problems. Each decision boundary restricts observable information and feasible interventions before evaluation. The controllers implement executable conditional control flow: the runtime evaluates locally observable conditions, dispatches the prescribed intervention when applicable, and otherwise preserves native execution.

Two additional tractability choices shape the framework:

- **Alternation:** search for local intervention policies under a fixed signal representation, expanding that representation only when no further improvement can be found.
- **Sequential portfolio construction:** "Each accepted controller updates the incumbent harness, after which residual failures are re-mined to guide subsequent search."

Together these choices replace a large coupled harness-design problem with a sequence of smaller, empirically evaluated optimization problems, while retaining end-to-end task performance as the criterion for accepting interventions. Backward localization searches for locally observable conditions under which feasible interventions improve downstream outcomes, without requiring an explicit model of the agent's transition dynamics or exhaustive search over possible harnesses.

### Contributions

- **A structured formulation of runtime harness optimization.** Harness adaptation is represented as optimization over boundary-conditioned local decision spaces, in which observability and feasible actions are jointly constrained by runtime location. This prunes infeasible interventions and decomposes a coupled runtime-control problem into mechanically valid local search spaces.
- **A decomposed optimization algorithm.** Backward failure localization, alternating signal–policy search, and sequential portfolio construction against a moving incumbent are combined, avoiding unrestricted joint search over signal representations, local policies, and interacting controllers while retaining empirical downstream value as the acceptance criterion.
- **An empirical investigation of effectiveness, structure, and portability.** Across tool-use and memory-intensive agent benchmarks, the paper studies controller effectiveness, intervention placement, and optimization and deployment costs, plus frozen composition with global prompt optimization, zero-shot transfer across compatible BFCL hosts, reliability, and constraint mitigation.

## 2 Related Work

### Optimization around fixed language models

TextGrad, DSPy, and GEPA optimize instructions or compound LM programs, while ACE adapts evolving contexts. Automated agent design searches over workflows and agent architectures, including AFlow and ADAS. Recent work extends optimization to the execution harness itself: Self-Harness mines failures, proposes harness modifications, and regression-tests changes, while other approaches search executable harness programs or guide harness evolution through failure attribution, persistent refinement, retrospective trajectories, and structured patching. AnchorOpt complements these approaches "by structuring the runtime-control search space around boundary-conditioned observation and action sets, alternating signal–policy search, and sequential controller selection."

### Runtime control and failure localization

Reflexion uses failure feedback to guide subsequent attempts; related work introduces runtime enforcement and conditional guardrails, while execution-level evaluation and trace analysis investigate agent risks, failure taxonomies, intermediate-step assessment, and error localization. AnchorOpt distinguishes failure diagnosis from intervention optimization: the observed failure need not identify the most effective decision boundary for correction, and a mechanically valid repair need not improve downstream task performance.

### Sequential optimization and credit assignment

Backward localization relates to hindsight and counterfactual credit assignment and trajectory-level agent learning, and recent work also advocates Bayesian decision-making at the agent orchestration layer. Building on a decision-centric perspective, AnchorOpt optimizes feasible runtime controllers around a fixed model through empirical downstream evaluation, without requiring an explicit environment model.

## 3 Structured Runtime Optimization

### 3.1 From global harness optimization to local decisions

Given a native harness with a fixed host model, optimization tasks and evaluation criteria, a runtime adapter, an optimization model, and a search budget, AnchorOpt returns an ordered portfolio of learned runtime rules called **anchors**. The adapter exposes where the agent can be observed and intervened upon and what actions are executable there; the learned anchors specify when and how to intervene.

Formally, let $H_0$ denote the native harness. A portfolio $\mathcal{P} = (A_1, \dots, A_K)$ is an ordered collection of anchors installed into it, and $H_0 \oplus \mathcal{P}$ denotes the resulting execution system. The objective is to improve downstream task reward subject to applicable safety and resource constraints. The experiments primarily use task success; latency, execution cost, and intervention frequency can also enter the objective.

Table 1 makes the boundary constraint concrete: what can be observed and what can be done depend on where in the loop the boundary sits.

**Table 1. Runtime boundaries constrain observable information and feasible interventions.**

| Boundary | Available information | Possible control semantics |
|---|---|---|
| Pre-generation | Current context and persistent state; no proposed call yet | Change/augment context or request a new generation; cannot inspect a future proposed call |
| Post-generation / pre-execution | Proposed response or tool call and its arguments, plus current state | Pass through, request reconsideration, suppress or replace a pending call when executable |
| Post-execution | Realized tool result/error and updated state | Route recovery or transform the observation/state for future decisions; cannot undo completed execution merely by suppressing it |

**Covers:** Abstract; §1 Introduction (including contributions); §2 Related Work; §3–§3.1 Structured Runtime Optimization through Table 1
