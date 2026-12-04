---
type: index
title: 'REE: A Scientific Research Entrance Exam for AI Agents'
description: Folder index for the REE research folder: summary, beginner, intermediate, expert, X post, and wiki pages.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-12-04T06:40:42Z
sources:
  - id: original
    resource: https://arxiv.org/pdf/2611.34646
  - id: local-copy
    resource: source/source.md
tags: [ai-agents, benchmarking, scientific-research, evaluation]
---

# REE: A Scientific Research Entrance Exam for AI Agents

REE is a 100-task benchmark that gives AI agents 12 hours to iteratively improve a working starter solution on real research problems across five scientific areas. This folder holds distilled notes on the paper: start with the summary, build up through beginner and intermediate, read the expert critique, then dive into the wiki pages.

## How to work through this

1. Read [summary](summary.md) first (~2 min) for the TL;DR: protocol, main ideas, and headline results.
2. Read [beginner](beginner.md) next (~5 min) for the plain-language version: what REE is, why it matters, and key terms.
3. Read [intermediate](intermediate.md) next (~10 min) for the full protocol: problem design, 0–100 scale, run stages, and results over time.
4. Read [expert](expert.md) next (~10 min) for claims vs. evidence, novelty, weaknesses, and the trial verdict.
5. Dive into [wiki pages](#wiki) as needed for per-section detail, then check the [X post draft](x_post.md).

## Read This Folder

- [summary](summary.md) — TL;DR, problem and motivation, main ideas, key findings, future directions.
- [beginner](beginner.md) — plain-language explainer: what REE is, why it matters, how it works, where to use it, key terms.
- [intermediate](intermediate.md) — the problem, main ideas, how a run works, evidence and results, how to apply it, limitations.
- [expert](expert.md) — claims vs. evidence, novelty, weaknesses and blind spots, applicability, verdict (trial).
- [x_post](x_post.md) — the draft post for X about this source, with long version.

## Wiki

| Page | Covers |
|---|---|
| [01](wiki/01-ree-scientific-research-entrance-exam.md) | REE overview: 100 problems, 5 areas, 12-hour protocol, 0–100 scale, headline wins |
| [02](wiki/02-iterative-improvement-and-atcoder-context.md) | Motivation: AtCoder win, recursive self-improvement, evaluation shift, REE in brief |
| [03](wiki/03-benchmark-problems-design.md) | Problem design: open-ended criteria, starter plus dev data, offline run, held-out scoring |
| [04](wiki/04-composition-23-domains-table.md) | Composition: 100 tasks across 23 domains and 91 sub-fields, modalities, Table 2 |
| [05](wiki/05-domain-breakdown-language-society-culture.md) | Language, Society and Culture: 24-task breakdown, per-area scores, token efficiency |
| [06](wiki/06-scoring-upper-bound-and-metrics.md) | Run in detail: GPT-6.1 Sol structural-breaks trajectory, 142 lattice features, Figure 6 |
| [07](wiki/07-agent-scores-and-results.md) | Agent results: pacing in 7 versions vs 27, early gains, late jumps, Figure 7 |
| [08](wiki/08-leading-agents-method-choices.md) | Validation discipline: self-selection of final solution, untouched-data checks, MWE case |
| [09](wiki/09-related-benchmarks-and-references.md) | References and appendix: expert-solution kinds, challenge situations, run settings |
| [10](wiki/10-tracing-strong-methods-appendix.md) | Tracing methods: LLM-judge originality classes, results by group, token use |
| [11](wiki/11-case-study-widening-method.md) | Case study: widening the method, lattice reconstruction, freezing and final score |

## Original Source

- Upstream: https://arxiv.org/pdf/2611.34646
- Local copy: [source/source.md](source/source.md)
