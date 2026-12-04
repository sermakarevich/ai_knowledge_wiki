---
type: index
title: 'Beyond Semantic Similarity: Rethinking Retrieval for Agentic Search via Direct Corpus Interaction'
description: Folder index for the DCI paper replacing top-k retrievers with direct grep/read corpus interaction, covering results, ablations, behavior, and traces.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-17T05:38:23Z
sources:
  - id: original
    resource: https://arxiv.org/abs/2605.05242
  - id: local-copy
    resource: source/source.md
tags: [agentic-search, direct-corpus-interaction, retrieval-interfaces, rag]
---
# Beyond Semantic Similarity: Rethinking Retrieval for Agentic Search via Direct Corpus Interaction

This folder distills the paper proposing direct corpus interaction (DCI) for agentic search. Start with the short summary, then the digest for evidence and numbers, then the wiki pages for controlled ablations, behavior analysis, and full trace walkthroughs.

## How to work through this

1. Read [summary](summary.md) (~2 min) for the TL;DR, problem, ideas, and headline numbers.
2. Read [digest](digest.md) (~10 min) for the per-page claims and key points verbatim from the wiki.
3. Work through the wiki pages in order: paradigm and interface (01–02), setup and main results (03–04), ablations and benchmarks (05–07), behavior (08), then success and failure traces (09–14).
4. Use [explainer](explainer.md) for plain-language intuition, [critical_thinking](critical_thinking.md) for limits, and [questions](questions.md) for retrieval practice.

## Read This Folder

- [Summary](summary.md) — TL;DR, problem and motivation, ideas, findings, future directions.
- [Digest](digest.md) — per-page In-one-sentence plus Key points for all 14 wiki pages.
- [Explainer](explainer.md) — plain-language guide: what DCI is, why it matters, how it works, where to use it.
- [Critical thinking](critical_thinking.md) — claims vs. evidence, novelty, weaknesses, applicability, verdict.
- [Questions](questions.md) — 15 retrieval-practice Q&A covering every wiki page.
- [X post](x_post.md) — the draft post for X about this source, with long version and angle note.

## Wiki

| Page | Covers |
| --- | --- |
| [01](wiki/01-introduction-rethinking-retrieval.md) | Top-k bottleneck claim and DCI proposal with BrowseComp-Plus, QA, and ranking headline gains |
| [02](wiki/02-operating-on-units.md) | DCI definition, observation contrast, interface-design reframing, scaffolds, context management |
| [03](wiki/03-controlled-analysis-setup.md) | L0–L4 context policies, Coverage and Localization metrics, scaffold configs and setup |
| [04](wiki/04-retrieval-agents-browsecomp-plus.md) | Matched-backbone BrowseComp-Plus, QA, and IR main results plus resolution-over-recall evidence |
| [05](wiki/05-toolset-expressivity-rq6.md) | RQ6 read-plus-grep vs. full-bash expressivity, accuracy gain vs. cost trade-off |
| [06](wiki/06-references-models.md) | Bibliography span, contents map, and BrowseComp-Plus closed-corpus control setup |
| [07](wiki/07-datasets-nq-benchmarks.md) | QA and ranking benchmarks, corpus stats, baselines, accuracy and resolution metrics |
| [08](wiki/08-dci-agent-behavior-analysis.md) | Bash tool-use distribution, six operation patterns, instruction templates start |
| [09](wiki/09-success-case-trace-start.md) | 12-clue football success trace to England 1-0 Belgium plus Made You Up book trace opening |
| [10](wiki/10-trace-corpus-file-navigation.md) | Book authorship verification, NQ Conan and St. Louis traces, BRIGHT-Biology case start |
| [11](wiki/11-trace-turn-4-reasoning.md) | Proximate vs. ultimate causation check and SciFact radioiodine verification trace |
| [12](wiki/12-trace-fit-assessment.md) | Gomes vs. Denis Suarez fit assessment from Barcelona 2018-19 season evidence |
| [13](wiki/13-trace-game-identification.md) | Late-trace Inter Milan conclusion without squad-sheet proof, searches and stock-take |
| [14](wiki/14-failure-mode-trace.md) | Broad-query movie-identification failure ending in hallucinated The Family Man |

## Original Source

- arXiv: [Beyond Semantic Similarity: Rethinking Retrieval for Agentic Search via Direct Corpus Interaction](https://arxiv.org/abs/2605.05242)
- Local copy: [source/source.md](source/source.md)
