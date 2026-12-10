[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# ReAPO Overview and Claims
**In one sentence:** ReAPO casts prompt optimization as a lightweight ReAct agent loop with evaluation and reflection tools that matches or beats specialized optimizers (GEPA, MIPROv2) with 2–7× fewer evaluation rollouts, arguing elaborate evolutionary search is unnecessary.
## Key points
- ReAPO (ReAct Agents for Prompt Optimization) is a ReAct-style loop [Yao et al., 2023] equipped with evaluation and introspection/reflection tools, starting from an initial LLM system and its component prompts.
- Each round it evaluates the system on a training set, analyzes failures and divergences from ground truth, identifies error patterns, and proposes revisions, following a single greedy lineage (like TextGrad [Yuksekgonul et al., 2025]) that records every round's prompts and returns the best on the training set.
- Evaluated on six public benchmarks spanning multi-hop QA, mathematical reasoning, fact verification, instruction following, and privacy-conscious delegation, plus five real enterprise agentic tasks.
- With GPT-5 as optimizer and GPT-4.1 Mini as system model, it matches or outperforms specialized methods with 2–7× fewer evaluation rollouts and lower API cost on public benchmarks (Figure 1 rollout budgets: e.g., HotpotQA 6,871; HoVer 7,051; AIME 270/1,839; LiveBench 726/1,839; IFBench 1,050/3,593; PUPA 666/2,426 — see table).
- Prompts transfer zero-shot to Qwen3.5-9B [Qwen Team, 2026a], and ReAPO stays effective when Qwen3.5-9B serves as both optimizer and system model.
- Reports bootstrap confidence intervals over five independent runs, showing single-run evaluations on small benchmarks can mislead because LLM variance may obscure true gains.
- Ablation asymmetry: with a GPT-5 optimizer [OpenAI, 2025], ReAPO stays competitive on public benchmarks without introspection tools but trails substantially on enterprise workflows, suggesting frontier models have internalized public-benchmark patterns while enterprise workloads need genuine task-specific refinement.
---
## Abstract
**Covers:** Title block, authors, arXiv:2611.36061v1 [cs.CL] 26 Nov 2026, Abstract; NeurIPS 2026 venue note

Paper title and authors: "Simplicity is Enough: ReAct Agents for Prompt Optimization" by Andrei Dumitrescu, Andrei C. Rusu (equal contribution, corresponding author: rusu.c.andrei@gmail.com), Adrian Catalin Badea, Bai Li, Cosmin Maria, Ion Anghelina, Tomasz Lukasz Religa, Dragos H Bobolea (UiPath). Presented at the 40th Conference on Neural Information Processing Systems (NeurIPS 2026).

Verbatim central question and claim:

> "Prompt optimization has recently been approached with increasingly specialized search procedures and evolutionary frameworks. In this work, we ask whether such complexity is necessary to achieve competitive performance."

> "We introduce ReAPO (ReAct Agents for Prompt Optimization), a lightweight framework that casts prompt optimization as an agentic process built around a ReAct loop augmented with evaluation and reflection tools."

> "Rather than relying on bespoke optimization machinery, ReAPO iteratively refines prompts through error analysis, reflective reasoning, and validation against the optimization objective."

Efficiency and evaluation claims:

> "Across these settings, this agentic optimizer can match or outperform specialized prompt optimization methods, with 2–7× fewer evaluation rollouts and a lower API cost on the public benchmarks."

> "We also report confidence intervals over multiple independent runs and show that single-run evaluations on small benchmarks can give a misleading picture of relative performance, since LLM variance may obscure true gains."

Code and prompts: to be made available at https://github.com/UiPath/agents-gym-core.

## Figure 1: ReAPO vs GEPA
**Covers:** Figure 1 caption and plotted rollout budgets

Caption (verbatim): "Figure 1: ReAPO matches or exceeds GEPA on six public benchmarks. Left: Test scores (GPT-5 optimizer, GPT-4.1 Mini eval) with 95% CIs over five runs. Right: Optimization cost in terms of evaluation-rollout budgets across training and/or validation splits."

| Benchmark | Rollout budget (lower bar) | Rollout budget (upper bar) |
|---|---|---|
| HotpotQA | — | 6,871 |
| HoVer | 900 | 7,051 |
| AIME | 270 | 1,839 |
| LiveBench | 726 | 1,839 |
| IFBench | 1,050 | 3,593 |
| PUPA | 666 | 2,426 |

Left panel compares Baseline vs GEPA vs ReAPO test scores (%) on HotpotQA, HoVer, AIME, LiveBench, IFBench, PUPA.

## Introduction
**Covers:** Section 1 Introduction (prompting background, trend critique, ReAPO loop, evaluation design, saturation finding)

Background: "Prompting has emerged as a primary mechanism for adapting Large Language Models (LLMs) to downstream tasks without parameter updates," making prompt optimization "an attractive alternative to fine-tuning for practical deployment [Zhou et al., 2023, Pryzant et al., 2023, Khattab et al., 2024]."

Trend critique: recent methods (APO [Pryzant et al., 2023], MIPROv2 [Opsahl-Ong et al., 2024], GEPA [Agrawal et al., 2026]) formulate optimization as search over discrete candidate instructions but rely on "increasingly specialized optimization workflows, including evolutionary operators, Pareto-front maintenance, and mutation heuristics," so "empirical progress has come at the cost of escalating outer-loop complexity, large rollout budgets, and, at times, hand-crafted feedback signals that require task-specific engineering effort."

ReAPO loop: "formulates prompt optimization as a ReAct-style loop [Yao et al., 2023] equipped with evaluation and introspection tools. Starting from an initial LLM system and its component prompts, the agent repeatedly evaluates the system on a training set, analyzes failures and divergences from the ground truth, identifies error patterns, and proposes revisions."

Sufficiency claim (verbatim): "Its central claim is one of sufficiency: competitive performance in prompt optimization does not necessitate elaborate evolutionary mechanisms."

Evaluation design: six established benchmarks (multi-hop QA, fact verification, mathematical reasoning, instruction following, privacy-conscious delegation); comparison against MIPROv2 and GEPA on task performance and optimization cost; zero-shot transfer of optimized prompts to Qwen3.5-9B [Qwen Team, 2026a], then full optimization with Qwen3.5-9B as both optimizer and system model; plus five enterprise agentic tasks.

Saturation finding: "our ablations expose benchmark saturation: with a GPT-5 optimizer [OpenAI, 2025], ReAPO stays competitive on the public benchmarks without its introspection tools but trails substantially on specialized enterprise workflows. This asymmetry suggests that frontier models have internalized public-benchmark patterns through repeated exposure, while enterprise workloads, unlikely to appear in training data, require genuine task-specific refinement. Evaluating prompt optimization on less-saturated agentic benchmarks is therefore essential."

## Main contributions
**Covers:** Section 1 contribution bullets

- ReAPO framework: "a prompt optimization framework built around a ReAct agent loop with evaluation and reflection tools, which refines a single prompt lineage rather than a population of candidates. Across six public benchmarks, it matches or outperforms GEPA and MIPROv2 on most tasks while using 2–7× fewer evaluation rollouts and incurring a lower API cost. These findings hold at smaller scale: the resulting prompts transfer zero-shot to Qwen3.5-9B, and ReAPO remains effective even when this model serves as both the optimizer and the system model."
- Uncertainty reporting: "To account for the documented variability in LLM evaluation [Biderman et al., 2024], we report bootstrap confidence intervals across multiple independent runs. Our results show that this variability can materially alter the apparent ranking of prompt optimization methods, complicating the interpretation of performance gains reported from a single run."
- Enterprise extension and tool ablation: "We extend the evaluation to real enterprise agentic tasks, where ReAPO yields strong gains in most cases. Tool ablations expose a key asymmetry in its components: without its introspection tools, ReAPO with a GPT-5 optimizer remains competitive on public benchmarks but underperforms on specialized enterprise workflows. This suggests that the optimizer's latent familiarity with a task can compensate for the absence of introspection."
