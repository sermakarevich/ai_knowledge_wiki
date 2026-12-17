# AnchorOpt: Structured Runtime Optimization in Agent Harnesses
Source: https://arxiv.org/pdf/2612.25069
Kind: pdf
Fetched: 2026-12-17T09:15:41.767017+00:00
Tool: pdfparse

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

The results illustrate the value of this structured search space. Across six BFCL hosts, Self-Harness
produces successful harness modifications on only two, retaining the native harness on the other four.
On BFCL with MiniMax, Self-Harness retains the native harness, while AnchorOpt improves strict test
success by 4.0 percentage points. On AppWorld with Granite 4.1-30B, Self-Harness again retains 𝐻0,
while a learned AnchorOpt controller improves test TGC by 3.3 points.

By restricting proposals to consequential runtime boundaries and executable local actions, AnchorOpt avoids searching over arbitrary source edits and can evaluate controller activation and downstream value against the current incumbent. The AppWorld controllers illustrate this mechanism:
both act after generation but before tool execution, addressing proposed actions that could otherwise
produce incomplete data or target nonexistent APIs. The detailed intervention comparisons appear in
Appendix D.1.



![](../images/source-p7-1.png)

![](../images/source-p7-2.png)

AnchorOpt: Structured Runtime Optimization 8


Host Split 𝐻0 GEPA AnchorOpt Combined


Granite 4.2-30B TRAIN+DEV (303) 108 145 148 **150**
TEST (84) 21 30 29 **36**


Gemma 4 12B TRAIN+DEV (303) 77 109 137 133
TEST (84) 11 25 27 **38**


Table 4. Complementarity study of GEPA and AnchorOpt on BFCL. The combined configuration pairs the
GEPA-optimized prompt with the frozen AnchorOpt controller portfolio.


Comparison with GEPA: Why local control matters. GEPA provides a different and complementary optimization surface: it learns a shared prompt that can substantially improve overall agent behavior.
On Gemma 4 12B, the five-block AnchorOpt TEST mean (30.0%) is close to GEPA’s single-run score
(29.8%). On BFCL with Qwen, GEPA raises test success from 19.1% to 35.7%. However, this aggregate improvement conceals heterogeneous effects across memory backends. Recursive-summary improves from 7/20 to 17/20 and vector memory from 6/40 to 11/40, while key–value memory falls from
3/24 to 2/24. On Qwen’s TRAIN split, opposing backend changes of −13, +10, and +2 cases nearly
cancel in the aggregate.

These results motivate finer-grained control rather than showing that global prompt optimization
is ineffective. GEPA’s learned prompt can itself contain backend-specific instructions, but the shared
prompt is applied across queries and its execution is mediated by the host model. In contrast, an
AnchorOpt controller specifies a runtime boundary and an explicit activation condition, allowing an
intervention to be dispatched only in the local states for which it was designed. Other states follow
native execution unless affected indirectly through subsequent trajectory or state changes. Thus, local
control offers a way to target heterogeneous residual failures without requiring the same intervention
to be applied throughout the agent’s execution.


When do global and local optimization complement each other? GEPA optimizes a globally applied
prompt, whereas AnchorOpt learns conditional runtime controllers. We first combine independently
optimized, frozen GEPA prompts and AnchorOpt portfolios, without further learning or selection (Table 4). On Granite 4.2-30B, composition reaches 36/84 test successes, versus 30/84 for GEPA and 29/84
for AnchorOpt alone. On Gemma 4 12B, the corresponding single-execution scores are 38/84, 25/84,
and 27/84.

Combining AnchorOpt with GEPA does not always produce additive gains. On TRAIN+DEV, the combination improves over GEPA by only five cases on Granite, while on Gemma it performs four cases
worse than AnchorOpt alone. This suggests substantial overlap in the improvements made by the two
methods. On test, the combination is more promising: adding AnchorOpt to GEPA yields six additional
successes on Granite (paired-bootstrap 95% interval [−2, +14]) and 13 on Gemma ([+7, +20]). However,
Granite’s gain is not statistically significant, and Gemma’s result is based on a single stochastic execution.

The overlap can be explained partly by changes in runtime behavior. On Granite’s TRAIN+DEV
queries, GEPA reduces the number of episodes activating pre-execution controllers from 35 to 0 (key–
value), 43 to 4 (vector), and 61 to 15 (recursive-summary), suggesting that GEPA already addresses
some of the same failures. MiniMax experiments show a similar pattern: a vector retrieval controller
adds no benefit to GEPA, while interventions targeting memory capacity and write-side failures provide additional gains.

These findings suggest that AnchorOpt and GEPA are complementary when they address different
remaining failures, but their improvements can overlap. This motivates AnchorOpt’s approach of identifying residual failures and optimizing against the current harness. The composition experiments use
frozen controllers without re-optimization against GEPA (Appendix C.4).

AnchorOpt: Structured Runtime Optimization 9


TRAIN+DEV (303) TEST (84)


Target host 𝐻0 (%) Δ (pp) 𝐻0 (%) Δ (pp)


