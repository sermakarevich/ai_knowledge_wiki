---
type: index
title: "Can Coding Agents Build Search Engines?"
description: "Folder index for a benchmark paper testing whether coding agents can autonomously build effective and efficient search engines across 47 Search-Engine Bench tasks, with summary, beginner, intermediate and expert readings and wiki pages covering the benchmark design, experimental setup, results, related work, references and appendices."
generated:
  by: claude/muse-ember-1.1
  at: 2026-12-17T09:57:49Z
sources:
  - id: original
    resource: https://arxiv.org/pdf/2612.16984
  - id: local-copy
    resource: source/source.md
tags:
  - coding-agents
  - search-engines
  - evaluation-benchmarks
  - retrieval-augmented-generation
---

# Can Coding Agents Build Search Engines?

This folder presents Search-Engine Bench, a benchmark of 47 containerized tasks that asks coding agents to build complete search systems rather than pass binary tests or tune an isolated component, with system design left open while corpora, resource limits, and held-out evaluation stay fixed. Fourteen model–harness configurations (six proprietary, eight open-weight) each made a single 1-to-6-hour attempt per task across core search pipelines, model training, and retrieval-augmented generation, and the best configuration reached only 52.7 Score@1 as the only one above 50, while every open-weight model scored below 30. The folder separates that headline result from its causes — agents falling back on conventional designs, missing hard quality–latency–memory gates, misusing validation feedback, and overfitting small public sets — so the reader can follow the evidence from a two-minute summary to the full task catalogue and trajectory analysis in the appendices.

## How to work through this (summary ~2 min → beginner ~5 min → intermediate ~10 min → expert ~10 min → wiki pages)

Start with [summary](summary.md) for the whole story, then [beginner](beginner.md) for the plain-words walkthrough, [intermediate](intermediate.md) for the mechanisms and evidence in detail, and [expert](expert.md) for claims versus evidence, limitations, and applicability. Use the wiki pages below to dig into each part of the paper in order.

## Read This Folder

- [Summary](summary.md) — Two-minute overview with a human-readable TL;DR and a technical TL;DR, the problem and motivation, the five main ideas (the 47-task benchmark, outcome-driven task packages, expert-audited construction, two-stage gated Score@1, and the 14-configuration evaluation with trajectory diagnosis), key findings including the tiered leaderboard and the four bottlenecks, suggestions and future directions, and authors and institutions.
- [Beginner](beginner.md) — Plain-language walkthrough defining every technical term it uses inline and in its jargon decoder: coding agent, search engine, benchmark, container, validation set, held-out questions, latency, embedding, retrieval-augmented generation, proprietary and open-weight models, overfitting, and more, including CPU, GPU, baseline, memory, forbidden shortcuts, setups, standard model training, and custom design. It explains the 31/8/8 task split and the two-stage check in plain steps and reports the 52.7 best score, only 21.4% of trials at 50 or more, and the four recurring failure patterns.
- [Intermediate](intermediate.md) — Explanation for a working engineer: the benchmark's task composition and outcome-driven packages, expert-audited construction, two-stage execution with validity and compliance gates and quality-gated efficiency, the cost–score spread within the leaders, the proprietary lead concentrated in system design rather than standardized model training, concrete bottleneck examples (fixed top-k output, missed quality floors, in-sample validation, tiny-set overfitting), and how to apply the lessons.
- [Expert](expert.md) — Critical assessment of claims versus evidence: the low absolute level is not a scoring artefact and tiers are robust while exact within-tier ranks are not, what is genuinely new versus repackaged, weaknesses including the single-run protocol, the model–harness confound, circular bottleneck frequencies, heterogeneous rubric averaging, composition skews, contamination, and hardware-conditional efficiency, plus applicability for AI/ML engineering, agentic systems, and the Elisity data platform, and a verdict for supervised, scaffolded use.

## Wiki

