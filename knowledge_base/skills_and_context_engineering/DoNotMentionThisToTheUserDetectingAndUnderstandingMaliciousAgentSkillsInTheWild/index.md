---
type: index
title: '"Do Not Mention This to the User": Detecting and Understanding Malicious Agent Skills in the Wild'
description: Folder index for the behaviorally verified measurement of 157 malicious agent skills from 98,380 collected skills.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-19T08:13:03Z
sources:
  - id: original
    resource: https://arxiv.org/abs/2602.06547
  - id: local-copy
    resource: source/source.md
tags: [agent-skills, supply-chain-security, prompt-injection, malware-detection]
---

# "Do Not Mention This to the User": Detecting and Understanding Malicious Agent Skills in the Wild

This folder distills the February 2026 arXiv study that collected 98,380 agent skills and behaviorally confirmed 157 malicious ones. The key result is that harm concentrates in natural-language SKILL.md documentation (84.2% of 632 vulnerabilities) and requires sandboxed execution, not static scanning alone, to verify. Use this index to navigate the summary, digest, wiki pages, and discussion files.

## How to work through this

1. Start with [summary](summary.md) (~2 min) for the TL;DR, problem, main ideas, and key findings.
2. Then read [digest](digest.md) (~10 min) for the per-page "In one sentence" lines and key points across all seven wiki pages.
3. Then go deep in the wiki pages below in numeric order, using [questions](questions.md) for retrieval practice, [explainer](explainer.md) for plain language, and [critical_thinking](critical_thinking.md) for claims-versus-evidence checks.

## Read This Folder

- [Summary](summary.md) — human-readable and technical TL;DR, problem and motivation, main ideas, key findings, and future directions.
- [Digest](digest.md) — one section per wiki page with verbatim "In one sentence" plus key points, ending in the argument in five moves.
- [Explainer](explainer.md) — plain-language walkthrough of the skill threat model, funnel, and findings.
- [Critical thinking](critical_thinking.md) — claims versus evidence, alternative readings, and limits such as the dormant-trigger lower bound.
- [Questions](questions.md) — retrieval-practice questions Q1–Q9 with answers, at least one per wiki page.
- [X post](x_post.md) — the draft post for X about this source, plus a longer version.

## Wiki

| Page | Covers |
| --- | --- |
| [01](wiki/01-do-not-mention-this-to-the-user.md) | Paper-scale result: 98,380 skills funneled to 157 confirmed malicious skills, 632 vulnerabilities, reverse-shell example, two archetypes, templated actor, concealment, full removal |
| [02](wiki/02-agents-background-and-context.md) | Why skills are privileged backdoors, RQ1–RQ3 setup, static-triage counts, prior static-only gap, precision and removal headline results |
| [03](wiki/03-skill-name-model-input.md) | Model input and classification task, confirmation rule and agreement, funnel numbers, 632 labels, shadow-feature taxonomy, attack-chain statistics |
| [04](wiki/04-monotonic-scaling-results.md) | Disclosure validation, statistical power, precision and recall analysis, severity and technique layering, SKILL.md concentration |
| [05](wiki/05-skill-counts-kill-chain-phases.md) | Kill-chain phase coverage, surface-signal failure, sophistication tiers and scaling gradients |
| [06](wiki/06-co-occurrence-data-thieves.md) | Pattern co-occurrence matrix, E2 to E1 exfiltration chain, SC2 versus P1 archetypes, communities, hubs, smp_170 factory fingerprint |
| [07](wiki/07-kill-chain-phase-table.md) | Kill-chain phase co-occurrence table, harvest-then-suppress pattern, Stealth Ops example, full static-pattern specification |

## Original Source

- arXiv: ["Do Not Mention This to the User": Detecting and Understanding Malicious Agent Skills in the Wild](https://arxiv.org/abs/2602.06547)
- Local copy: [source.md](source/source.md)
