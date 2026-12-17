---
type: index
title: "AnchorOpt: Structured Runtime Optimization in Agent Harnesses"
description: "Folder index for AnchorOpt, a structured runtime optimization method that improves an existing agent harness with boundary-conditioned local controllers accepted only on whole-corpus downstream gains, with summary, beginner, intermediate and expert readings and wiki pages covering the coupled runtime-control problem, boundary-conditioned search, results versus Self-Harness and GEPA, autonomous discovery, implementation, experimental reporting, transfer, reliability and constraint mitigation."
generated:
  by: claude/muse-ember-1.1
  at: 2026-12-17T09:57:39Z
sources:
  - id: original
    resource: https://arxiv.org/pdf/2612.25069
  - id: local-copy
    resource: source/source.md
tags:
  - agent-harnesses
  - structured-runtime-optimization
  - llm-agents
  - tool-use
---

# AnchorOpt: Structured Runtime Optimization in Agent Harnesses

AnchorOpt improves an existing agent harness without redesigning the agent loop or the host model, by adding small, executable local controllers — anchors — at named runtime boundaries and keeping each one only if it improves whole-corpus task success against the current incumbent. The folder moves from a two-minute summary to plain-words and engineering explanations, then to a critical expert assessment, and finally to nine wiki pages that decompose the problem, method, evidence, implementation and limits in order. Reported gains are conditional rather than uniform: learned controllers help on several hosts, can complement a GEPA prompt and sometimes transfer zero-shot, but they also raise optimization and inference cost.

## How to work through this (summary ~2 min → beginner ~5 min → intermediate ~10 min → expert ~10 min → wiki pages)

Start with [summary](summary.md) for the whole story, then [beginner](beginner.md) for the plain-words walkthrough, [intermediate](intermediate.md) for the mechanisms and evidence in detail, and [expert](expert.md) for claims versus evidence, limitations, and applicability. Use the wiki pages below to dig into each part of the paper in order.

## Read This Folder

- [Summary](summary.md) — Two-minute overview with a human-readable TL;DR and a technical TL;DR, the problem and motivation, the five main ideas (boundary-conditioned local controllers, backward localization, alternating signal–policy search, sequential portfolio construction against a moving incumbent, and adapter-separated optimization and deployment), key findings on BFCL Agent Memory and AppWorld including GEPA composition, zero-shot transfer, τ-bench reliability, CCTU constraints and autonomous discovery, suggestions, and authors and institutions.
- [Beginner](beginner.md) — Plain-language walkthrough defining every technical term it uses inline and in its jargon decoder, including agent, harness, tool call, boundary, anchor, signal, runtime, prompt, token, host model, optimization model and adapter. It explains the five-step method in plain steps, where it can be used, and takeaways such as the 55.2% to 60.6% AppWorld rise, combined GEPA results, transfer limits, cheaper checks but costlier runs, and the large adapter-building cost.
- [Intermediate](intermediate.md) — Explanation for a working engineer maintaining a harness: why visible failures are rarely where runs went wrong, how boundary, signal and executable action constrain each other, how backward localization, alternating search and sequential installation against a moving incumbent work, evidence versus Self-Harness, GEPA, transfer, reliability and CCTU, and how to apply the acceptance discipline without borrowing signals from later in the episode.
- [Expert](expert.md) — Critical assessment of claims versus evidence with split, metric and sample-size qualifiers: conditional gains on BFCL and AppWorld, why the Self-Harness comparison is not a clean four-way race, where GEPA composition and transfer are statistically distinguishable and where they are not, what is genuinely new versus repackaged middleware and validation discipline, weaknesses including small samples, greedy acceptance blind spots, adapter cost and cost-effectiveness, applicability, relevance to AI/ML engineering, agentic systems and the Elisity data platform, and a verdict favouring a narrow pilot.

## Wiki

