---
type: Research Index
title: Monitoring - Claude Code Docs
description: How Claude Code exports usage, cost and tool-activity telemetry (metrics, events, traces) through OpenTelemetry, and how to configure, attribute and read it.
generated:
  by: claude/claude-sonnet-5-5
  at: 2026-10-06T08:53:00Z
sources:
  - id: original
    resource: https://code.claude.com/docs/en/monitoring-usage
  - id: local-copy
    resource: source/source.md
tags: [claude-code, opentelemetry, monitoring, cost-attribution]
---

# Monitoring - Claude Code Docs

This Anthropic documentation page explains how an organization can see what its developers' Claude Code sessions do and spend. Claude Code exports metrics, events (logs) and optional traces through OpenTelemetry, switched on with environment variables or managed settings. Data can be labeled by team, cost center or repository, and prompt text stays hidden unless you opt in.

## How to work through this

Start with the summary (~2 min) for the big picture. Then read the digest (~10 min) for the key facts of every section. Go to the wiki pages when you need the full detail of one topic, such as an event schema or an exporter variable.

## Read This Folder

- [Summary](summary.md): short overview of the page
- [Digest](digest.md): key facts per wiki page
- [Explainer](explainer.md): plain-language explanation
- [Critical thinking](critical_thinking.md): claims, gaps and verdict
- [Questions](questions.md): retrieval practice
- [X post](x_post.md): draft post for X about this source

## Wiki

| Page | Covers |
|------|--------|
| [01](wiki/01-overview-and-doc-index.md) | Overview of OTel telemetry and the docs index |
| [02](wiki/02-quick-start-and-exporters.md) | Quick start, administrator configuration, exporter variables |
| [03](wiki/03-protocols-and-configuration.md) | Protocols, mTLS, cardinality and beta traces |
| [04](wiki/04-metrics-and-attributes.md) | Tool span attributes, content gating, dynamic headers |
| [05](wiki/05-custom-attributes-and-team-cost-attribution.md) | Custom attributes and team cost attribution |
| [06](wiki/06-workflow-attributes-and-events.md) | Workflow and repository attributes, metrics, event correlation |
| [07](wiki/07-tracing-prompts-and-activity.md) | Tracing prompts and activity, core event schemas |
| [08](wiki/08-api-request-events.md) | API request/response body events and other event schemas |
| [09](wiki/09-plugin-and-skill-events.md) | Plugin, skill, hook and error events |
| [10](wiki/10-hook-and-plugin-events.md) | Hook, compaction, subagent, survey, retention events |
| [11](wiki/11-managed-settings-events.md) | Managed settings telemetry and interpreting monitoring data |
| [12](wiki/12-tool-decision-events-and-usage-notes.md) | Tool decision events, SIEM mapping, backends, privacy flags |

## Original Source

- [Monitoring - Claude Code Docs](https://code.claude.com/docs/en/monitoring-usage)
- [Local copy](source/source.md)
