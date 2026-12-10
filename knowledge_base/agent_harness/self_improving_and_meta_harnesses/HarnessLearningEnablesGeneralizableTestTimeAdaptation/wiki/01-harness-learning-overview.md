> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]

# Harness Learning Overview

**In one sentence:** Harness learning trains a proposer model with RL to revise a solver's executable harness from execution feedback, framing revisions as meta-learned weight updates that transfer test-time adaptation to unseen tasks without parameter updates.

## Key points

- A language-model agent is jointly defined by its model and its harness — the executable program organizing model calls, tool use, and information flow.
- Harness learning trains a proposer to revise a solver's harness using execution feedback, formulated as meta-learning over executable programs with revisions as weight updates.
- The proposer is trained with reinforcement learning using task performance of revised harnesses as reward, optionally initialized with supervised fine-tuning.
- At test time the proposer refines the harness from successive executions on a new task without any parameter-space update; both proposer and solver remain frozen.
- On Reasoning Gym, training improves revision quality on task families excluded from both supervised and RL training, and single-step revision with the trained 4B proposer outperforms the 35B teacher on average.
- In multi-hop QA, a proposer trained on HotpotQA transfers to MuSiQue and 2WikiMultihopQA, and policies trained on individual revisions keep improving harnesses over multiple rounds.
- Contributions claimed: learning to adapt executable harnesses at test time, generalization to unseen tasks, and iterative test-time adaptation with analysis of reliability, auxiliary structure, and generated-tool use.

---

## Abstract

**Covers:** Title block + Abstract (arXiv:2609.35738v1 [cs.CL] 28 Sep 2026)

> "A language-model agent is jointly defined by its model and its harness, the executable program that organizes model calls, tool use, and information flow."

- Authors listed: Alvin Zhang, Xuecheng Liu, Zixuan Wang, Fahim Tajwar, Daman Arora, Ruslan Salakhutdinov, Daniel Khashabi, Yuda Song, Andrea Zanette.
- Problem: different tasks call for different ways of organizing operations, so the harness needs adapting using feedback from the task at hand.
- Method: train a proposer model to revise a solver's harness using execution feedback; formulated as meta-learning over executable programs, with harness revisions as weight updates in gradient-based adaptation; RL with task performance of revised harnesses as reward.
- Test time: proposer uses feedback from successive executions on a new task to refine the harness, without performing any parameter-space update.
- Results preview: reasoning and multi-hop QA show improved revision quality and transfer of test-time adaptation to unseen tasks; policies trained on individual revisions can continue improving over multiple rounds, while benefits of training on revision sequences vary across settings.

## 1 Introduction

**Covers:** Section 1

- Definition: "A harness is the executable program that organizes calls to a foundation model and interactions with tools"; it determines what the model sees, which tools it can use, and how execution proceeds.
- Motivation: these choices strongly shape performance, so adapting the harness improves how a model uses its capabilities without changing its parameters.
- Challenge: finding effective revisions often requires repeated experimentation at test time, and revisions that work on one task may not transfer to another.
- Framing: harness learning as meta-learning over executable programs — outer loop trains the revision model (proposer) from execution outcomes; inner loop uses the proposer to adapt a harness from execution feedback; learns a reusable revision procedure transferable to unseen tasks without updating model parameters at test time.
- Implementation: proposer edits executable harness code — given task description, current harness, and execution report, it generates a code change; trained with RL on resulting-harness performance, optionally initialized with SFT; at test time applied repeatedly, each execution's feedback guiding the next revision.

### Figure 1: Harness learning loop

**Covers:** Figure 1 + caption (p. 1)

| Element | Role |
|---|---|
| Harness hₜ₋₁ + Questions | Input with task and current `harness.py`; solver frozen |
| Proposer + Edit yₜ | Reads task description, current harness hₜ₋₁, execution report; writes code edit |
| Illustrative edit | `- return solver(x)` → `+ a = solver(x)` / `+ if not valid(a):` / `+   a = retry(x, a)` / `+ return a` (adds answer validation and retry) |
| Apply → Harness hₜ | Running revised harness yields task reward + execution report / next revision |
| Training vs test | Training updates only the proposer; at test time both models are frozen |

> "Training updates only the proposer, and at test time both models are frozen."

### Evaluation preview and contributions

**Covers:** Section 1, eval paragraph + contributions list

- Reasoning Gym: training improves revision quality on task families excluded from both supervised and reinforcement learning; single-step revision: trained 4B proposer outperforms 35B teacher on average.
- Multi-hop QA: proposer trained on HotpotQA transfers to MuSiQue and 2WikiMultihopQA.
- Both settings: trained proposers can continue improving harnesses over successive rounds of test-time adaptation; in QA even a proposer trained only on seed-harness inputs continues improving revised harnesses, suggesting generalization across adaptation contexts and tasks.
- Contributions:
  1. Learning to adapt executable harnesses at test time via meta-learning over executable programs, no parameter updates at test time.
  2. Generalization to unseen tasks (reasoning tasks and QA benchmarks unseen during training).
  3. Iterative test-time adaptation — proposers trained on individual revisions keep improving over successive rounds; analysis of revision reliability, auxiliary structure, and generated-tool use.

## 2 Related Work (partial)

**Covers:** Section 2, harness optimization + meta-learning paragraphs (p. 2)

- Harness optimization: automated agent design optimizes pipelines/workflows; harness-specific methods use execution feedback to revise programs governing agent behavior; concurrent work trains dedicated models for harness construction/revision (Harness-R1 with supervised init + RL with frozen solver; JIT-Agent with task-conditioned generation, repair, evolution).
- This study's distinction: frames harness revision as a learned adaptation procedure and examines whether successive rounds of execution feedback improve performance on task families excluded from training.
- Meta-learning: uses experience across tasks to learn an initialization or adaptation procedure (AdaptFlow shared workflow initialization; The Last Harness outer loop over harness-evolution blueprints).
- This formulation: executable harness code is the adapted object; proposer is the adaptation rule; inner loop can change control flow, tool interfaces, and sequence of model calls; proposer learns from execution feedback to make discrete changes; at test time both proposer and solver remain frozen, and graded execution feedback on development questions guides successive revisions; TTHE also adapts executable harnesses with frozen models using unlabeled traces (further discussion in Appendix A).

## 3.1 Harness

**Covers:** Section 3.1 Harness (p. 2, truncated in chunk)

- Given a language model, a harness is the executable program that orchestrates the model's calls throughout a task: constructs context for each call, controls when calls occur, executes tool requests, incorporates environmental feedback for iterative problem solving.
- Harness design determines how a model interacts with its environment; example: a coding-agent harness can expose tools for inspecting files, editing code, and running tests, then return observations to the model.
- A harness can be changed while the model's parameters stay fixed.
