---
type: index
title: 'texttron/hyde'
description: Folder index for texttron/hyde HyDE zero-shot dense retrieval with entry points and wiki map.
generated:
  by: claude/muse-spark-1.3-contributor
  at: '2026-10-17T08:20:59Z'
sources:
- id: original
  resource: https://github.com/texttron/hyde
- id: local-copy
  resource: source/source.md
tags: [rag, zero-shot-retrieval, dense-retrieval, hypothetical-documents]
---
# texttron/hyde

texttron/hyde is the runnable demo of HyDE: instead of searching with the short query, GPT-3 imagines hypothetical documents that are mean-pooled with the query into one Contriever vector for dense search. It needs no human relevance labels but costs N+1 encoder calls plus LLM generation per query. Start with the summary, then the digest, then the wiki pages for the package, prompts, and notebooks.

## How to work through this

1. Read [summary](summary.md) (~2 min) for the TL;DR, problem, ideas, and findings.
2. Read [digest](digest.md) (~10 min) for the three wiki-page summaries and the five-move argument.
3. Deep-dive the wiki pages in order via the table below, then check [explainer](explainer.md), [critical_thinking](critical_thinking.md), and [questions](questions.md).

## Read This Folder

- [summary](summary.md) — TL;DR, problem and motivation, ideas, findings, futures.
- [digest](digest.md) — Verbatim-per-bullet condensation of all three wiki pages.
- [explainer](explainer.md) — Plain-language walkthrough of the method and results.
- [critical_thinking](critical_thinking.md) — Claims vs evidence, novelty, weaknesses, verdict.
- [questions](questions.md) — Retrieval practice questions covering every wiki page.
- [x_post](x_post.md) — The draft post for X about this source.

## Wiki

| Page | Covers |
|---|---|
| [01](wiki/01-overview.md) Overview | README overview and run steps: paper link, fictional-document + Contriever mechanism, pyserini / index / key / notebooks |
| [02](wiki/02-src.md) src | `src/hyde` package: OpenAI/Cohere generators, eight-task Promptor, HyDE mean-pooled encode and e2e search |
| [03](wiki/03-top-level-files.md) top-level-files | `hyde-demo.ipynb` walkthrough, `hyde-dl19.ipynb` DL19 eval, minimal `.gitignore` |

## Original Source

- GitHub: [texttron/hyde](https://github.com/texttron/hyde)
- Local copy: [source](source/source.md)