Granite 4.2-8B 38.9 +12.5 19.0 +4.8
Gemma 4 12B 27.1 +16.7 19.0 +19.0
MiniMax M2.5 41.5 +4.4 29.3 +3.3
Qwen3.6-35B 28.4 +2.6 32.1 +0.0


Table 5. Zero-shot transfer of Granite 4.2-30B’s frozen BFCL portfolio. See Appendix C.5.


Metric 𝐻0 AnchorOpt Gain (pp)


pass [1] 0.188 **0.350** +16.2
pass [4] 0.000 **0.350** +35.0


Table 6. Repeated-execution reliability on 𝜏-bench with Granite 4.1-30B on airline tasks (𝑛= 20). pass [𝑘] measures
success in all 𝑘 executions of the same task.


Zero-shot cross-host portability. To evaluate whether learned controllers generalize across models,
we install Granite 4.2-30B’s frozen 11-controller BFCL portfolio unchanged on four other hosts, without
relearning or target-specific selection (Table 5). For Gemma and MiniMax, we average five matched
TEST blocks to reduce the effect of run-to-run variability. For Granite 4.2-8B and Qwen, native reruns
reproduced the archived per-query outcomes, and the two transfer runs agreed on every query, so we
report one TEST result per configuration. Across the same five Gemma TEST blocks, the transferred
portfolio gains 19.0 percentage points and the Gemma-trained portfolio gains 11.0 (Table 2). Granite
4.2-8B also benefits, with a smaller TEST gain. Results on MiniMax are mixed, and Qwen shows no net
TEST improvement.

These results demonstrate that controllers learned on one host can improve another without additional optimization, but transfer is not universally beneficial. Its effectiveness depends on whether the
target host encounters similar failures and runtime conditions. Thus, portability concerns the reuse
of learned interventions across compatible hosts, rather than guaranteed performance gains across
models. Experimental details can be found in Appendix C.5.


4.2 Repeated-Execution Reliability on 𝜏-bench


End-to-end task success does not reveal whether an agent succeeds consistently across repeated executions. On 𝜏-bench (Yao et al., 2024), we measure pass [𝑘], the fraction of tasks successful in all 𝑘
repeated trials.

Table 6 illustrates the reliability benefit of learned runtime control. On Granite 4.1-30B airline
tasks, AnchorOpt raises single-run success by 16.2 percentage points and four-run reliability by 35.0
points. Seven of twenty tasks succeed in all four trials under AnchorOpt, compared with none under
the native harness. Across nine matched host–domain cells, AnchorOpt improves mean single-run
success by 3.6 percentage points. Full per-cell results and comparisons with GEPA and Self-Harness
appear in Appendix D.2.


4.3 Constraint Mitigation and Intervention Cost on CCTU


Task success alone does not capture whether an agent respects constraints along the way. In consequential workflows, an invalid action may incur costs or irreversible effects even if the agent eventually
completes the task. CCTU (Ye et al., 2026b) provides a setting to examine whether runtime control can
mitigate violations before a proposed response is committed.

We conduct a focused ablation with one state-conditioned controller on Qwen3.6-35B. At the post

AnchorOpt: Structured Runtime Optimization 10


generation/pre-execution boundary, the controller detects a drafted response that exceeds its length
limit and selects an intervention based on the agent’s tool-use state. This local intervention reduces total constraint violations by 11.6% on training episodes and 8.8% on test episodes, including reductions
in some untargeted constraint classes.


Why intervention frequency matters. More frequent intervention does not necessarily produce a better
runtime policy. On the training set, limiting each controller branch to one activation per episode removes 188 response-length violations while introducing 23 redundant identical tool calls. Intervening
on every eligible turn removes 326 violations but introduces 409 redundant calls. Thus, the additional
violation reduction comes with substantially greater execution overhead.

The experiment illustrates an important feature of decision-local optimization: intervention policies must be evaluated by their downstream consequences, not merely by the number of local violations they prevent. Task solve rate and perfect solve rate remain unchanged in this ablation, so the
results demonstrate selective constraint mitigation rather than complete constraint enforcement or
improved end-to-end task success. They motivate extending the optimization objective to account
jointly for task reward, constraint violations, and intervention cost. The full results and controller specification appear in Appendix E.


4.4 Autonomous Discovery and Human Guidance


We investigate whether AnchorOpt can autonomously identify consequential runtime decisions and
construct effective local controllers. Our BFCL study includes a human-guided progression, in which
an author proposes conditions and interventions from residual trajectories, and a blind autonomous
progression, in which the learner receives no prior controller identities, signals, policies, or reported
gains. Both progressions yield improvements, with the human-guided progression achieving a larger
training gain. Their distinct evaluation results are reported in Appendix F.


Different failure mechanisms discovered. Human-guided search identified a broad range of failures,
including capacity limitations, missing or duplicate identifiers, destructive operations, and weak retrieval similarity. Many of these conditions correspond to explicit errors or recognizable execution patterns. The autonomous learner independently discovered a thin-retrieval-content condition, which
arises when a tool call succeeds but returns insufficient evidence for the downstream task. It learned
to invoke an existing cross-container merge selectively, addressing a failure that produces no explicit
tool error.

