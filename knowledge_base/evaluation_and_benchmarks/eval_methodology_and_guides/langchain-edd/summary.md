# What Is Eval-Driven Development? How to Improve AI Agents

**Article:** [What Is Eval-Driven Development? How to Improve AI Agents](https://www.langchain.com/blog/what-is-eval-driven-development) — LangChain Blog, November 9, 2026

## Human Readable TL;DR

This article explains a careful way to build computer helpers that answer questions and take actions for people. You first write down exactly what good work looks like for one task at a time. Then you make a small set of test examples before you change anything, so you know where you started. After each change you check all the examples to see what got better and what got worse, and you keep fixing until the work is solid.

## TL;DR

Eval-driven development (EDD) is a three-step loop for improving AI agents: define what good looks like for one behavior, write the eval before building, and then make a change and compare experiments to hill-climb toward better performance. Because agent outputs vary, admit more than one correct answer, and depend on self-chosen tool steps, evals replace traditional tests by scoring runs across a set of examples with code checks or LLM judges. The article walks through an internal docs agent adding a create_ticket tool, showing how a baseline experiment, side-by-side comparison, trace debugging, and a held-out set catch regressions and overfitting. It closes by moving evals into automated checks and production monitoring so regressions are caught before release and live failures become new test examples.

---

## Problem & Motivation

Manual prompt-then-try iteration works at first when errors are obvious, but over time it becomes increasingly difficult to know whether the most recent change made an agent better or worse. EDD solves this by giving teams a consistent set of metrics to measure agent performance against and guide decision making. The problem is sharper for agents than for traditional software because outputs vary from run to run even for the same question, more than one natural-language answer can be correct despite different phrasing, and the agent chooses its own steps so it can call an unneeded tool or skip a needed one and still reach the right answer. Without a stable measurement loop, a fix for one case silently breaks another and faster shipping only increases the risk of untested changes reaching users.

## Main Original Ideas

1. **Define what good looks like for one behavior at a time.** Work starts from a product requirements document listing behaviors the agent must handle, then narrows to a single behavior from a planned feature or a past failure so each change has a narrow hill-climbing target. Before writing code the team writes a short pass-or-fail spec covering when the behavior should happen, what the agent should do, what it should not do, and which existing behaviors must keep working.

2. **Write the eval before you build, borrowing from test-driven development.** The eval becomes the definition of success and the agent is built toward it, with the initial run expected to fail where capability does not yet exist. The dataset is a collection of examples with inputs and optional golden reference outputs, best sourced from real agent runs because users phrase things unpredictably, and each example pairs an input question with the tool the agent should call.

3. **Score flexibly with code evals and LLM judges.** Evals can score any aspect of a run such as the final answer, an action taken, a single step, a full tool-call sequence, or a multi-turn thread, using a deterministic code check where tool choice or state is checkable and an LLM judge where judgment is needed. For agents that change their environment such as coding agents in sandboxes, grading must check the end state left in the system with a clean environment per run, for which the article points to Harbor and Terminal-Bench as the task harness and test pattern.

4. **Hill-climb by comparing experiments and debugging traces.** Each agent change is run over the full dataset and logged as its own experiment in LangSmith so two versions can be compared side-by-side per example, watching both average score and per-example regressions where a fix overwrites working behavior. Reviewing the trace of a failed run, which records every model call and tool call, reveals the cause such as an overly broad tool description, and rerunning the eval provides objective evidence of improvement.

5. **Automate evals in development and extend them to production.** Fast code checks block bad merges while slower LLM-judge evals run nightly or before release, dataset splits narrow iteration to the behavior under work and the full set gates shipping, and pytest and Vitest integration keeps evals next to code on every pull request. In production, online evaluators score sampled live traces, annotation queues add human review and validate judges against people, and dashboards plus trace clustering turn emerging failure patterns into new dataset examples.

## Key Findings

Running a baseline before adding the create_ticket tool showed ticket examples failing as expected while search_docs and web_search examples recorded what already worked, creating the reference for later comparison. After adding the tool, ticket examples passed and the average score rose, but one how-to question regressed from docs search to ticket filing, demonstrating that average gains can hide overwritten good behavior. The trace showed the tool description claimed VPN and laptop issues broadly, so any VPN mention matched, and narrowing the description to requests needing IT action made every example pass. A perfect score on a small tuned set remains suspect because iteration can overfit to phrasing, so a held-out set not inspected during tuning is needed to tell whether gains generalize. In production the dataset from development is necessarily incomplete, so sampled online scoring, human annotation, score and cost and latency dashboards, and clustering of thousands of traces are required to see whether a release helped or hurt and to surface new patterns.

## Suggestions & Future Directions

Tie every eval to a specific change such as a failure being fixed or a feature about to be built rather than adding evals without a purpose, and define success up front as pass or fail instead of loose goals like helpfulness. Always write the eval first and confirm it fails on the current broken version so it cannot pass by design, and review each example rather than only the average before keeping a change. Match eval speed to the workflow, keep judges narrow and pass-or-fail instead of ambiguous numeric scales, and verify each LLM judge against human scores through annotation before relying on it. For readers going further, the article points to published Deep Agents evals, LangSmith evaluation guides, and follow-up material on common eval questions, eval engineering for Deep Agents, and automating eval engineering, alongside a webinar and a LangChain Academy course on LangSmith.

## Authors & Institutions

The article is by Divya Santhanam and published by LangChain on the LangChain Blog, describing practices and tooling built around LangSmith, LangSmith Engine, and Deep Agents with references to the open-source Harbor harness behind Terminal-Bench.
