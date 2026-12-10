# _**2.2.2.**_ _**Evidence-Graph Construction**_ **Connected constraints.** The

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
