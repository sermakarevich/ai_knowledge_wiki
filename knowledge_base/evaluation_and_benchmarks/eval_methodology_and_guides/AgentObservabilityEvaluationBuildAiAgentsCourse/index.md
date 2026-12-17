---
type: index
title: "Agent Observability & Evaluation: Build AI Agents Course"
description: "Index for the distilled LangChain Academy course on evaluating AI agents, from trace-driven failure analysis and judge alignment to offline and online evaluation, benchmarks, and CI guardrails."
generated:
  by: claude/muse-ember-1.1
  at: 2026-12-17T09:56:50Z
sources:
  - id: original
    resource: https://academy.langchain.com/courses/improving-agents-with-evals
  - id: local-copy
    resource: source/source.md
tags:
  - agent-evaluation
  - observability
  - llm-evals
  - langchain
---

# Agent Observability & Evaluation: Build AI Agents Course

This folder distils LangChain Academy's free, 27-lesson course on checking whether an AI agent does its job well and fixing failures once they are found. It follows a trace-first workflow — read real runs, group failures, build a dataset and baseline, then compare before and after — and extends that loop to judge alignment, whole-thread grading, production monitoring, benchmarks, and CI gates.

## How to work through this

Work in this order: summary (~2 min) → beginner (~5 min) → intermediate (~10 min) → expert (~10 min) → wiki pages. The summary gives the whole course at a glance, the beginner and intermediate pages rebuild it step by step at increasing depth, the expert page tests its claims and limits, and the wiki pages hold the module-by-module course notes.

## Read This Folder

- [Summary](summary.md) — the shortest account: what the course covers, its seven main ideas, and key findings, from starting with 20 to 30 real traces to using benchmarks and CI as release guardrails.
- [Beginner](beginner.md) — the same workflow in plain steps, with every term defined in ordinary words and a jargon decoder at the end.
- [Intermediate](intermediate.md) — the mechanism in depth: why start from observed failures, how code checks and LLM judges divide the work, and how offline and online evaluation form a loop.
- [Expert](expert.md) — a critical check of the claims: what is supported, what is repackaged established practice, and the blind spots around evidence, sampling, judge drift, gate statistics, privacy, and vendor framing.

## Wiki

| Page | Covers |
|---|---|
| [01](wiki/01-module-0-getting-started.md) | Module 0: Getting Started — course introduction, setup, meeting the agent, and what an eval is; the full course outline for Modules 1–3 and the Capstone; and the course FAQ on starting evals, code checks vs LLM judges, offline vs online evals, whole-thread grading, costs, benchmarks, and CI. |

## Original Source

- Original course: [Agent Observability & Evaluation: Build AI Agents Course](https://academy.langchain.com/courses/improving-agents-with-evals)
- Local copy: [source.md](source/source.md)
