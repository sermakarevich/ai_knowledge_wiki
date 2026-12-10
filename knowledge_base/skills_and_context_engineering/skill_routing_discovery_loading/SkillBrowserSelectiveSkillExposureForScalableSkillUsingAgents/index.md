---
type: index
title: "SkillBrowser: Selective Skill Exposure for Scalable Skill-Using Agents"
description: "Folder index for Ye et al. (2026) on Selective Skill Exposure: Meta-Skill-managed on-demand SkillGrep retrieval over a 26,262-skill repository, evaluated on SRA-Bench with BER/UER diagnostics."
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-19T08:32:14Z
sources:
  - id: original
    resource: https://arxiv.org/abs/2610.23554v1
  - id: local-copy
    resource: source/source.md
tags: [selective-skill-exposure, skill-retrieval, meta-skill-agents, context-engineering]
---

# SkillBrowser: Selective Skill Exposure for Scalable Skill-Using Agents

This folder distills the Ye et al. (2026) paper on Selective Skill Exposure (SSE), where a reusable Meta-Skill lets the solving agent invoke SkillGrep with a capability-oriented query only when needed. Start with the two-minute summary, then the ten-minute digest, then the thirteen wiki pages for motivation, method, SkillGrep internals, benchmarks, and cost analysis.

## How to work through this

1. Read [Summary](summary.md) (~2 min) for the TL;DR, problem framing, original ideas, and key findings.
2. Read [Digest](digest.md) (~10 min) for the verbatim key-point trail across all thirteen wiki pages plus the argument in five moves.
3. Work through the [wiki pages](#wiki) below in order, using [Retrieval Practice](questions.md) to test yourself after each page.

## Read This Folder

- [Summary](summary.md) — human-readable TL;DR, main ideas, findings, and future directions.
- [Digest](digest.md) — section-by-section key points with one-sentence framings.
- [Explainer](explainer.md) — plain-language walkthrough of SkillBrowser.
- [Critical Thinking](critical_thinking.md) — claims-versus-evidence appraisal.
- [Questions](questions.md) — retrieval-practice questions with answers.
- [X Post](x_post.md) — the draft post for X about this source.

## Wiki

| Page | Covers |
| ---- | ------ |
| [01](wiki/01-selective-skill-exposure-overview.md) | SSE definition, skills vs tools, progressive-disclosure and static-retrieval failures, SkillBrowser overview |
| [02](wiki/02-motivating-example.md) | Figure 1 contrast: metadata distraction, noisy-query failure, capability-query success |
| [03](wiki/03-retrieval-accuracy-skillgrep-baseline.md) | Gold Load vs K degradation and static Recall@5 baselines motivating need-driven exposure |
| [04](wiki/04-methods-when-skill-is-needed.md) | State-dependent ideal exposure, Meta-Skill online loop, offline SkillGrep setup |
| [05](wiki/05-skillbrowser-meta-skill-method.md) | Meta-Skill plus SkillGrep method, baselines, BER/UER diagnostics, pooled results |
| [06](wiki/06-exposure-accuracy-tradeoff.md) | Table 3 exposure-accuracy tradeoff, ablations, ToolQA usage counts and latency |
| [07](wiki/07-references-author-fragment.md) | Limitations, fixed-corpus scope, asymmetric latency, references and SkillGrep indexing start |
| [08](wiki/08-structured-metadata-detail.md) | Structured metadata mj, searchable views Vj, structured intent qi, lexical/sparse/dense signals |
| [09](wiki/09-ranking-fusion-candidate-selection.md) | Reciprocal rank fusion, compatibility re-scoring, threshold/top-k filtering with abstention |
| [10](wiki/10-benchmark-capability-table.md) | SRA-Bench subset instances, skills, capability types, and 26,262-skill corpus scale |
| [11](wiki/11-full-results-selective-exposure.md) | Appendix C full results: UER reduction wins vs model-dependent BER under-invocation |
| [12](wiki/12-resource-use-latency.md) | ToolQA call rates, LLM-call and token costs, uniformly higher online latency |
| [13](wiki/13-benchmark-gold-llm-selection.md) | GLM-5.1 latency, Gold vs SkillBrowser transitions, pooled McNemar comparisons |

## Original Source

- arXiv: [SkillBrowser: Selective Skill Exposure for Scalable Skill-Using Agents](https://arxiv.org/abs/2610.23554v1)
- Local copy: [source/source.md](source/source.md)
