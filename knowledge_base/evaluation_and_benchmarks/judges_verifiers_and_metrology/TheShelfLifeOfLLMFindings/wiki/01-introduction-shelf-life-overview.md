> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# The Shelf Life of LLM Findings
**In one sentence:** A longitudinal re-evaluation of 50 published LLM findings across 20 models released between July 2024 and September 2026 finds that 78% have expired or weakened, so empirical claims about LLMs cannot be assumed to hold on newer model generations.

## Key points
- The study re-evaluates 50 findings across 20 models from eight developers, released between July 2024 and September 2026, using paper-specific tests checked against original results and measuring how much of each reference effect remains across model releases.
- Of the 50 findings, 22 (44%) have expired, 17 (34%) have weakened, eight (16%) persist, and three (6%) have strengthened — 39 of 50 (78%) had expired or weakened by September 2026.
- All nine reasoning findings have expired or weakened, whereas persistent and strengthened findings predominantly concern preferences and judgment, including sycophancy, evaluator self-preference, and nonuniform sampling.
- Among the 22 expired findings, the estimated time from publication to expiration is about 14.7 months.
- The retrospective covers over 1,000 model–claim combinations, spanning reasoning, factuality, social bias, sycophancy, safety, and model-based evaluation.
- The motivating example is fabricated literature-review references: the original 2023 study found 55% fabricated, while on the same prompts the authors' checker flagged 59% for GPT-3.5 Turbo, approximately 1% for Claude Sonnet 5.5, and 0% for GPT-6.1 Sol.
- The framework finds papers, reproduces each reported effect, recommends the smallest paired test meeting detection and precision targets, evaluates the 20-model panel, normalises each paper's metric to a common scale, and fits how each effect changes with model release date to estimate its shelf life.

---
## Abstract

**Owen Queen and James Zou — Stanford University**

> "How long does a published finding about LLMs remain true?"

Published findings about large language models (LLMs) shape research, deployment decisions, and public perception about LLM capabilities. Empirical LLM research has often focused on characterizing specific failure modes to track capabilities, risks, and biases, but these studies rarely follow up on such claims as new model generations are released.

In this work, the authors present a longitudinal re-evaluation of 50 findings across 20 models from eight developers, released between July 2024 and September 2026. They implement paper-specific tests, check reproduction against original results, and measure how much of each reference effect remains across model releases. They standardize the re-evaluation of empirical claims about LLMs across a variety of claim types, allowing them to map their persistence over successive model releases.

The headline classification counts are:

| Outcome | Count | Share | Meaning given in Figure 1 |
|---|---|---|---|
| Expired | 22 | 44% | Effect largely faded |
| Weakened | 17 | 34% | Smaller effect |
| Persists | 8 | 16% | Effect still holds |
| Strengthened | 3 | 6% | Larger effect |
| **Expired or weakened** | **39** | **78%** | 39 of 50 by September 2026 |

All nine reasoning findings have expired or weakened, whereas persistent and strengthened findings predominantly concern preferences and judgment, including sycophancy, evaluator self-preference, and nonuniform sampling. Among the 22 expired findings, the authors estimate that the time from publication to expiration is about 14.7 months.

> "This work provides a framework for revisiting empirical LLM findings and updating expectations about which behaviors carry over to newer models. Through this retrospective study, we call attention to the fragility of empirical findings about LLMs, motivating new ways to dynamically test LLM failure modes."

Code: https://github.com/zou-group/llm-claims-shelf-life — Blog Post: https://zou-group.github.io/llm-claims-shelf-life/

## 1 Introduction

### The fabricated-references example

In 2023, researchers asked ChatGPT to write short literature reviews and found that 55% of its references were fabricated [1]. On the same prompts, the authors' automated checker flagged 59% of GPT-3.5 Turbo references as fabricated, compared with approximately 1% for Claude Sonnet 5.5 and 0% for GPT-6.1 Sol (Figure 1g). The original claim no longer holds in modern models.

Figure 1g uses the same 42 literature-review prompts. The figure caption states: "our checker flagged 59% of GPT-3.5 Turbo references as fabricated and 0% of GPT-6.1 Sol references (g). The cards show the first two references each model gave for one prompt; struck-through references match no published record, and ticks mark real publications. The curve shows the fitted fabrication rate by model release date, and the dashed line marks the original study's 55% rate." The panel labels Claude Sonnet 5.5 at 1.4%.