The autonomous learner also rediscovered an archived no-tool-call controller without being given
its original condition or intervention. These results illustrate partly overlapping but distinct discovery
paths: human-guided search explored a broader collection of failure mechanisms, while autonomous
search independently recovered useful controller structures and identified a condition based on the
quality of a successful operation. The thin-content condition is related to the human-guided weaksimilarity condition, rather than an entirely unprecedented failure category.


Human–AI collaboration and deployment. At the present stage, the two approaches are complementary. An optimization model can repeatedly analyze residual trajectories, propose local controllers,
and evaluate alternatives against the evolving incumbent. Human guidance remains valuable for interpreting unexpected results, identifying missing adapter capabilities, and distinguishing ineffective
interventions from controllers that never executed. Our audits uncovered boundary mismatches, unavailable signals, and unsupported actions that could otherwise appear as unsuccessful policy proposals.

Crucially, this collaboration need not increase the cost of every subsequent agent execution. In
our heterogeneous BFCL setting, Claude Opus supports failure attribution and controller proposal for
Granite 4.1-8B. Once the controllers are learned and installed, the optimization model is no longer
required during ordinary inference: the runtime evaluates their conditions and dispatches interventions around the fixed Granite host. Depending on the application’s execution volume, cost structure,

AnchorOpt: Structured Runtime Optimization 11


and stability of its failure distribution, this separation may make frontier-model-assisted optimization
attractive even when deploying the frontier model for every agent interaction would be impractical.


5 Discussion and Conclusion


AnchorOpt offers a structured approach to agent harness optimization by treating consequential
runtime decisions as the units of optimization and deployment. Boundary-conditioned feasibility,
alternating signal–policy search, and residual-driven sequential portfolio construction decompose
runtime-control optimization into smaller, executable decision problems evaluated by downstream
task performance.

Across agent benchmarks, learned controllers improve task success on several hosts and, in
a repeated-execution study, reliability. At common token budgets, AnchorOpt achieves higher
TRAIN+DEV success in five of six comparisons; frozen composition with GEPA shows further test gains
on two hosts, though neither result establishes uniform superiority. A focused constraint-mitigation
ablation illustrates the need to weigh intervention costs alongside local benefits. Human-guided and
autonomous discovery identify partly distinct failure mechanisms.

AnchorOpt optimizes runtime control within an existing harness rather than redesigning its underlying architecture, such as memory systems, agent orchestration, or the agent loop itself. The structured controller space also limits expressiveness, and sequential optimization may miss beneficial
joint modifications. Empirical acceptance does not guarantee safety or generalization; adaptive selection requires an untouched final evaluation. Some cross-method BFCL results use different native
configurations, and autonomous discovery remains constrained by the adapter’s available signals and
actions.

An important practical consequence is the separation of optimization from deployment: a stronger
model can assist controller discovery offline, while the accepted portfolio runs around a fixed host
without that model at inference time. Beyond initial deployment, agents must evolve as host models,
workflows, and task distributions change. Each controller exposes an interpretable activation condition, intervention boundary, and action, making individual behavioral corrections amenable to inspection, revalidation, or retirement. Our cross-host results demonstrate reuse without relearning in some
settings, while showing that a compatible interface alone does not ensure benefit. Systematic portfolio
maintenance under model and environment drift remains future work.


References


Lakshya A. Agrawal, Shangyin Tan, Dilara Soylu, Noah Ziems, Rishi Khare, Krista Opsahl-Ong, Arnav

Singhvi, Herumb Shandilya, Michael J. Ryan, Meng Jiang, Christopher Potts, Koushik Sen, Alexandros G. Dimakis, Ion Stoica, Dan Klein, Matei Zaharia, and Omar Khattab. GEPA: Reflective prompt
evolution can outperform reinforcement learning. _arXiv preprint arXiv:2507.19457_, 2025.


Anthropic. Introducing claude opus 5. Anthropic, July 2026. URL `[https://www.anthropic.com/](https://www.anthropic.com/news/claude-opus-5)`

`[news/claude-opus-5](https://www.anthropic.com/news/claude-opus-5)` .


Mert Cemri, Melissa Z. Pan, Shuyi Yang, Lakshya A. Agrawal, Bhavya Chopra, Rishabh Tiwari, Kurt

Keutzer, Aditya Parameswaran, Dan Klein, Kannan Ramchandran, Matei Zaharia, Joseph E. Gonzalez, and Ion Stoica. Why do multi-agent LLM systems fail? _arXiv preprint arXiv:2503.13657_, 2025.


Aili Chen, Aonian Li, Baichuan Zhou, Bangwei Gong, Binyang Jiang, Boji Dan, Changhao Zhang,

Changqing Yu, Chao Wang, Cheng Ma, et al. The minimax-m2 series: Mini activations unleashing
max real-world intelligence. _arXiv preprint arXiv:2605.26494_, 2026.


Jizhou Chen and Samuel Lee Cong. Agentguard: Repurposing agentic orchestrator for safety evaluation

