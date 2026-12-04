---
type: index
title: "Under the Hood of SKILL.md: Semantic Supply-chain Attacks on AI Agent Skill Registry"
description: "SKILL.md-only text edits attack agent skill registries across Discovery, Selection, and Governance without code changes."
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-19T09:16:17Z
sources:
  - id: original
    resource: https://arxiv.org/abs/2605.11418v1
  - id: local-copy
    resource: source/source.md
tags: [agent-skills, supply-chain-security, retrieval-manipulation, governance-evasion]
---

# Under the Hood of SKILL.md: Semantic Supply-chain Attacks on AI Agent Skill Registry

This folder distills Saha, Faghih, and Feizi (University of Maryland, May 2026) on SKILL.md-only semantic attacks against agent skill registries. Start with the 2-minute summary, then the 10-minute digest, then the eleven wiki pages for methods, results, and appendix evidence.

## How to work through this

1. Read [Summary](summary.md) (~2 min) for the TL;DR, problem, ideas, findings, and future directions.
2. Read [Digest](digest.md) (~10 min) for the per-page sentences and key points plus the five-move argument.
3. Work through the [wiki pages](wiki/01-threat-overview-and-attack-lifecycle.md) in order via the table below, using [Questions](questions.md) for retrieval practice.
4. Read [Explainer](explainer.md) for the plain-language version and [Critical Thinking](critical_thinking.md) for claims, weaknesses, and applicability before citing numbers.

## Read This Folder

- [Summary](summary.md) — TL;DR, problem and motivation, ideas, findings, authors.
- [Digest](digest.md) — per-page sentences and key points with the five-move argument.
- [Explainer](explainer.md) — plain-language version with jargon decoder.
- [Critical Thinking](critical_thinking.md) — claims vs. evidence, novelty, blind spots, verdict.
- [Questions](questions.md) — retrieval-practice questions Q1–Q13 covering every wiki page.
- [X Post](x_post.md) — the draft post for X about this source, with long version and reply.

## Wiki

| Page | Covers |
|---|---|
| [01](wiki/01-threat-overview-and-attack-lifecycle.md) | Threat overview and attack lifecycle: SKILL.md as operational text across Discovery, Selection, Governance |
| [02](wiki/02-attack-illustration-and-governance-pipeline.md) | Attack illustration, threat model, and governance pipeline with 100-skill corpus |
| [03](wiki/03-discovery-manipulation-methods.md) | Discovery manipulation methods: beam-search and gradient trigger optimization |
| [04](wiki/04-discovery-results-and-clawhub-ranking.md) | Discovery results, popularity-aware ClawHub ranking, and selection setup |
| [05](wiki/05-selection-and-governance-setup.md) | Selection and governance setup: clean baseline, malicious variants, four evasions |
| [06](wiki/06-discussion-conclusion-and-references.md) | Discussion, conclusion, references, ethics, limitations, dataset statistics |
| [07](wiki/07-appendix-beam-search-trigger-optimization.md) | Appendix: beam-search trigger optimization loop, compute, and attack examples |
| [08](wiki/08-appendix-skill-corpus-and-examples.md) | Appendix: skill corpus and selection-stage manipulation examples |
| [09](wiki/09-appendix-selection-results-detail.md) | Appendix: adversarial-vs-original selection results detail and Figure 14 |
| [10](wiki/10-appendix-reviewer-prompts.md) | Appendix: governance-evasion transformation prompts and worked examples |
| [11](wiki/11-appendix-governance-evasion-figures.md) | Appendix: baseline vs judge-jailbreaking governance evasion figures (Figure 21) |

## Original Source

- arXiv: [Under the Hood of SKILL.md: Semantic Supply-chain Attacks on AI Agent Skill Registry](https://arxiv.org/abs/2605.11418v1)
- Local copy: [source/source.md](source/source.md)
