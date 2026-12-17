# Agent Observability & Evaluation: Build AI Agents Course

**Article:** [Agent Observability & Evaluation: Build AI Agents Course](https://academy.langchain.com/courses/improving-agents-with-evals) — LangChain Academy, date not stated in the course material

## Human Readable TL;DR

This is a free online course with 27 lessons that takes about two hours in total. It teaches how to check whether an AI assistant is doing its job well and how to fix problems once mistakes are found. Learners start by studying real examples of mistakes, grouping similar mistakes together, and fixing one group at a time while comparing the before and after results. The course ends by showing how to keep checking the assistant after it is released and how to build a lasting set of tests for it.

## TL;DR

The course is a free, 27-lesson, roughly two-hour program from LangChain Academy that moves from evaluation fundamentals through advanced and production evaluations to a capstone benchmark. Its starting workflow is to read 20 to 30 real traces when an agent has no evaluations yet, group failures into categories, turn a chosen category into a dataset, run a baseline experiment, fix the behavior, and run a second experiment for comparison. It distinguishes deterministic code checks, which are free, fast, and repeatable, from LLM judges used for subjective questions, and it warns that a judge should only be trusted after it has been checked against human labels and disagreements have been resolved by making undefined rules explicit. Offline evaluations guard changes before release, online evaluations grade production traffic without a reference output and feed failures back into the offline dataset, multi-turn conversations should be graded as a whole thread, and benchmarks and continuous-integration checks provide version-to-version guardrails.

---

## Problem & Motivation

AI agents can fail in ways that are hard to see from a single interaction, especially when a team has no evaluation dataset and therefore no baseline against which to judge whether a change helped or harmed behavior. The course addresses that starting problem directly: without real examples, a team cannot tell which failures matter most, which checks should be automated, or whether an automated judge agrees with the team's own standards. It also addresses the later problems that appear once basic evaluations exist, namely how to evaluate long conversations whose individual turns may look acceptable while the conversation as a whole fails, how to monitor production traffic without letting evaluation costs grow unchecked, and how to prevent regressions from reaching users when a minimum quality standard is already known.

## Main Original Ideas

1. **Start from observed failures** — When an agent has no evaluations, the recommended first step is to read about 20 to 30 traces, group what went wrong into failure categories, choose one category to focus on first, and turn those traces into a dataset. A baseline experiment then establishes current performance, and after a fix another experiment is run so improvement can be judged by comparison rather than by impression.

2. **Match the checker to the question** — Deterministic checks should be written in code, for example when verifying the arguments a tool was called with, because code is essentially free, fast, and returns the same answer every time. Subjective questions, such as tone or whether a recommendation makes sense for a user, should instead be handled by an LLM judge.

3. **Align the judge before trusting it** — An LLM judge becomes trustworthy only after it is checked against human judgement: a set of traces is labelled by hand, the judge is run on the same traces, disagreements are examined, and any rule or policy that was previously undefined is added to the judge prompt before running it again. Disagreement is therefore treated not only as judge error but also as a signal that the team's own policy may never have been stated clearly.

4. **Combine offline and online evaluation** — Offline evaluations run the agent on a dataset before a change is shipped, while online evaluations grade production traffic as it arrives, usually with no reference output. The two are meant to work as a loop, because failures caught online should become examples in the offline dataset so that the same failure is caught before the next release.

5. **Grade the whole conversation thread** — Multi-turn conversations should be evaluated as a whole thread rather than turn by turn, because every turn can look fine while the conversation fails, for example when a detail given early by the user is lost a few turns later. LangSmith supports this by grouping turns under a shared thread ID, with a thread evaluator grading the conversation once it goes idle.

6. **Keep online evaluation affordable** — Online costs are controlled by running code checks on every trace while running judges only on a sample, filtering to traces where failures are expected or sampling a percentage at high volume, or using a cheaper model for judging, such as a decision model.

7. **Use benchmarks and CI as release guardrails** — A benchmark is a set of tasks, each with an instruction, an environment, and a test of the end state, and Harbor runs each task in its own sandbox while logging the run to LangSmith as an experiment so scores can be compared across versions. Evaluations can also run in continuous integration on every pull request and fail the check if a score drops below a set minimum, with lesson 1.7 showing a GitHub Action that blocks the merge.

## Key Findings

The distilled course material presents its guidance as an ordered practice rather than as a set of experimental results, and its central claim is that evaluation should begin from real failures rather than from abstract criteria invented in advance. Reading a small set of traces and grouping them into failure categories gives a team a concrete dataset and a baseline, after which fixes can be assessed by comparing experiments instead of relying on subjective impressions of improvement. The course likewise finds that the choice of evaluator matters: code is preferable wherever the expected answer is deterministic, whereas subjective quality requires an LLM judge whose agreement with human labels has been demonstrated rather than assumed. When human labels and judge outputs disagree, the material suggests that the cause is often an unstated rule or policy, so aligning the judge also clarifies the team's own standards.

The material further presents offline and online evaluation as complementary rather than interchangeable, since offline runs protect a release while online grading observes actual production traffic that may contain failures no dataset anticipated. Feeding online failures back into the offline dataset closes that loop, while grading whole threads addresses failures that only become visible across a conversation, such as an early user detail being forgotten. Finally, the course presents benchmarks logged as comparable experiments and CI runs with a minimum score as ways to turn evaluation from a one-off check into a repeatable guardrail against regressions, with sampling, filtering, code checks on every trace, and cheaper judging models keeping production monitoring economically practical.

## Suggestions & Future Directions

The course's own progression suggests the order in which a team without evaluations should proceed, beginning with Module 0's introduction, setup, and definition of an eval, then Module 1's fundamentals covering datasets, evaluators, experiments, code evaluators, LLM-as-judge, decision models, and evals in CI. From there, Module 2 extends the practice to pairwise evaluations, multimodal evaluation, sandboxed evaluations, and RebookBench, while Module 3 addresses what changes in production through online evaluators, judge alignment, dashboards and alerts, cost control, and the online-to-offline feedback loop. The capstone direction is to build a benchmark of the team's own, so the longer-term goal is a durable evaluation system that combines pre-release datasets, CI gates, production monitoring, and curated regression examples rather than a single evaluation run.

## Authors & Institutions

The wiki material names no individual authors and gives no publication date, so this summary does not attribute the course to specific people. The course is presented through LangChain Academy at the URL given above, and the material references LangSmith as the platform that groups conversation threads, runs thread evaluators, and logs benchmark runs as experiments, Harbor as the tool that runs each benchmark task in its own sandbox, and a GitHub Action in lesson 1.7 as the example mechanism for blocking a merge when an evaluation score falls below its minimum.
