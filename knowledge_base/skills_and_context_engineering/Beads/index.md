---
type: Folder Index
title: "steveyegge/beads"
description: "Index of the research folder on Beads (bd), a Dolt-backed, dependency-aware graph issue tracker that gives AI coding agents persistent memory."
generated:
  by: claude/claude-sonnet-5-5
  at: 2026-10-05T05:18:00Z
sources:
  - id: original
    resource: https://github.com/steveyegge/beads
  - id: local-copy
    resource: source/source.md
tags: [beads, issue-tracker, agent-memory, dolt, coding-agents]
---

# steveyegge/beads

Beads (`bd`) is a command-line issue tracker built for AI coding agents. It keeps work items ("beads") in a Dolt database, links them with typed dependencies, and shows agents which tasks are ready to start. This folder holds a summary, a digest, a 16-page wiki, and review material about the repository.

## How to work through this

1. Read the [summary](summary.md) first (about 2 minutes) for the problem, the approach and the main mechanisms.
2. Read the [digest](digest.md) next (about 10 minutes) for the one-sentence answer and key points of every wiki page.
3. Open the wiki pages below only for the components you need in depth.

## Read This Folder

- [summary](summary.md): short technical analysis of the repository.
- [digest](digest.md): condensed version of all wiki pages.
- [explainer](explainer.md): plain-language explanation for non-experts.
- [critical_thinking](critical_thinking.md): strengths, weaknesses and open doubts.
- [questions](questions.md): retrieval questions for self-testing.

## Wiki

| Page | Covers |
|------|--------|
| [01](wiki/01-overview.md) | README: what Beads is and why it replaces markdown plans |
| [02](wiki/02-backend.md) | Public `backend` package for storage backends, and `.github` CI and release automation |
| [03](wiki/03-cmd-cli.md) | `beadserrors` error vocabulary and the cobra-based `bd` CLI in `cmd/bd` |
| [04](wiki/04-internal-and-integrations.md) | MCP server, Claude Code and Junie integrations, and the `internal/` Go tree |
| [05](wiki/05-issueops-and-journalops.md) | Role interfaces for atomic issue mutations and the read-only mutation journal |
| [06](wiki/06-memoryops-and-npm-package.md) | Keyed-note memory contract and the `@beads/bd` npm wrapper |
| [07](wiki/07-schema-and-scripts.md) | Public schema wrapper and the release, CI and migration scripts |
| [08](wiki/08-plugins-and-release-gates.md) | Shared Claude/Codex/Copilot plugin and archived release-gate verdicts |
| [09](wiki/09-agent-and-beads-dirs.md) | Dolt merge-conflict runbook and the release formula |
| [10](wiki/10-claude-plugin.md) | `.claude` hooks and skills, and the local plugin marketplace |
| [11](wiki/11-docs-and-engdocs.md) | User docs site and maintainer architecture and testing docs |
| [12](wiki/12-examples-and-format.md) | Runnable integration examples and the public `format` package |
| [13](wiki/13-devcontainer-and-githooks.md) | Dev container setup and the repo's git hooks |
| [14](wiki/14-test-and-tests.md) | Guard tests and differential test harnesses |
| [15](wiki/15-third-party-and-tools.md) | Dolt module patches for Bazel and the Bazel test tooling |
| [16](wiki/16-winget-and-top-level-files.md) | winget manifests, build and release config, and the root Go package |

## Original Source

- Original repository: [https://github.com/steveyegge/beads](https://github.com/steveyegge/beads)
- Local copy: [source/source.md](source/source.md)
