---
type: index
title: On the science of autonomous research and discovery I
description: Folder index for the paper on autonomous LLM research systems, covering IID versus Metropolis hill-climbing, NK-landscape theory, and multiagent compute-latency tradeoffs across eight code tasks.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-12-10T17:46:33Z
sources:
  - id: original
    resource: https://arxiv.org/pdf/2612.15488
  - id: local-copy
    resource: source/source.md
tags: [autonomous-research, llm-agents, code-optimization, metropolis-sampling, nk-landscapes]
---

# On the science of autonomous research and discovery I

This folder distills the paper into a layered reading path from a two-minute summary to deep expert analysis. It covers how single and parallel LLM agents hill-climb verifiable code tasks, and when refinement, prompt steering, or more agents help. Start at the top and go deeper as needed.

## How to work through this

Read the [summary](summary.md) (~2 min) for the core result, then the [beginner](beginner.md) guide (~5 min) for plain-words concepts. Continue to the [intermediate](intermediate.md) guide (~10 min) for mechanisms and evidence, then the [expert](expert.md) analysis (~10 min) for claims, limits, and applicability. Finish with the wiki pages below for section-by-section detail.

## Read This Folder

- [Summary](summary.md) — TL;DR, problem, ideas, findings, and future directions.
- [Beginner](beginner.md) — plain-words explanation with a jargon decoder.
- [Intermediate](intermediate.md) — mechanisms, evidence, and how to apply it.
- [Expert](expert.md) — claims versus evidence, novelty, weaknesses, and verdict.

## Wiki

| Page | Covers |
| --- | --- |
| [01](wiki/01-contents-introduction-overview.md) | Paper contents map and introduction framing of trial-and-error learning, exploration, and communication |
| [02](wiki/02-reward-information-single-proposal.md) | How much reward information one proposal destroys and why roughness decides refine-versus-explore |
| [03](wiki/03-autonomous-research-formalism-setup.md) | Agent-plus-harness formalism, Metropolis rule, NK landscapes, and bin-packing setup |
| [04](wiki/04-reward-reparameterization.md) | Rank-based metrics, IID best-reward distributions, and start of single-agent optimization |
| [05](wiki/05-semantic-vs-behavioral-distance.md) | Semantic versus behavioral program distance and landscape roughness measurements |
| [06](wiki/06-multiagent-autoresearch.md) | Non-communicating cohorts, compute versus latency, ergodicity, and glassy memory |
| [07](wiki/07-numeric-cohort-scale-fragment.md) | Cohort compute-latency tradeoff and Weibull first-hit scaling laws |
| [08](wiki/08-conclusion.md) | Conclusion: continual learning, diversity, tradeoff results, and four open questions |
| [09](wiki/09-authors-references-fragment.md) | Bibliography fragment, no argument or result |
| [10](wiki/10-appendix-related-works.md) | Related works on NK theory, program search, evolutionary autoresearch, and multi-agent systems |
| [11](wiki/11-evaluation-describer-model.md) | Describer-model evaluation of description embeddings for bin-packing programs |
| [12](wiki/12-appendix-autoresearch-task-details.md) | Bin-packing task details, prompts, scoring, and fixed- versus fresh-stream evaluation |
| [13](wiki/13-response-format-prompts.md) | Response format, circle-packing and pruning task definitions, prompts, and scoring |
| [14](wiki/14-figures-task-results-a.md) | Behavioral memory results, matrix-multiplication spec, and start of protein design |
| [15](wiki/15-numeric-thresholds-fragment.md) | OCR fragment on protein-design Metropolis behavior and function-minimization setup |
| [16](wiki/16-appendix-loop-lines-atcoder.md) | Loop-lines AtCoder task, reasoning and ban effects, and Metropolis efficiency gains |
| [17](wiki/17-figures-results-b.md) | Codeforces ban and Metropolis versus IID results on two competition problems |
| [18](wiki/18-appendix-reward-landscape-roughness.md) | Reward-landscape roughness estimators and Best-Fit plateau geometry |
| [19](wiki/19-appendix-circle-packing-pitfalls.md) | Circle-packing glassy failure case for Muse Spark 1.3 under Metropolis |
| [20](wiki/20-appendix-multiagent-communications.md) | Initial communicating-agent examples versus independent-agent baselines |

## Original Source

- ArXiv PDF: [On the science of autonomous research and discovery I](https://arxiv.org/pdf/2612.15488)
- Local copy: [source/source.md](source/source.md)
