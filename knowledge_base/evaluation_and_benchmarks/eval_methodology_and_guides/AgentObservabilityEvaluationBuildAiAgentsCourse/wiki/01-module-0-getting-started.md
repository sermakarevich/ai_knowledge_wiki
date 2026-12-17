> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Module 0: Getting Started
**In one sentence:** Module 0 introduces the course — covering introduction, setup, meeting the agent, and what an eval is — as the first part of a free course of 27 lessons and 2 hours of content that proceeds through eval fundamentals, advanced evals, and evals in production to a capstone benchmark.
## Key points
- The course is free, with 27 lessons and 2 hours of content, and Module 0 consists of Introduction, Set Up, Meet the Agent, What is an Eval?, and Module 0 Feedback.
- If an agent has no evals, the recommended start is to read about 20 to 30 traces, group what went wrong into failure categories, turn a chosen category into a dataset, run a baseline experiment, then fix the behavior and run another experiment to compare against the baseline.
- Use code when a check is deterministic, such as the arguments a tool was called with — code is essentially free, fast, and gives the same answer every time — and use an LLM judge for subjective questions such as tone or whether a recommendation makes sense for a user.
- An LLM judge should only be trusted after checking it against your own labels: label a set of traces yourself, run the judge on the same traces, examine disagreements, add any previously undefined rule or policy to the judge prompt, and run it again.
- Offline evals run the agent on a dataset before shipping a change, while online evals grade production traffic as it comes in, usually with no reference output, and failures caught online should become examples in the offline dataset.
- Multi-turn conversations should be graded as a whole thread, since every turn can look fine while the conversation fails — for example when the agent loses a detail the user gave early on — and LangSmith groups turns on a shared thread ID for a thread evaluator that grades the conversation once it goes idle.
- Online eval costs are kept down by running code checks on every trace and running judges only on a sample, filtering to traces where failures are expected or sampling a percentage at high volume, or using a judge with a cheaper model such as a decision model.
- A benchmark is a set of tasks, each with an instruction, an environment, and a test of the end state, run by Harbor in its own sandbox and logged to LangSmith as an experiment for comparing scores across versions; evals can also run in CI on every pull request, failing the check if a score drops below a set minimum.
---
## Module 0: Getting Started

The chunk lists the following Module 0 sections, without providing their lesson bodies:

| # | Section |
|---|---|
| 1 | Introduction |
| 2 | Set Up |
| 3 | Meet the Agent |
| 4 | What is an Eval? |
| 5 | Module 0 Feedback |

## Course outline

### About this course

| Attribute | Value |
|---|---|
| Price | Free |
| Lessons | 27 lessons |
| Content length | 2 hours of content |

### Module 1: Eval Fundamentals

- Datasets
- Evaluators
- Experiments
- Code Evaluators
- LLM-as-Judge
- Decision Models
- Evals in CI
- Module 1 Feedback

### Module 2: Advanced Evals

- Pairwise Evals
- Multimodal
- Sandboxed Evals
- RebookBench
- Module 2 Feedback

### Module 3: Evals in Production

- What Changes in Production
- Online Evaluators
- Aligning Your Judge
- Dashboards and Alerts
- Keeping Costs Down
- Online to Offline
- Wrap Up
- Module 3 Feedback

### Capstone

- Capstone - Build a Benchmark

## Frequently asked questions

### Where should I start if my agent has no evals?

> "If you’re just starting out, we recommend reading about 20 to 30 traces and group what went wrong into failure categories. Choose a category to focus on first, turn those traces into a dataset, and run a baseline experiment. Then try fixing the behavior and run another experiment to check for improvement by comparing against the baseline. Module 0 and Module 1 follow these steps."

### When should I use a code check and when should I use an LLM judge?

> "Use code when your check is deterministic, like the arguments a tool was called with. Code is essentially free, fast, and gives the same answer every time. Use a judge for subjective questions, like tone or whether a recommendation makes sense for a user."

### Can I trust an LLM judge?

> "Only after you check it against your own labels. Label a set of traces yourself, run the judge on the same traces, and look at where you disagree. Disagreements often come from a rule or policy your team never clearly defined. Add that rule to the judge prompt and run it again. Module 3 covers this in 3.3."

### What’s the difference between offline and online evals?

> "Offline evals run your agent on a dataset before you ship a change. Online evals grade production traffic as it comes in, usually with no reference output. You need both. Failures you catch online become examples in your offline dataset, so the same failure gets caught before the next release."

### How do I evaluate a conversation with many turns?

> "Grade the whole thread. Every turn can look fine while the conversation as a whole fails, for example when the user gives a detail early on and the agent loses it a few turns later. LangSmith groups the turns on a shared thread ID. A thread evaluator grades the conversation once it goes idle."

### How do I keep online evals from getting expensive?

> "Run code checks on every trace, and run judges on a sample of traces. Filter to the traces where you expect failures, or sample a percentage at high volume. You can also use a judge that uses a cheaper model, like a decision model."

### What is a benchmark?

> "A benchmark is a set of tasks. Each task has an instruction, an environment, and a test that checks the end state. Harbor runs each task in its own sandbox and logs the run to LangSmith as an experiment, so you can compare scores across versions."

### Can evals run in CI?

> "Yes! Run your dataset on every pull request and fail the check if a score drops below a minimum you set. Lesson 1.7 shows a GitHub Action that does this and blocks the merge."

**Covers:** Module 0: Getting Started — course introduction, setup, meeting the agent, and what an eval is; course outline for Modules 1–3 and the Capstone; About this course FAQ.
