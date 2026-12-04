---
type: Repository Index
title: "langchain-ai/langgraph"
description: "Index of notes on langchain-ai/langgraph: a low-level orchestration framework for durable, stateful agents with Pregel execution, checkpoints, memory, prebuilt agents, CLI deployment, and repo automation."
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-08T09:18:23Z
sources:
  - id: original
    resource: https://github.com/langchain-ai/langgraph
  - id: local-copy
    resource: source/source.md
tags: [agent-orchestration, durable-execution, stateful-agents, checkpointing]
---

# langchain-ai/langgraph

LangGraph is a low-level orchestration framework for building, managing, and deploying long-running, stateful agents with durable execution, human-in-the-loop oversight, and persistent memory. This folder distills the repository into a technical summary, a per-component digest, and six wiki pages covering the runtime libraries, examples, docs shim, repo automation, and root files. Start here to find the fastest path to any claim or detail.

## How to work through this

Start with the summary (about 2 minutes), then read the digest (about 10 minutes) for the one-sentence takeaway and key points of each component. Open individual wiki pages when you need the detail on one part of the repo, and use the questions to test yourself afterwards.

## Read This Folder

- [Summary](summary.md): short technical overview of the repository.
- [Digest](digest.md): one-sentence takeaway and key points for every wiki page.
- [Explainer](explainer.md): plain-language walkthrough for non-experts.
- [Critical thinking](critical_thinking.md): strengths, weaknesses and caveats of the claims.
- [Questions](questions.md): retrieval-practice questions with answers.
- [X post](x_post.md): the draft post for X about this source.

## Wiki

| Page | Covers |
|------|--------|
| [01](wiki/01-overview.md) | Overview: low-level stateful-agent framework, install, durable execution, human-in-the-loop, memory, LangSmith and deployment |
| [02](wiki/02-libs.md) | Runtime libraries: Pregel engine, checkpoint persistence and store, prebuilt agents, CLI, and deployment-server SDK |
| [03](wiki/03-examples.md) | Archival examples: moved notebook stubs, chat-simulation helper, and Postgres DeltaChannel recovery tool |
| [04](wiki/04-docs.md) | Docs redirect shim: redirect-site generator, fallback URLs, and llms.txt index |
| [05](wiki/05-github.md) | Repo automation: issue and PR templates, path-filtered CI, releases, benchmarks, and external-contributor gating |
| [06](wiki/06-top-level-files.md) | Root support files: gitignore rules, markdown lint config, and monorepo contributor instructions |

## Original Source

- [Original repository (GitHub)](https://github.com/langchain-ai/langgraph)
- [Local copy](source/source.md)
