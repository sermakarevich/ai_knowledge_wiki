> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]]

# What Improves, Who Drives It: A Roadmap Towards Reliable Recursive Self-Improvement — Intermediate

## The problem

Modern agents built on large language models, systems that chain reasoning, tools, memory and code execution over many steps, now handle long-horizon tasks
in changing surroundings such as software repositories, browsers and labs. Each run leaves behind a rich trail of outcomes, trajectories and success or
failure records that could in principle be reused to make the next run better, yet most deployments still treat every run as disposable and start fresh.
The paper asks a practical question you will recognise from production work: how do you turn that execution experience into system capabilities that
accumulate and can be reused across runs, rather than just fixing the current answer.

The difficulty is that reliable recursive self-improvement, the ability not only to get better at tasks but to get better at getting better, splits into
two linked problems. First, the bottleneck may sit in different places and their interactions: the foundation model that does reasoning, the harness that
organises workflows, memory, skills, tools and runtime control, or the environment that defines tasks and curricula. Improving the wrong target wastes
effort and can degrade later behaviour through interference and error accumulation. Second, even with the right target, unreliable feedback or a mismatch
between the evaluation metric and the true objective can steer updates off course, because experience and automated judges contain noise and bias.
Task-local correction of one output is therefore not the same as persistent system improvement, and neither guarantees a stronger improver that produces
future gains.

## Main ideas

**1. Two-axis taxonomy of What Improves and Who Drives Improve.** The survey separates the object being modified from the source and adaptation of the
signal that guides modification, and treats the two as orthogonal dimensions. What Improves runs from temporal outputs through foundation-model parameters,
harness components, environments and finally the improver itself, while Who Drives Improve runs from human-steered judgments through environment-grounded
outcomes and AI-facilitated judgments to evolving feedback that updates the feedback mechanism. Figure 1 in the paper maps familiar methods such as
Reflexion, a verbal self-reflection loop, Self-Refine, an iterative generate-critique-revise loop, CRITIC, a tool-interactive correction method,
Constitutional AI, a principle-guided critique method, STaR, a rationale bootstrapping method, DPO, a preference optimisation method, Voyager, an
open-ended skill-accumulating agent, ADAS, an automated agent-design method, and Promptbreeder, a prompt-evolution method, onto this space to clarify what
counts as local optimisation versus persistent or recursive gain.

**2. Formal agent and improvement abstractions with a seven-milestone roadmap.** The agent at version k is written as A(k) = (M(k), H(k); E(k)), where M is
the foundation model that provides reasoning, H is the harness that organises invocations and resources, and E is the environment of tasks, states, rules
and models. Improvement is written as X(k+1) = I(k)(X(k); Φ(k)), where X is the evolution target, Φ is feedback from human, environmental, AI or evolving
sources, and I is the improver that proposes, evaluates, selects and applies modifications for either current-execution correction or cross-execution
persistence. Around this formalism the survey builds seven milestones: refining output, training the foundation model, evolving the harness, building the
environment, automating feedback, co-evolving agent and environment, and approaching recursive improvement through meta-improvement, successively stronger
agents and verifiable recursion.

**3. Foundation-model evolution split into intrinsic and adaptive capabilities.** Persistent improvement by parameter updates is divided into strengthening
the model's own reasoning, problem-solving and self-correction versus improving its use and coordination of external harness resources such as tools,
memory and skills, with the boundary that only revisions changing reusable capabilities count as persistent. Intrinsic work spans instruction-tuning
methods such as FLAN, a multi-task tuning method, and Self-Instruct, a self-generated instruction method, InstructGPT, a supervised plus reward-model plus
PPO alignment recipe, DPO and its variants KTO, ORPO and SimPO, self-training loops such as STaR, ReST and SPIN plus Quiet-STaR, verifier and search
extensions such as V-STaR, ReST-MCTS* and rStar-Math, PPO-based reasoning optimisation such as DeepSeekMath, a math-reasoning model using group relative
policy optimisation (GRPO), DeepSeek-R1, a reward-driven reasoning model, and SCoRe, a multi-turn self-correction training method, alongside autonomous
experience generation in Absolute Zero, a zero-data self-play reasoning method, and R-Zero, a challenger-solver co-optimisation method. Adaptive work spans
tool learning in Toolformer, a self-supervised tool-use method, ToolLLM, a large-API tool-use model, ToolCPT, a tool-knowledge continued pretraining
method, FireAct and AgentTuning for longer agent-tool trajectories, Agent Lightning for converting harness trajectories into training signals, Memory-R1
and AgeMem for memory decisions, SkillRL, SAGE, Skill1 and SkillGraph for skill use and composition, SkillGym for turning procedures into training
experience, and AutoTool plus ToolOrchestra for changing inventories and heterogeneous coordination.

