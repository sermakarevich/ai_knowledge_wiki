---
type: index
title: "Agensh: Scaling Organizational Intelligence to 1,024 Agents"
description: "Folder index for the Agensh paper: orchestrator-free gather-claim-act-verify-merge loop, scaling to 1,024 agents, and emergent cooperation."
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-09-28T13:41:05Z
sources:
  - id: original
    resource: https://arxiv.org/pdf/2609.26781
  - id: local-copy
    resource: source/source.md
tags: [multi-agent-systems, self-organization, agent-scaling, program-synthesis]
---

# Agensh: Scaling Organizational Intelligence to 1,024 Agents

Agensh replaces the central orchestrator with identical peer workers that self-organize through an asynchronous gather–claim–act–verify–merge loop over shared workspace, messaging, and typed-context infrastructure. Scaling from 1 to 128 agents lifts mean ProgramBench test-pass rates ~49%, and to 1,024 agents on pandoc from 33.89% to 55.06%, with reviewer, integrator, and protocol roles emerging purely from scale. This folder holds a 2-minute summary, a 10-minute digest, five wiki pages, a plain-language explainer, critical analysis, and retrieval questions.

## How to work through this

1. Start with the [summary](summary.md) (~2 min) for the TL;DR, headline numbers, and main ideas.
2. Read the [digest](digest.md) (~10 min) for the full argument in five sections with key points.
3. Go deep into the [wiki pages](#wiki) in order, then check understanding with [questions](questions.md); use [explainer](explainer.md) for intuition and [critical_thinking](critical_thinking.md) for claims-vs-evidence scrutiny.

## Read This Folder

- [Summary](summary.md) — TL;DR, problem and motivation, main ideas, key findings, future directions.
- [Digest](digest.md) — condensed key points for all five wiki pages plus the argument in five moves.
- [Explainer](explainer.md) — plain-language walkthrough: what it is, why it matters, how the loop works, where to use it.
- [Critical thinking](critical_thinking.md) — claims vs. evidence, novelty, weaknesses, applicability, verdict.
- [Questions](questions.md) — ten retrieval-practice questions with answers covering every wiki page.

## Wiki

| Page | Covers |
|------|--------|
| [01](wiki/01-agensh-overview.md) — Agensh: Scaling Organizational Intelligence to 1,024 | Paper title/abstract, Figures 1–3 captions, Section 1 Introduction, start of Section 2 up to §2.1 loop header |
| [02](wiki/02-cooperation-loop-and-infrastructure.md) — Cooperation Loop and Infrastructure | Worker cooperation-loop steps 1–5 through §2.2 organization infrastructure, §2.3 implementation, and §3–3.1 scaling results (pp. 3–5 of source) |
| [03](wiki/03-scaling-results-and-emergent-cooperation.md) — Scaling Results and Emergent Self-Organized Cooperation | Table 1 (five hardest ProgramBench tasks) through Conclusion scaling numbers; emergent-cooperation observations at 8 / 32 / 128 / 1,024 agents |
| [04](wiki/04-worker-prompt.md) — Worker Prompt (1,024-Agent Configuration) | Appendix A, Worker Prompt for the 1,024-agent configuration (pp. 10–12), plus refs [15]–[24] |
| [05](wiki/05-runtime-and-experiment-details.md) — Runtime and Experiment Details: Working with the Tools | Chunk section "Working with the tools" (events, work cycle), Appendix B.1 event-driven runtime, B.2 shared-context delivery, Appendix C experiment details |

## Original Source

- ArXiv PDF: [Agensh: Scaling Organizational Intelligence to 1,024 Agents](https://arxiv.org/pdf/2609.26781)
- Local copy: [source/source.md](source/source.md)
