---
type: index
title: "SkillRouter: Skill Routing for LLM Agents at Scale"
description: "Folder index for the SkillRouter paper: body-aware skill routing over ~80K skills with a compact 1.2B retrieve-and-rerank pipeline."
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-19T08:56:25Z
sources:
  - id: original
    resource: https://arxiv.org/abs/2603.22455v5
  - id: local-copy
    resource: source/source.md
tags: [skill-routing, llm-agents, retrieval-reranking, context-engineering]
---
# SkillRouter: Skill Routing for LLM Agents at Scale

SkillRouter studies skill routing under progressive disclosure, where the router sees full skill bodies but the agent sees only names and descriptions. Its compact 1.2B body-aware retrieve-and-rerank pipeline reaches 74.0% Hit@1 over ~80K skills, beating a 16B base while serving 5.8x faster. Start with the summary, then the digest, then the wiki pages for evidence and caveats.

## How to work through this

1. Read [summary](summary.md) (~2 min) for the TL;DR, problem, ideas, and findings.
2. Read [digest](digest.md) (~10 min) for the section-by-section argument in ten moves.
3. Deep-dive the wiki pages in order for methods, ablations, and case studies, then test yourself with [questions](questions.md) and the plain-language [explainer](explainer.md).

## Read This Folder

- [Summary](summary.md) — TL;DR, problem, ideas, findings, and future directions.
- [Digest](digest.md) — ten-section condensed argument with verbatim key points.
- [Explainer](explainer.md) — plain-language walkthrough with analogy and jargon decoder.
- [Critical thinking](critical_thinking.md) — claims vs. evidence, novelty, weaknesses, and applicability.
- [Questions](questions.md) — retrieval practice with answers covering every wiki page.
- [X post](x_post.md) — the draft post for X about this source.

## Wiki table

| Page | Covers |
|---|---|
| [01](wiki/01-skillrouter-skill-routing-for-llm-agents.md) | SkillRouter: Skill Routing for LLM Agents — hidden-body gap and 1.2B pipeline headline |
| [02](wiki/02-benchmark-construction-we-build-the-benchmark.md) | Benchmark Construction: We Build the Benchmark — 75 queries over ~80K skills, Easy/Hard tiers |
| [03](wiki/03-false-negative-filtering-because-the-hard.md) | False Negative Filtering, Cross-Encoder Reranking, and Key Ablations — filter and listwise gains |
| [04](wiki/04-encoder-reranker-hit-1-hit-3-hit-5-hit-10.md) | Encoder Reranker Hit@1 Hit@3 Hit@5 Hit@10 — Supp transfer and end-to-end agent success |
| [05](wiki/05-stephen-robertson-and-hugo-zaragoza-the.md) | References fragment, metadata audit, and evaluation appendices (A–C start) — pool stats and metric definitions |
| [06](wiki/06-the-three-skill-fields-t-ti-f.md) | The Three Skill Fields — attention, stratification, and Oracle-ND body-signal controls |
| [07](wiki/07-section-4-summarizes-the-37-979-synthetic.md) | Section 4 Summarizes the 37,979 Synthetic (Query, Skill) Pairs — training data, negatives, caps, and K=20 |
| [08](wiki/08-recall-k-0-65-0-60-0-55-0-50-top-20.md) | Recall@K top-20 — encoder coverage, loss ablations, per-query diagnostics, and retrieval cases |
| [09](wiki/09-these-cases-illustrate-how-routing-quality.md) | These cases illustrate how routing quality — downstream mechanism cases including one negative |
| [10](wiki/10-several-design-choices-ensure-that-skillbench-su.md) | Several design choices ensure that SkillBench-Supp is credible and unbiased — leakage controls and difficulty splits |

## Original Source

- arXiv: [SkillRouter: Skill Routing for LLM Agents at Scale](https://arxiv.org/abs/2603.22455v5)
- Local copy: [source/source.md](source/source.md)