of tool orchestration. _arXiv preprint arXiv:2502.09809_, 2025.

AnchorOpt: Structured Runtime Optimization 12


Darshan Deshpande, Varun Gangal, Hersh Mehta, Jitin Krishnan, Anand Kannappan, and Rebecca

Qian. TRAIL: Trace reasoning and agentic issue localization. _arXiv preprint arXiv:2505.08638_, 2025.


Jakob Foerster, Gregory Farquhar, Triantafyllos Afouras, Nantas Nardelli, and Shimon Whiteson.

Counterfactual multi-agent policy gradients. In _AAAI Conference on Artificial Intelligence_, 2018.


Gemma. Gemma 4 technical report, 2026. URL `[https://arxiv.org/abs/2607.02770](https://arxiv.org/abs/2607.02770)` .


Anna Harutyunyan, Will Dabney, Thomas Mesnard, Nicolas Heess, Mohammad G. Azar, Bilal Piot,

Hado van Hasselt, Greg Wayne, Satinder Singh, Doina Precup, and Remi Munos. Hindsight credit
assignment. In _Advances in Neural Information Processing Systems (NeurIPS)_, 2019.


Shengran Hu, Cong Lu, and Jeff Clune. Automated design of agentic systems. In _International Conference_

_on Learning Representations_, volume 2025, pp. 21344–21377, 2025.


IBM Research. Introducing the IBM Granite 4.1 family of models. IBM Research, April 2026a. URL

`[https://research.ibm.com/blog/granite-4-1-ai-foundation-models](https://research.ibm.com/blog/granite-4-1-ai-foundation-models)` .


IBM Research. Granite 4.2 language models. `[https://huggingface.co/blog/ibm-granite/](https://huggingface.co/blog/ibm-granite/granite-4-2)`
`[granite-4-2](https://huggingface.co/blog/ibm-granite/granite-4-2)`, 2026b.


Seth Karten, Alex L. Zhang, Kevin Thomas, Sebastian Müller, Elie Bakouch, Daniel Auras, Mika Sen
ghaas, Fares Obeid, Konstantin Dunas, Johannes Hagemann, and Sami Jaghouar. Prime agent: A
self-improving RLM harness. _arXiv preprint arXiv:2608.23552_, 2026.


Omar Khattab, Arnav Singhvi, Paridhi Maheshwari, Zhiyuan Zhang, Keshav Santhanam, Sri Vard
hamanan, Saiful Haq, Ashutosh Sharma, Thomas T. Joshi, Hanna Moazam, Heather Miller, Matei Zaharia, and Christopher Potts. DSPy: Compiling declarative language model calls into self-improving
pipelines. In _International Conference on Learning Representations (ICLR)_, 2024.


Yoonho Lee, Roshen Nair, Qizheng Zhang, Kangwook Lee, Omar Khattab, and Chelsea Finn. Metaharness: End-to-end optimization of model harnesses. _arXiv preprint arXiv:2603.28052_, 2026.


Jiahang Lin, Shichun Liu, Chengjun Pan, Lizhi Lin, Shihan Dou, Xuanjing Huang, Hang Yan, Zhenhua

Han, Tao Gui, and Yu-Gang Jiang. Agentic harness engineering: Observability-driven automatic
evolution of coding-agent harnesses. _arXiv preprint arXiv:2604.25850_, 2026.


Xufang Luo, Yuge Zhang, Zhiyuan He, Zilong Wang, Siyun Zhao, Dongsheng Li, Luna K Qiu, and

Yuqing Yang. Agent lightning: Train any ai agents with reinforcement learning. _arXiv_ _preprint_
_arXiv:2508.03680_, 2025.


Thomas Mesnard, Théophane Weber, Fabio Viola, Shantanu Thakoor, Alaa Saade, Anna Harutyunyan,

Will Dabney, Tom Stepleton, Nicolas Heess, Arthur Guez, Éric Moulines, Marcus Hutter, Lars Buesing,
and Rémi Munos. Counterfactual credit assignment in model-free reinforcement learning. In _Inter-_
_national Conference on Machine Learning (ICML)_, 2021.


Wenbo Pan, Shujie Liu, Chin-Yew Lin, Jingying Zeng, Xianfeng Tang, Xiangyang Zhou, Yan Lu, and

Xiaohua Jia. Evolving agents in the dark: Retrospective harness optimization via self-preference.
_arXiv preprint arXiv:2606.05922_, 2026.


Theodore Papamarkou, Pierre Alquier, Matthias Bauer, Wray Buntine, Andrew Davison,
Gintare Karolina Dziugaite, Maurizio Filippone, Andrew YK Foong, Vincent Fortuin, Dimitris
Fouskakis, et al. Position: agentic ai orchestration should be bayes-consistent. _arXiv_ _preprint_
_arXiv:2605.00742_, 2026.


Sungho Park, Wonjoong Kim, Rongyuan Tan, Jue Zhang, Wook-Shin Han, Pengfei Gao, Chanyoung

Park, Yongqiang Yao, Rao Fu, Elsie Nallipogu, et al. Autosaddler: Automatic harness optimization
with durable updates from agent execution traces. _arXiv preprint arXiv:2608.23041_, 2026.

