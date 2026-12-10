---
type: research
title: "Mem0: Building Production-Ready AI Agents with Scalable Long-Term Memory"
description: "Mem0 and Mem0g, an LLM-driven long-term memory layer for agents, evaluated on LOCOMO against RAG, full-context, Zep, LangMem and OpenAI memory on accuracy, latency and token cost."
generated:
  by: claude/claude-sonnet-5-5
  at: 2026-10-07T03:21:00Z
sources:
  - id: original
    resource: https://arxiv.org/abs/2504.19413
  - id: local-copy
    resource: source/source.md
tags: [agent-memory, long-term-memory, llm-agents, rag, benchmarks]
---

# Mem0: Building Production-Ready AI Agents with Scalable Long-Term Memory

Chatbots forget earlier conversations once the history outgrows the context window. Mem0 reads each conversation, extracts key facts and keeps them up to date with ADD, UPDATE, DELETE or NOOP decisions, while Mem0g stores the same facts as a graph. On the LOCOMO benchmark both beat other memory systems and cut latency and token cost sharply compared with feeding the full conversation.

## How to work through this

1. Read the [summary](summary.md) (about 2 minutes) for the problem, ideas and results.
2. Read the [digest](digest.md) (about 10 minutes) for the key points of every wiki page.
3. Open the wiki pages below when you need detail on one part of the paper.

## Read This Folder

- [summary](summary.md): short overview of the paper
- [digest](digest.md): one-sentence summaries and key points of all wiki pages
- [explainer](explainer.md): plain-language explanation
- [critical_thinking](critical_thinking.md): strengths, limits and open questions
- [questions](questions.md): retrieval practice questions with answers
- [x_post](x_post.md): draft post for X about this source

## Wiki

| Page | Covers |
|---|---|
| [01](wiki/01-intro-and-motivation.md) | Title, abstract and introduction: why fixed context windows fail and what Mem0 claims |
| [02](wiki/02-related-work-and-mem0-architecture.md) | Mem0 extraction and update phases (ADD, UPDATE, DELETE, NOOP) and the start of Mem0g |
| [03](wiki/03-graph-memory-mem0g.md) | Mem0g graph storage and retrieval, LOCOMO dataset, metrics and first baselines |
| [04](wiki/04-baselines-and-results.md) | OpenAI and Zep baselines and results per LOCOMO question type |
| [05](wiki/05-latency-results.md) | Latency and accuracy trade-offs versus RAG, full-context and other memory systems |
| [06](wiki/06-token-cost-and-conclusion.md) | Token footprint, Zep's operational delays, conclusion and future work |
| [07](wiki/07-appendix-prompts-a.md) | Appendix A: LLM-as-a-Judge prompt and the Mem0 answer-generation prompt |
| [08](wiki/08-appendix-prompts-b.md) | Appendix B and C: answer procedure, ChatGPT prompt, Algorithm 1 and baseline descriptions |

## Original Source

- [arXiv paper](https://arxiv.org/abs/2504.19413)
- [Local copy](source/source.md)
