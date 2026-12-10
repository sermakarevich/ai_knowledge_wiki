[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Conclusion (Section 5)
**In one sentence:** This work defined and measured continual learning, idea diversity, and multiagent time–compute tradeoff using an analyzable toy model plus real LLMs hill-climbing real tasks under a single-temperature Metropolis harness, finding single sequential agents surprisingly compute-efficient and fixed-harness MARS performance strongly task/tool-dependent, and lists four open questions on landscape roughness, communication protocols, benchmarks, and cost models.
## Key points
- The paper claims to introduce critical components for a science of autonomous research and discovery by quantitatively defining and measuring (i) continual learning, (ii) idea diversity, and (iii) multiagent time–compute tradeoff in long autoresearch runs.
- It pursued two complementary thrusts: a toy model analyzable numerically and analytically, and real LLMs hill-climbing real tasks controlled by a Metropolis harness with a single temperature hyperparameter governing the exploration/exploitation tradeoff.
- Main practitioner observations and advice are stated to be in Section 1; this chunk highlights two observations warranting further community investigation.
- First highlighted observation: a single agent working sequentially seems very compute-efficient — it dominates every other strategy tried in the toy model once Metropolis temperature is optimized, and is often more compute-efficient than a cohort on real tasks except when it anchors heavily to the current idea and under-explores (a scenario reproduced in the model).
- Second highlighted observation: MARS performance with a fixed harness depends substantially on the task and the tools available to the agent, implying the harness almost certainly has to be learnt during the task.
- The sequel is scoped as the complementary direction: science of MARS scaling on difficult tasks with more standard evaluation harnesses modified for multiagency and for the iterative nature of research tasks.
- Open questions concern characterizing reward-landscape roughness for optimal compute allocation, whether any structured communication protocol beats unstructured sampling when rewards are sparse, what counts as a suitable multiagent-autoresearch benchmark (full reward-vs-compute curve), and how to model competing inference, verification, and wall-clock costs.
---
## Summary and discussion
**Covers:** Section 5, summary and discussion (source pp. 35–36)

> "In this work we introduced (some) of the critical components for developing science of autonomous research and discovery. We quantitatively defined and measured (i) continual learning, (ii) idea diversity and (iii) multiagent time-compute tradeoff in long autoresearch runs."

The two thrusts, quoted verbatim:

> "we focused on two complementary thrusts: toy model that can be analyzed numerically and analytically and real LLMs hill-climbing real tasks controlled by Metropolis harness - a simple harness with a single temperature hyperparameter that controls exploration/exploitation tradeoff."

The chunk states:

> "Our main observation and advice for practitioners running multiagent autoresearch are presented in Section 1."

## Two observations warranting further investigation
**Covers:** Section 5, two highlighted observations (source p. 35)

First — single sequential agent compute efficiency:

> "a single agent working on a research task sequentially seems to be very compute efficient. In the toy model it dominates every other strategy we tried once Metropolis temperature (_i.e._ exploration/exploitation tradeoff) is optimized. In actual autoresearch tasks it is often more compute efficient than a cohort, except a few cases where the agent anchors to the current idea very heavily and does not explore enough. We were able to reproduce this scenario in our model."

Second — task/tool dependence of a fixed harness:

> "performance of MARS with a fixed harness depends quite substantially on the nature of the task and tools that an agent has available. This implies that harness almost certainly has to be learnt during the task."

Sequel direction, quoted verbatim:

> "The sequel will focus on the complementary direction: science of MARS scaling on difficult tasks with more standard evaluation harnesses modified for multiagency and for iterative nature of research tasks."

## Open questions
**Covers:** Section 5, open questions (source pp. 35–36)

The chunk frames this as:

> "This work represents a first step towards developing a general scientific framework for scaling multiagent autonomous research systems."

Four questions are listed:

### 1. Best way of characterizing roughness of the reward landscape?
- Claim: roughness determines the extent to which autoresearch problems can be accelerated by multiagent teams and fixes how compute should be proportioned among agents (see Figure 1).
- Proposed need: compute-efficient tools for experimentally characterizing roughness; methods in this work (computing reward correlations using various samplers and distance measures) are described as a start, subject to limitations in Section 3.2.2, with open use/refinement for optimal resource allocation.
- Expectation stated: eventually a team of agents will use these ideas to decide how to allocate its own computational budget.

### 2. General principles for designing multiagent communication protocols?
- Context cites literature on inter-agent protocols navigating exploration/exploitation (Park et al. (2026); Du et al. (2023); Zhang et al. (2025)), notes hard-coding protocols introduces inductive bias, and cites a from-scratch learning study (Jha et al. (2026)).
- Open doubt: whether any structured strategy can substantially beat unstructured sampling where hill-climbing has become slow and improvements sparse — there, sparse rewards mean strategy selection acts essentially on noise while paying compute overhead and aging risk.
- Hypothesis: weakly structured approaches such as IID queries or the Metropolis harness may become asymptotically optimal, consistent with Gupta et al. (2026) and Dong and Shigida (2026).
- Stated position: MARS will learn to allocate its own resources efficiently in the near future, but concrete baselines are still needed to judge MARS self-governance.

### 3. Which problems are suitable benchmarks for multiagent autoresearch?
- Claim: autoresearch lacks a widely adopted benchmark set, partly because the quantity of interest is non-trivial (footnote: the main motivation for the work was confusion about what to measure and how to A/B test autoresearch systems).
- Contrast: standard agent benchmarks (Chan et al. 2025; Wijk et al. 2024; Imajuku et al. 2025; ByteDance Seed 2026; Lyu et al. 2026) summarize performance by a single number such as pass rate or best reward within fixed budget; some (OpenAI 2024, 2025) plot performance vs. compute and/or latency.
- Required object: how quickly performance improves on task/evaluator feedback — the full reward-vs-compute curve R̂(C), compared with IID agents and with n independent agents at matched compute — because a score at one budget can rank harnesses differently from another (Gupta et al. 2026; Oved et al. 2026).

### 4. Computational cost model?
- Scope in this work: evaluations basically free and very fast, with all computational cost from inference tokens.
- Opposite limit: verification cost dominant, inference relatively cheap; general scientific applications likely have both competing with each other and with external time pressure.
- Requirement: MARS performance resolved under (i) inference cost, (ii) verification/evaluation cost, and (iii) wall-clock time; even with task/model/harness fixed, MARS strategy must depend on these budgets, so benchmark design placing these costs at the center is critically important.

## Closing
**Covers:** Section 5 closing (source p. 36)

> "Science of multiagent autonomous research systems is in its very early stages and will become increasingly critical once long-horizon tasks' computational costs start to approach (and, inevitably, exceed) the computational cost scales of pre-training. Future parts of this series will aim to tackle these open questions and further advance the science of multiagent autonomous research systems."

Note on references: the chunk body continues into a References list (Anthropic through Kauffman entries shown); it carries no conclusion claims and is not summarized here beyond the cited works named above.
