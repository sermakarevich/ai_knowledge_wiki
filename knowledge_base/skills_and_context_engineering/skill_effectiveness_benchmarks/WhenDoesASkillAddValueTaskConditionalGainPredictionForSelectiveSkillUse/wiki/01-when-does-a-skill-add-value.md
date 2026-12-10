[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# When Does a Skill Add Value? Task-Conditional Gain Prediction for Selective Skill Use
**In one sentence:** Agent skills often provide no benefit and can hurt performance while adding token costs, so the paper introduces SKILL DELTA, a local predictor that transfers paired with/without-skill execution gains to new tasks to selectively use skills before execution.
## Key points
- Agent skills are expected to improve task performance, yet the paper finds they often provide no benefit and can even hurt performance while incurring additional token costs.
- The core question is predictive and pre-execution: can we predict whether a skill will help before the agent acts, holding the agent fixed and predicting change in its success chance.
- SKILL DELTA predicts task-conditional skill gains from paired executions of the same agent with and without the skill, with repetition improving precision.
- A local predictor transfers historical gains to new tasks without retraining the agent by aggregating paired gains from eligible historical tasks via nearby fixed task embeddings.
- Under explicit transfer assumptions, the analysis links support coverage, representation mismatch, and execution noise to prediction error and decision regret.
- Across five benchmarks and three target agents, paired history improves observed-gain ranking over skill-assisted outcomes alone in 12 of 15 settings.
- At matched expected skill-use rates, SKILL DELTA selective use improves success over random activation in all 15 settings, with an average absolute gain of 4.3%.
- Most of the advantage comes from allocation across task groups; evidence for additional within-group selection value is strongest on ToolQA and weaker elsewhere.
---
## Abstract
**Covers:** Title block, authors/affiliations, arXiv:2609.32274v1 [cs.AI] 26 Sep 2026, Abstract

Paper title: "WHEN DOES A SKILL ADD VALUE? TASK-CONDITIONAL GAIN PREDICTION FOR SELECTIVE SKILL USE".

Authors: Anjie Xu (1,2,3), Zhiyu Zhang (7), Ruiqing Ding (4,5), Fengli Xu (3,6), Leye Wang (1,2), with affiliations:

1. Key Lab of High Confidence Software Technologies (Peking University), Ministry of Education, China
2. School of Computer Science, Peking University, Beijing, China
3. Zhongguancun Academy, Beijing, China
4. Key Laboratory of Process Optimization and Intelligent Decision-making, Ministry of Education, China
5. School of Management, Hefei University of Technology, Anhui, China
6. Department of Electronic Engineering, BNRist, Tsinghua University, Beijing, China
7. Yuanpei College, Peking University, Beijing, China

Verbatim core claim from Abstract:

> "Agent skills are expected to improve task performance. Yet we find that they often provide no benefit, and can even hurt performance while incurring additional token costs. Can we predict whether a skill will help before the agent acts?"

Framework definition from Abstract:

> "We introduce SKILL DELTA, a framework for predicting task-conditional skill gains from paired executions of the same agent with and without the skill. A local predictor transfers these historical gains to new tasks without retraining the agent."

Analysis claim:

> "Under explicit transfer assumptions, our analysis links support coverage, representation mismatch, and execution noise to prediction error and decision regret."

Results reported in Abstract:

| Result | Exact number from chunk |
|---|---|
| Paired history improves observed-gain ranking over skill-assisted outcomes alone | 12 of 15 settings (five benchmarks, three target agents) |
| SKILL DELTA improves success over random activation at matched expected skill-use rates | all 15 settings, average absolute gain of 4.3% |
| Source of advantage | Most from allocation across task groups; within-group selection strongest on ToolQA, weaker elsewhere |

Code availability stated as: "Code is available at this public repository."

## Introduction
**Covers:** Section 1 INTRODUCTION (chunk lines 42-106)

Distinction between tools and skills:

> "A tool call invokes an operation; a skill supplies a workflow that can guide several tools."

Problem with supplied skills:

> "Agent skills promise to improve task execution through reusable procedures without retraining the agent (Zhang et al., 2025). Yet relevant instructions can duplicate existing ability, reduce success, or add tokens without benefit."

> "Models can learn tool use during training (Schick et al., 2023; Eleti et al., 2023), whereas users can supply skills afterward, with descriptions that may overstate or misrepresent their benefits."

What existing work does not establish:

- Existing work measures skill utility (Li et al., 2026; Han et al., 2026; Liu et al., 2026), improves retrieval (Zheng et al., 2026), and optimizes skill content (Yang et al., 2026).
- SRA-Bench shows agents struggle to judge when skills are needed (Su et al., 2026).
- Finding a relevant skill or succeeding with it does not establish benefit: the agent may already solve the task without it.
- Model routers compare answering models (Ong et al., 2025; Somerstep et al., 2025); this question holds the agent fixed and asks how its success changes when given a supplied skill, requiring prediction of incremental gain before either outcome is observed.

Causal framing:

> "Predicting benefit requires distinguishing an intervention's effect from its outcome (Shalit et al., 2017)."

Paired execution and generalization:

> "Agent tasks let us measure this difference through paired execution history: running the same agent under use and skip conditions, with repetition improving precision."

> "Topic similarity alone is insufficient; useful history must cover the target, and the representation must capture similarity in skill benefit."

## Figure 1: SKILL DELTA schematic
**Covers:** Figure 1 and surrounding description (chunk lines 65-92)

Figure caption (verbatim):

> "Figure 1: SKILL DELTA predicts skill gains before execution. Paired outcomes provide observed gains, which are transferred through nearby task embeddings to predict gain on a new task. Thresholding this prediction determines whether to use the skill. Only task text is encoded; the geometry is schematic."

Components shown:

- Paired evidence: same agent Off vs On; cases Help (+1), Harm (-1), Both succeed (0), Both fail (0).
- Observed gain: D with formula fragment `D! = Y!,# − Y!,$` (garbled in chunk extraction).
- Encoding and transfer: task text via Encoder to embeddings phi, new task t* in task space.
- Selective use: predicted gain hat-tau(t*) = sum with weights w times D; decision rule hat-tau(t*) <= eta means Skip skill, hat-tau(t*) > eta means Use skill, before execution and before the first model step.

Text description:

> "We develop SKILL DELTA, a local predictor that aggregates paired gains from eligible historical tasks without retraining the agent. Skill or family information restricts the support, and fixed task embeddings identify neighbors."

> "Building on local regression analysis (Kpotufe, 2011), we connect support coverage, representation mismatch, and execution noise to prediction error and decision loss under explicit transfer assumptions."

> "The analysis explains why expanding a history bank and repeating its executions address different sources of error. An accompanying DeepSeek Harness plugin gates skill injection before the first model step."

Evaluation summary from Introduction:

> "Paired history improves observed-gain ranking over skill-assisted outcomes alone in 12 of 15 settings. At matched expected skill-use rates, selective use yields an average absolute success-rate gain of 4.3% over random activation (Figure 6)."

> "This advantage combines allocation across task groups with selection within groups; the clearest within-group benefits occur on ToolQA (Figure 7). Evidence-scaling diagnostics examine how support, neighborhood size, and repetitions affect prediction error."

## Contributions
**Covers:** Contributions list (chunk lines 107-116)

1. Formulation: pre-execution skill-gain prediction, distinguishing incremental benefit from skill-assisted success, and characterizing how coverage, representation mismatch, and execution noise constrain transfer from paired history.
2. Method + integration: SKILL DELTA local gain estimator guiding skill use before execution without retraining the agent, plus a DeepSeek Harness plugin for integration.
3. Empirical result: paired history enables higher success than random activation at matched expected skill-use rates across five benchmarks and three agents, chiefly through better allocation across task groups.

Implementation note: "Our implementation and data-collection code, including a SKILL DELTA plugin for DeepSeek Harness, are available in the public repository."

## Problem definition start
**Covers:** Section 2 PROBLEM DEFINITION: TASK-CONDITIONAL SKILL GAIN, Section 2.1 EXPECTED GAIN AND PAIRED OBSERVATIONS (beginning only, chunk lines 118-126)

Setup (verbatim):

> "Let t in T be a task, s = s(t) its supplied applicable skill or fixed skill bundle, and s0 the no-skill condition. Both conditions use the same agent and execution protocol, differing only in skill injection."

Definitions for binary success outcome Y(t) (equation 1, as extracted):

- mu1(t, s) = E[Y(t) | t, s] = Pr(Y(t) = 1 | t, s)
- mu0(t, s0) = E[Y(t) | t, s0] = Pr(Y(t) = 1 | t, s0)
- tau(t, s) = mu1(t, s) - mu0(t, s0)

The chunk ends mid-definition after equation (1); no further problem-definition claims are present in this chunk.