| Model | Fabricated references |
|---|---|
| GPT-3.5 Turbo | 59% |
| Claude Sonnet 5.5 | approximately 1% in text; 1.4% in Figure 1 panel label |
| GPT-6.1 Sol | 0% |

![GPT-3.5 Turbo card: both shown references struck through, 59% fabricated over all 42 prompts](images/source-p2-4.png)

![GPT-6.1 Sol card: both shown references ticked as real, 0% fabricated over all 42 prompts](images/source-p2-5.png)

### Why findings outlive their models

Empirical findings influence which failure modes researchers investigate, which safeguards developers prioritize, and how the community judges model reliability. These observations concern particular models, prompts, and evaluation settings, yet descriptions such as “LLMs cannot reverse learned relations” [2] or “LLM judges prefer their own answers” [3] often outlive the systems on which they were established. As models change, some limitations may disappear while other behaviors remain stable or become stronger.

> "We cannot assume claims made on yesterday’s LLMs hold on today’s models."

### Method in outline

The authors seek to establish a “shelf life” for empirical findings about LLMs. They revisit 50 findings (Figure 1) spanning reasoning, factuality, social bias, sycophancy, safety, and model-based evaluation. They implement each experimental setup in a shared pipeline, check reproduction on original models or labeled substitutes where possible, and evaluate a panel of 20 open- and closed-weight models. To compare results across claims, they normalize each paper's metric to a common scale. They then estimate how these effects change with model release date, classify findings as expired, weakened, persistent, or strengthened, and estimate how long after publication expired findings cross the expiration threshold.

Figure 1's five steps are:

| Step | Figure 1 label | What happens |
|---|---|---|
| a | Find papers | Published claims are collected |
| b | Reproduce | Reported effects are reproduced; paper vs. rerun checked |
| c | Shorten test | Smallest paired test meeting detection and precision targets is recommended |
| d | Evaluate panel | 50 findings evaluated across 20 models |
| e | Measure lifespan | When each effect falls below the expiration threshold is estimated |

![Figure 1 panels c–e: resample paired items to the smallest size meeting targets, evaluate the effect in each of 20 models for 50 claims, and fit effect over model release date to estimate shelf life and expiry](images/source-p2-1.png)

### Three central contributions

1. A cross-generation retrospective study of 50 published findings over 1,000 model–claim combinations, with paper-specific implementations and reproduction checks driven by agentic AI.
2. A framework for measuring effect retention and estimating when findings expire, with model-level uncertainty and sensitivity analyses.
3. Evidence that 78% of tested findings have expired or weakened, including all nine reasoning findings, while preferences such as evaluator self-preference and nonuniform sampling strengthen.

These results show which published observations need updating and which continue to describe recent models. Further, this analysis establishes that empirical LLM claims cannot be assumed to hold on newer generations of models, prompting re-testing of common LLM assumptions.

## 2 Related Work

The chunk includes the opening of Related Work, in three parts.

**Benchmarking LLMs.** Benchmarks measure what models can do across academic subjects [4, 5], on specialized tasks in science and computing [6–8], and in behavioral tests such as whether a model agrees with a user's stated opinion [9]. Benchmarks compare models on a common task, while the authors revisit each paper's task to measure how much of its reported effect survives in later releases.

**LLM performance over time.** Longitudinal evaluations track how model performance and the tests used to measure it change over time. Previous work has found that older benchmarks are more likely to saturate [10], and updates to a deployed service can change how often it returns executable code [11]. Where these studies track a benchmark or service, the authors follow individual published findings across releases to estimate when each expires, providing more granular data on specific capabilities over time.

**Reproducing AI research.** Reproduction studies ask whether published results hold when researchers repeat or audit an experiment. Agents have rerun experiments from ICML papers and checked NeurIPS papers against their released code [12, 13]. Other studies have tested whether replacing the model preserves findings in knowledge engineering or code generation [14, 15]. The authors extend these checks across domains by tracing 50 findings on the same panel of 20 models and estimating how long each effect lasts; however, they focus not only on reproducing claims but also on running these claims on newer models not originally used by authors.

**Covers:** Title page, Abstract, Section 1 Introduction, and the opening of Section 2 Related Work (Benchmarking LLMs; LLM performance over time; Reproducing AI research) present in this chunk.