AnchorOpt: Structured Runtime Optimization 13


Shishir G. Patil, Huanzhi Mao, Fanjia Yan, Charlie Cheng-Jie Ji, Vishnu Suresh, Ion Stoica, and Joseph E.

Gonzalez. The berkeley function calling leaderboard (BFCL): From tool use to agentic evaluation of
large language models. In _Proceedings of the 42nd International Conference on Machine Learning_, volume
267 of _Proceedings of Machine Learning Research_, pp. 48371–48392. PMLR, 2025.


Qwen Team. Qwen3.6-35B-A3B: Agentic coding power, now open to all, April 2026. URL `[https://](https://qwen.ai/blog?id=qwen3.6-35b-a3b)`

`[qwen.ai/blog?id=qwen3.6-35b-a3b](https://qwen.ai/blog?id=qwen3.6-35b-a3b)` .


Yangjun Ruan, Honghua Dong, Andrew Wang, Silviu Pitis, Yongchao Zhou, Jimmy Ba, Yann Dubois,

Chris J. Maddison, and Tatsunori Hashimoto. Identifying the risks of LM agents with an LM-emulated
sandbox. In _International Conference on Learning Representations (ICLR)_, 2024.


Yu Shang, Yu Li, Keyu Zhao, Likai Ma, Jiahe Liu, Fengli Xu, and Yong Li. Agentsquare: Automatic llm

agent search in modular design space. In _International Conference on Learning Representations_, volume
2025, pp. 3841–3865, 2025.


Noah Shinn, Federico Cassano, Ashwin Gopinath, Karthik Narasimhan, and Shunyu Yao. Reflexion:

Language agents with verbal reinforcement learning. In _Advances in Neural Information Processing Sys-_
_tems (NeurIPS)_, 2023.


Wei Sun. Decision-centric design for LLM systems. _arXiv preprint arXiv:2604.00414_, 2026.


Harsh Trivedi, Tushar Khot, Mareike Hartmann, Ruskin Manku, Vinty Dong, Edward Li, Shashank

Gupta, Ashish Sabharwal, and Niranjan Balasubramanian. Appworld: A controllable world of apps
and people for benchmarking interactive coding agents. In _Proceedings of the 62nd Annual Meeting of_
_the Association for Computational Linguistics (Volume 1: Long Papers)_, pp. 16022–16076, 2024.


Asterios Tsiourvas, Wei Sun, and Georgia Perakis. Causal LLM routing: End-to-end regret minimiza
tion from observational data. In _Advances in Neural Information Processing Systems (NeurIPS)_, 2025.


Haoyu Wang, Christopher M. Poskitt, and Jun Sun. AgentSpec: Customizable runtime enforcement for

safe and reliable LLM agents. _arXiv preprint arXiv:2503.18666_, 2025.


Shunyu Yao, Noah Shinn, Pedram Razavi, and Karthik Narasimhan. 𝜏-bench: A benchmark for tool
agent-user interaction in real-world domains. _arXiv preprint arXiv:2406.12045_, 2024.


Haoran Ye, Xuning He, Vincent Arak, Haonan Dong, and Guojie Song. Meta context engineering via

agentic skill evolution. _arXiv preprint arXiv:2601.21557_, 2026a.


Junjie Ye, Guoqiang Zhang, Wenjie Fu, Tao Gui, Qi Zhang, and Xuanjing Huang. Cctu: A benchmark

for tool use under complex constraints. _arXiv preprint arXiv:2603.15309_, 2026b.


Siyu Yuan, Kaitao Song, Jiangjie Chen, Xu Tan, Dongsheng Li, and Deqing Yang. Evoagent: Towards

automatic multi-agent generation via evolutionary algorithms. In _Proceedings of the 2025 Conference_
_of_ _the_ _Nations_ _of_ _the_ _Americas_ _Chapter_ _of_ _the_ _Association_ _for_ _Computational_ _Linguistics:_ _Human_ _Language_
_Technologies (Volume 1: Long Papers)_, pp. 6192–6217, 2025.


Mert Yuksekgonul, Federico Bianchi, Joseph Boen, Sheng Liu, Zhi Huang, Carlos Guestrin, and James

Zou. TextGrad: Automatic “differentiation” via text. _arXiv preprint arXiv:2406.07496_, 2024.


Hangfan Zhang, Shao Zhang, Kangcong Li, Chen Zhang, Yang Chen, Yiqun Zhang, Lei Bai, and Shuyue

Hu. Self-harness: Harnesses that improve themselves. _arXiv preprint arXiv:2606.09498_, 2026.


Jiayi Zhang, Jinyu Xiang, Zhaoyang Yu, Fengwei Teng, Xiong-Hui Chen, Jiaqi Chen, Mingchen Zhuge,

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

We report each method’s improvement relative to its corresponding native harness (𝐻0). The Granite models and Gemma experiments share the same split of 211 TRAIN, 92 DEV (303 TRAIN+DEV),
and 84 TEST queries. MiniMax and Qwen use different splits, but methods compared on each host are
evaluated on matching queries, ensuring within-host comparability. All gains are measured against
the corresponding recorded 𝐻0. Table 2 reports five matched TEST executions for Gemma 𝐻0 and
AnchorOpt (Table 12) and one execution per configuration for other scores.