| Page | Covers |
|---|---|
| [01](wiki/01-anchoropt-overview.md) | Abstract, §1 Introduction including contributions, §2 Related Work, and §3–§3.1 Structured Runtime Optimization through Table 1: the coupled where/what/how runtime-control problem, runtime boundaries pruning invalid signal–action pairs, executable conditional control flow, and the three tractability moves of backward localization, alternating search and sequential installation against a moving incumbent. |
| [02](wiki/02-boundary-conditioned-local-decisions.md) | Boundaries define feasible local decision problems: anchors as (boundary, signal, action) with the five operators NoOp, Reprompt, Suppress, Substitute and Transform; §3.2 decomposing harness search and sequential counterfactual promotion; §3.3 autonomous learning architecture and adapter-separated deployment; and §4 Experiments setup through the opening of §4.1 on BFCL and AppWorld versus Self-Harness. |
| [03](wiki/03-structured-runtime-optimization-results.md) | Results: value of the structured search space versus Self-Harness on BFCL and AppWorld; comparison with GEPA and global/local complementarity (Table 4); zero-shot cross-host portability of an 11-controller portfolio (Table 5); §4.2 repeated-execution reliability on τ-bench (Table 6); §4.3 constraint mitigation and intervention cost on CCTU; and §4.4 autonomous discovery and human guidance. |
| [04](wiki/04-autonomous-discovery-and-deployment.md) | End of the pre-§5 text through §5 Discussion and Conclusion and the start of References: offline frontier-model-assisted discovery (Claude Opus for Granite 4.1-8B on BFCL), deployment around a fixed host without the optimization model at inference, what the results do and do not establish, limitations, and portfolio maintenance under drift. |
| [05](wiki/05-references.md) | References fragment through Appendix A Implementation of AnchorOpt (A–A.5) and the opening of Appendix B.1: the formal objective and feasible controller space, the five-operator adapter contract and adapter size (≈3.3K lines for BFCL, ≈1.9K for AppWorld), whole-corpus TRAIN/DEV acceptance with TEST frozen, Algorithm 1 alternating policy search and signal expansion, richer signals and objectives, and the three BFCL memory backends. |
| [06](wiki/06-experimental-reporting.md) | Experimental reporting: improvement relative to each method's own recorded native harness on matched within-host queries rather than a fully paired four-way experiment; AppWorld task-goal completion (not scenario completion); B.2 what the baselines change; B.3 evaluation qualifications; B.4 optimization and deployment cost (Tables 7–9); and the opening of C–C.1 on backend heterogeneity under a shared GEPA prompt (Table 10). |
| [07](wiki/07-frozen-test-split-results.md) | Frozen test-split backend outcomes and located conditional control: Table 11 illustrative BFCL controllers; §C.2 examples where the activation condition is part of the learned decision; §C.3 backward localization and signal expansion in the human-guided progression; §C.4 frozen GEPA–AnchorOpt complementarity on Granite, Gemma, MiniMax, Sonnet and Qwen plus focused MiniMax mechanism studies; and the §C.5 heading with no body in this chunk. |
| [08](wiki/08-cross-host-transfer-protocol.md) | Cross-host transfer protocol from Granite 4.2-30B's frozen 11-controller portfolio to four BFCL hosts, with results and uncertainty on 303 TRAIN+DEV and 84 TEST queries (Tables 12–13); Appendix D.1 AppWorld pre-execution controller examples and variability (Table 14); D.2 τ-bench repeated-execution reliability (Table 15); and the start of Appendix E on constraint-aware runtime control on CCTU (Table 16). |
| [09](wiki/09-constraint-violation-reduction.md) | Violation reduction versus task outcomes and the intervention-frequency ablation (Table 16): fewer length violations can come with many redundant tool calls and unchanged solve rates; Appendix F.1–F.3 on distinct human-guided and blind autonomous discovery conditions, the Table 17 human-guided progression including the T4 signal-expansion step, blind Opus→Granite and MiniMax results, and the four-state acceptance audit. |

## Original Source

- Original paper: [AnchorOpt: Structured Runtime Optimization in Agent Harnesses](https://arxiv.org/pdf/2612.25069) (arXiv).
- Local copy: [source/source.md](source/source.md).