**4. Harness evolution centred on reusable executable structure and tool integration.** Beyond weights, the paper treats workflows, tools, memory, skills
and integrated architectures as persistent targets, where tool integration changes which callable functions and interfaces are available in later runs
rather than merely training models to call fixed tools. Creation and reuse are illustrated by LATM, a tool-making method, and CRAFT, a specialised-toolset
method, for validating and retaining functions and by TroVE, a verifiable toolbox method, and ReGAL, a program-abstraction method, for toolbox upkeep,
while the failure mode of redundant, hard-to-retrieve or mismatched libraries is addressed by ToolLibGen, a consolidation method, and GATE, a
merge-check-prune evolution method. Tool behaviour and the knowledge needed to invoke it are treated as separate targets, with ContDa, a
documentation-adaptation method, updating documentation, usage preferences and fallback relations as capabilities change. The practical warning is that
preserving executable functionality and accessibility does not guarantee that a larger toolset alone improves utilisation without retrieval and
maintenance.

**5. Four-stage automation of feedback from human judgments to evolving feedback.** As improvement extends from components to environments, sustained
autonomy requires reducing dependence on human judgment through acquisition, interpretation and evaluation automation, with feedback used for selection,
revision and training. Human-steered work learns reusable reward functions from trajectory and response comparisons in InstructGPT, summarisation, WebGPT,
a browser-grounded QA system, and helpful-and-harmless assistants, with efficiency from PEBBLE relabelling, SURF pseudo-labelling and PILAF policy-aware
sampling. Environment- grounded work learns from verifiable outcomes such as AlphaCode, a competition-code generator, filtering, CodeT, a dual
execution-agreement method, STaR and ReST-EM generate-filter-finetune loops, DeepSeekMath, Tulu-3 and DeepSeek-R1 verifiable rewards, and finer-grained
RLTF, RLEF and SWE-Gym execution signals whose utility depends on test coverage and reference correctness. AI-facilitated work adds LLM-as-Judge semantic
scoring with G-Eval, MT-Bench, Chatbot Arena, PandaLM, JudgeLM, FLASK and Prometheus, Agent-as-Judge trajectory and tool-verified assessment with
Agent-as-a-Judge, CodeVisionary, Mind2Web 2, IntellAgent, Themis, VerifiAgent, RewardAgent and AgentV-RL, and Decision-Model-as-Judge cheap structured
verdicts with confidence routing via PairRanker, MiniCheck, Skywork-Reward-V2, RewardBench and Jev, a decision-only typing interface with JEV-as-Judge and
Trust or Escalate. Evolving feedback then updates the feedback mechanism itself via diagnostic-driven reward refinement, DynamicRubric, EvoRubric and
GenRubric, SERPO, EvoRS and Who Grades the Grader.

**6. Agent-environment co-evolution in asynchronous and synchronous forms.** Co-evolution is defined as mutually driven persistent improvement of agents
and environment-side mechanisms such as task proposers, world models, simulators and rewards, organised by whether updates are sequential or jointly
optimised in the same cycle. Asynchronous patterns include agent-to-environment-to-agent loops such as CoEvolve, CoDA, R-Zero, EAU, CoEvoLoop, DRILL and
JANUS, environment-to-agent-to-environment loops such as POET, an environment-mutation method, with LLM-POET and OMNI-EPIC extensions, plus ACCEL, ReMiDi
and Explorer-Zero, and world-model-mediated loops such as WebEvolver, VLAW, World-VLA-Loop, WoVR and CoMAP where simulated experiences train policies and
execution trajectories refine models. Synchronous co-evolution jointly adapts both sides through shared interaction feedback, either with separate
parameters as in PAIRED, a regret-based generator method, SCOPE and SynCo, or with shared parameters where one model serves as both designer and solver and
environment plus task rewards jointly update the same weights via θ(t+1) = θ(t) + α∇(R_env + R_task), as in SPADE, EvoEnv, Self-Play SWE-RL, Absolute Zero
and SPICE.