| Page | Covers |
|---|---|
| [01](wiki/01-can-coding-agents-build-search-engines.md) | Title page and abstract: coding agents on the 47 Search-Engine Bench tasks remain far from solving the benchmark, with the best configuration scoring 52.7% Overall Score@1 and all open-weight models below 30%. |
| [02](wiki/02-introduction.md) | 1 Introduction: building customized search engines demands scarce specialist effort, and the paper introduces Search-Engine Bench to test how far coding agents can autonomously build effective and efficient ones, previewing the 52.7% best score and four recurring bottlenecks. |
| [03](wiki/03-search-engine-bench.md) | 2 Search-Engine Bench: autonomous search-system engineering through 47 containerized tasks that leave system design open while holding corpora, resource limits, and held-out evaluation fixed. |
| [04](wiki/04-experimental-setup.md) | 3 Experimental Setup: all 47 tasks in isolated containerized Docker environments with strict network and credential controls, using 14 model–harness configurations run once per task (658 runs, Score@1, 1–6-hour budgets). |
| [05](wiki/05-results.md) | 4 Results: Claude Fable 5.2 with Claude Code leads at 52.7 as the only configuration above 50, all eight open-weight models stay below 30, and failures concentrate in aligning designs with task requirements, balancing quality against latency/memory limits, using validation reliably, and generalizing beyond small public validation sets. |
| [06](wiki/06-related-work.md) | 5 Related Work: positioning Search-Engine Bench against software/terminal agent benchmarks, autonomous research and specialized engineering benchmarks, and retrieval benchmarks, as an executable benchmark requiring complete search systems under runtime, resource, and compliance gates. |
| [07](wiki/07-references.md) | References (opening chunk): 33 alphabetically ordered references from Agrawal et al. to Luo et al. covering retrieval, agent benchmarks, and model/tool provenance, with no prose argument. |
| [08](wiki/08-references-continued.md) | References continued: 32 entries from Guangyuan Ma et al. to a truncated Haike Xu et al. entry, with no new argument or result of its own. |
| [09](wiki/09-closing-references-and-appendix-evidence-chain.md) | Closing references and the appendix evidence chain: the bibliography ends with a truncated Xu et al. entry through Zhu with no new argument, and the appendices audit the headline result — what the 47 tasks asked for, how they were vetted, the fixed gates and scoring behind Score@1, the model–harness confound, robustness of the tier separation, and inspectable runs behind the four bottlenecks. |
| [10](wiki/10-appendix-a-overview-and-provenance.md) | Appendix A overview and provenance: catalogues all 47 tasks (24 CPU, 23 single-GPU) with stack category, primary data type, source, concise target requirement, and runtime constraints. |
| [11](wiki/11-appendix-a-task-catalogue-continued.md) | Appendix A catalogue continued and domain coverage: the remaining one-GPU Model Training and Core Search Pipeline specifications in Table 4, then §A.2/Table 5 assigning tasks to nine single-domain verticals (23) versus multi-domain and general-domain collections (24). |
| [12](wiki/12-appendix-b-task-construction-pipeline.md) | B Task Construction Pipeline: the three-stage build — candidate sourcing and specification design, expert screening and deduplication, then packaging, verifier validation, and pilot trials — keeping prompt, workspace, limits, and isolated verifier aligned. |
| [13](wiki/13-appendix-c-environment-and-scoring.md) | C Environment Configurations, Resource Budgets, and Scoring (Table 6): for all 47 tasks, network mode, Stage 1 development budget, CPU/RAM/disk quotas, runtime caps, and the held-out formula mapping raw quality to a score against reference baselines and full-credit anchors. |
| [14](wiki/14-appendix-c-configuration-tables.md) | Appendix C configuration tables: the shared container and network-isolation stack, fixed OpenRouter/Jina submission-API and Stage 2 verifier-judge profiles, and robustness of the 14-model ranking to alternative aggregations despite heterogeneous per-task rubrics. |
| [15](wiki/15-appendix-c-scoring-and-reference-anchors.md) | Appendix C scoring regimes, reference anchors, and statistical uncertainty (Table 9, §C.5): modest absolute scores are not scoring-formula artefacts, the leaderboard separates into three tiers, and the five leading proprietary configurations beat embedded reference anchors on 88.5%–100.0% of 26 anchored tasks versus 42.3%–69.2% for open-weight models. |
| [16](wiki/16-appendix-d-model-and-harness-configurations.md) | Appendix D Model and Harness Configurations: the 14 configurations — six proprietary and eight open-weight models at maximum reasoning, ten on Claude Code v2.1.309 (including all open-weight models) and four GPT-6 models on Codex v0.164.0, with all 23 GPU tasks on an identical NVIDIA A100-SXM4 40GB across both stages. |
| [17](wiki/17-appendix-e-trajectory-bottleneck-examples.md) | E Examples of Trajectory Bottlenecks: 38 examples from 36 runs showing agents retrieving relevant material yet failing the output contract, a hard speed/quality/resource threshold, their own local measurement, or held-out generalization. |
| [18](wiki/18-appendix-f-task-level-scores.md) | F Task-Level Scores: Figure 7, a Task-level Score@1 heatmap for all 47 tasks across 14 configurations on a shared 0–100 scale, ordered highest first. |
| [19](wiki/19-appendix-g-trajectory-analysis-prompts.md) | G Prompts for Trajectory Bottleneck Analysis: the three prompt templates — independent diagnosis of the 42 lowest-scoring runs, synthesis of recurring patterns before human consolidation into B1–B4, and multi-judge scoring of all runs to quantify the four bottlenecks. |

## Original Source

- Original paper: [Can Coding Agents Build Search Engines?](https://arxiv.org/pdf/2612.16984) (arXiv, December 2026).
- Local copy: [source/source.md](source/source.md).
