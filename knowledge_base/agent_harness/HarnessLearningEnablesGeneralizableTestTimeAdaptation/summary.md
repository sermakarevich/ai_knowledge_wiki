# Harness Learning Enables Generalizable Test-Time Adaptation

**Paper:** [Harness Learning Enables Generalizable Test-Time Adaptation](https://arxiv.org/pdf/2609.35738) — arXiv, 28 Sep 2026

## Human Readable TL;DR

AI assistants follow built-in instructions for how to break down questions, use tools, and check their work. The same instructions do not work equally well for every kind of question. The researchers built a second program that rewrites those instructions after looking at mistakes on practice questions. That rewriting skill is learned from many examples, and it still helps on entirely new kinds of questions without changing the main AI itself.

## TL;DR

The paper introduces harness learning: training a proposer model to revise a solver's executable harness from execution feedback, framed as meta-learning over executable programs where harness revisions act as weight updates. The proposer receives the task description, current harness code, and an execution report and produces a code edit, and it is trained with reinforcement learning on the task performance of the revised harness, optionally initialized with supervised fine-tuning on teacher revisions. At test time both proposer and solver stay frozen while the proposer iteratively refines the harness from successive executions on a new task with no parameter updates. Evaluated on Reasoning Gym and multi-hop question answering, the learned revision procedure transfers to task families and benchmarks excluded from all training and keeps improving harnesses over multiple rounds.

---

## Problem & Motivation

A language-model agent is jointly defined by its model and its harness, the executable program that organizes model calls, tool use, and information flow. The harness determines what the model sees, which tools it can use, and how execution proceeds, and these choices strongly shape performance, so adapting the harness can improve how a model uses its existing capabilities without changing its parameters. The difficulty is that different tasks call for different ways of organizing operations, finding effective revisions often requires repeated experimentation at test time, and revisions that work on one task may not transfer to another. Prior harness-optimization work searches over pipelines or revises programs from feedback, and concurrent efforts train dedicated harness editors, but this study asks whether revision itself can be learned as a reusable adaptation procedure that generalizes to unseen tasks through successive rounds of execution feedback.

## Main Original Ideas

1. **Harness learning as meta-learning over programs:** the outer loop trains the revision model from execution outcomes across tasks while the inner loop uses that proposer to adapt executable harness code from execution feedback, with revisions playing the role of weight updates in gradient-based adaptation and both models frozen at test time.

2. **Proposer trained with verifiable rewards:** the proposer is first initialized with supervised fine-tuning on filtered teacher revisions and then trained with reinforcement learning (GRPO with group-normalized advantages) where the reward is the task performance of the revised harness plus a small validity term, using a fixed pool of family, parent-harness, and report contexts on Reasoning Gym and direct RL from the base proposer on question answering.

3. **Iterative test-time adaptation protocol:** at test time the proposer is applied repeatedly, with each execution's feedback guiding the next revision, evaluated in single-step mode with independent proposals and oracle best-of-N selection and in multistep mode where a candidate is retained only when it improves development-set score (Reasoning Gym) or by best scoring exact match (question answering) over successive rounds.

4. **Transfer-first evaluation design:** unseen tasks are strictly excluded from both supervised and reinforcement training, with Reasoning Gym holding out whole task families under canonical and format-varied questions and question answering training only on HotpotQA while testing on MuSiQue and 2WikiMultihopQA, scoring always on held-out instances disjoint from feedback questions.

## Key Findings

On 21 unseen Reasoning Gym families, supervised fine-tuning followed by reinforcement learning raises mean single-step revision scores from 0.32 with the base proposer to 0.62, and the trained 4B proposer outperforms its 35B teacher on average, with mean scores of 0.600 versus 0.567 on the 27 families with teacher results. Training also sharply improves reliability: the combined rate of failed edits plus zero-scoring harnesses falls from around 38% for the base proposer to about 15% on canonical, 6% on format-varied, and 8% on unseen families, and the advantage over the teacher holds under alternative failed-edit scoring rules. In multi-hop question answering, a proposer trained on HotpotQA transfers to unseen benchmarks, with single-step means above the seed on all three datasets and large oracle gains (for example 2WikiMultihopQA rising from a 0.25 seed to about 0.31 mean and 0.47 Oracle@8), while learned edits preserve multi-hop retrieval, separate evidence for query formulation from evidence for answering, and add retrieval depth or re-search triggers where the base model sometimes collapses to a single call.

Policies trained only on individual revisions keep improving harnesses over multiple rounds, and in question answering a proposer trained solely on seed-harness inputs continues to improve already-revised harnesses, suggesting the learned skills extend to new adaptation contexts. After five Reasoning Gym revisions all trained proposers finish above the base model, with single-step RL reaching about 0.699 canonical and 0.725 format-varied, while question-answering gains accumulate over ten rounds because the seed already contains a retrieval workflow whose depth, evidence access, and search triggers can each be refined. By contrast, training explicitly on revision sequences, fixed later-round states, composition-prompt pools, harder-task pools, and added structural or tool-use rewards does not consistently beat single-step RL on repeated revision, and composition gains remain blocked because correct helper algorithms still fail at surrounding parsing, tool-communication, and answer-extraction interfaces, with task reward often favoring interpreter loops even when helper tools are requested.

## Suggestions & Future Directions

The authors note that Reasoning Gym supervision comes from a single teacher and concentrates on interpreter loops and direct algorithmic solutions, so future work should explore stronger teachers or direct reinforcement learning from models with prior harness-design knowledge. Training currently uses prescribed revision prompts and externally generated reports with a fixed solver, which motivates tool-using proposers that can inspect and test designs themselves and joint optimization of proposer and solver following concurrent scaffold-solving work. Open methodological questions include whether assigning credit across rounds rather than rewarding each revision locally would make longer revision chains more effective, and whether supervised demonstrations of successive revisions or different distributions of intermediate harnesses could yield larger multistep gains. The stated emphasis for follow-up is broader transfer to unseen tasks and longer tool-use trajectories.

## Authors & Institutions

The authors are Alvin Zhang, Xuecheng Liu, Zixuan Wang, Fahim Tajwar, Daman Arora, Ruslan Salakhutdinov, Daniel Khashabi, Yuda Song, and Andrea Zanette. The wiki notes record support from Johns Hopkins Advanced Research Computing, the CMU FLAME center and compute clusters, DOE leadership-computing facilities, and NSF grants, with fellowship support acknowledged for individual authors.
