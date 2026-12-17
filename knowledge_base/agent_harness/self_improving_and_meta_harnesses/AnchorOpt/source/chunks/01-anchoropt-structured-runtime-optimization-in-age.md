# AnchorOpt: Structured Runtime Optimization in Agent Harnesses

## AnchorOpt: Structured Runtime Optimization in Agent Harnesses

Wei Sun [1] Tenzin Gyaltsen [2] Ruofeng Liu [2] Linh Tran [1]

1IBM Research 2MIT

Abstract

Agent harnesses govern consequential runtime decisions around language models, including tool invocation, persistent-state modification, and error recovery. Optimizing these decisions jointly is challenging: intervention placement determines what can be observed and executed, signals and policies
must be designed together, and local modifications interact through downstream trajectories. We
introduce AnchorOpt, a structured runtime optimization framework that decomposes this coupled
runtime-control problem into tractable local decisions within a fixed agent loop. First, backward
localization identifies consequential decisions from residual failures, while runtime boundaries constrain observable signals and feasible interventions. Second, the optimizer searches for local policies
under available signals and expands the signal representation when search stalls. Third, accepted
controllers are installed sequentially, with residuals re-mined and candidates evaluated against the
evolving incumbent by their downstream task value. The resulting controllers have explicit runtime
activation and execution semantics. Experiments on BFCL Agent Memory and AppWorld demonstrate improvements across multiple host models and environments. We further show that local
runtime optimization can complement global prompt optimization, yielding additional gains when
composed with GEPA. Finally, we evaluate optimization and deployment costs, cross-host transfer,
repeated-execution reliability, and constraint-mitigation trade-offs.

1 Introduction

LLM agents repeatedly make consequential runtime decisions: whether to invoke tools, modify persistent state, retrieve information, recover from errors, or terminate. These decisions are interdependent:
an inappropriate memory write may cause a retrieval failure several steps later, while a locally sensible
recovery action may degrade subsequent performance. Improving agent performance and reliability
therefore requires optimizing not only the language model, but also the execution system governing
its interactions with tools, state, and the environment.

Recent approaches have demonstrated the value of optimizing prompts and compound LM programs (Khattab et al., 2024; Agrawal et al., 2025), workflows (Zhang et al., 2025a), and increasingly
the agent harness itself (Lee et al., 2026; Zhang et al., 2026; Lin et al., 2026). Yet harness optimization
presents a challenging sequential decision problem. Agent execution may involve stochastic generation, large action spaces, and long horizons, with earlier actions changing the states and decisions encountered later. Failures may become observable only long after the decisions responsible for them.
Moreover, the information available and corrective actions feasible at any point depend on when intervention occurs: a proposed tool call can be modified before execution, whereas its realized result is
observable only afterward. Optimizing a harness thus requires jointly determining _where_ to intervene,
_what_ to observe, _how_ to act, and which interventions to deploy together. The resulting search over interacting runtime policies and their possible continuations can become computationally prohibitive.

We introduce AnchorOpt, a framework that makes harness optimization more tractable by representing runtime control as constrained local decision problems. As illustrated in Figure 1, each decision boundary restricts both observable information and feasible interventions, eliminating invalid

1

AnchorOpt: Structured Runtime Optimization 2

Figure 1. Baseline agent execution (left) and AnchorOpt runtime control (right). Each runtime boundary constrains the
observable signals and feasible interventions of its local controller. The operator choice shown separately in the figure
is part of the executable policy 𝜇 in Eq. (1).

signal–action combinations before evaluation. The resulting controllers implement executable conditional control flow rather than merely modifying the host model’s instructions: the runtime evaluates
locally observable conditions, dispatches the prescribed intervention when applicable, and otherwise
preserves native execution.

We focus on runtime harness optimization rather than open-ended harness architecture design.
AnchorOpt retains the underlying agent loop and its components, and optimizes conditional interventions at exposed runtime decision boundaries. Within this constrained space, AnchorOpt improves
tractability in two additional ways. First, it alternates between searching for local intervention policies
under a fixed signal representation and expanding that representation only when no further improvement can be found. Second, it constructs the controller portfolio sequentially rather than optimizing all
interacting controllers jointly. Each accepted controller updates the incumbent harness, after which
residual failures are re-mined to guide subsequent search. Together, these design choices replace a
large, coupled harness-design problem with a sequence of smaller, empirically evaluated optimization
problems, while retaining end-to-end task performance as the criterion for accepting interventions.

A central component is backward localization: the point where a failure becomes visible need not
be the most effective place to intervene. AnchorOpt traces residual failures to earlier consequential
decisions and searches for locally observable conditions under which feasible interventions improve
downstream outcomes. In this way, the framework provides structured, decision-local control without requiring an explicit model of the agent’s transition dynamics or exhaustive search over possible
harnesses. Our contributions are:

 - **A structured formulation of runtime harness optimization.** We represent harness adaptation as
