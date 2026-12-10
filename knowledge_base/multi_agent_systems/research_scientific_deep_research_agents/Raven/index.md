---
type: Research Paper Index
title: "Raven: The Harness of Harnesses for Composable Agentic Intelligence"
description: "Index of notes on EverMind AI's Raven paper: a Host Agent that composes model–harness pairs through checked DAGs, with harness evolution, memory, skills, theory and benchmark results."
generated:
  by: claude/claude-sonnet-5-5
  at: 2026-10-05T09:14:00Z
sources:
  - id: original
    resource: https://arxiv.org/pdf/2609.33439
  - id: local-copy
    resource: source/source.md
tags: [multi-agent-orchestration, agent-harness, agent-memory, agent-skills]
---

# Raven: The Harness of Harnesses for Composable Agentic Intelligence

Raven is an open-source system from EverMind AI that treats each pair of an AI model and its harness (tools, instructions, recovery habits) as a unit that can be combined with others. A Host Agent plans a dependency graph of tasks, hands each task to the best specialist, and checks the plan before running it. The paper adds harness self-evolution, memory, skill reuse, a theory of when composition helps, and benchmark wins on orchestration, research, coding, design and on-call work.

## How to work through this

Start with the summary (about 2 minutes), then read the digest (about 10 minutes) for the per-section key points. Open individual wiki pages when you need the detail on one part of the paper, and use the questions to test yourself afterwards.

## Read This Folder

- [Summary](summary.md): short plain-language and technical overview of the paper.
- [Digest](digest.md): one-sentence takeaway and key points for every wiki page.
- [Explainer](explainer.md): plain-language walkthrough for non-experts.
- [Critical thinking](critical_thinking.md): strengths, weaknesses and caveats of the claims.
- [Questions](questions.md): retrieval-practice questions with answers.

## Wiki

| Page | Covers |
|------|--------|
| [01](wiki/01-raven-the-harness-of-harnesses-for.md) | Overview of Raven, its motivation, components and headline results |
| [02](wiki/02-1-introduction-advances-in-large-language.md) | Introduction and the opening of the theory section |
| [03](wiki/03-at-a-source-v-uses-only.md) | Typed contracts, soundness and the reliability bound for composed execution |
| [04](wiki/04-for-a-grammar-with-bounded-expanded.md) | Theory roles, graph planning, admission checks and execution with a completion judge |
| [05](wiki/05-b-host-side-interventions-rendered-prompt-contin.md) | Host-side interventions, memory flow and shared group memory |
| [06](wiki/06-here-the-positive-integer-kgroup-is.md) | Group memory prefetch, outcomes and verdicts; start of harness self-evolution |
| [07](wiki/07-semantic-archive-to-support-reuse-across.md) | Harness Gene Bank, gated screening and the start of the memory system |
| [08](wiki/08-assignment-combines-semantic-similarity-with-tem.md) | Scene assignment, retrieval, user context and the Skill Forge catalog |
| [09](wiki/09-query-sources-and-budgets-let-xin.md) | Task-aware skill selection, skill self-evolution and the MAOB benchmark opening |
| [10](wiki/10-reference-guided-construction-maob-specifies-the.md) | How MAOB is built, its metrics and orchestration results |
| [11](wiki/11-consistent-accuracy-gains-across-backbones-raven.md) | Raven-Research, Raven-Code and Raven-Design accuracy gains across backbones |
| [12](wiki/12-entries-provide-product-level-reference-scores-w.md) | Design visual results, Raven-Oncall automation and skill retrieval gains |
| [13](wiki/13-multi-agent-collaboration-can-be-organized-aroun.md) | Related work, conclusion and future directions |
| [14](wiki/14-20-c-a-r-hoare-an.md) | Reference list tail and Appendix A notation and execution semantics |
| [15](wiki/15-e-u-v-put-yu.md) | Serial execution, finite-query limit, workflow reliability and the typed task grammar |
| [16](wiki/16-resource-and-error-recurrences-to-account.md) | Resource and error recurrences, implementation defaults and self-evolution gains |
| [17](wiki/17-grading-tokens-and-cost-an-llm.md) | Grading, token and cost accounting, and skill-gain tables |

## Original Source

- [Original paper (arXiv)](https://arxiv.org/pdf/2609.33439)
- [Local copy](source/source.md)
