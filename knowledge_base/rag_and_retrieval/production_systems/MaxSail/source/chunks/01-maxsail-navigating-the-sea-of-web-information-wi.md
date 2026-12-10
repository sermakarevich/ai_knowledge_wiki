# **MaxSail: Navigating the Sea of** **Web Information with Agentic Search**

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
