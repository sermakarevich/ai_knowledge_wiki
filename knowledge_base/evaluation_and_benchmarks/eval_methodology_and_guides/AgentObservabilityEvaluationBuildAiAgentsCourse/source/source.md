# Agent Observability & Evaluation: Build AI Agents Course
Source: https://academy.langchain.com/courses/improving-agents-with-evals
Kind: article
Fetched: 2026-12-17T09:15:06.066347+00:00
Tool: urllib

Agent Observability & Evaluation: Build AI Agents Course

Sign In

Register

Enroll for free

Watch Intro Video

###  Module 0: Getting Started

Introduction

Set Up

Meet the Agent

What is an Eval?

Module 0 Feedback

###  Module 1: Eval Fundamentals

Datasets

Evaluators

Experiments

Code Evaluators

LLM-as-Judge

Decision Models

Evals in CI

Module 1 Feedback

###  Module 2: Advanced Evals

Pairwise Evals

Multimodal

Sandboxed Evals

RebookBench

Module 2 Feedback

###  Module 3: Evals in Production

What Changes in Production

Online Evaluators

Aligning Your Judge

Dashboards and Alerts

Keeping Costs Down

Online to Offline

Wrap Up

Module 3 Feedback

###  Capstone

Capstone - Build a Benchmark

###  About this course

Free

            27 lessons

2 hours of content

                      Where should I start if my agent has no evals?

If you’re just starting out, we recommend reading about 20 to 30 traces and group what went wrong into failure categories. Choose a category to focus on first, turn those traces into a dataset, and run a baseline experiment. Then try fixing the behavior and run another experiment to check for improvement by comparing against the baseline. Module 0 and Module 1 follow these steps.

                      When should I use a code check and when should I use an LLM judge?

Use code when your check is deterministic, like the arguments a tool was called with. Code is essentially free, fast, and gives the same answer every time. Use a judge for subjective questions, like tone or whether a recommendation makes sense for a user.

                      Can I trust an LLM judge?

Only after you check it against your own labels. Label a set of traces yourself, run the judge on the same traces, and look at where you disagree. Disagreements often come from a rule or policy your team never clearly defined. Add that rule to the judge prompt and run it again. Module 3 covers this in 3.3.

                      What’s the difference between offline and online evals?

Offline evals run your agent on a dataset before you ship a change. Online evals grade production traffic as it comes in, usually with no reference output. You need both. Failures you catch online become examples in your offline dataset, so the same failure gets caught before the next release.

                      How do I evaluate a conversation with many turns?

Grade the whole thread. Every turn can look fine while the conversation as a whole fails, for example when the user gives a detail early on and the agent loses it a few turns later. LangSmith groups the turns on a shared thread ID. A thread evaluator grades the conversation once it goes idle.

                      How do I keep online evals from getting expensive?

Run code checks on every trace, and run judges on a sample of traces. Filter to the traces where you expect failures, or sample a percentage at high volume. You can also use a judge that uses a cheaper model, like a decision model.

                      What is a benchmark?

A benchmark is a set of tasks. Each task has an instruction, an environment, and a test that checks the end state. Harbor runs each task in its own sandbox and logs the run to LangSmith as an experiment, so you can compare scores across versions.

                      Can evals run in CI?

Yes! Run your dataset on every pull request and fail the check if a score drops below a minimum you set. Lesson 1.7 shows a GitHub Action that does this and blocks the merge.

                Request a workshop
