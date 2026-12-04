---
type: index
title: "anthropics/claude-agent-sdk-python"
description: "Python SDK wrapping the Claude Code CLI with one-shot query(), stateful ClaudeSDKClient, in-process MCP tools, hooks, and session stores."
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-10T05:12:29Z
sources:
  - id: original
    resource: https://github.com/anthropics/claude-agent-sdk-python
  - id: local-copy
    resource: source/source.md
tags: [claude-agent-sdk, python-sdk, claude-code, agent-loop]
---

# anthropics/claude-agent-sdk-python

This folder distills the Python Agent SDK (v0.2.165): a thin typed runtime over a bundled Claude Code CLI subprocess. Start with the summary for the architecture, use the digest for per-area detail, then go deep in the wiki pages for files, options, and tests.

## How to work through this

1. Read [summary](summary.md) (~2 min) for the overview, architecture, message protocol, and gotchas.
2. Read [digest](digest.md) (~10 min) for per-area key points across all nine wiki pages.
3. Go deep in the [wiki pages](#wiki) below for full file-level evidence, then test yourself with [questions](questions.md).

## Read This Folder

- [Summary](summary.md) — technical analysis: architecture, protocol, pipeline, key files, limits.
- [Digest](digest.md) — per-area key points, one section per wiki page.
- [Explainer](explainer.md) — guided explanation of the SDK.
- [Critical thinking](critical_thinking.md) — strengths, weaknesses, and open questions.
- [Questions](questions.md) — retrieval practice, at least one question per wiki page.
- [X post](x_post.md) — the draft post for X about this source.

## Wiki

| Page | Covers |
| --- | --- |
| [01](wiki/01-overview.md) | Overview: query()/ClaudeSDKClient, MCP tools, hooks, types and errors |
| [02](wiki/02-claude.md) | .claude/: test agent, slash commands, settings hooks, verify skill |
| [03](wiki/03-github.md) | .github/: OIDC auth, egress firewall, hardening checks, CI workflows |
| [04](wiki/04-e2e-tests.md) | e2e-tests/: live API/CLI checks for agents, hooks, MCP, streaming, sessions |
| [05](wiki/05-examples.md) | examples/: runnable patterns for agents, hooks, MCP, streaming, session stores |
| [06](wiki/06-scripts.md) | scripts/: version pinning, CLI download, wheel build, maintenance helpers |
| [07](wiki/07-src.md) | src/: CLI subprocess runtime, control protocol, MCP bridges, session persistence |
| [08](wiki/08-tests.md) | tests/: mocked and backend-parametrized contract checks for lifecycle and parsing |
| [09](wiki/09-top-level-files.md) | Top-level files: contributor workflow, packaging, Docker test setup, releases |

## Original Source

- Upstream: [anthropics/claude-agent-sdk-python](https://github.com/anthropics/claude-agent-sdk-python)
- Local copy: [source/source.md](source/source.md)
