# LLM and Agent Evaluation | MLflow AI Platform

**Article:** [LLM and Agent Evaluation | MLflow AI Platform](https://mlflow.org/docs/latest/genai/eval-monitor/) — MLflow Docs, 2026

## Human Readable TL;DR

Building smart chat programs that answer questions and do tasks is hard to get right, because small changes can make answers worse without anyone noticing. This guide shows how MLflow helps teams test those programs in an organized way, collect comments from real users, and check quality automatically. It also explains how to watch the programs once they are live to see how fast they run, how much they cost, and where they make mistakes.

## TL;DR

MLflow frames Evaluation-Driven Development as the core practice for building high-quality LLM applications and agents, covering the full loop from development to production. The platform centers on evaluation datasets as a centralized store for test inputs and expected results, human feedback attached to traces with user and revision metadata, built-in and custom LLM-as-a-judge scorers for automated quality checks, systematic evaluation tracking for team review, and production monitoring with tracing for latency, cost, and quality. Each evaluation is defined by three parts — a dataset with inputs and expectations, scorers that encode the quality criteria, and a predict function that generates outputs — and results are reviewed in the MLflow UI under Runs, with a public demo available via demo.mlflow.org or `uvx mlflow demo`.

---

## Problem & Motivation

Building reliable language-model applications and agents is difficult because quality is hard to define and easy to lose: manual checks are slow, need expert time, and do not scale as prompts, models, and tools keep changing. The article argues that teams need a systematic way to measure and protect quality from early testing through live use, so that improvements can be compared fairly and problems can be found before users feel them. MLflow is presented as an open platform for this work, giving teams one place to keep test data, record what people think of the answers, run repeated checks, and watch live behavior for slowdowns and rising costs.

## Main Original Ideas

1. **Evaluation-Driven Development as a practice:** the article names systematic testing and measurement before and during building as the way to get high-quality assistants and agents, with MLflow supporting each step from test data to live monitoring.

2. **Evaluation Datasets as a shared test store:** test questions, correct answers, and other check data are kept together in one managed place so that testing changes from one-off tries into repeatable checks that the whole team can use.

3. **Human feedback tied to runs:** comments and ratings from users and experts are saved together with the full record of what the program did, including who gave the feedback, when it was given, and how it was changed, so that real-world experience feeds back into improvements.

4. **Automated judges for quality:** ready-made computer reviewers plus tools to build custom reviewers take over much of the slow manual review work, letting teams check answers for correctness and rules such as language or style at larger scale.

5. **Three-part evaluation setup:** every check is built from a dataset of inputs and expected results, reviewers that state the rules, and a function that runs the program on the test inputs, with results stored and compared in MLflow for team work and a live tracing view that records speed and token use at each step to find slow spots and chances to save.

## Key Findings

The guide shows that these pieces work together as a full loop: teams first gather solid test data, then collect human views on real outputs, then use automatic reviewers to extend those views to many more cases, then run full checks and study the results in the MLflow interface. The worked example makes the pattern concrete, using a small set of questions and expected answers, a prediction function that calls a chat model, and reviewers for correctness and for rules such as answering in English, called through a single evaluate call. Production tracing adds the live side of the loop by recording how long each step takes and how many tokens it uses alongside quality measures, which helps teams spot slowdowns, control running costs, and choose where to improve next.

## Suggestions & Future Directions

The article points teams toward trying the flow hands-on through the hosted demo or the local demo command and reviewing runs in the user interface, which lowers the barrier to adopting organized testing. It implies that teams should keep growing their test sets from live traces and human notes so that checks stay close to what users actually ask, and should expand custom automatic reviewers to cover product-specific rules that ready-made checks miss. Continued work on tighter links between live monitoring, test data upkeep, and team review would help close the loop from finding a problem in production to preventing it in the next release.

## Authors & Institutions

MLflow documentation team, MLflow open-source AI platform community.
