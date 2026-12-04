---
type: Wiki Index
title: llm-wiki · GitHub
description: Karpathy's gist proposing an LLM-maintained, persistent markdown wiki instead of per-question RAG, plus the community comments that add implementations, trust checks and token compression.
generated:
  by: claude/claude-sonnet-5-5
  at: 2026-10-05T05:02:00Z
sources:
  - id: original
    resource: https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f
  - id: local-copy
    resource: source/source.md
tags: [llm-wiki, knowledge-management, rag, agent-memory, context-compression]
---

# llm-wiki · GitHub

Andrej Karpathy's gist argues that an LLM should build and maintain a persistent, interlinked markdown wiki, instead of re-retrieving raw chunks for every question. The gist itself is short and abstract. Most of the material here comes from its comment pages, where people share implementations, lessons about trust and lookup, and tools that shrink token cost.

## How to work through this

1. Read the [summary](summary.md) (about 2 minutes) for the idea and the headline numbers.
2. Read the [digest](digest.md) (about 10 minutes) for every wiki page's one-sentence takeaway and key points.
3. Open the wiki pages below for the detail on a thread you care about, and use the [questions](questions.md) to test yourself.

## Read This Folder

- [Summary](summary.md): plain-language TL;DR, ideas, findings and open questions.
- [Digest](digest.md): one section per wiki page, plus the argument in short.
- [Explainer](explainer.md): the ideas explained step by step for non-experts.
- [Critical thinking](critical_thinking.md): what is and is not backed up by evidence.
- [Questions](questions.md): retrieval-practice questions with hidden answers.

## Wiki

| Page | Covers |
|------|--------|
| [01](wiki/01-karpathy-llm-wiki-idea.md) | The core idea: three layers, ingest/query/lint, index.md and log.md, qmd |
| [02](wiki/02-why-this-works.md) | Why bookkeeping makes LLM wikis viable, the Memex link, first comments |
| [03](wiki/03-stale-check-in-a-repo.md) | `lnk stale` thread, OpenCode requests, Curated Thoughts, Synapse MCP |
| [04](wiki/04-comments-implementations-a.md) | Write-time conflict resolution, graph-backed index, LongMemEval and ECT-QA results |
| [05](wiki/05-comments-implementations-b.md) | Real uses and lessons: agents not consulting the wiki, trust, capture bots |
| [06](wiki/06-comments-implementations-c.md) | sqz: pre-injection compression of coding-agent tool output |
| [07](wiki/07-compress-any-mcp-server.md) | `sqz-mcp` proxy, lazy tool descriptions, dedup and honest cost accounting |
| [08](wiki/08-comments-implementations-d.md) | Jev/OpenJev classifier pitch and the emailed sqz README |
| [09](wiki/09-install-and-usage-commands.md) | sqz install, hooks, `doctor`, `discover`, CLI and dedup workarounds |
| [10](wiki/10-sqz-mcp-tools-list.md) | `sqz recall`, stats, regret signals, six compression stages, privacy |
| [11](wiki/11-obelyth-cortex-quote-checking.md) | Obelyth Cortex: model-free quote checking against git commits |

## Original Source

- [llm-wiki · GitHub](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)
- [Local copy](source/source.md)