optimization over boundary-conditioned local decision spaces, in which observability and feasible
actions are jointly constrained by runtime location. This formulation prunes infeasible interventions and decomposes a coupled runtime-control problem into a collection of mechanically valid
local search spaces.

 - **A** **decomposed** **optimization** **algorithm.** We combine backward failure localization, alternating
signal–policy search, and sequential portfolio construction against a moving incumbent. This
avoids unrestricted joint search over signal representations, local policies, and interacting controllers, while retaining empirical downstream value as the criterion for accepting improvements.

 - **An** **empirical** **investigation** **of** **effectiveness,** **structure,** **and** **portability.** Across tool-use and

![](../images/source-p2-1.png)

AnchorOpt: Structured Runtime Optimization 3

memory-intensive agent benchmarks, we study controller effectiveness, intervention placement,
and optimization and deployment costs. We further examine frozen composition with global
prompt optimization, zero-shot transfer across compatible BFCL hosts, reliability, and constraint
mitigation.

2 Related Work

Optimization around fixed language models. TextGrad (Yuksekgonul et al., 2024), DSPy (Khattab
et al., 2024), and GEPA (Agrawal et al., 2025) optimize instructions or compound LM programs, while
ACE (Zhang et al., 2025b) adapts evolving contexts. Automated agent design further searches over
workflows and agent architectures, including AFlow (Zhang et al., 2025a) and ADAS (Hu et al., 2025),
alongside related approaches (Ye et al., 2026a; Shang et al., 2025; Yuan et al., 2025). Recent work
extends optimization to the execution harness itself. Self-Harness (Zhang et al., 2026) mines failures,
proposes harness modifications, and regression-tests changes. Other approaches search executable
harness programs or guide harness evolution through failure attribution, persistent refinement, retrospective trajectories, and structured patching (Lee et al., 2026; Lin et al., 2026; Karten et al., 2026;
Pan et al., 2026; Park et al., 2026). AnchorOpt complements these approaches by structuring the
runtime-control search space around boundary-conditioned observation and action sets, alternating
signal–policy search, and sequential controller selection.

Runtime control and failure localization. Reflexion (Shinn et al., 2023) uses failure feedback to guide
subsequent attempts. Related work introduces runtime enforcement and conditional guardrails
(Wang et al., 2025; Chen & Cong, 2025), while execution-level evaluation and trace analysis investigate
agent risks, failure taxonomies, intermediate-step assessment, and error localization (Ruan et al.,
2024; Cemri et al., 2025; Deshpande et al., 2025; Zhuge et al., 2024). AnchorOpt distinguishes failure
diagnosis from intervention optimization: the observed failure need not identify the most effective
decision boundary for correction, and a mechanically valid repair need not improve downstream task
performance.

Sequential optimization and credit assignment. Backward localization relates to hindsight and counterfactual credit assignment (Foerster et al., 2018; Harutyunyan et al., 2019; Mesnard et al., 2021)
and trajectory-level agent learning (Luo et al., 2025). Recent work also advocates Bayesian decisionmaking at the agent orchestration layer (Papamarkou et al., 2026). Building on a decision-centric perspective (Tsiourvas et al., 2025; Sun, 2026), AnchorOpt optimizes feasible runtime controllers around
a fixed model through empirical downstream evaluation, without requiring an explicit environment
model.

3 Structured Runtime Optimization

3.1 From Global Harness Optimization to Local Decisions

Given a native harness with a fixed host model, optimization tasks and evaluation criteria, a runtime
adapter, an optimization model, and a search budget, AnchorOpt returns an ordered portfolio of
learned runtime rules, which we refer to as _anchors_ . The adapter exposes where the agent can be
observed and intervened upon, and what actions are executable there; the learned anchors specify
when and how to intervene.

Let 𝐻0 denote the native harness. A portfolio 𝒫= (𝐴1, …, 𝐴𝐾) is an ordered collection of anchors
installed into it; 𝐻0 ⊕𝒫 denotes the resulting execution system. The objective is to improve downstream task reward subject to applicable safety and resource constraints. Our experiments primarily
use task success; latency, execution cost, and intervention frequency can also enter the objective.

AnchorOpt: Structured Runtime Optimization 4

Boundary Available information Possible control semantics

Pre-generation Current context and persistent state; no
proposed call yet

Pre-generation Current context and persistent state; no Change/augment context or request a
proposed call yet new generation; cannot inspect a future

proposed call
Post-generation / pre- Proposed response or tool call and its ar- Pass through, request reconsideration,
execution guments, plus current state suppress or replace a pending call when

Post-generation / pre- Proposed response or tool call and its ar- Pass through, request reconsideration,
execution guments, plus current state suppress or replace a pending call when

executable
Post-execution Realized tool result/error and updated Route recovery or transform the obserstate vation/state for future decisions; can

Proposed response or tool call and its arguments, plus current state

Route recovery or transform the observation/state for future decisions; cannot undo completed execution merely by
suppressing it

Table 1. Runtime boundaries constrain observable information and feasible interventions.
