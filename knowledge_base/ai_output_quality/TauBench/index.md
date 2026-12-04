---
type: Index
title: "$τ$-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains"
description: "Study folder for τ-bench, a benchmark where tool-using LM agents talk to a simulated user under a domain policy, scored by final database state and the pass^k reliability metric."
generated:
  by: claude/claude-sonnet-5-5
  at: 2026-10-06T13:57:30Z
sources:
  - id: original
    resource: https://arxiv.org/abs/2406.12045
  - id: local-copy
    resource: source/source.md
tags: [agent-evaluation, tool-use, reliability, benchmarks, customer-service]
---

# $τ$-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains

τ-bench (Sierra, 2024) tests AI agents that act like customer-service staff: they chat with a simulated customer, call database tools and must follow a company policy. Success means the final database matches the single correct state. The paper adds pass^k, which asks whether an agent succeeds on *every* one of k repeated tries, and shows that even gpt-4o is far from reliable.

## How to work through this

Start with the [summary](summary.md) (~2 min), then the [digest](digest.md) (~10 min), then open the wiki pages below for the parts you need.

## Read This Folder

- [Summary](summary.md): plain-language TL;DR, main ideas and findings.
- [Digest](digest.md): one-sentence summary and key points for every wiki page.
- [Explainer](explainer.md): the paper explained in simple terms.
- [Critical thinking](critical_thinking.md): strengths, weaknesses and open questions.
- [Questions](questions.md): retrieval-practice questions with answers.
- [X post](x_post.md): draft post for X about this source.

## Wiki

| Page | Covers |
|---|---|
| [01](wiki/01-overview-and-motivation.md) | Abstract, introduction, Figure 1, start of related work |
| [02](wiki/02-related-work-and-benchmark-design.md) | Related work, POMDP formulation, Table 1, pass^k metric |
| [03](wiki/03-benchmark-construction.md) | Construction stages, domains, main experiments, cost |
| [04](wiki/04-results-and-failure-analysis.md) | Failure analysis, policy ablation, discussion |
| [05](wiki/05-references-and-limitations.md) | References, checklist, Appendix A–B.1 (task difficulty, API table) |
| [06](wiki/06-appendix-retail-policy.md) | Exchange tool code, full retail policy, start of airline policy |
| [07](wiki/07-appendix-airline-policy.md) | Airline policy and start of data generation code |
| [08](wiki/08-appendix-data-generation.md) | User profile generation, data examples, retail Task 0 start |
| [09](wiki/09-appendix-trajectory-example-1.md) | Yusuf Rossi exchange failure, Task 7 start |
| [10](wiki/10-appendix-trajectory-example-2.md) | Water bottle and desk lamp listings |
| [11](wiki/11-appendix-trajectory-example-3.md) | Desk lamp exchange end, Task 42 start |
| [12](wiki/12-appendix-trajectory-example-4.md) | Address update, jigsaw puzzle exchange, airline data examples |
| [13](wiki/13-appendix-airline-trajectory.md) | Airline database entries, successful Task 0 trajectory |
| [14](wiki/14-appendix-airline-trajectory-end.md) | End of the airline trajectory (Mia Li booking) |

## Original Source

- Paper: [arXiv 2406.12045](https://arxiv.org/abs/2406.12045)
- Local copy: [source/source.md](source/source.md)