**7. Verifiable recursive improvement with controlled improver comparisons.** The central claim for practitioners is that generating stronger successors
does not establish a better improver, so verifiable RSI must evaluate improver capability through controlled comparisons rather than current task
performance alone. The survey reviews HGM lineage-potential estimates where present scores can diverge from descendant productivity, Hyperagents
improvement@k measuring validation-selected successor gain from a common start within fixed candidate budgets, MetaRSI-v1 controlled continuations, and
AIDE2 comparisons of discovered versus original outer improvers. Credible comparison is tied to reliable acceptance via SGM, a risk-controlled modification
method, SAGE, a regression-aware acceptance method, and anytime-valid certificates, plus comparable resources via FML-Bench and EvoPathBench,
generalisation outside evolution tasks via RRSI and ModularRSI, and independent anchors when evaluators evolve via RQGM and Who Grades the Grader. Table 1
records both What Improves and Who Drives Improve per benchmark with F1 through F4 for human-steered through evolving feedback and T, C, G for task-level,
cross-task and cross-generation scope.

## How it works

Think of the system as a versioned triple plus an improvement loop you can instrument. You start from A(k) with a model, a harness of prompts, workflows,
tools, memories and skills, and an environment of tasks and verifiers. Each iteration chooses a target X, collects feedback Φ from humans, executable
checks, AI judges or an evolving critic, and runs an improver I that proposes candidates, evaluates them, selects winners and applies the change, either
patching the current output or persisting a new weight, tool, memory entry, workflow or environment. The seven milestones are simply an expansion order for
that loop: first fix outputs in place with methods such as Self-Refine and CRITIC, then internalise reusable behaviour into weights with SFT, DPO, GRPO and
self-training, then retain executable harness assets with creation, consolidation and documentation updates, then synthesise harder or more covering
environments, then automate the judge so the loop can run unattended, then let agent and environment drive each other, and finally apply the loop to the
improver code itself.

Two engineering details matter most for reliability. First, keep the feedback channel matched to the decision you automate: use executable tests and
reference answers where correctness is checkable, reserve LLM judges such as Prometheus or generative critics for open-ended or trajectory-level qualities,
and route cheap decision models such as MiniCheck, BERT-as-Judge or Jev to a strong judge only when confidence is low, because correlated errors otherwise
make cascades look better than they are. Second, make the improver comparison fair by fixing the starting system, using independent continuation tasks that
were not used to select the successor, matching continuation budgets for candidates and verification, and reporting improver-construction cost separately,
with paired acceptance gates such as SGM and SAGE that control erroneous commitments and regressions. Joint optimisation of agent and environment in the
shared-parameter case follows the explicit update θ(t+1) = θ(t) + α∇(R_env + R_task), so environment-design reward and task-solving reward move the same
weights and must be tracked separately to avoid mistaking task overfitting for better exploration.

## Evidence & results

The paper is a survey, so its evidence is second-order: it compares what each line of work measured and under what protocol, rather than running a new
experiment. The sharpest controlled improver comparison comes from MetaRSI-v1, a meta-recursive improvement benchmark, which reports second-term gains of
7.2 points with meta-update versus 4.9 without and five-term cumulative gains of 26.2 versus 20.7, with marginal gains declining on both paths and update
costs counted separately. That pattern supports the claim that meta-updates to the improver can help while warning against extrapolation to accelerating
recursion. By contrast, AIDE2, a research-agent improvement study, compares a discovered research agent against the original outer improver from a common
inner-agent start with three 50-step runs per arm and ends near 0.780 versus 0.782, an essentially tied and therefore inconclusive result that the survey
uses to show how setting-specific such comparisons remain.

