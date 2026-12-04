---
type: Research Index
title: "Create custom subagents - Claude Code Docs"
description: "Folder index for the Claude Code documentation page on subagents: Markdown-defined specialist agents with their own context, tools, model and permissions."
generated:
  by: claude/claude-sonnet-5-5
  at: 2026-10-05T05:07:00Z
sources:
  - id: original
    resource: https://code.claude.com/docs/en/sub-agents
  - id: local-copy
    resource: source/source.md
tags: [claude-code, subagents, agents, context-engineering, permissions]
---

# Create custom subagents - Claude Code Docs

This is the Claude Code documentation page on subagents. A subagent is a specialist assistant, written as a Markdown file with YAML frontmatter, that runs in its own context window with its own prompt, tools, model and permissions and returns only a summary. The page covers scopes, tool and MCP restrictions, memory, hooks, forks, nesting limits, compaction and resume.

## How to work through this

Start with the [summary](summary.md) (about 2 minutes), then read the [digest](digest.md) (about 10 minutes) for the key points of every section, and open individual wiki pages when you need the detail. Finish with the retrieval questions to test yourself.

## Read This Folder

- [Summary](summary.md): problem, main ideas and TL;DR.
- [Digest](digest.md): the key points of every wiki page in one read.
- [Explainer](explainer.md): a plain-language walkthrough.
- [Critical thinking](critical_thinking.md): limits, risks and open questions.
- [Questions](questions.md): retrieval practice with hidden answers.

## Wiki

| Page | Covers |
|---|---|
| [01](wiki/01-subagents-overview.md) | Overview, built-in agents (Explore, Plan, general-purpose) and quickstart |
| [02](wiki/02-scopes-and-configuration.md) | Project, user, CLI, managed and plugin scopes; hot reload; name collisions |
| [03](wiki/03-models-tools-and-permissions.md) | Frontmatter fields, silently skipped files, model resolution and forcing |
| [04](wiki/04-tool-restrictions-and-mcp.md) | Tool allow/deny lists, background tool limits, MCP scoping, permission modes, skills, memory |
| [05](wiki/05-example-subagents.md) | Persistent memory scopes, hooks, disabling subagents, ways to invoke them |
| [06](wiki/06-prompts-and-invocation.md) | Prompt replacement, `--agent`, foreground vs background, errors, output scanning |
| [07](wiki/07-skills-vs-subagents-and-patterns.md) | Skills vs subagents, nesting depth, concurrency cap, startup context, resume |
| [08](wiki/08-compaction-resume-and-lifecycle.md) | Compaction, forks and four example subagent definitions |
| [09](wiki/09-hook-validation-script.md) | Read-only SQL guard hook script and next steps |

## Original Source

- [Original page](https://code.claude.com/docs/en/sub-agents)
- [Local copy](source/source.md)
