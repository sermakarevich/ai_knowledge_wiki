# MaxSail: Navigating the Sea of Web Information with Agentic Search
Source: https://arxiv.org/pdf/2612.12367
Kind: pdf
Fetched: 2026-12-10T16:37:19.834835+00:00
Tool: pdfparse

# **MaxSail: Navigating the Sea of** **Web Information with Agentic Search**

**Maxwell Team**


**MaxSail System:** [https://github.com/maxwell-model](https://github.com/maxwell-model)
**MaxSail Trajectory:** [https://huggingface.co/maxwell-model](https://huggingface.co/maxwell-model)


**Abstract**


We present MaxSail, an agentic search system for sustained, evidence-grounded open-web


research. MaxSail combines capability-oriented mid-training with post-training on challeng
ing, verifiable tasks built through answer-first knowledge-graph construction and question

auditing. Supervised fine-tuning (SFT) aligns tool-use trajectories, while reinforcement

learning improves task resolution and efficiency. Controlled 9B SFT comparisons show that

our data yields higher average success than both original and refined open-source alter
natives, while its longer training trajectories do not lead to more evaluation rounds. Our

context-management method VeriMax guides inference-time exploration with answer verifi
cation. We evaluate 4B, 9B, and 35B-A3B models across search benchmarks. Under AVG@8

evaluation, the 35B-A3B model with VeriMax achieves 86.9% on BrowseComp, 90.7 F1 on

DeepSearchQA, and 48.3% on held-out LoHoSearch. Multi-agent search further improves

performance across multiple benchmarks. MaxSail also achieves the fewest tool-use rounds

and highest tool-call compression ratio among the compared agents. Reinforcement learning

reduces both rounds and tool calls relative to SFT.


**Figure 1:** MaxSail-35B-A3B uses VeriMax (blue). The first five panels compare Small-scale agents and

GPT-6-Luna; LoHoSearch uses selected cross-scale references. Nonlinear display heights expand differences in

the first four panels and compress them in WideSearch; labels show actual scores. Reference strategies and

evaluation setups vary.


1



![](../images/source-p1-1.png)

**1.** **Introduction**


Open-web research requires agents to gather information, connect evidence across sources, and revise

their investigations as new facts emerge. For questions with interdependent clues, the agent must

track unresolved constraints and distinguish evidence that supports a candidate from evidence that

merely mentions it. Search-R1 trains language models to interleave reasoning with retrieval (Jin et al.,

2025), while DeepResearcher extends reinforcement learning to live-web interaction (Zheng et al.,

2025). Reliable search requires agents to choose informative actions, evaluate supporting evidence,

and recognize when they can answer. Errors in these decisions can accumulate over long trajectories,

increasing cost without resolving the question.


Training this behavior is challenging because high-quality trajectories are costly to collect and final
answer correctness provides limited supervision for intermediate decisions. Synthetic tasks expand

coverage but must remain answerable and resist shortcuts. Accepting only successful trajectories

can discard useful local decisions, while imitating entire unfiltered traces can reinforce redun
dant searches and unsupported conclusions. REDSearcher combines structured task synthesis with

capability-oriented mid-training (Chu et al., 2026). SearchArt verifies synthetic questions, trajectories,

and retrieved evidence (Mei et al., 2026). MiroThinker-1.7 develops atomic agentic capabilities,

while MiroThinker-H1 adds local and global verification during inference (MiroMind Team et al.,

2026). These approaches motivate connecting capability learning, task construction, and verification

throughout agent development.


We present MaxSail, a search-agent system that integrates these components through stagewise


training and a unified execution harness. Decision-level and trajectory-level supervision develop

complementary skills, while shared tools, context policies, and interaction budgets connect training

rollouts with evaluation. This separation allows broad capability learning before complete-trajectory

alignment.


Mid-training progresses from individual search decisions and single-turn distillation at 32K context

to long-context decisions and complete interactions at 128K. These decisions cover when to search,

how to plan and revise queries, and how to locate and synthesize supporting evidence. Locally

verified supervision retains useful actions from imperfect trajectories. For post-training, answer-first

synthesis constructs evidence graphs from a Wikidata snapshot, checks answer uniqueness within

that snapshot, and prunes redundant constraints. Question auditing, obfuscation, and search rollouts

check fidelity and solvability while reducing direct-lookup shortcuts. Supervised fine-tuning (SFT)

aligns verified trajectories with the tool protocol, followed by reinforcement learning for task-outcome

optimization. At inference time, **VeriMax**, our context-management method, checks candidate

answers against collected evidence and audits unresolved constraints to guide further search. It uses

auxiliary verification models within episode and time budgets, preserving useful findings or restarting

unproductive investigations without changing policy weights.


Under matched 9B SFT training, MaxSail leads OpenSeeker and REDSearcher in Avg@8 on both

benchmarks, including refined variants that update trajectories while preserving queries (Tables 5

and 6). The MaxSail-trained model also uses fewer downstream interaction rounds despite longer

training demonstrations. These controlled comparisons independently support the value of our data.


With **VeriMax**, MaxSail-35B-A3B achieves **highly** **competitive** **results** across the primary search


benchmarks and held-out LoHoSearch (Zhao et al., 2026) (Tables 2 and 3). Our 4B and 9B variants also

deliver strong performance at smaller model sizes. These results support broad search capability and

generalization to unseen long-horizon tasks. Cross-system comparisons remain subject to differences

in tools and inference budgets.


2

**2.** **Training Data Construction**


We construct complementary data for two stages of agent learning. Mid-training develops reusable


search decisions from capability examples and locally verified interaction spans (Section 2.1). Post
training uses verifiable questions and accepted tool-using trajectories for complete-trajectory SFT and

task-level RL (Section 2.2). The key distinction is the unit of supervision: useful local decisions can

contribute to mid-training even when the full trajectory is unsuitable as an SFT demonstration.


**2.1.** **Mid-Training Data**
_**2.1.1.**_ _**Two-stage data design**_

We combine capability decomposition with trajectory-based learning, as explored in AgentFounder,


REDSearcher, Step-DeepResearch, and the MiroThinker family (Su et al., 2025; Chu et al., 2026;

StepFun Agent-Team, 2025; MiroMind Team et al., 2026). Stage I develops individual search decisions

from QA collections, documents, and recorded tool observations. Stage II combines these decisions

across longer interactions. Both use supervised sequence training; retrieval-based verification is an

offline data-processing step.


_**2.1.2.**_ _**Stage I: search capability data**_

Stage I contains five capability-specific families and single-turn trajectory distillation. The capability

families share the remaining token budget equally after reserving the Part-I distillation share.


**Search necessity assessment.** Factual and freshness-sensitive questions from sources such as Natural

Questions, TriviaQA, SimpleQA, and FreshQA are paired with self-contained reasoning, coding,

and writing tasks. A teacher supplies a routing decision and rationale: search, answer directly, or

clarify. Contrastive examples vary the need for external evidence while preserving the topic; schema,

provenance, and judge checks validate the route.


**Search planning.** Using multi-hop QA sources such as HotpotQA, MuSiQue, and 2WikiMultiHopQA,

or successful search traces, a teacher constructs subgoals, evidence requirements, queries, and

stopping conditions. Checks cover dependency order, supporting-fact coverage, and whether the plan

is recoverable from information available to the agent.


**Query reformulation.** Failed, weakened, or successive queries supply revision examples. Conditioned

on the request, previous query, and retrieval feedback, the teacher revises entity, time, terminology, or

source constraints. Acceptance requires improved retrieval under the same frozen backend without

changing the user’s intent.


**Evidence synthesis.** Questions and visible evidence train supported answers, claim-level citations,

conflict resolution, and further search or abstention when evidence is insufficient. Verification checks

correctness, citation support, and coverage. Construction-time gold answers are not exposed as

unsupported input.


**Evidence localization.** The request and current subgoal are paired with supporting and distractor

documents. Targets identify relevant supporting or contradicting spans and explain their significance.

Span and semantic checks verify entity, relation, and time constraints; shuffled documents discourage

reliance on position rather than evidence.


**Single-turn trajectory distillation.** Part I selects a consequential turn with a visible prefix up to 32K

tokens from self-built or open trajectories and recycled rollout states. A stronger teacher rewrites

the next decision while preserving the request, action history, observations, and unresolved subgoals.

Only the rewritten turn receives loss, after checks for tool validity, state consistency, and absence of

future-information leakage.


3

_**2.1.3.**_ _**Stage II: interaction trajectory data**_

Stage II provides three complementary forms of supervision.


**Long-context single-turn distillation.** Part II extends the same turn-level construction to prefixes

up to 128K tokens, including accumulated search results, page observations, and previous attempts.

Supervision remains restricted to one rewritten next action.


**Complete trajectories.** Self-built and open long-horizon traces connect retrieval, evidence reading,

query revision, and answering. Loss is assigned to verified spans, allowing useful actions from

otherwise imperfect trajectories to contribute. Unlike SFT acceptance, this does not require the entire

interaction to be a desirable demonstration (Section 2.2.4).


**Multi-decision interaction.** A teacher proposes plausible next actions and shuffles them with the

observed action. Action selection precedes recorded or replayed feedback; a step verifier checks

evidence progress, tool validity, and downstream outcome. Incorrect choices are labelled and excluded

from imitation targets.


**2.2.** **Post-Training Tasks and Trajectories**

Our data pipeline is _answer-first and constraint-driven_ : an answer entity anchors an evidence graph,

whose constraints guide question construction and subsequent trajectory verification (Figure 2).

The objective is to create challenging questions with verifiable answers, then retain demonstrations

that resolve them through grounded search. Our goal is to turn these tasks into transferable search

capabilities, rather than simply produce longer demonstrations. Graph validity, question fidelity,

and trajectory quality are assessed separately. Section 4.3 evaluates this goal through matched SFT

comparisons and downstream interaction analysis.


_**2.2.1.**_ _**Seed Selection**_

We balance answer obscurity, relational richness, and retrievability (Dong et al., 2026; Lu et al.,

2025). Seeds should support connected evidence without being obvious from memory or too poorly

documented to investigate. Selection accounts for differences between scholarly and general entities;

downstream search assesses whether candidate questions remain answerable with available evidence.


_**2.2.2.**_ _**Evidence-Graph Construction**_
**Connected constraints.** The graph combines an answer entity, intermediate entities, their relations,

and descriptive attributes. Shared entities couple different branches, requiring clues to be resolved

jointly rather than as unrelated lookups. Intermediate names can remain hidden while their relational

roles are preserved (Figure 3). Structural screening favors sufficiently connected evidence, but

topology alone is not treated as proof of question difficulty.


4

![](../images/source-p5-1.png)

**Figure 2** **|** Data synthesis pipeline: graph construction and verification, question generation and auditing,

then rollout and trajectory filtering. Alternative-answer review diagnoses ambiguity rather than proving

open-web uniqueness.



![](../images/source-p5-2.png)





![](../images/source-p5-3.png)

























**Figure 3** **|** Evidence-graph examples: authors share an unnamed institution (left); a film expands through

several relation branches (right). Dashed boxes denote attribute types. These schematic fragments do not

establish uniqueness.


5

![](../images/source-p6-1.png)

**Figure 4** **|** Uniqueness verification over a fictional snapshot. Candidate propagation and backtracking must

exclude every alternative assignment; another eligible cofounder invalidates uniqueness even if the company

answer is unchanged. Budget exhaustion is unverified, not a pass.


6

![](../images/source-p7-1.png)

**Figure 5** **|** Question obfuscation: name withholding, five attribute-value transformations, shared-reference

preservation, and web consistency checks. Panels (a)–(c) are schematic; (d) is a constructed counterexample,

not a recorded failure.


**Uniqueness and irreducibility.** Let SK ( _𝐺_ ) denote the complete entity assignments satisfying graph
_𝐺_ in knowledge snapshot K. The graph-level acceptance condition is


��SK ( _𝐺_ )�� = 1 _._ (1)


This concerns the full assignment, including intermediate entities, not only the final answer (Figure 4).

Unverified graphs are not accepted as unique.


We reduce redundant identifying clues while preserving this condition:


_𝐺_ ← _𝐺_ [′] only if |SK ( _𝐺_ [′] )| = 1 _._ (2)


Pruning reduces direct-lookup shortcuts without claiming global minimality. The guarantee is condi
tional on the checked snapshot and base graph, not the open web.


_**2.2.3.**_ _**Question Synthesis**_

A language model realizes the graph as a question without revealing the answer. The question must

preserve its identifying facts, relation directions, and shared-entity references. A separate fidelity

audit checks that the wording retains these constraints and does not leak hidden names (Appendix A).


We then reduce explicit lookup cues through name withholding and attribute abstraction (Chen et al.,

2026; Liu et al., 2026). Rewrites must remain factually grounded, preserve the requested answer and

relational structure, and avoid unsupported descriptions. Graph-derived questions use the source

constraints as their factual reference; other questions use retrieved evidence where new descriptions


7

require support. Separate model auditing and consistency checks determine acceptance. Figure 5

illustrates the transformations and their consistency checks. [1]


Original questions, rewrites, and supporting sources remain linked. Because abstraction may weaken

specificity, factual consistency alone does not establish that a rewritten question has only one valid

answer; subsequent rollout analysis checks for ambiguity and practical solvability.


_**2.2.4.**_ _**Trajectory Synthesis and Verification**_

We refer to this trajectory-production pipeline as _Refinement_ . Section 4.3 also applies it to open-source


queries to construct stronger comparison data.


**Grounded** **demonstrations.** We screen out questions already answered correctly without tools,

then collect tool-using trajectories from the remaining candidates. The teacher sees the question but

not the reference answer or hidden evidence graph, so the intended constraints must be resolved

through the tool environment (Section 3.3.2).


We retain goal-conditioned and raw-observation views of the same interaction. The former focuses


teacher observations on the current information need; the latter trains evidence selection from noisier

page content while retaining the collected reasoning and actions (Du et al., 2026b).


**Tool-error injection.** To teach recovery from environmental failures, we sample a fraction _𝜌_ query of

queries for perturbation. For selected queries, starting at round _𝑇_ start, each tool call is perturbed with

probability _𝑝_ err. Unselected queries and earlier rounds remain unchanged. The perturbations depend

on the tool (Figure 6):


 - **Search.** Truncate the URL fields of all results in the selected response, making the returned links

inaccessible.

 - **Visit.** Corrupt returned page content with mixed-language text and garbled characters, producing

degraded observations.

 - **Sandbox.** Perturb code before execution by truncating it to induce failure or inserting an infinite

loop to trigger a timeout. The resulting error is returned as the tool observation.


The teacher must respond by retrying, revising arguments, or seeking an alternative evidence path.

Recovery demonstrations remain subject to the same final quality standards as ordinary rollouts.


**Quality criteria.** Trajectory acceptance goes beyond matching the reference answer:


 - **Correctness and interaction quality.** Require a completed, correct answer and coherent tool inter
actions; reject malformed, unsupported, or severely repetitive demonstrations without penalizing

necessary recovery from environmental failures.

 - **Relation coverage.** Require tool evidence and grounded reasoning for the retained graph relations,

including entity identities, relation directions, and shared references. The source graph defines

what must be established but is not itself retrieved evidence.

 - **Counterfactual** **robustness.** Test whether the conclusion remains grounded when confronted

with a plausible alternative. Acceptance requires an evidence-supported resolution consistent

with the reference, not unsupported agreement or insistence. Challenge interactions are used for

filtering, not added to the exported training demonstration.


[1The Penn example is a constructed counterexample; official university pages support its private status and Philadelphia](https://srfs.upenn.edu/financial-aid/undocumented)

[location.](https://www.upenn.edu/about)


8

![](../images/source-p9-1.png)



**Perturb the selected tool call**





![](../images/source-p9-2.png)



![](../images/source-p9-3.png)





![](../images/source-p9-4.png)



![](../images/source-p9-5.png)









**Figure 6** **|** Tool-error injection and recovery. Query sampling, starting round, and per-call probability

control perturbations to Search, Visit, and Sandbox. Failure excerpts and recovery actions are schematic.


Alternative-answer review helps distinguish possible question ambiguity from solver error. It is a

diagnostic rather than an exhaustive open-web uniqueness test; similarly, failure within a finite search

budget does not establish that a question is unsolvable.


_**2.2.5.**_ _**Balancing Performance and Efficiency**_

We complement challenging graph-derived tasks with everyday search questions to teach economical


evidence gathering (Xie et al., 2026b; Hadad et al., 2026; Zhang et al., 2026). Their trajectory

construction discourages unnecessary continuation once sufficient evidence supports an answer. This

complements the no-tool pre-screen: the screen removes already-solvable questions, whereas the

efficiency-oriented subset teaches concise tool use when external evidence is needed. Together, the

sources support sustained investigation when necessary and timely resolution otherwise.


**3.** **Agent Training and Optimization**


We establish a pre-RL cold start, optimize search behavior through reinforcement learning, and use a


shared harness for training and evaluation.


**3.1.** **Pre-RL Cold Start**

Before RL, we establish a cold-start policy through mid-training followed by supervised fine-tuning.

Mid-training develops reusable search capabilities using the data in Section 2.1, while SFT aligns com

9

plete, evidence-grounded demonstrations with the deployed tool protocol (Section 2.2.4). Together,

they provide the capabilities and interaction behavior on which RL optimizes task outcomes.


**3.2.** **Reinforcement Learning**
_**3.2.1.**_ _**RL Algorithms**_

Policy optimization is based on Entropy Importance Sampling Policy Optimization (ESPO) (Sheng

et al., 2025). The ESPO objective is



_._ (3)



_𝐺_
∑︁


_𝑖_ =1



1

| _𝜏_ |



| _𝑦𝜏_ |
∑︁


_𝑡_ =1



∑︁


_𝜏_



_𝜏_ _[𝑖,𝑡][,]_ [clip][�]



1

| _𝑦𝜏_ |




_𝑠_ _[𝑖,𝑡]_




- [�]



_𝑠𝜏_ _[𝑖,𝑡]_ [(] _[𝜃]_ [)] _[,]_ [1][ −] _[𝜖]_ _𝜏_ _[,]_ [1][ +] _[ 𝜖]_ _𝜏_



_𝑖,𝑡_
�� _𝐴𝜏_



JESPO( _𝜃_ ) = 𝔼 _𝑥_ ∼D _,_
{ _𝑦𝑖_ } _𝑖_ _[𝐺]_ =1 [∼] _[𝜋][𝜃]_ old [(·|] _[𝑥]_ [)]



JESPO( _𝜃_ ) = 𝔼 _𝑥_ ∼D _,_
{ _𝑦𝑖_ } _[𝐺]_ [∼] _[𝜋][𝜃]_




 1

_𝐺_



min



_𝜏_ _[𝑖,𝑡]_ [(] _[𝜃]_ [)] _[𝐴]_ [�] _𝜏_ _[𝑖,𝑡]_



Here D is the prompt distribution. Following ESPO’s notation, | _𝜏_ | denotes the number of entropy
groups in a response, and | _𝑦𝜏_ | is the number of tokens in a group; the objective averages over responses,
groups, and their tokens. The terms _𝑠𝜏_ _[𝑖,𝑡]_ [(] _[𝜃]_ [)][,] _[𝐴]_ [�] _𝜏_ _[𝑖,𝑡]_ [, and] _[ 𝜖]_ _𝜏_ [denote the group-conditioned token importance]

ratio, normalized token-level advantage, and entropy-adaptive clipping radius, respectively. For agent

trajectories, the loss is restricted to assistant-generated tokens; prompts and tool observations provide

conditioning context.


**Turn-Level Grouping.** In the reasoning setting considered by ESPO, entropy grouping importance

sampling is applied within a generated response. For agentic tasks, we apply it separately to each

assistant turn, conditioned on the interaction history available at that turn. Tokens within each turn

are partitioned by predictive entropy, and importance ratios are computed for the resulting turn-local

groups. Tokens from different turns are not pooled into a shared entropy group, and intervening tool

observations remain conditioning context rather than participating in the grouping.


_**3.2.2.**_ _**Reward Design**_

The proposed turn-level reward combines answer correctness with efficiency and reliability penalties.
For rollouts of question _𝑥_, let C _𝑥_ = { _𝑖_ : _𝑅_ [out] _𝑖_ ≥ _𝜂_ } denote the judged-correct subset, with _𝜂_ ∈(0 _,_ 1].


The additive reward is subject to a correctness-preserving penalty budget:



_𝑅𝑖,𝑘_ = _𝑅_ [out]




[out] _𝑖_ - _𝛼𝑃𝑖_ [eff]



_𝑖_ [eff] - _𝛽𝑃𝑖,𝑘_ [rel]



_𝑖,𝑘_ [rel] _[,]_ _𝛼, 𝛽_ ∈[0 _,_ 1] _,_ s.t. _𝛼𝑃𝑖_ [eff]



_𝑖_ [eff] + _𝛽𝑃𝑖,𝑘_ [rel]




[rel]

_𝑖,𝑘_ [≤] _[𝑅]_ [out] _𝑖_




[out] _𝑖_ ( _𝑖_ ∈C _𝑥_ ) _._ (4)



The constraint bounds the applied joint deduction: the nominal weighted sum is capped at the

outcome reward only for correct trajectories. This prevents penalty-induced correctness-ranking

inversion, where auxiliary penalties make a correct rollout score below an incorrect one. Binary

outcome rewards give _𝑅_ correct ≥ 0 ≥ _𝑅_ incorrect, allowing ties but not guaranteeing positive advantages

for all correct samples. _𝑅𝑖,𝑘_ is a turn-level supervision target, not an incremental reward to be summed

across turns. Figure 7 illustrates how the target is assigned to selected turns in example trajectories.


**Outcome Reward.** _𝑅_ [out] _𝑖_ is obtained by evaluating the extracted final answer against the reference


using an LLM judge, with an answer-overlap fallback. A missing extractable answer receives zero

reward. Eligibility for the efficiency penalty and the correctness cap is determined from this un
penalized score. The ordering guarantee above applies to binary judge scores, not to continuous

overlap-based fallback scores.


**Efficiency** **Term.** Outcome reward alone does not distinguish equally correct answers obtained

through different numbers of interaction turns. Extra searches or follow-up reasoning may therefore

increase inference cost without changing the score. However, questions that remain unsolved may

require further search or reasoning to close evidence gaps. A turn-count penalty on failed rollouts


10

### **Reward Assignment in Agentic Trajectories**



![](../images/source-p11-1.png)

































































**Figure 7** **|** Turn-level rewards along example trajectories for the same question. (a,b) Contrast the shortest

and longest correct rollouts with no protocol violations, isolating the efficiency penalty. (c) Execution recovers

from a format violation, but the final answer is incorrect; no efficiency penalty is applied, and the erroneous

and subsequent valid turns receive rewards of −0 _._ 25 and 0, respectively. All trajectories are schematic, with
_𝛼_ = _𝛽_ = _𝑐_ = 0 _._ 5 for illustration.


could discourage this exploration and bias the policy toward premature termination. We therefore

restrict the efficiency penalty to judged-correct trajectories, favoring shorter successful solutions

without imposing an additional length-based penalty on unsuccessful exploration. This avoids a

_fail-fast problem_ : when an agent expects that it will fail, it may learn that a quick, unsupported answer

is preferable to continued evidence gathering. A length penalty on failed rollouts would then train

away exploration itself, rather than distinguish efficient resolution from unresolved uncertainty.



We use an adaptive, turn-based variant of Sample Optimal Length (SOL) from ShorterBetter (Yi et al.,

2025). Length _𝑇𝑖_ counts assistant turns, not tokens or tool calls: parallel calls within one turn count
once, while a turn without tool use still counts. When the judged-correct subset C _𝑥_ is nonempty,
define _𝑇_ [min] = min _𝑇_ and _𝑇_ [max] = max _𝑇_ . The efficiency penalty is



_𝑥_ [min] = min _𝑖_ ∈C _𝑥_ _𝑇𝑖_ and _𝑇𝑥_ [max]



_𝑥_ [max] = max _𝑖_ ∈C _𝑥_ _𝑇𝑖_ . The efficiency penalty is



_𝑇𝑖_ - _𝑇_ [min]



_𝑥_



_𝑥_ _,_



(5)



_𝑃𝑖_ [eff] =








_𝑥_

_𝑇_ [max] 


_𝑥_ [max] - _𝑇𝑥_ [min]



_,_ _𝑖_ ∈C _𝑥,_ _𝑇_ [max]



_𝑥_ [max] _> 𝑇𝑥_ [min]



0 _,_ otherwise _._



SearchArt uses threshold-defined utility regions over normalized turn counts (Mei et al., 2026). Such

regions may require model-specific recalibration and become misaligned during training. Our adaptive

reference instead recomputes both bounds from each question’s sampled correct rollouts, tracking

the policy’s evolving successful behavior without preset length cutoffs.


Before the joint cap, the shortest correct trajectory incurs no efficiency deduction and the longest

incurs _𝛼_ when their lengths differ. Incorrect trajectories receive no efficiency penalty; all-wrong groups

and correct subsets with no turn-count variation receive none either. The efficiency deduction is placed


11

on the last generated token before group-relative advantages are computed. This is a turn-based,

correct-only adaptation, rather than the original token-length penalty.


**Reliability Term.** Final-answer correctness does not ensure protocol-compliant execution: fallback

parsing may recover a malformed tool call and allow a correct answer. We consider a severity
weighted, turn-local penalty that distinguishes recoverable format errors from failures to complete

the interaction protocol.


For assistant turn _𝑘_ of trajectory _𝑖_, define



0 _,_ no protocol violation _,_


_𝑐,_ recoverable format violation _,_


1 _,_ terminal protocol violation _,_



_𝑃_ [rel]

_𝑖,𝑘_ [=]








0 _<_ _𝑐<_ 1 _._ (6)



Recoverable violations are malformed tool calls recovered by fallback parsing. Terminal violations are

missing valid final answers or failures of the forced-answer protocol, including continued tool use. If

checks overlap, the higher severity takes precedence.


Before the joint cap, recoverable and terminal violations contribute _𝛽𝑐_ and _𝛽_, respectively. Equation 4

limits their combined deduction with the efficiency penalty only on correct trajectories; incorrect

trajectories retain the full reliability deduction. Tool observations are excluded from policy supervision.

The proposed severity weighting and correctness cap remain to be implemented and empirically

validated.


**3.3.** **Harness and Context Management**

All rollout, trajectory collection, and evaluation in MaxSail run through one execution harness.

The harness fixes the agent–environment contract: the tool set and its observation formats, the

budgets that bound an episode, the policy that governs what the model sees once its interaction

history outgrows the context window, and an optional verification loop that decides whether a

candidate answer should be returned or followed by further investigation. The verification-guided

workflow, VeriMax (Section 3.3.4), starts with an agentic search episode that produces a candidate

and trajectory. Evidence-grounded verification checks the candidate, and trajectory auditing guides

the next episode when confidence is insufficient. The tool and context policies and the verification

loop are configurable, allowing their effects to be measured as controlled treatments of the same

checkpoint. Because training-time trajectory collection and evaluation share the same action parser,

tool semantics, context policy, and termination logic, the comparisons in Section 4 hold the runtime

fixed and vary only the model or the mechanism under study.


_**3.3.1.**_ _**Agent loop**_

An episode begins with a system prompt that declares the available tools and the final-answer

protocol, followed by the task question and, for a VeriMax refinement, the compact search state from

the preceding audit. The search policy then alternates between free-form reasoning and tool use:

each assistant turn may issue one or more tool calls, the harness executes them and appends the

observations to the history, and the next turn is generated from the extended history. The episode ends

when the model emits a candidate answer under the declared protocol, yielding both the answer and

its evidence-bearing trajectory. Without VeriMax, this candidate is returned directly; with VeriMax,

it is passed to the confidence scorer before the harness decides whether to return it or continue

investigating.


An episode is bounded by an interaction-round cap, a visible-context token budget, and the time


12

available under the per-sample wall-clock limit. Context exhaustion first invokes the configured

context policy (Section 3.3.3). When an episode can no longer continue under its budgets, the harness

performs _forced finalization_ : it appends a closing instruction that forbids further tool use and requests

a best-effort answer from the evidence gathered so far, so a budget-bound trajectory is scored on

what it found rather than counted as an automatic failure.


Defective actions are handled inside the loop. A tool call that cannot be parsed, or a byte-identical

repeat of an earlier call, is rolled back: the offending turn is removed from the visible history and the

model regenerates from the previous state. Rollbacks draw on a bounded attempt budget separate

from the round cap, so a policy that keeps emitting invalid actions runs out of budget instead of

looping indefinitely.


_**3.3.2.**_ _**Tool layer**_

The search policy uses Search and Visit to retrieve web results and evidence, and Sandbox to perform

computation. All three return observations to the policy, with observation semantics held fixed across

all experiments.


**Search.** The search tool returns an aggregated result page: ranked entries carrying title, URL, snippet,

and publication date where available. Search trajectories often re-issue near-duplicate queries, so the

harness can additionally track, per trajectory, which results the model has already seen. When a fresh

result page overlaps almost entirely with previously shown entries, the harness retrieves a deeper

candidate pool for the same query and returns the highest-ranked entries that are new to the model;

when that pool is itself used up, the observation states so explicitly and directs the model away from

repeating the query. Both behaviors surface as ordinary observations the policy can react to, not as

silent rewrites of its requests.


**Visit.** Copying a full page into the context is the fastest way to exhaust a context window, and most

of any page is irrelevant to the question at hand. The visit tool therefore takes a target URL together

with a short statement of what the model wants from the page. The harness fetches and normalizes

the page, then hands content and goal to an auxiliary extractor model, which returns the passages

relevant to the goal — verbatim evidence plus a brief summary — and only this extraction enters

the policy context. If extraction fails, or the call carries no goal, the tool degrades to returning the

cleaned page text, and the whole mechanism can be switched off per run to measure its contribution.


**Sandbox.** A Python execution tool backed by a sandbox pinned to the trajectory: variables and files

persist across calls within one episode, and the sandbox is destroyed when the episode ends, so no

state leaks between samples.


Across all tools, failures are policy inputs rather than events the harness papers over: an unreachable

page, a rate-limited domain, and an exhausted result pool each produce a distinct observation, and

deciding what to do next is left to the model.


_**3.3.3.**_ _**Context management**_

Long-horizon search can exhaust a context window within an episode and can require further

investigation after a candidate answer has been produced. The harness manages both cases without

requiring the search policy to expose a dedicated compression action. The first three settings below

govern history at the context limit; VeriMax governs the state passed between completed episodes,

using verification and auditing rather than context exhaustion to decide whether and how to continue.


**Off.** In `off`, the history grows untouched. When the next request would exceed the context budget,

the harness rolls back the newest tool interaction and proceeds directly to forced finalization. This is

the baseline: one window of evidence, answered from what fits.


13

**Table 1** **|** Three families of context management and verification-based scaling. Families are non-exclusive.

Summary examples include teacher rollouts (DeepSearch-World) and a machine-learning-engineering

trajectory-collection harness (Agents-A1). Verification controls inference effort and does not necessarily

compress context.


Method Family Representative Systems Mechanism



Summary QUEST (Xie et al., 2026a);

Step-DeepResearch (StepFun Agent-Team,

2025); DeepSearch-World (Geng et al.,

2026); Agents-A1 (Bai et al., 2026); AREX

(Lu et al., 2026); SearchArt

(DeepResearch) (Mei et al., 2026).


Discard-All QUEST (Xie et al., 2026a);

MiroThinker-1.7 (MiroMind Team et al.,

2026); FORT-Searcher (Deng et al., 2026);

SearchArt (DeepSearch) (Mei et al., 2026);

Marco DeepResearch (Zhu et al., 2026).



Verification-Based

Scaling



AREX (Lu et al., 2026); SearchArt (Mei

et al., 2026); Marco DeepResearch (Zhu

et al., 2026); MiroThinker-H1 (MiroMind

Team et al., 2026); Apodex-1.0-H (Apodex

Team, 2026a).



Compress accumulated history into a compact

research state containing useful findings, sources,

unresolved issues, and next steps. Compression can be

triggered by a context threshold or an explicit agent

action. Subsequent reasoning uses this state,

optionally together with recent interactions or

retrievable external memory.


Clear accumulated interaction history when a context

or turn budget is exhausted, or when the trajectory

becomes unproductive. Restart from the original

question and system instructions without carrying a

summary of the discarded trajectory.


Check intermediate decisions, candidate answers, or

complete evidence chains, and use the feedback to

allocate further inference effort. Insufficient support

prompts additional search, refinement, or resampling;

verified evidence guides answer acceptance or

selection. This control can be combined with summary

or discard-all policies.



**Summary.** In `summary`, when the context budget is reached, the entire history is handed to an

auxiliary model that compresses it into a structured account of the investigation: findings confirmed

so far with their sources, approaches already tried and how they ended, questions still open, and the

intended next steps. Search then resumes in a fresh context from the original question augmented

with this account, and may do so a bounded number of times before forced finalization applies.


**Discard-all.** In `discard-all`, reaching the context limit drops the history entirely and search
resumes from the bare question. This setting isolates the value of the carried state in `summary` : any

gap between the two measures what the compressed account contributes beyond a fresh start.


**VeriMax.** In `verimax`, each episode runs under its configured within-episode context policy. After a

candidate is produced, a confidence scorer determines whether it meets the acceptance threshold.

If it does not, trajectory auditing supplies a compact search state for the next episode or directs a

fresh start. This state carries preserved findings, open issues, and the next objective; it is feedback

grounded in the audit, rather than a summary triggered by a full context window.


Table 1 groups context management and verification-based scaling into three families. The mechanisms

describe shared principles; representative systems may combine families or use different settings

across tasks.


14

**VeriMax**
Verification-guided agentic search harness



![](../images/source-p15-1.png)

















![](../images/source-p15-2.png)

















![](../images/source-p15-3.png)



















At the budget limit, return the highest-scored candidate.


**Figure 8** **|** VeriMax: verification-guided agentic search in the MaxSail harness. Search produces a candidate

answer and an evidence-bearing trajectory. A confidence scorer checks the answer against the question and

gathered evidence; the acceptance gate returns it when _𝑐_ ≥ _𝜏_ . Otherwise, a trajectory auditor assesses

evidence gaps and search direction. A compact search state — preserved findings, open issues, and the next

objective — guides the next episode, which may instead start afresh. At the overall budget limit, the

highest-scored candidate is returned.


_**3.3.4.**_ _**VeriMax:**_ _**verification-guided agentic search**_

VeriMax is an inference-time control loop that uses verification to guide further investigation, following

recent verification-based search systems (Lu et al., 2026; MiroMind Team et al., 2026; Zhao et al.,

2026). Each episode starts from the original question, optionally augmented with an audited search

state, and returns a candidate answer with its evidence-bearing trajectory. An auxiliary _confidence_
_scorer_ evaluates the question, candidate, and collected evidence, assigning a score _𝑐_ ∈[0 _,_ 100]. The
harness returns the answer when _𝑐_ ≥ _𝜏_, where _𝜏_ is a fixed acceptance threshold.


If _𝑐<_ _𝜏_ and budget remains, an auxiliary _trajectory auditor_ checks unresolved constraints and evidence
gaps. For a productive trajectory, it creates a compact state containing _preserved findings_ with sources,
_open_ _issues_, and the _next_ _objective_ . This state augments the original question for the next episode

(Figure 8). Unproductive trajectories trigger a fresh start, as do repeated answers detected by a stall


guard.


Each sample has an operation budget, with one operation defined as a complete search episode

producing a candidate, and a shared wall-clock budget across episodes. If either budget is exhausted

before acceptance, the harness returns the highest-scored candidate so far, which may remain below

the threshold. The scorer and auditor operate outside the search policy, leaving its weights unchanged.

The loop applies to any policy that can complete an episode, and its effect is evaluated in Section 4.


15

_**3.3.5.**_ _**Multi-agent search**_

VeriMax scales inference along the depth of one investigation: each further operation revisits the

question with feedback from the previous audit. Hard questions also reward breadth — independent

investigations that enter the problem through different clues, and whose evidence is compared before

an answer is chosen. Multi-agent search realizes breadth inside one episode: a _lead_, the _researchers_ it
delegates to, and per-candidate _checkers_ all run the same search policy with the same Search and
Visit tools. Let a question carry clues C = {1 _, . . ., 𝑚_ }.


**Planning and delegation.** After an initial look at the question, the lead lists its clues and writes a
research plan _𝑃_ = {( _𝛼𝑘, 𝑤𝑘_ )} _𝑘_ _[𝐾]_ =1 [that delegates the investigation dynamically to] _[𝐾]_ [researchers, one]

research angle _𝛼𝑘_ per researcher. The harness parses the plan and starts researcher _𝑘_ in a fresh context
with the _work order_ _𝑤𝑘_ : the full question, the angle _𝛼𝑘_, the clues C _𝑘_ ⊆C it should attack, the sources

and search strategies to use, and what to report back — candidate answers with the evidence and

sources that support or rule them out.


**Independent research.** Researchers investigate independently and each returns a report _𝑟𝑘_ . The

lead may continue its own investigation, but the harness holds the research phase open until all _𝐾_
reports have arrived, so the phase ends with the lead’s summary _𝑠_ and the full set { _𝑟𝑘_ } _𝑘_ _[𝐾]_ =1 [.]


**Candidate-by-clue** **matrix.** An auxiliary model compiles _𝑠_ and { _𝑟𝑘_ } into a candidate set A and a
matrix _𝑀_ ∈{v _,_ x _,_ o} [|A|×] _[𝑚]_, where _𝑀𝑎,𝑗_ records whether clue _𝑗_ is verified, contradicted, or still open for
candidate _𝑎_ . The _open set_ of a candidate is _𝑂_ ( _𝑎_ ) = { _𝑗_ : _𝑀𝑎,𝑗_ = o }.


**Candidate verification.** For every candidate with _𝑂_ ( _𝑎_ ) ≠ ∅, the harness starts a fresh checker whose
only task is to close _𝑂_ ( _𝑎_ ): for each open clue, find a source that verifies or contradicts it, given the

question, the candidate, and what the reports already say. The harness waits for every checker; their
findings update _𝑀_ to _𝑀_ [′] before the lead decides.


**Decision.** The lead decides under fixed rules. A candidate with an established contradiction, _𝑀𝑎,𝑗_ [′] [=][ x]


for some _𝑗_, is disqualified unless another source shows the contradiction itself to be wrong. For a

question asking for one answer, a candidate with an open cell cannot be chosen while a rival has the

same cell open, and between candidates that fit equally the plain, well-documented one is preferred.

For a question asking for a set of answers, the answer is every candidate whose clues are all verified.

Each phase runs under its own wall-clock budget; when the decision phase exhausts it, the harness

applies forced finalization as in a single episode.


_**3.3.6.**_ _**Large-scale tool-result caching**_

Agentic search rollout at scale is bounded less by model throughput than by the web: thousands of

concurrent trajectories issue overlapping search queries and page fetches, and live endpoints answer

slowly, rate-limit aggressively, and change under repeated measurement. MaxSail therefore serves

search and visit observations through a purpose-built, large-scale caching layer. Each compute node

hosts a local cache service seeded from a shared snapshot of all previously fetched results, so the

bulk of tool calls are answered at local-disk latency; only genuinely new requests reach the live

web, and their outbound traffic is spread across a fleet of relay endpoints so that no single egress

point becomes a concurrency bottleneck. Results fetched during a run are merged back into the

shared snapshot afterward, so cache coverage compounds across runs. Cache keys are derived from

the request alone, never from the model issuing it, which means every model under comparison

reads identical observations for identical requests. Together these properties let the harness sustain

hundreds of concurrent trajectories per node while keeping evaluations repeatable and insulating

model comparisons from drift in live web content.


16

**4.** **Experiments**


We evaluate MaxSail across three model sizes to assess search performance and tool-use efficiency.


Data ablations further examine the effectiveness of post-training data.


**4.1.** **Evaluation Setup**
**Models.** MaxSail-35B-A3B is initialized from Qwen3.6-35B-A3B and receives post-training without

additional mid-training. MaxSail-4B and MaxSail-9B start from Qwen3.5-4B-Base and Qwen3.5-9B
Base, respectively, and undergo mid-training followed by supervised fine-tuning and reinforcement

learning.


**Benchmarks.** We use five primary benchmarks covering targeted search, multi-step information

gathering, and reasoning with tools. BrowseComp (Wei et al., 2025) tests the ability to identify

obscure facts and entities from interdependent clues. xBench-DeepSearch-2510 (xBench Team, 2025)

evaluates deep information seeking on challenging web-search questions, using the fixed 2510 release.

DeepSearchQA (Gupta et al., 2025) requires complete and accurate answer sets assembled through

multi-step search. Humanity’s Last Exam (HLE) (Phan et al., 2025) tests expert-level knowledge and

reasoning across disciplines. We use its 2,158-question text-only subset with tool access. WideSearch

(Wong et al., 2025) evaluates structured information collection through 200 tasks, evenly divided


between English and Chinese, that require gathering entities and their attributes into tables.


**Evaluation** **protocol.** We report MaxSail benchmark scores as AVG@8, using task accuracy for

BrowseComp, xBench-DeepSearch-2510, and HLE, answer-level F1 for DeepSearchQA, and item-level

F1 for WideSearch. The post-training data ablation also reports Pass@8 (Table 5). During evaluation,

access to Hugging Face is blocked to reduce the risk of benchmark-answer leakage.


**4.2.** **Main Results**
_**4.2.1.**_ _**Search-Agent Benchmark Results**_

Table 2 presents our evaluations alongside published search-agent results from technical reports

and official model cards (Xie et al., 2026a; Geng et al., 2026; Bai et al., 2026; Lu et al., 2026; XYZ

Agentic Team, 2026; Apodex Team, 2026b,c; Deng et al., 2026; Mei et al., 2026; Liu et al., 2026; Kimi

Team, 2026; Nex AGI, 2026; The BigBang Team, 2026). For each reference model and benchmark,

we select the highest reported score among the inference strategies documented in these sources,

supplemented by the original Tongyi, MiroThinker, and Marco reports (Tongyi DeepResearch Team,

2025; MiroMind Team et al., 2025; Zhu et al., 2026) and official Qwen and Marco model cards

(Qwen Team, 2026a,b; ATH-MaaS, 2026). This comparison is not a controlled leaderboard: retrieval


backends, web snapshots, context policies, inference budgets, and judges differ across systems.

Scores from different checkpoints, benchmark versions, or oracle pass@ _𝑘_ evaluations are not merged.

QUEST-4B/9B report BrowseComp and HLE subsets, while Kimi-K3 reports full HLE. HLE splits and

WideSearch protocols vary across sources.


Models are grouped by total rather than activated parameter count. The three MaxSail rows report

our evaluation results. The Apodex-mini XBench score is from the BigBang team’s evaluation (The

BigBang Team, 2026).


17

**Table 2** **|** Search-agent benchmark performance (%, higher is better). MaxSail scores are shown as without

VeriMax / with VeriMax. Bold and underlined values mark the highest and second-highest scores per

benchmark within the Small and Tiny groups, using VeriMax scores for MaxSail. Ties share a rank. A dash

denotes an unreported result. Reference evaluation protocols vary, as described in the text.



**HLE**
**w/ Tools** **WideSearch**



**XBench-DS**



**Scale** **Model** **Parameters** **BrowseComp**



**DeepSearchQA**
**2510** **(F1)**



**(F1)**



**Large**


scale


**Small**


scale


**Tiny**

scale



AREX-Base 122B-10B 82.5 71.0 89.9 52.4 82.0


Qwen3.5-397B 397B-17B 78.6 61.0 82.1 48.3 74.0


XYZ-Aquila-pro 397B-17B 84.8 - 92.5 53.3 81.2


DeepSeek-V4-Pro 1.6T-49B 83.4 90.0 88.7 48.2 78.0


Kimi-K3 2.8T-104B 91.2 - 95.0 56.0 

SearchArt-27B 27B 70.06 - - - 64.0


Tongyi-DeepResearch-30B 30B-3B 58.3 55.0 - 38.3 41.7


FORT-Searcher 30B-3B 72.2 57.2 - - 

QUEST-35B 35B-3B 64.6 - - 37.2 60.6


Qwen3.5-35B-A3B 35B-3B 61.0 - 68.5 47.4 59.1


Qwen3.6-35B-A3B 35B-3B 67.9 - - 36.2 60.1


Apodex-1.0-mini 35B-3B 71.5 61.8 82.2 46.8 

Agents-A1 35B-3B 75.5 - - 47.6 

BigBang-V1 35B-3B 76.8 64.6 - **52.5** 

XYZ-Aquila-mini 35B-3B 78.8 - 89.5 51.1 **80.8**


Nex-N2.5-mini 35B-3B 83.4 - - - 

Iris-mini 35B-3B 85.9 - 89.9 52.4 

MaxSail-35B-A3B 35B-3B 68.8/ **86.9** 56.5/ **66.8** 79.4/ **90.7** 36.6/ **52.5** 73.9/77.7


QUEST-4B 4B 40.0 - - 36.2 55.0


Apodex-1.0-4B 4B 48.8 - 69.9 32.9 

AREX-Turbo 4B 70.7 57.0 78.5 40.6 68.5


Marco-DR 8B 31.4 42.0 29.9 22.5 

MiroThinker-v1.0 8B 31.1 34.0 36.7 21.5 

DeepSearch-World-9B 9B 31.2 - - 25.7 

QUEST-9B 9B 45.4 - - 36.9 58.5



_**4.2.2.**_ _**Advanced Benchmark Evaluation**_

Beyond the primary benchmarks, we use held-out LoHoSearch (Zhao et al., 2026) to assess gener
alization to long-horizon search tasks. LoHoSearch targets search problems beyond the difficulty

ceiling of human-constructed benchmarks. Each of its 544 English questions describes an obscure

entity through a long chain of interlocking clues and asks for a short, verifiable answer. LoHoSearch

is held out from all training stages. We report MaxSail-35B-A3B in two settings: without context

management, where a single episode must solve the task within its context budget, and with VeriMax

(Section 3.3.4).


Without context management, MaxSail-35B-A3B reaches 33.3%, within 1.5 points of GPT-5.5 and


roughly twice the accuracy of DeepSeek-V4-Pro, Claude-Opus-4.6, and Kimi-K2.6. Because Lo
HoSearch is not part of training, this margin indicates that the search behavior learned from our data

transfers to unseen questions nearly twice as long as those in BrowseComp (median 967 versus 544

characters). VeriMax raises the score by a further 15.0 points to 48.3%, ahead of every reference

model. This gain is consistent with the design of VeriMax: with a long chain of clues, a single episode

can settle on a candidate that satisfies only part of the constraints, and checking each candidate

against the collected evidence before returning it gives the agent further episodes to resolve the rest.


18

**Table 3** **|** Accuracy on held-out LoHoSearch tasks. All scores are percentages; higher is better. Bold marks

the best score. Reference scores are published LoHoSearch results (Zhao et al., 2026). MaxSail scores use

AVG@8 in our harness; tool backends and inference budgets may differ from the reference evaluations.


**Model** **Accuracy**


MaxSail-35B-A3B, w/ VeriMax **48.3**

GPT-5.5 34.7

MaxSail-35B-A3B 33.3

DeepSeek-V4-Pro 16.0

Claude-Opus-4.6 15.6

Kimi-K2.6 15.5

Gemini-3.1-Pro 13.3

GLM-5.1 12.8

Claude-Opus-4.7 10.3

DeepSeek-V4-Flash 10.0

LongCat-Flash-Thinking-2601 9.7

MiniMax-M2.7 2.5

MiniMax-M2.5 2.3


Since the reference scores come from different evaluation setups, the comparison places MaxSail in

the published landscape rather than providing a controlled ranking.


_**4.2.3.**_ _**Multi-agent Search Results**_

We evaluate multi-agent search with MaxSail-35B-A3B in every agent role on BrowseComp, XBench

DS-2510, and DeepSearchQA, using the metrics of Table 2 (F1 for DeepSearchQA), and compare it

with the baseline and VeriMax scores of the same checkpoint in that table. Figure 9 shows the three

configurations side by side.


Multi-agent search improves on VeriMax on all three benchmarks, reaching 89.2% on BrowseComp,

76.0% on XBench-DS-2510, and 91.7 F1 on DeepSearchQA, above every small-scale reference model

in Table 2. Relative to the baseline, VeriMax contributes 18.1, 10.3, and 11.3 points, and multi-agent

search a further 2.3, 9.2, and 1.0 points. The largest further gain is on XBench-DS-2510, where

VeriMax leaves the widest margin; on DeepSearchQA, where VeriMax already reaches 90.7 F1, the

additional gain is smallest. These results indicate that the two mechanisms are complementary:

VeriMax deepens a single line of investigation, whereas multi-agent search widens the set of candidates

and closes their open clues before one is chosen.


_**4.2.4.**_ _**Search Efficiency**_

We assess inference efficiency through the average number of tool-use rounds and individual tool calls


per question on BrowseComp and xBench-DS-2510. We define the _tool-call compression ratio_ (CR) as
CR = _𝐶_ [¯] / _𝑅_ [¯], where _𝐶_ [¯] and _𝑅_ [¯] are the average tool-call count and round count per question. Higher CR

indicates that more tool calls are concentrated into each interaction round. In the efficiency panel of

Table 4, bold and underlining mark the highest and second-highest CR, respectively. Rounds and calls

are reported without ranking marks. The performance panel compares SFT and post-RL scores using

the five benchmarks and without-VeriMax / with-VeriMax convention of Table 2. Its Δ row reports RL

minus SFT in score points for each configuration. Tool-use statistics are measured without VeriMax.


19

![](../images/source-p20-1.png)

**Figure 9** **|** MaxSail-35B-A3B on BrowseComp, XBench-DS-2510, and DeepSearchQA (F1) under three

harness configurations: the baseline, a single episode without context management; VeriMax (Section 3.3.4);

and multi-agent search (Section 3.3.5). The policy checkpoint is unchanged across configurations.


**Table 4** **|** Search efficiency and performance. Tool-use statistics are measured without VeriMax. Scores:
AVG@8 (without/with VeriMax); Δ = RL − SFT in score points (green + / red −).


_Tool-use efficiency_


BrowseComp xBench-DS-2510


Model Rounds Calls CR Rounds Calls CR


Agents-A1 88.9 96.7 1.09 35.7 35.7 1.00


XYZ-Aquila-mini 144.8 147.1 1.02 85.2 86.6 1.02


AREX-Turbo 48.4 87.0 1.80 34.8 42.5 1.22


Nex-N2.5-mini 96.1 195.4 2.03 57.1 185.9 3.26


Iris-mini 39.3 155.6 3.96 29.5 112.5 3.81


_Benchmark performance:_ _MaxSail-35B-A3B_



HLE

w/ Tools WideSearch



xBench-DS



Stage BrowseComp



DeepSearchQA

2510 (F1)



(F1)



Δ −0 _._ 9/+0 _._ 9 +0 _._ 9/−0 _._ 5 +0 _._ 7/+0 _._ 6 −5 _._ 0/+1 _._ 0 −1 _._ 6/−0 _._ 8



20

**Comparable** **performance** **with** **lower** **interaction** **cost.** Under the baseline setting without Ver
iMax, RL substantially improves tool-use efficiency while maintaining broadly comparable search

performance. Accuracy changes by less than one percentage point on each of the two efficiency

benchmarks, while tool-use rounds fall by 39.6% on BrowseComp and 36.9% on xBench-DS-2510.

Total calls also fall by 19.1% and 21.1%, respectively. These paired observations show that shorter

interaction sequences are accompanied by a reduction in total tool use at a similar observed level of

task performance. The practical benefit is completing search with fewer sequential interactions and

fewer calls, rather than relying on longer exploration to sustain accuracy.


**Higher CR reflects more concentrated tool use.** CR increases on both benchmarks because the

reduction in rounds is proportionally larger than the reduction in calls. The remaining calls are

therefore concentrated into fewer interaction rounds. This distinction matters: a higher CR alone

could also arise from making more calls, whereas the post-RL model here uses fewer calls overall. The

result supports a more compact interaction pattern, rather than a larger call budget. The cross-model

comparison is consistent with this observation: MaxSail has the fewest rounds and highest CR among

the listed agents on both benchmarks.


**Interpretation** **under** **the** **baseline** **setting.** The efficiency measurements are collected without

VeriMax and are therefore interpreted alongside the baseline scores, not the higher scores obtained

with VeriMax. Both scoring configurations are reported to show the SFT-to-RL change under each

inference setting, but the baseline tool-use statistics do not establish the cost of the VeriMax configu
ration. Moreover, tool-use counts are available only for BrowseComp and xBench-DS-2510. These

count-based results describe interaction efficiency on the two measured benchmarks, not measured

wall-clock latency or redundant-call rates.


**4.3.** **Ablation Studies**

We assess post-training data by its contribution to downstream search, rather than by training

trajectory length alone. All SFT variants start from the same mid-trained Qwen3.5-9B-Base checkpoint.

We keep the SFT training configuration and optimization budget fixed, varying only the training


data: OpenSeeker, REDSearcher, or MaxSail. We evaluate each variant on BrowseComp-50 and

xBench-DS-2510 using Avg@8 and Pass@8 in the ReAct tool-use setting.


To assess MaxSail data under a fairer comparison, we include a _Refinement_ control for OpenSeeker

and REDSearcher. Here, Refinement refers to our trajectory-production pipeline in Section 2.2.4,

including rollout collection and verification. We retain the original open-source queries and use this

pipeline to produce updated tool-using trajectories for them, rather than replacing their questions

with MaxSail-generated tasks. The refined controls therefore assess the existing questions under our

trajectory-production process, rather than only through their original demonstrations. Table 5 reports

both original and refined variants.


**Effective supervision under matched training.** MaxSail achieves the highest Avg@8 and Pass@8 on

both benchmarks among the original and refined variants. The same initialization, SFT configuration,

and optimization budget make this a comparison of training data rather than model scale or training

stage. The consistent Avg@8 advantage across both downstream benchmarks is particularly relevant:

the benefit is not confined to one evaluation. These comparisons assess the capabilities learned by the

student, rather than judging data quality solely from the difficulty or length of teacher demonstrations.

They support the usefulness of MaxSail data as transferable search supervision under the evaluated

training setup.


**Comparison beyond trajectory freshness.** Applying our trajectory-production pipeline substantially

improves both open-source baselines. Because their queries are retained, this improvement highlights


21

**Table 5** **|** Post-training data comparison from the same mid-trained Qwen3.5-9B-Base checkpoint. Scores

are percentages. Bold marks first place and underlining marks second place in each metric; ties share a rank.


BrowseComp-50 xBench-DS-2510


Model Avg@8 Pass@8 Avg@8 Pass@8


OpenSeeker 34.0 64.0 39.5 70.0


_↩_ → + Refinement 58.0 80.0 56.4 82.0


REDSearcher 49.8 70.0 45.1 68.0


_↩_ → + Refinement 59.8 80.0 56.3 82.0


MaxSail **63.0** **84.0** **58.0** **84.0**


**Table 6** **|** Trajectory length and tool use in the training data and on downstream ReAct benchmarks. Bold

marks the lowest downstream rounds on each benchmark. CR denotes the tool-call compression ratio (avg.

tool calls divided by avg. rounds) for the training trajectories.


_Training trajectories_


SFT data Avg. rounds Avg. tool calls CR


OpenSeeker 39.5 189.6 4.80

REDSearcher 42.0 195.0 4.64

MaxSail 64.3 267.0 4.15


_Downstream evaluation_


BrowseComp-50 xBench-DS-2510


Model Rounds Calls Rounds Calls


OpenSeeker 70.7 254.7 56.5 201.9

REDSearcher 77.7 226.4 57.7 164.0

MaxSail **63.4** 255.3 **52.1** 193.4


the importance of trajectory supervision when assessing a data source. Weaker results from the

original versions should therefore not be interpreted as showing that the underlying questions lack

training value. MaxSail nevertheless retains its advantage on both metrics against the refined controls.

Its benefit is thus observed even after the open-source demonstrations have been strengthened, rather

than only in a comparison with their original versions. This supports the training value of the MaxSail

task-and-trajectory dataset as a whole, while leaving open which individual construction choices

account for the remaining difference.


**Longer training trajectories, not longer evaluation.** Table 6 contrasts training trajectories with

downstream ReAct rollouts. MaxSail training trajectories contain more rounds and tool calls than

the open-source datasets, yet the MaxSail-trained checkpoint uses fewer interaction rounds on both

downstream benchmarks. The combination of higher Avg@8 and fewer rounds is consistent with

learning useful search behavior from extended demonstrations, rather than simply reproducing their

interaction length. Longer training investigations need not translate into a tendency to continue

searching for longer at evaluation time. Total tool-call counts remain mixed across baselines, so the

efficiency finding concerns fewer sequential rounds, not uniformly fewer calls or a directly measured


22

reduction in redundant tool use. Together, the two tables support the aim of our task construction

and trajectory verification: improving downstream search capability without merely lengthening the

student’s searches.


**5.** **Related Work**


Agentic search systems increasingly combine mid-training, supervised fine-tuning, and reinforcement

learning. AgentFounder develops reusable agent behavior through mid-training, while Tongyi Deep
Research and QUEST integrate search-oriented data synthesis with staged training (Su et al., 2025;

Tongyi DeepResearch Team, 2025; Xie et al., 2026a). REDSearcher and Step-DeepResearch organize

supervision around evidence gathering, planning, and long-horizon interaction (Chu et al., 2026;

StepFun Agent-Team, 2025). MaxSail follows this staged approach, with mid-training progressing

from individual search decisions to grounded multi-turn interaction.


The quality of training tasks and trajectories is another central concern. OpenSeeker-v2 emphasizes

informative trajectories, FORT-Searcher constructs shortcut-resistant tasks, and SearchArt combines

task synthesis with verification (Du et al., 2026a; Deng et al., 2026; Mei et al., 2026). DeepSearch
World further uses process verification and reflection to improve training traces (Geng et al., 2026).


MaxSail combines answer-first knowledge-graph task construction, question auditing, and trajectory

refinement. Our data comparison also refines the open-source baselines while retaining their queries,

separating the value of task construction from the effect of outdated trajectories.


Reinforcement learning connects search behavior to task outcomes. Search-R1 and DeepResearcher

optimize interleaved reasoning and retrieval, including interaction with live search environments (Jin

et al., 2025; Zheng et al., 2025). Search-R1+ studies reward and action penalties, while Search-E1

learns from more efficient sibling trajectories (Xu et al., 2026; Liang et al., 2026). MaxSail similarly

considers both resolution quality and tool-use efficiency, applying its length penalty only to successful

trajectories to preserve exploration on unresolved tasks.


Inference-time systems also affect search performance. AI4AI at Scale uses exact-state replay within

system optimization, Apodex distinguishes standard ReAct execution from higher-compute agent

teams, and MiroThinker-H1 incorporates verification into long-horizon research (XYZ Agentic Team,

2026; Apodex Team, 2026a; MiroMind Team et al., 2026). MaxSail shares a tool and context interface

across training and evaluation; VeriMax adds answer verification and context management at inference

time. We therefore report model-stage improvements separately from inference-time gains, rather

than attributing the entire system improvement to model training.


**6.** **Conclusion**


We presented MaxSail, an agentic search system that brings together data construction, staged model


training, and verification-guided execution. Its goal is to support sustained investigation: gathering

evidence, resolving uncertainty, and arriving at well-supported answers while using tools efficiently.

Reliable search requires more than retrieving relevant pages. An agent must decide what information

is missing, revise its search as evidence accumulates, and recognize when the available support is

sufficient to answer.


MaxSail’s data study suggests that challenging supervision can support stronger downstream search

without inducing longer evaluation trajectories.


This points to a practical goal for data construction: teaching agents to acquire, connect, and use

evidence, rather than simply extending demonstrations. Staged training develops these behaviors,

while the runtime supports them through consistent tool interfaces, context management, and answer

verification. This design treats data, model behavior, and inference-time support as complementary


23

parts of the same system. It also places efficiency alongside answer quality: useful exploration

should resolve uncertainty rather than merely extend the interaction, and verification should guide

further investigation when the evidence remains incomplete. We will continue to improve MaxSail’s

capabilities, reliability, and efficiency, broadening the tasks it can handle and strengthening its

ability to recover from incomplete or conflicting evidence. A key direction is to further develop

our existing multi-agent search framework, improving task delegation, evidence sharing, and cross
agent verification. We will refine coordination and resource allocation so that agents investigate

complementary directions and resolve conflicting findings without duplicating effort. Building on the

current training and execution framework, we aim to develop a more capable research system for

broader and more demanding information-seeking workflows.


**Contributors**


All authors contributed equally to this work.


Mone Marina, Yuepeng Sheng, Yibo Liu, Tian Zhao, Xingye Chen, Xingran Zhao, Yongshun Zhang,

Yizhang Chen, Yuwei Huang, Anxiang Zeng


24

**References**


Apodex Team. Apodex-1.0: A verification-centric agent team for discoverative intelligence. Technical report,


Apodex AI, June 2026a. URL `[https://www.apodex.com/pdf/20260608](https://www.apodex.com/pdf/20260608)` . Technical report, released

June 8, 2026.


Apodex Team. Apodex-1.0-4B-SFT model card, 2026b. URL `[https://huggingface.co/apodex/](https://huggingface.co/apodex/Apodex-1.0-4B-SFT)`
`[Apodex-1.0-4B-SFT](https://huggingface.co/apodex/Apodex-1.0-4B-SFT)` .


Apodex Team. Apodex-1.0-mini model card, 2026c. URL `[https://huggingface.co/apodex/Apodex-1.](https://huggingface.co/apodex/Apodex-1.0-mini)`

`[0-mini](https://huggingface.co/apodex/Apodex-1.0-mini)` .


ATH-MaaS. Marco-DeepResearch-8B model card, 2026. URL `[https://huggingface.co/ATH-MaaS/](https://huggingface.co/ATH-MaaS/Marco-DeepResearch-8B)`
`[Marco-DeepResearch-8B](https://huggingface.co/ATH-MaaS/Marco-DeepResearch-8B)` .


Lei Bai, Zongsheng Cao, Yang Chen, Zhiyao Cui, Shangheng Du, Yue Fan, Shiyang Feng, Zijie Guo, Haonan He,


Liang He, et al. Scaling the horizon, not the parameters: Reaching trillion-parameter performance with a

35b agent, 2026. URL `[https://arxiv.org/abs/2606.30616](https://arxiv.org/abs/2606.30616)` .


Shuang Chen, Kaituo Feng, Hangting Chen, Wenxuan Huang, Dasen Dai, Quanxin Shou, Yunlong Lin, Xiangyu


Yue, Shenghua Gao, and Tianyu Pang. OpenSearch-VL: An open recipe for frontier multimodal search agents,

2026. URL `[https://arxiv.org/abs/2605.05185](https://arxiv.org/abs/2605.05185)` .


Zheng Chu, Xiao Wang, Jack Hong, Huiming Fan, Yuqi Huang, Yue Yang, Guohai Xu, Shengchao Hu, Dongdong


Kuang, et al. REDSearcher: A scalable and cost-efficient framework for long-horizon search agents, 2026.

URL `[https://arxiv.org/abs/2602.14234](https://arxiv.org/abs/2602.14234)` .


Jia Deng, Yimeng Chen, Xiaoqing Xiang, Ziyang Zeng, Shuo Tang, Wayne Xin Zhao, Feng Chang, Chuan Hao,


Yuan Wei, Ran Tao, Bryan Dai, and Ji-Rong Wen. FORT-Searcher: Synthesizing shortcut-resistant search

tasks for training deep search agents, 2026. URL `[https://arxiv.org/abs/2606.12087](https://arxiv.org/abs/2606.12087)` .


Yao Dong, Xinglin Xiao, Liwei Dong, Xinlong Jin, Zhengbo Li, Heng Zhang, Duyun Wang, and Nan Xu.


S1-DeepResearch: Beyond search, toward real-world long-horizon research agents, 2026. URL `[https:](https://arxiv.org/abs/2606.15367)`
`[//arxiv.org/abs/2606.15367](https://arxiv.org/abs/2606.15367)` .


Yuwen Du, Rui Ye, Shuo Tang, Keduan Huang, Xinyu Zhu, Yuzhu Cai, and Siheng Chen. OpenSeeker
v2: Pushing the limits of search agents with informative and high-difficulty trajectories, 2026a. URL

`[https://arxiv.org/abs/2605.04036](https://arxiv.org/abs/2605.04036)` .


Yuwen Du, Rui Ye, Shuo Tang, Xinyu Zhu, Yijun Lu, Yuzhu Cai, and Siheng Chen. OpenSeeker: Democratizing


frontier search agents by fully open-sourcing training data, 2026b. URL `[https://arxiv.org/abs/2603.](https://arxiv.org/abs/2603.15594)`
`[15594](https://arxiv.org/abs/2603.15594)` .


Xinyu Geng, Xuanhua He, Sixiang Chen, Yanjing Xiao, Fan Zhang, Shijue Huang, Haitao Mi, Zhenwen Liang,


Tianqing Fang, and Yi R. Fung. DeepSearch-World: Self-distillation for deep search agents in a verifiable

environment, 2026. URL `[https://arxiv.org/abs/2607.07820](https://arxiv.org/abs/2607.07820)` .


Nikita Gupta, Riju Chatterjee, Lukas Haas, Connie Tao, Andrew Wang, Chang Liu, Hidekazu Oiwa, Elena


Gribovskaya, Jan Ackermann, John Blitzer, Sasha Goldshtein, and Dipanjan Das. DeepSearchQA: Bridging the

comprehensiveness gap for deep research agents. Google technical report, 2025. URL `[https://storage.](https://storage.googleapis.com/deepmind-media/DeepSearchQA/DeepSearchQA_benchmark_paper.pdf)`
`[googleapis.com/deepmind-media/DeepSearchQA/DeepSearchQA_benchmark_paper.pdf](https://storage.googleapis.com/deepmind-media/DeepSearchQA/DeepSearchQA_benchmark_paper.pdf)` .


Guy Hadad, Shadi Iskander, Sofia Tolmach, Oren Kalinsky, Haggai Roitman, and Ran Levy. HotelQuEST:


Balancing quality and efficiency in agentic search. In _Proceedings of the 19th Conference of the European Chapter_
_of the Association for Computational Linguistics (Volume 5:_ _Industry Track)_, pages 209–225. Association for
Computational Linguistics, 2026. doi: 10.18653/v1/2026.eacl-industry.16. URL `[https://aclanthology.](https://aclanthology.org/2026.eacl-industry.16/)`
`[org/2026.eacl-industry.16/](https://aclanthology.org/2026.eacl-industry.16/)` .


Bowen Jin, Hansi Zeng, Zhenrui Yue, Dong Wang, Hamed Zamani, and Jiawei Han. Search-R1: Training LLMs


to reason and leverage search engines with reinforcement learning, 2025. URL `[https://arxiv.org/abs/](https://arxiv.org/abs/2503.09516)`
`[2503.09516](https://arxiv.org/abs/2503.09516)` .


Kimi Team. Kimi K3: Open frontier intelligence, 2026. URL `[https://arxiv.org/abs/2607.24653](https://arxiv.org/abs/2607.24653)` .


25

Zihan Liang, Yufei Ma, Ben Chen, Zhipeng Qian, Xuxin Zhang, Huangyu Dai, and Lingtao Mao. Search-E1:


Self-distillation drives self-evolution in search-augmented reasoning, 2026. URL `[https://arxiv.org/](https://arxiv.org/abs/2605.22511)`
`[abs/2605.22511](https://arxiv.org/abs/2605.22511)` .


Ziyuan Liu, Hengqi Liu, Zichuan Wang, Yang Qin, Jiachen Liang, Xu Chu, Shaowei Chen, Yuantao Gu, and


Mu Chuan. Iris: Climbing to the search frontier, 2026. URL `[https://arxiv.org/abs/2609.04304](https://arxiv.org/abs/2609.04304)` .


Rui Lu, Zhenyu Hou, Zihan Wang, Hanchen Zhang, Xiao Liu, Yujiang Li, Shi Feng, Jie Tang, and Yuxiao


Dong. DeepDive: Advancing deep search agents with knowledge graphs and multi-turn rl, 2025. URL

`[https://arxiv.org/abs/2509.10446](https://arxiv.org/abs/2509.10446)` .


Shuqi Lu, Chaofan Li, Kun Luo, Zhang Zhang, Hui Wang, Hongwang Xiao, Lei Xiong, Jiahao Wang, Sen Wang,


Xiyan Jiang, Wanli Li, Yuyang Hu, Hongjin Qian, Bingyu Yan, Jianlyu Chen, Ziyi Xia, Yingxia Shao, Kang

Liu, Zhicheng Dou, Di He, Chaozhuo Li, Qiwei Ye, Zhongyuan Wang, and Zheng Liu. AREX: Towards a

recursively self-improving agent for deep research, 2026. URL `[https://arxiv.org/abs/2607.21461](https://arxiv.org/abs/2607.21461)` .


Lang Mei, Xiaohan Yu, Chong Chen, Liyan Liu, Xiangnan Chen, Jinchao Ma, Chao Feng, Li Huang, Siyu Mo,


Sichen Kang, Yunkun Xu, Zhihan Yang, Zhujun Xue, Jingren Zhang, Qing He, Yingdi Huang, Hao Jiang,

Ziao Ma, Zewei Pan, Minhao Sun, Zhuo Tao, Jinzhao Xiao, Gangtao Xin, Huanyao Zhang, Wenjian Zhang,

Jiangshan Zhang, Guojie Zhu, Jiaxin Mao, and Wentao Zhang. SearchArt: Training long-horizon search

agent with scalable synthetic and verified task, 2026. URL `[https://arxiv.org/abs/2607.24850](https://arxiv.org/abs/2607.24850)` .


MiroMind Team, Song Bai, Lidong Bing, Carson Chen, Guanzheng Chen, et al. MiroThinker: Pushing the


performance boundaries of open-source research agents via model, context, and interactive scaling, 2025.

URL `[https://arxiv.org/abs/2511.11793](https://arxiv.org/abs/2511.11793)` .


MiroMind Team, S. Bai, L. Bing, L. Lei, R. Li, et al. MiroThinker-1.7 & H1: Towards heavy-duty research agents


via verification, 2026. URL `[https://arxiv.org/abs/2603.15726](https://arxiv.org/abs/2603.15726)` .


Nex AGI. Nex-N2.5: Vision into action, 2026. URL `[https://nex-agi.com/](https://nex-agi.com/)` .


Long Phan et al. Humanity’s last exam, 2025. URL `[https://arxiv.org/abs/2501.14249](https://arxiv.org/abs/2501.14249)` .


Qwen Team. Qwen3.5: Official model cards, 2026a. URL `[https://huggingface.co/Qwen/Qwen3.](https://huggingface.co/Qwen/Qwen3.5-397B-A17B)`
`[5-397B-A17B](https://huggingface.co/Qwen/Qwen3.5-397B-A17B)` .


Qwen Team. Qwen3.6-35B-A3B model card, 2026b. URL `[https://huggingface.co/Qwen/Qwen3.](https://huggingface.co/Qwen/Qwen3.6-35B-A3B)`
`[6-35B-A3B](https://huggingface.co/Qwen/Qwen3.6-35B-A3B)` .


Yuepeng Sheng, Yuwei Huang, Shuman Liu, Anxiang Zeng, and Haibo Zhang. ESPO: Entropy importance


sampling policy optimization, 2025. URL `[https://arxiv.org/abs/2512.00499](https://arxiv.org/abs/2512.00499)` .


StepFun Agent-Team. Step-DeepResearch technical report, 2025. URL `[https://arxiv.org/abs/2512.](https://arxiv.org/abs/2512.20491)`

`[20491](https://arxiv.org/abs/2512.20491)` .


Liangcai Su, Zhen Zhang, Guangyu Li, Zhuo Chen, Chenxi Wang, Maojia Song, Xinyu Wang, Kuan Li, Jialong


Wu, et al. Scaling agents via continual pre-training, 2025. URL `[https://arxiv.org/abs/2509.13310](https://arxiv.org/abs/2509.13310)` .


The BigBang Team. BigBang: Pursuing open-ended intelligence through self-evolving synthesis of verifiable


frontier tasks, 2026. URL `[https://endlessfrontier.tech/](https://endlessfrontier.tech/)` .


Tongyi DeepResearch Team. Tongyi deepresearch technical report, 2025. URL `[https://arxiv.org/abs/](https://arxiv.org/abs/2510.24701)`

`[2510.24701](https://arxiv.org/abs/2510.24701)` .


Jason Wei, Zhiqing Sun, Spencer Papay, Scott McKinney, Jeffrey Han, Isa Fulford, Hyung Won Chung,


Alex Tachard Passos, William Fedus, and Amelia Glaese. BrowseComp: A simple yet challenging benchmark

for browsing agents, 2025. URL `[https://arxiv.org/abs/2504.12516](https://arxiv.org/abs/2504.12516)` .


Ryan Wong, Jiawei Wang, Junjie Zhao, Li Chen, Yan Gao, Long Zhang, Xuan Zhou, Zuo Wang, Kai Xiang,


Ge Zhang, Wenhao Huang, Yang Wang, and Ke Wang. WideSearch: Benchmarking agentic broad info-seeking,

2025. URL `[https://arxiv.org/abs/2508.07999](https://arxiv.org/abs/2508.07999)` .


xBench Team. xBench-DeepSearch-2510. Official benchmark dataset, 2510 release, 2025. URL `[https:](https://huggingface.co/datasets/xbench/DeepSearch-2510)`

`[//huggingface.co/datasets/xbench/DeepSearch-2510](https://huggingface.co/datasets/xbench/DeepSearch-2510)` .


26

Jian Xie, Tianhe Lin, Zilu Wang, Yuting Ning, Yuekun Yao, Tianci Xue, Zhehao Zhang, Zhongyang Li, Kai


Zhang, Yufan Wu, Shijie Chen, Boyu Gou, Mingzhe Han, Yifei Wang, Vint Lee, Xinpeng Wei, Xiangjun Wang,

Yu Su, and Huan Sun. QUEST: Training frontier deep research agents with fully synthetic tasks, 2026a. URL

`[https://arxiv.org/abs/2605.24218](https://arxiv.org/abs/2605.24218)` .


Roy Xie, Deepak Gopinath, David Qiu, Dong Lin, Haitian Sun, Saloni Potdar, and Bhuwan Dhingra. Over

searching in search-augmented large language models. In _Proceedings_ _of_ _the_ _19th_ _Conference_ _of_ _the_ _Eu-_
_ropean_ _Chapter_ _of_ _the_ _Association_ _for_ _Computational_ _Linguistics_ _(Volume_ _1:_ _Long_ _Papers)_, pages 7714–

7739. Association for Computational Linguistics, 2026b. doi: 10.18653/v1/2026.eacl-long.361. URL

`[https://aclanthology.org/2026.eacl-long.361/](https://aclanthology.org/2026.eacl-long.361/)` .


Yinuo Xu, Shuo Lu, Jianjie Cheng, Meng Wang, Qianlong Xie, Xingxing Wang, Ran He, and Jian Liang. How


to train your deep research agent? prompt, reward, and policy optimization in Search-R1, 2026. URL

`[https://arxiv.org/abs/2602.19526](https://arxiv.org/abs/2602.19526)` .


XYZ Agentic Team. AI4AI at Scale: A full-pipeline system for enhancing LLM agentic capabilities. Tech

nical report, XYZ AI Lab, 2026. URL `[https://xyz-lab.ai/blogs/ai4ai-at-scale/assets/](https://xyz-lab.ai/blogs/ai4ai-at-scale/assets/bounded-exploration-ai4ai-system-optimization.pdf)`
`[bounded-exploration-ai4ai-system-optimization.pdf](https://xyz-lab.ai/blogs/ai4ai-at-scale/assets/bounded-exploration-ai4ai-system-optimization.pdf)` .


Jingyang Yi, Jiazheng Wang, and Sida Li. ShorterBetter: Guiding reasoning models to find optimal inference


length for efficient reasoning, 2025. URL `[https://arxiv.org/abs/2504.21370](https://arxiv.org/abs/2504.21370)` .


Wenlin Zhang, Kuicai Dong, Junyi Li, Yingyi Zhang, Xiaopeng Li, Pengyue Jia, Yi Wen, Derong Xu, Maolin


Wang, Yichao Wang, Yong Liu, and Xiangyu Zhao. To search or not to search: Aligning the decision boundary

of deep search agents via causal intervention, 2026. URL `[https://arxiv.org/abs/2602.03304](https://arxiv.org/abs/2602.03304)` .


Jiarui Zhao, Rongzhi Zhang, Lingchuan Liu, Hao Yang, Xunliang Cai, and Xi Su. LoHoSearch: Benchmarking


long-horizon search agents beyond the human difficulty ceiling, 2026. URL `[https://arxiv.org/abs/](https://arxiv.org/abs/2606.12837)`
`[2606.12837](https://arxiv.org/abs/2606.12837)` .


Yuxiang Zheng, Dayuan Fu, Xiangkun Hu, Xiaojie Cai, Lyumanshan Ye, Pengrui Lu, and Pengfei Liu. Deep

Researcher: Scaling deep research via reinforcement learning in real-world environments, 2025. URL

`[https://arxiv.org/abs/2504.03160](https://arxiv.org/abs/2504.03160)` .


Bin Zhu, Qianghuai Jia, Tian Lan, Junyang Ren, Feng Gu, Feihu Jiang, Longyue Wang, Zhao Xu, and Weihua


Luo. Marco DeepResearch: Unlocking efficient deep research agents via verification-centric design, 2026.

URL `[https://arxiv.org/abs/2603.28376](https://arxiv.org/abs/2603.28376)` .


27

Appendix


**Appendix**

### **Appendix A Question Audit Examples**


These three production records illustrate the pre-obfuscation QA audit in Section 2.2.3. Each diagram

shows the audit-relevant KG relations; other clues remain in the complete question below. The auditor

receives the evidence specification as text, not as an image. Orange marks the hidden answer, while

teal links emphasize shared entities.


Questions and JSON verdicts are reproduced without content changes. A pass applies only to this QA

gate. These records have not been re-audited or independently fact-checked; they do not measure

audit accuracy or prove answer uniqueness.


**Audit** **fields.** The auditor compares the generated question with the evidence specification and
returns lists of `missing` facts or attributes, `hub_named` entities whose names should remain hidden,
and `direction_errors` that reverse a relation’s subject and object. A lost shared-entity reference

counts as missing, but omitting an intentionally hidden name does not. Names explicitly permitted

by the specification are not errors. The boolean `answer_leaked` flags direct or name-equivalent
answer disclosure. The overall verdict, `ok`, is not a confidence score: it is `true` only when all issue
lists are empty and `answer_leaked` is `false` . These fields describe the QA audit before obfuscation,

not the later rewrite audit.


**Reading** **a** **verdict.** An empty list, `[]`, means that the auditor reported no issue of that type; a
non-empty list records the flagged names or constraints. Any reported issue calls for `ok:` `false` .
A missing or `null` verdict is unverified, not a pass. These are the auditor’s judgments rather than

independently established facts, as the disputed rejection in Section A.3 illustrates. For shared entities,

`missing` concerns a lost relationship or co-reference, whereas `hub_named` concerns an exposed

name.


28

Appendix



![](../images/source-p29-1.png)

















**A.1.** **Shared Place:** **Pass**
**What is checked?** Do the two cast members’ birthplaces and the university headquarters still refer to


the same place, _𝑍_ ?



![](../images/source-p29-2.png)



![](../images/source-p29-3.png)



29

Appendix



![](../images/source-p30-1.png)





























**A.2.** **Unnamed Authors:** **Pass**
**What is checked?** Does the unnamed advisor remain an author, and does the question retain the


shared institution _𝑊_ ? Names may be omitted if these roles and clues are still represented.



![](../images/source-p30-2.png)



![](../images/source-p30-3.png)



30

Appendix



![](../images/source-p31-1.png)

















**A.3.** **Director Reference:** **Recorded Rejection**
**What is checked?** The auditor flagged the film’s relation to Esteban Crespo as missing. Red identifies


that flagged edge in the specification; it does not mean the edge is absent from the KG.



![](../images/source-p31-2.png)



![](../images/source-p31-3.png)



31

