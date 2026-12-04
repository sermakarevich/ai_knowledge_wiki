---
type: index
title: "SoK: Agentic Skills -- Beyond Tool Use in LLM Agents"
description: "Folder index for the SoK on reusable agentic skills: definition S = (C, pi, T, R), lifecycle, design patterns, acquisition, security, and SkillsBench evaluation."
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-19T09:03:48Z
sources:
  - id: original
    resource: https://arxiv.org/abs/2602.20867v1
  - id: local-copy
    resource: source/source.md
tags: [agentic-skills, llm-agents, context-engineering, skill-security]
---

# SoK: Agentic Skills -- Beyond Tool Use in LLM Agents

This folder distills the Systematization of Knowledge paper that defines reusable agentic skills as callable procedural-knowledge modules and maps their full lifecycle. The paper's headline result is that curated, focused skills substantially improve agent success while unverified self-generated skills degrade it. Use this index to navigate the summary, digest, wiki pages, and study aids.

## How to work through this

Start with [summary](summary.md) (~2 min) for the TL;DR, problem, ideas, and findings. Then read [digest](digest.md) (~10 min) for the section-by-section bullets drawn verbatim from the wiki pages. Then go deep on the wiki pages in order, test yourself with [questions](questions.md), and check [critical_thinking](critical_thinking.md) for claims-vs-evidence scrutiny.

## Read This Folder

- [Summary](summary.md) — TL;DR, problem and motivation, main ideas, key findings, future directions.
- [Digest](digest.md) — section-by-section digest with verbatim bullets per wiki page plus the argument in five moves.
- [Explainer](explainer.md) — plain-language explainer of what skills are and why they matter.
- [Critical thinking](critical_thinking.md) — claims-vs-evidence analysis and open questions.
- [Questions](questions.md) — retrieval-practice questions with answers, one or more per wiki page.
- [X post](x_post.md) — the draft post for X about this source.

## Wiki

| Page | Covers |
| ---- | ------ |
| [01](wiki/01-sok-overview.md) | SoK overview: reusable callable skills, lifecycle, seven patterns, representation x scope, security, and evaluation |
| [02](wiki/02-skill-definition-formalization.md) | Formal 4-tuple S = (C, pi, T, R) and how it separates skills from tools, plans, memory, and templates |
| [03](wiki/03-skills-vs-related-abstractions.md) | Why templates alone are not skills; HTN/BDI/STRIPS precursors; skills as procedural memory |
| [04](wiki/04-skill-lifecycle-discovery.md) | Lifecycle: discovery, practice and refinement, distillation, storage and similarity-based retrieval |
| [05](wiki/05-execution-and-evaluation.md) | Execution by representation (context, sandbox, parameters) and deterministic evaluation harnesses |
| [06](wiki/06-design-patterns-foundations.md) | Patterns 3-5: workflow enforcement, self-evolving libraries, hybrid NL+code macros |
| [07](wiki/07-design-patterns-comparison.md) | Meta-skills vs marketplace, Table 4 trade-offs, and pattern co-occurrence (median 2) |
| [08](wiki/08-representation-scope-taxonomy.md) | Scope axis: single-tool, multi-tool, web skills, UI fragility, and master-table excerpt |
| [09](wiki/09-skill-acquisition-composition.md) | Acquisition (distillation, practice, curriculum, meta-skills) and runtime composition and routing |
| [10](wiki/10-security-threat-model.md) | Threat model: payloads, leakage, drift, confused deputy, C-poisoning, trust tiers, ClawHavoc |
| [11](wiki/11-governance-risk-matrix.md) | Per-pattern risks, severities, mitigations, and the ClawHub 36.8% malicious-skill case |
| [12](wiki/12-verification-certification.md) | Why binary scanners fail; SHA-256 provenance, three-layer skill-native auditing, outcome evaluation |
| [13](wiki/13-evaluation-results-challenges.md) | SkillsBench results: curation vs self-generation, focus vs bloat, and open challenges |

## Original Source

- arXiv: [SoK: Agentic Skills -- Beyond Tool Use in LLM Agents](https://arxiv.org/abs/2602.20867v1)
- Local copy: [source/source.md](source/source.md)
