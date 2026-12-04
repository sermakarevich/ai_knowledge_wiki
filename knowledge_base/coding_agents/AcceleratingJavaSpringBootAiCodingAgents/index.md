---
type: index
title: Accelerating Java and Spring Boot Web App Development with AI Coding Agents — Repository Practices for the Claude Code and Codex Era
description: Folder index for the CodeNote playbook on shaping Spring Boot repositories — readable design, unified agent instructions, and mechanical CI guardrails — so AI coding agents produce fast, type-safe, auditable output.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-30T07:04:27Z
sources:
  - id: original
    resource: https://codenote.pages.dev/en/posts/java-spring-boot-ai-coding-agents-acceleration/
  - id: local-copy
    resource: source/source.md
tags: [spring-boot, java, ai-coding-agents, repository-practices]
---

# Accelerating Java and Spring Boot Web App Development with AI Coding Agents — Repository Practices for the Claude Code and Codex Era

This folder distills a CodeNote playbook (January 2026) arguing that repository design — not model choice — drives AI coding-agent outcomes on Spring Boot. Start with the summary for the thesis, use the digest for verbatim key points, then go deep in the wiki pages for the Modulith design, CI guardrails, Testcontainers/TDD loop, and MCP integration.

## How to work through this

1. Read [Summary](summary.md) (~2 min) for the TL;DR, problem, and main ideas.
2. Read [Digest](digest.md) (~10 min) for verbatim key points plus the argument in five moves.
3. Go deep in the wiki pages in order ([01](wiki/01-repository-practices-claude-code-codex-era.md) → [02](wiki/02-ai-tests-testcontainers-tdd.md) → [03](wiki/03-references.md)), then check [Explainer](explainer.md), [Critical thinking](critical_thinking.md), and [Questions](questions.md).

## Read This Folder

- [Summary](summary.md) — human-readable TL;DR, problem and motivation, main ideas, findings.
- [Digest](digest.md) — verbatim key points per chunk plus the five-move argument.
- [Explainer](explainer.md) — plain-language version of the playbook.
- [Critical thinking](critical_thinking.md) — claims vs. evidence and what is genuinely new.
- [Questions](questions.md) — retrieval practice covering every wiki page.

## Wiki

| Page | Covers |
|---|---|
| [01 — Repository practices, Claude Code and Codex era](wiki/01-repository-practices-claude-code-codex-era.md) | Three-layer stack thesis, Spring Boot 4.0/3.5 + Java 21/25 baseline, Modulith 2.0 with hexagonal modules, unified instruction files, Claude Code skills/subagents/slash commands, CI guardrails with `./gradlew check` |
| [02 — AI tests with Testcontainers and TDD](wiki/02-ai-tests-testcontainers-tdd.md) | Testcontainers `@ServiceConnection`, prescribed test slices, `/tdd` loop, Gradle cache and continuous-build feedback loop, Spring AI 1.1 MCP server, Java/Spring-specific shipping gaps and credential isolation |
| [03 — References](wiki/03-references.md) | The article's eleven-entry reference list (Spring Boot, Modulith, Spring AI, Claude Code, Codex, AGENTS.md, ArchUnit, Testcontainers, Spotless, Lefthook, MCP) |

## Original Source

- Original article: https://codenote.pages.dev/en/posts/java-spring-boot-ai-coding-agents-acceleration/
- Local copy: [source/source.md](source/source.md)
