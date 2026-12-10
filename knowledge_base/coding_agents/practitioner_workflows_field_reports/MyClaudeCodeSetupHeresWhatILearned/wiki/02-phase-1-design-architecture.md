[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Phase 1: Design & Architecture
**In one sentence:** Phase 1 establishes design boundaries with slash commands that produce concrete artifacts, then iterates on them with agents, silent skills, MCP grounding, and always-loaded rules until the design is solid.
## Key points
- Start with slash commands to establish design boundaries, then iterate with agents and skills rather than holding vague conversations.
- Slash commands produce concrete, iterable artifacts: DDD artifacts, architectural diagrams, API contracts, ADRs, database design, and ERDs.
- Agents refine the design by challenging assumptions, identifying missing NFRs, normalizing schemas, and proposing database choice, tech stack, and deployment topology.
- Skills activate silently by Claude based on context and task type, feeding the right templates and patterns into every response without being asked.
- MCP servers ground designs in reality — `context7` checks current tech stack and framework capabilities so architecture does not depend on deprecated APIs.
- Always-loaded rules enforce cross-phase behaviors: no silent failures, surface assumptions before coding, and verify before claiming "done".
- The iteration cycle that used to take days of back-and-forth now takes minutes, because agents challenge assumptions, skills inject proven patterns, and MCP servers verify against live docs before committing.
---
## Slash commands set the foundation
**Covers:** Phase 1: Design & Architecture — slash-command artifacts

Slash commands set the foundation: produces DDD artifacts, Architectural diagrams, API contracts, and ADRs, plus database design and ERDs. These commands give a concrete artifact to iterate on rather than vague conversation.

| Artifact type | Examples from chunk |
|---|---|
| Domain / architecture | DDD artifacts, Architectural diagrams, ADRs |
| Contracts / data | API contracts, Database design, ERDs |

## Agents refine the design
**Covers:** Phase 1: Design & Architecture — agent iteration

Agents refine the design: challenges assumptions, identifies missing NFRs, normalizes schemas, choice of database, tech stack and proposes deployment topology. The workflow is back-and-forth until the design is solid.

## Skills, MCP servers, and rules
**Covers:** Phase 1: Design & Architecture — skills, MCP, rules

- Skills activate silently by Claude based on context and task type and feed the right templates and patterns into every response without you asking.
- MCP servers ground designs in reality — `context7` checks current tech stack and framework capabilities so your architecture doesn't depend on deprecated APIs.
- Rules (always loaded) enforce behaviors across all phases: no silent failures, surface assumptions before coding, verify before claiming "done."

> "I've always done upfront design, but the iteration cycle used to take days of back-and-forth. Now I can do it in minutes — agents challenge assumptions, skills inject proven patterns, and MCP servers verify against live docs before I commit to anything."

This is one example mix — swap components to match your team's stack and workflow.