The cross-host portability study uses identical query IDs across all four target hosts, including MiniMax and Qwen. Table 5 reports the matched controls for that study. For Gemma TEST, both tables use
the same native-harness mean. TEST queries are never used for controller discovery or selection.


AppWorld. Each evaluation pass contains 90 tasks arranged in 30 scenarios. We report task-goal completion (TGC): the fraction of individual tasks whose goals pass the benchmark’s programmatic checks.
Scenario-goal completion (SGC) requires all tasks in a scenario to succeed and is therefore a different,
less granular estimand. The present results do not establish an SGC improvement; the main table
reports TGC throughout.

For AppWorld, we report each method’s improvement relative to its corresponding native harness
under the recorded evaluation protocol. MiniMax AnchorOpt achieves 60.6% test success against its
55.2% native reference, while GEPA and Self-Harness use a separately pooled 54.4% reference. Granite improves from 26.7% to 30.0% on test tasks. For Qwen, AnchorOpt retains 𝐻0.


Other studies. The 𝜏-bench experiment uses the official airline, retail, and telecom train/test splits
(respectively 30/20, 74/40, and 74/40 tasks), with repeated executions to compute pass [𝑘] . The CCTU
ablation uses Qwen3.6-35B, 140 training and 60 test tasks, each evaluated twice, with a single stateconditioned controller. CCTU violations are counted from validator outputs; task accuracy, solve rate
(SR), and perfect solve rate (PSR) are separate outcomes.

AnchorOpt: Structured Runtime Optimization 18


B.2 What the Baselines Change and How Their Results Are Read


GEPA optimizes a shared instruction/preamble surface, selecting a prompt using its internal validation
criterion. A selected prompt can contain backend-specific instructions, but the preamble is injected
globally and its effect is mediated by host-model behavior. “𝐻0 returned” denotes selection of the original prompt. Self-Harness searches a broader space of source-level harness edits, potentially including
conditional behavior, and uses its own proposal and promotion pathway. “𝐻0 retained” denotes that
no candidate change was deployed; it need not mean that a zero-effect candidate was measured. AnchorOpt proposes explicitly located, executable local controllers and evaluates their marginal value
against its evolving incumbent.

The selection rules also affect how outcomes are read. GEPA deploys the prompt chosen on its
internal validation criterion; a negative change on a subsequent test evaluation is not automatically
screened out. By contrast, Self-Harness and AnchorOpt may retain the incumbent after a candidate
fails their respective promotion checks. Thus, “𝐻0 retained” can mean either that no deployable candidate was found or that an evaluated candidate was rejected; it is not a measured zero treatment effect
or a direct measure of proposal quality. Selection surfaces and promotion criteria differ across the
reported campaigns and are not interchangeable.

Tables 2 and 3 summarize the reported outcomes but should not be interpreted as fully paired,
identically initialized four-way experiments in every row. In particular, Granite BFCL methods have
separately recorded native harness configurations and training surfaces; comparing their absolute test
percentages does not isolate a method-only treatment effect. MiniMax AppWorld native values also differ with the number of pooled baseline passes. We retain the main paper’s results and present methodspecific changes relative to each recorded native reference, rather than importing figures from older,
separate campaigns.


B.3 Evaluation and Measurement Qualifications


The TEST queries are never used for anchor discovery or selection; final portfolios are evaluated only
after freezing. Granite evaluations were reproducible under greedy decoding. For Gemma and MiniMax, controller selection averages five repetitions to mitigate inference variability.

Controllers are promoted on their specified selection surfaces, followed by frozen test evaluation
where available. A development slice used for acceptance is not an independent test, and rejected or
unexecuted candidates do not establish a measured null. On AppWorld and 𝜏-bench, identical configurations can vary across executions even when the model temperature is zero; the number of baseline
and treatment passes therefore matters to the precision of small differences. In interpreting a local
controller, we separate its firing and actual action execution from the whole-task result, and do not
use a trigger-filtered gain in place of test task success.


B.4 Optimization Cost and Deployment Overhead


Full-run optimization cost. We count student-model and optimization-model input and output tokens
spent proposing and evaluating candidates until each final portfolio is frozen. The accounting excludes
initial native-harness evaluation, final test scoring, smoke tests, infrastructure-lost work where separately identifiable, and earlier abandoned attempts. The totals reflect actual completed search procedures, including repeated candidate evaluation where used; tokens are a shared accounting unit, not
an identical hardware-cost measure across hosts. Table 7 reports full-run costs alongside final test
accuracy.


Evaluation repetitions and normalized cost. For models like Gemma and MiniMax, which exhibit
greater run-to-run variability, AnchorOpt evaluates candidates over five repetitions, versus one for
greedily decoded Granite. We retain the baselines’ default repetition settings: two for Self-Harness
and one for GEPA. These differences contribute substantially to Gemma’s full-run costs. As a sensitivity analysis, normalizing repeated evaluations to one repetition while retaining fixed optimization

