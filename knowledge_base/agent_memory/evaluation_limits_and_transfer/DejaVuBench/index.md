---
type: index
title: "DejaVuBench: Do Agents Learn from Experience over Ultra-Long Horizons?"
description: "Folder index for DejaVuBench, a benchmark testing whether agents reliably learn from experience over ultra-long-horizon task streams and repeated attempts."
generated:
  by: claude/muse-ember-1.1
  at: "2026-12-17T10:54:03+01:00"
sources:
  - id: original
    resource: https://arxiv.org/pdf/2612.10884
  - id: local-copy
    resource: source/source.md
tags: [agent-memory, benchmarking, long-horizon-agents, self-improvement]
---

# DejaVuBench: Do Agents Learn from Experience over Ultra-Long Horizons?

DejaVuBench tests nine models across six ultra-long-horizon suites, with cross-task streams of 6–35 million tokens and cross-attempt tasks repeated under persistent memory and verifier feedback. Its central finding is qualified: agents reuse experience and saved exploration, but the tested memory mechanisms are unreliable over long streams, because incorrect, task-specific, or stale notes can propagate early errors. This folder collects a short summary, three levelled explainers, and detailed wiki pages covering the design, results, and appendices.

## How to work through this

summary ~2 min → beginner ~5 min → intermediate ~10 min → expert ~10 min → wiki pages

## Read This Folder

- [Summary](summary.md) — the shortest account, with the paper's problem, main ideas, key findings, and future directions.
- [Beginner](beginner.md) — a plain-words introduction defining the key terms it uses.
- [Intermediate](intermediate.md) — a working-engineer account of the design, evidence, and how to apply it.
- [Expert](expert.md) — a critical assessment of claims vs. evidence, novelty, weaknesses, and applicability.

## Wiki

| Page | Covers |
|---|---|
| [01](wiki/01-overview-and-research-questions.md) | Overview and research questions: six suites, two transfer settings, nine models, four memory arms, and the headline unreliability finding (SD up to 41 points with memory vs. at most 5 without). |
| [02](wiki/02-benchmark-design.md) | Benchmark design: what counts as transferable knowledge, the cross-task and cross-attempt suite composition, and the minimal harness with Control, ICL, File store, and Mem0 arms. |
| [03](wiki/03-results.md) | Results: memory saves exploration but not reliably success; unvalidated reuse, stale notes, noise tolerance, and cross-attempt gains that depend on model and feedback detail. |
| [04](wiki/04-discussions-and-conclusions.md) | Discussions and conclusions: why reuse is unreliable, preserving progress vs. learning from failure, the compaction null result, and future directions. |
| [05](wiki/05-references.md) | References, first part: 14 complete bibliography entries plus the start of a fifteenth, truncated entry. |
| [06](wiki/06-references-continued.md) | References, continued: bibliography fragment across printed pages 15–17, opening mid-entry and ending with the ReasoningBank reference. |
| [07](wiki/07-appendix-leftover-details.md) | Appendix A leftover details: Table 3 positioning DejaVuBench as the only benchmark with all four properties marked and a 6M–35M token scale, plus memory-instruction figures. |
| [08](wiki/08-appendix-task-construction.md) | Appendix B task construction: PolicyDesk and APIArch synthetic streams, composed lessons/skills, scheduled policy changes, scoped exceptions, and anti-cheating checks. |
| [09](wiki/09-appendix-result-deepdive.md) | Appendix D result deepdive: pass rate vs. mean reward, family-specific memory effects in PolicyDesk, and file-store size vs. Mem0 and native harnesses. |
| [10](wiki/10-appendix-detailed-results.md) | Appendix detailed results: file store matching ICL at lower token cost for capable models, seed variance from unvalidated reuse, noise reaching context without causing failures, and compaction. |
| [11](wiki/11-appendix-detailed-results-continued.md) | Appendix detailed results, continued: SWE-Marathon compaction counts and memory audits, DABStep/APIArch seed-variance cases, and the Mem0 extractor ablation showing no clear gain. |

## Original Source

- Original paper: [arXiv PDF](https://arxiv.org/pdf/2612.10884)
- Local copy: [source/source.md](source/source.md)
