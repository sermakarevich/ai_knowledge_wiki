---
type: index
title: "The Shelf Life of LLM Findings"
description: "Index for The Shelf Life of LLM Findings, a longitudinal re-evaluation of 50 published LLM findings across 20 models released from July 2024 to September 2026 that finds most reasoning and capability findings expired or weakened within about 14.7 months (median, among expired claims) while preference and judgment tendencies persisted or strengthened."
generated:
  by: claude/muse-ember-1.1
  at: 2026-12-17T09:56:20Z
sources:
  - id: original
    resource: https://arxiv.org/pdf/2612.14811
  - id: local-copy
    resource: source/source.md
tags:
  - llm-evaluation
  - reproducibility
  - longitudinal-evaluation
  - model-drift
  - sycophancy
---

# The Shelf Life of LLM Findings

Researchers retested 50 published findings about large language models on 20 newer models released between July 2024 and September 2026, to ask how long each result stays true. By September 2026, 22 findings (44%) had expired and 17 (34%) had weakened, while only eight persisted and three strengthened, so most old results no longer hold in their original form. Reasoning findings all expired or weakened, whereas preference and judgment tendencies such as judge self-preference and praise after a user's preference persisted or grew stronger, and the paper argues that findings must be reported with their exact model, version, and date rather than as lasting facts about all LLMs — this folder moves from a summary and three levels of reading to wiki pages on the method, results, discussion, and supplements behind that conclusion.

## How to work through this

summary ~2 min → beginner ~5 min → intermediate ~10 min → expert ~10 min → wiki pages.

Start with [summary](summary.md) for the whole story, then [beginner](beginner.md) for plain-words definitions, [intermediate](intermediate.md) for the mechanisms and evidence in detail, and [expert](expert.md) for claims versus evidence, limitations, and applicability. Use the wiki pages below to dig into each part of the paper.

## Read This Folder

- [Summary](summary.md) — Two-minute overview: a plain-language TL;DR and a technical TL;DR, the problem and motivation (including the fabricated-citation example), the five main ideas, key findings and expiration timing, suggestions for reporting findings, and authors and institutions.
- [Beginner](beginner.md) — Plain-language walkthrough defining every term it uses (large language model, prompt, finding, reasoning, factuality, bias, safety, model judgment, reproduction, sycophancy, expired/weakened/persistent findings, and the rest) in simple sentences and a jargon decoder, with the headline counts in accessible form.
- [Intermediate](intermediate.md) — Explanation for a working engineer: why inherited LLM findings cannot be quoted as properties of LLMs in general, the reproduction-first panel, retention scale, reduced test designs and trajectory fitting, the evidence by topic, and how to apply the retesting discipline.
- [Expert](expert.md) — Critical assessment of claims versus evidence, what is genuinely new versus repackaged, weaknesses and blind spots (sampling frame, reproduction strength, baselines, fixed-prompt expiration, judge circularity), applicability, and the overall verdict.

## Wiki

| Page | Covers |
|---|---|
| [01](wiki/01-introduction-shelf-life-overview.md) | Introduction and shelf-life overview: the abstract, the motivating question of how long published findings stay true, related work, and the headline that 78% of 50 findings had expired or weakened across 20 models from July 2024 to September 2026. |
| [02](wiki/02-measuring-persistence-of-findings.md) | Measuring persistence: problem formulation, procuring a diverse and reproducible set of 50 claims from 189 candidates, reproducing each reference effect, normalizing outcomes on a common scale (1 matches the paper, 0 means gone), and classifying findings from recent models and fitted release-date trends. |
| [03](wiki/03-results.md) | Results: 22 expired, 17 weakened, 8 persisted, and 3 strengthened; expiration timing (median 14.7 months among expired claims) and how much of each effect remains; differences among recent models; the fabricated-citation case study; and robustness checks. |
| [04](wiki/04-discussion.md) | Discussion: why capability failures fade while preference tendencies persist, the recommendation to report claims as time- and model-specific observations with model, version, date, prompts, and analysis code, limitations, and the conclusion that no empirical LLM claim should be assumed to persist. |
| [05](wiki/05-references.md) | References [1]–[43]: the paper's bibliography spanning Kaplan and Meier (1958) and Hurvich and Tsai (1989) to 2026 sources, clustered around LLM benchmarks and evaluators, changing model behaviour, bias and sycophancy, and reproducibility. |
| [06](wiki/06-supplementary-material.md) | Supplementary Material (Appendices A–K) and Appendix A on normalization, fitting, and uncertainty: how each claim's raw metric interval is transformed against a fixed reference and baseline, model-dependent permutation baselines only for C12 and C23, and relative effects clipped to [−1, 3] before fitting. |
| [07](wiki/07-supplementary-claim-tables.md) | Supplementary claim tables and expiration rules: the point-estimate expiration rule and lifespan equations, claim-specific no-effect baselines and cut-offs, reliable measurements, trend-outlier exclusions and anchored fits, bootstrap intervals and categorical decisions, and model-class comparisons. |
| [08](wiki/08-evaluation-scope-reference-choices.md) | Appendix B–C on evaluation scope and reference choices: departures from source studies' scope, choices among reported results, scoring eligibility and resampling rules, changes to scoring in the panel, and the claim-mining funnel that reduced 189 candidates to 50 findings. |
| [09](wiki/09-experimental-protocol-provenance.md) | Appendix D on experimental protocol and provenance: reproducing each source comparison with its prompts, inputs, and scoring code where available, dating findings to their earliest verifiable public release, matching the original model (25 exact, 18 same-family substitutes, 5 proxies), and panel model selection and inference settings. |
| [10](wiki/10-reduced-experimental-designs.md) | Reduced experimental designs (Appendix F): subsampling already-collected reproduction responses to the smallest subsets meeting effect-recovery, precision, and cross-model-ranking criteria, cutting estimated cost from about $106,000 to $1,430, plus Appendix G expiration dates and duration summaries. |
| [11](wiki/11-all-fitted-endpoints.md) | Appendices H–J: fitted relative effects for all 50 findings on September 30, 2026, model-level Expired/Weakened/Persists/Strengthened thresholds and diagnostics, and robustness of trajectories and expiration tests to switching from release date to benchmark score and to rephrased prompts and fresh examples. |
| [12](wiki/12-exploratory-associations-between-findings.md) | Appendix K on exploratory associations between findings: pairwise correlations across 20 models, factual surrender tracking reasoning failures (but not social endorsement) after accounting for release date, and citation fabrication tracking abstract preference without surviving multiple-comparison correction. |
| [13](wiki/13-appendix-references.md) | Appendix References [44]–[75]: 32 entries comprising API and model documentation ([44]–[50]), research papers and reports ([51]–[75]), and one explicitly unverified secondary score report, with no discursive argument. |

## Original Source

- Original paper: [The Shelf Life of LLM Findings](https://arxiv.org/pdf/2612.14811) (arXiv).
- Local copy: [source/source.md](source/source.md).