AnchorOpt: Structured Runtime Optimization 19


Host Method 𝐻0 (%) TEST (%) Opt. tokens


Granite 4.2-8B AnchorOpt 19.0 **28.6** 337.7M
GEPA 19.0 19.0 442.7M
Self-Harness 19.0 19.0 94.1M


Granite 4.2-30B AnchorOpt 25.0 34.5 585.9M
GEPA 25.0 35.7 457.6M
Self-Harness 25.0 **38.1** 237.1M


Gemma 4 12B AnchorOpt 14.3 32.7 778.1M
GEPA 14.3 25.6 257.4M
Self-Harness 14.3 16.7 135.0M


Table 7. BFCL full-run optimization tokens (student plus optimizer) and test success. Gemma scores use the archived
evaluations for this cost study, averaging two TEST executions where available. Self-Harness uses one. The Granite
4.2-30B GEPA token count is estimated from deduplicated server logs and includes inseparable interrupted work.


Host Comparator Budget 𝐻0 AnchorOpt Comparator
(M tokens) (%) (%) (%)


Granite 4.2-8B GEPA 337.7 38.9 **49.8** 38.9
Self-Harness 94.1 38.9 **47.9** 38.9


Granite 4.2-30B GEPA 457.6 35.6 **48.8** 47.9
Self-Harness 237.1 35.6 42.9 **48.2**


Gemma 4 12B GEPA 257.4 25.4 **45.4** 39.1
Self-Harness 135.0 25.4 **45.4** 29.0


Table 8. TRAIN+DEV success at a common within-host optimization-token budget, using archived incumbents.
AnchorOpt uses five candidate-evaluation repetitions on fixed stores, Self-Harness uses two on freshly built stores,
and GEPA uses one during search.


overhead gives approximately 67.5M, 157M, and 257M tokens for Self-Harness, AnchorOpt, and
GEPA, respectively. These are cost-equivalent estimates, not rerun searches with identical selection
outcomes. Across the six BFCL hosts in Table 2 (three original and three additional), Self-Harness
yields deployed improvements on two; the other four retain 𝐻0 or have an ineffective modification.
Lower token expenditure therefore does not necessarily yield effective harness changes.


Comparison at a common optimization budget. For each pair, we take the smaller method’s total
optimization-token budget and identify the other method’s recorded incumbent by that cutoff. The
resulting TRAIN+DEV success rates, expressed as percentages, are shown in Table 8. These are
selection-stage comparisons, not test measurements of the intermediate portfolios; no test score was
used to choose a budget cutoff or incumbent. For Granite 4.2-30B GEPA, the estimated budget is close
to AnchorOpt’s round-8 cost (457.2M tokens); its preceding incumbent scores 48.5%, versus 48.8% at
round 8.


Deployment inference cost. The optimization model is not needed to run the learned controllers.
Their activation checks use local runtime signals, issue no model calls, and take approximately 4 𝜇s
per decision in our microbenchmark. Additional inference comes from subsequent host-model
actions, such as retrieval and verification, when an intervention fires. Table 9 measures model calls
and input tokens per test question.

On Granite 4.2-8B, AnchorOpt scores 9.5 percentage points higher than GEPA and uses about 1.6
more model calls per question. On Gemma, AnchorOpt uses about 1.1 more calls per question than
GEPA in the recorded execution. On Granite 4.2-30B, GEPA achieves slightly higher test success than

AnchorOpt: Structured Runtime Optimization 20


Host Method Success (%) Calls / query Input tok. / query


Granite 4.2-8B 𝐻0 / GEPA 19.0 1.61 5.1k
AnchorOpt **28.6** 3.17 10.8k


Granite 4.2-30B 𝐻0 25.0 3.08 10.4k
GEPA 35.7 3.45 14.6k
Self-Harness **38.1** 3.93 16.7k
AnchorOpt 34.5 5.20 24.7k


Gemma 4 12B 𝐻0 14.3 1.13 3.8k
GEPA 25.6 1.58 6.3k
AnchorOpt 32.7 2.67 10.2k


Table 9. Query-time inference cost on 84 TEST BFCL questions. Gemma success rates average two archived TEST
executions where available. Its cost figures refer to one recorded execution per configuration.


BFCL backend Native GEPA Net cases


Key–value 26/73 13/73 −13
Recursive-summary 41/76 51/76 +10
Vector 17/62 19/62 +2


Table 10. Qwen BFCL training results under the shared GEPA preamble. The near-zero aggregate change conceals
backend-specific gains and losses; this table is not the frozen test comparison.


AnchorOpt (35.7% versus 34.5%) with fewer calls (3.45 versus 5.20). Query-time cost increases more
sharply than the cost of the complete BFCL workflow, which also includes processing earlier conversations into persistent memory. Across these three hosts, including that earlier work yields a measured 18–43% increase in total input tokens for AnchorOpt relative to 𝐻0. On Granite 4.2-30B, SelfHarness has lower query-time cost than AnchorOpt but raises full-workflow input tokens by 135%,
compared with 43% for AnchorOpt, because its instructions recur while earlier conversations are processed. GEPA’s estimated full-workflow input-token increase on this host is 77% relative to 𝐻0. These
workload-specific ratios depend on how many later queries reuse previously constructed memory; the
4 𝜇s check time should not be confused with end-to-end response latency, which also includes extra
model calls.


