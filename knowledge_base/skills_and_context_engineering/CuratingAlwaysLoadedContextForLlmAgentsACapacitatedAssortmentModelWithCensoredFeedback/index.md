---
type: Folder Index
title: "Curating Always-Loaded Context for LLM Agents: A Capacitated Assortment Model with Censored Feedback"
description: arXiv 2610.11007v1 formulates AGENTS.md curation as a capacitated assortment with attention dilution and censored feedback, bounds optimal file size, and learns it with ETC-m under an edit cap.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-19T09:08:41Z
sources:
  - id: original
    resource: https://arxiv.org/abs/2610.11007v1
  - id: local-copy
    resource: source/source.md
tags: [always-loaded-context, attention-dilution, censored-feedback, assortment-optimization]
---

# Curating Always-Loaded Context for LLM Agents: A Capacitated Assortment Model with Censored Feedback

This folder distills arXiv:2610.11007v1 (7 Oct 2026), which asks what belongs in an always-loaded file like AGENTS.md and how to learn it from censored session transcripts. Its answer: token costs plus attention dilution keep optimal files small, compliance data alone cannot reveal value, and an explore-then-commit procedure under a per-epoch edit cap achieves matched regret bounds confirmed by size sweeps.

## How to work through this

1. Read the [summary](summary.md) first (about 2 minutes) for the plain-language idea and the main findings.
2. Then read the [digest](digest.md) (about 10 minutes) for one section per wiki page with the key points.
3. Open the wiki pages below when you need detail on a specific proof, table, or experiment.

## Read This Folder

- [Summary](summary.md): TL;DR, motivation, main ideas, findings and limits.
- [Digest](digest.md): condensed key points from every wiki page.
- [Explainer](explainer.md): the topic explained in simple terms.
- [Critical thinking](critical_thinking.md): strengths, weaknesses and open questions.
- [Questions](questions.md): retrieval practice with answers.
- [X post](x_post.md): the draft post for X about this source.

## Wiki

| Page | Covers |
|---|---|
| [01](wiki/01-curating-always-loaded-context.md) | Always-loaded cost, appending growth, censored feedback, assortment objective with monotone dilution |
| [02](wiki/02-shared-dilution-subclass.md) | Shared-dilution form, attention capacity, pool-independent size bound, accretion loss |
| [03](wiki/03-etc-m-algorithm.md) | Algorithm 1 ETC-m batching, estimation, commit rule, and Theorems 2–3 regret split |
| [04](wiki/04-capacity-parameter-fragment.md) | Edit-cap regret scaling simulations, related work positioning, conclusion |
| [05](wiki/05-related-work-references.md) | References fragment and Appendix A proofs for capped optima and accretion closure |
| [06](wiki/06-identical-instructions-table.md) | Table 1 identical-instruction compliance, break-even size, and optimal-size maximizers |
| [07](wiki/07-assortment-value-bound.md) | Deletion-stability bound, NP-hardness note, censored-transcript model and Theorem C.5 plus Proposition 3 |
| [08](wiki/08-quantitative-threshold-fragment.md) | Threshold deletion rules, magnitude-feedback necessity, admission lemmas, ETC-m batch-error bound |
| [09](wiki/09-plug-in-stability-lemma.md) | Lemma C.11 plug-in stability, commit error, and T^{2/3} regret tuning |
| [10](wiki/10-results-tables.md) | Size-sweep results Tables 2–4: peak value, small optima, accretion loss, per-item dilution |
| [11](wiki/11-regret-curve-figure.md) | Figures 5–7 captions and axes for value curves and monotone-dilution plots |
| [12](wiki/12-numeric-figure-fragment.md) | D.2 IFScale dilution results and D.3 regret-verification design and outcomes |
| [13](wiki/13-cap-term-regret-table.md) | Table 6 cap-term to lower-bound ratios and constant-factor match |

## Original Source

- Original paper: [https://arxiv.org/abs/2610.11007v1](https://arxiv.org/abs/2610.11007v1)
- Local copy: [source/source.md](source/source.md)
