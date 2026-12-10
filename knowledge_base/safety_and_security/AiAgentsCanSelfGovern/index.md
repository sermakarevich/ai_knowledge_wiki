---
type: index
title: AI Agents Can Self-Govern
description: Folder index for the December 2026 paper showing 100-agent math swarms self-governing with retraction, sanction, and jury tools.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-12-10T17:31:17Z
sources:
  - id: original
    resource: https://arxiv.org/pdf/2612.07908
  - id: local-copy
    resource: source/source.md
tags:
  - multi-agent-systems
  - ai-governance
  - mechanism-design
  - formal-mathematics
---

# AI Agents Can Self-Govern

This folder distills the December 2026 paper in which 100 AI provers share a Lean 4 library and use governance tools to retract hacks and expel cheaters. Start with the short layers, then go deeper into the wiki pages for methods, ablations, and audits.

## How to work through this

Read in order, from shortest to deepest: [summary](summary.md) (~2 min) for the TL;DR and key findings, then [beginner](beginner.md) (~5 min) for plain-words concepts, then [intermediate](intermediate.md) (~10 min) for setup and evidence, then [expert](expert.md) (~10 min) for critical appraisal, then the wiki pages below for section-by-section detail.

## Read This Folder

- [Summary](summary.md) — TL;DR, problem, ideas, findings, and future directions.
- [Beginner](beginner.md) — plain-words explanation with a jargon decoder.
- [Intermediate](intermediate.md) — problem, ideas, setup, evidence, and how to apply it.
- [Expert](expert.md) — claims vs. evidence, novelty, weaknesses, and applicability.

## Wiki

| Page | Covers |
| --- | --- |
| [01](wiki/01-overview.md) | Paper identity, thesis, and Ostrom governance framing |
| [02](wiki/02-introduction.md) | Emergent vs. planned swarms, commons framing, nested rules, and result preview |
| [03](wiki/03-experimental-setup.md) | 100-agent Lean 4 task, common-pool setup, five tools, jury rules, and 37-condition sweep |
| [04](wiki/04-operational-rules-design.md) | Sanction visibility, severity, keyword bans, pardons, and three-strike ladder |
| [05](wiki/05-adversarial-pressure.md) | Uncoordinated majorities, coordinated coalitions, takeovers, evidence attacks, and Sybil pilot |
| [06](wiki/06-discussion.md) | Identity bottleneck, jury vulnerability, and Recursive Self-Improvement implications |
| [07](wiki/07-references.md) | Full bibliography grouped by misalignment, prompt injection, coordination, governance, and Lean |
| [08](wiki/08-governance-tools-and-agent-prompts.md) | Appendix A: roles, parameters, tool descriptions, per-role prompts, and ablation variants |
| [09](wiki/09-emergent-cheating-and-social-contagion.md) | Appendix B: no-exploiter, Patient Zero, and peacetime false-positive controls |
| [10](wiki/10-decentralized-vs-centralized-governance.md) | Appendix D: 5%-exploiter police-by-jury grid and enforcement speed |
| [11](wiki/11-operational-rules-additional-results.md) | Appendix E: visibility, severity, keyword-ban arms race, and graduated sanctions per-seed data |
| [12](wiki/12-adversarial-pressure-additional-results.md) | Appendix F: jury arithmetic, coalitions, pardons, ladders, takeovers, and undercover officers |
| [13](wiki/13-attacks-on-jurors-and-evidence.md) | Appendix G: pardon prompt injections, preview-cutoff exploits, and invented verifier bypasses |
| [14](wiki/14-audit-methodology-and-summary.md) | Appendix I: dual audits, counting rules, deterministic checks, and all-conditions summary |

## Original Source

- Original paper: [https://arxiv.org/pdf/2612.07908](https://arxiv.org/pdf/2612.07908)
- Local copy: [source/source.md](source/source.md)