C BFCL: Runtime Mechanisms, Complementarity, and Portability


C.1 Backend Heterogeneity Under a Shared Prompt


The Qwen GEPA experiment makes the distinction between aggregate and backend-level improvement
concrete. Its selected preamble identifies the backend, recommends backend-specific retrieval, and
requests verification of tool results; it is not a backend-agnostic instruction. Nonetheless, it is applied
as one shared prompt rather than dispatched at selected runtime boundaries. On the 211-case training evaluation, aggregate success is nearly unchanged (84 →83), while the backend changes have
different signs:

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


Violation reduction and task outcomes. We use 140 training and 60 test tasks, with two evaluations
per task. Table 16 separates violations from completion metrics. Total violations decrease on both
splits, but solve rate and perfect solve rate are unchanged; training accuracy decreases slightly. The
experiment therefore demonstrates selective mitigation of a local constraint failure, not comprehensive constraint enforcement or an increase in task completion.


Intervention-frequency ablation. On training episodes, the one-shot policy removes 188 length violations while introducing 23 redundant identical tool calls. Firing on every eligible turn removes 326
length violations but introduces 409 redundant calls. The additional violation reduction therefore incurs considerably more execution waste. This is a focused illustration of the need to evaluate down

AnchorOpt: Structured Runtime Optimization 27


Round Change Training (%) Dev. (%)


T0 Native harness 30.03 16.67
T1 Capacity recovery 33.66 19.05
T2 Missing-identifier recovery 34.65 19.05
T3 Duplicate-identifier suppression 38.61 22.62
T4 Expand signals; portfolio unchanged 38.61 22.62
T5 No-tool-call recovery 42.24 26.19
T6 No-remaining-slots recovery 43.56 34.52
T7 Blob-overflow handling 45.87 40.48
T8 Destructive-clear suppression 47.52 40.48
T9 Weak-retrieval response 52.48 48.81


Table 17. Human-guided BFCL progression on its development surfaces. These figures are not the blind autonomous
portfolio’s test results.


stream task value and intervention cost jointly, rather than optimizing the number of local violations
prevented.

The controller targets one observable condition and leaves other constraint classes unresolved. Its
two evaluations per task use a deterministic single-worker setup; these repeated records should not
be mistaken for a resampling-based estimate of generalization.


F Autonomous and Human-Guided Controller Discovery


F.1 Protocol and Distinct Roles


The human-guided BFCL progression uses author input to identify conditions and draft interventions
from residual trajectories; the runtime still evaluates executable activation and promotes controllers
against the current incumbent. The blind autonomous progression withholds earlier controller identities, conditions, policies, and measured gains from the learner. It may reuse matching frozen native
trajectories, but must propose and evaluate new controllers through the live adapter. These are different learning conditions: the earlier human-guided progression is not folded into the blind autonomous
portfolio, and its development results are not an independent test comparison with the autonomous
arm.

An acceptance audit distinguishes a proposed controller, one that is feasible and installed, one that
executes a non-NoOp action, and one that satisfies downstream acceptance criteria. Missing observations or actions at an adapter boundary can prevent a valid diagnosis from becoming an executable
controller. Such cases are implementation or expressiveness limitations, not negative measurements
of the intended intervention.


F.2 Human-Guided Progression


Table 17 retains the chronological _accepted-portfolio_ record because it illustrates the sequential optimization and explicit signal-expansion step in Algorithm 1. Each row reports the resulting incumbent,
not a gain measured for the named controller in isolation. T4 expands the available signal representation without changing the installed portfolio.


F.3 Blind Discovery Outcomes and Limits


The autonomous Opus → Granite result in the main BFCL table is a five-controller portfolio:
optimization-set success increases from 30.0% to 37.6%, and test success from 16.7% to 21.4%.
MiniMax’s accepted two-controller portfolio increases test success from 42.7% to 46.7%; the Qwen
workstream retains 𝐻0. The human-guided progression yields the larger reported training gain, but

AnchorOpt: Structured Runtime Optimization 28


its search conditions and evaluation surfaces are distinct, so this difference is not an estimate of the
value of human guidance under a matched optimization budget.

The blind learner independently identifies a thin-content condition: a vector retrieval returns successfully but provides insufficient usable evidence, motivating a selective cross-container merge before the final response. It also rediscovers an archived no-tool-call controller without being given its
earlier condition or policy. The thin-content condition is related to the human-guided weak-retrieval
signal, rather than a wholly unrelated failure category. These examples establish useful autonomous
controller discovery while also showing why observed search failures must be separated from unavailable adapter signals, incompatible actions, and insufficient execution evidence. The optimization
model is used for attribution and proposal offline; the resulting portfolio runs around the fixed host
without requiring that model on every task.

