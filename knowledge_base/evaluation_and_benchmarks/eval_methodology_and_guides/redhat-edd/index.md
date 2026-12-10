---
type: index
title: 'Eval-driven development: Build and evaluate reliable AI agents | Red Hat DeveloperRed Hat'
description: Folder index for the Red Hat Developer eval-driven development article — 8-stage eval journey, DeepEval LLM-as-judge, and CI nightly runs.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-11-13T08:00:42Z
sources:
  - id: original
    resource: https://developers.redhat.com/articles/2026/03/23/eval-driven-development-build-evaluate-ai-agents
  - id: local-copy
    resource: source/source.md
tags: [eval-driven-development, ai-agents, llm-evaluation, deepeval]
---

# Eval-driven development: Build and evaluate reliable AI agents | Red Hat DeveloperRed Hat

This folder distills the Red Hat Developer article by Michael Dawson (March 23, 2026) on eval-driven development for the `it-self-service-agent` quickstart. Start here to find the short summary, the verbatim digest, plain-language and critical takes, practice questions, and the four wiki deep-dives.

## How to work through this

1. Read [summary.md](summary.md) (~2 min) for the TL;DR, problem, main ideas, and findings.
2. Read [digest.md](digest.md) (~10 min) for the verbatim key points per wiki page plus the five-move argument.
3. Work through the wiki pages starting with [01](wiki/01-navigation.md) one by one for full detail with quotes and code, then test yourself with [questions.md](questions.md) and the [explainer](explainer.md) / [critical take](critical_thinking.md).

## Read This Folder

- [Summary](summary.md) — TL;DR, problem and motivation, main ideas, findings, and suggestions.
- [Digest](digest.md) — verbatim key points per wiki page plus the argument in five moves.
- [Explainer](explainer.md) — plain-language version: what eval-driven development is, why it matters, how it works.
- [Critical thinking](critical_thinking.md) — claims vs. evidence, repackaging check, blind spots, verdict.
- [Questions](questions.md) — retrieval practice questions with answers covering every wiki page.

## Wiki

| Page | Covers |
|------|--------|
| [01](wiki/01-navigation.md) Navigation | Article header, 9-part series context, 8-stage evaluations journey (stage 6 current); site nav boilerplate |
| [02](wiki/02-an-example-conversation.md) An example conversation | 9-turn laptop-refresh flow (ServiceNow lookup, RAG options, REQ3520696 ticket); CLI-first testing and JSON predefined scripts |
| [03](wiki/03-evaluating-conversations-with-deepeval.md) Evaluating conversations with DeepEval | DeepEval LLM-as-judge, 15 custom ConversationalGEval metrics, simulator-generated conversations, 11 known-bad cases and judge-model rule |
| [04](wiki/04-the-complete-flow.md) The complete flow | `evaluate.py` harness, GitHub CI nightly and soak runs, token cost ($0.64 sample), top-10 practices and quickstart path |

## Original Source

- Article: [Eval-driven development: Build and evaluate reliable AI agents | Red Hat DeveloperRed Hat](https://developers.redhat.com/articles/2026/03/23/eval-driven-development-build-evaluate-ai-agents)
- Local copy: [source/source.md](source/source.md)