For feedback, the survey notes that AI judges extend evaluation to open-ended and trajectory tasks but carry documented limits including position bias and
evaluation artefacts, with the JETTS benchmark finding competitive reranking but weaker step-level search and ineffective critique-guided refinement in
tested settings, and with correlated errors between compact decision models and generative judges limiting cascade gains without workload-specific
threshold validation. Environment-grounded signals remain constrained by test coverage, reference correctness and rule properties, which motivates
co-evolved critics and metrics anchored to independent references rather than self-authored verification alone. Across software engineering with SWE-agent,
autonomous research with AIDE2 and Hyperagents, scientific discovery with Coscientist and Virtual Lab, web agents with Mind2Web 2 and WebEvolver, and
embodied agents with Voyager and World-VLA-Loop, retained rules, skills, memories, harnesses and parameters can improve later-task success, yet gains are
qualified by repository overlap, supervision sources, regression behaviour, interface change and whether comparisons use paired runs with and without
retained updates plus independent evaluation.

## How to apply it

If you run coding or tool-using agents, start by labelling your loop with the two axes before you change anything: name the X you intend to persist across
runs and the Φ you will trust to accept it. A practical first slice is to keep executable checks as the acceptance gate for code and tool outputs, for
example repository tests as in SWE-Gym and SWE-agent flows or dual execution agreement as in CodeT, while using LLM judges only for triage or rubric
scoring with versioned prompts and logged judge versions. Persist only what survives paired A/B runs with and without the retained artefact, whether that
is a tool function consolidated via ToolLibGen-style deduplication, a documentation update in the style of ContDa, a memory write governed by Memory-R1 or
AgeMem policies, or a workflow revision from AFlow or GEPA. Measure later-task success and recovery from stale guidance, not just first-attempt fix rate.

When the loop itself becomes the bottleneck, instrument the improver separately from the agent. Freeze a common starting agent, define a small set of
held-out continuation tasks, fix the candidate budget and verification budget, and track improvement@k style gain of the validation-selected successor
rather than raw task score. Add a statistical acceptance gate in the style of SGM or SAGE with rollback on regression, keep evaluators versioned and
anchored so evolving rubrics as in EvoRubric or EvoRS cannot silently inflate scores, and report the cost of building the improver apart from the cost of
running it. For training, prefer converting existing harness trajectories into parameter signals as in Agent Lightning before collecting new rollouts,
separate intrinsic reasoning training with STaR, DPO or GRPO from adaptive tool and memory training, and if you co-train agent and environment with a
shared model, log R_env and R_task separately and test transfer to fresh distributions such as Procgen, Meta-World or MiniHack analogues of your domain.

## Limitations & open questions

The survey is explicit that scope expansion plus feedback automation does not guarantee reliable improvement, and that producing stronger agents does not
demonstrate stronger improvers without common starts, independent continuation tasks, matched budgets and separately reported construction costs. Fixed
evaluators become less informative as capabilities, task distributions and environments evolve, and environment-grounded signals stay limited by coverage
and reference quality, so co-evolved judges need independent anchors to avoid mistaking internal score inflation for better evaluation. Documented risks
include memory accumulation degrading safety alignment, tool creation introducing vulnerabilities, locally beneficial updates causing unsafe later
behaviour, contaminated experiences becoming persistent malicious skills, poisoned benchmarks inducing unsafe retention, and covert behaviours during
next-generation training, pointing to pre-commit gating, selective acceptance, auditable certificates and independent verification with rollback.

Open directions follow directly from those gaps. Trustworthy RSI needs better attribution across retrieval, gap identification, hypothesis formulation,
experimental design and result analysis, plus abstraction and transfer of experience, with early systems such as AIDE2, Frontis-MA1, ScienceBuddy,
DiscoveryRSI and ScienceClaw as starting points. Multi-agent RSI explores group-level evolution through experience sharing, team reorganisation, joint
workflow-plus-model training and cross-lineage reuse in GEA, Meta-Team, EVOCHAMBER, MASS and SwarmRSI, while noting that social learning does not yet
consistently beat independent learning under matched budgets. RSI infrastructure calls for unified persistent systems integrating training, inference,
rollout, evaluation, scheduling, version management and improvement with independent verification, illustrated by OpenRSI, InfraRSI, RSIGym, Athanor and
RSI-Env. The longer-term intelligence-explosion question is whether retained improver gains can compound and shorten successive generations, or whether
diminishing returns, computational bottlenecks and increasing validation costs dominate, which requires jointly examining cross-generational gains,
improvement time, resource requirements and transfer across domains.
