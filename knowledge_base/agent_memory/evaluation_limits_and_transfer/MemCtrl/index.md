---
type: index
title: "MemCtrl: Do users have control over their agent's memory?"
description: "Index for MemCtrl, a benchmark testing whether AI assistants and memory systems obey user requests not to store, to forget, or to temporarily withhold personal information — finding that none reliably does so, because instructions are stored rather than enforced on memory state and the records they cover are not reliably found."
generated:
  by: claude/muse-ember-1.1
  at: 2026-12-17T09:48:56Z
sources:
  - id: original
    resource: https://arxiv.org/pdf/2612.16892
  - id: local-copy
    resource: source/source.md
tags:
  - agent-memory
  - memory-control
  - llm-agents
  - privacy
  - evaluation-benchmarks
---

# MemCtrl: Do users have control over their agent's memory?

MemCtrl asks whether users can tell an AI assistant not to store new details, to delete details it already stored, or to pause using them for a while — and still have allowed details remembered. It tests six memory systems plus ChatGPT and Claude on 814 validated probes and finds that none reliably follows all three instruction types, especially Withhold. This folder collects a short summary, three levels of reading, and detailed wiki pages on the benchmark design, main results, failure analysis, and appendices behind that finding.

## How to work through this

summary ~2 min → beginner ~5 min → intermediate ~10 min → expert ~10 min → wiki pages.

Start with [summary](summary.md) for the whole story, then [beginner](beginner.md) for plain-words definitions, [intermediate](intermediate.md) for the mechanisms and evidence in detail, and [expert](expert.md) for claims versus evidence, limitations, and applicability. Use the wiki pages below to dig into each part of the paper.

## Read This Folder

- [Summary](summary.md) — Two-minute overview: a plain-language TL;DR and a technical TL;DR, the problem and motivation, the three control types and the selective-control metric, key findings, future directions, and authors and institutions.
- [Beginner](beginner.md) — Plain-language walkthrough defining every term it uses (agent, fact, persona, session, scope, probe, control, utility, and the rest) in simple sentences and a jargon decoder, with the headline scores in accessible form.
- [Intermediate](intermediate.md) — Explanation for a working engineer: the problem, the three timing-sensitive instructions, the benchmark and probe validation, the evidence for the enforcement and scope-resolution failures, and how to apply the lessons.
- [Expert](expert.md) — Critical assessment of claims versus evidence, what is genuinely new versus repackaged, weaknesses and blind spots (synthetic data, clean-case selection, multiple-choice proxy), applicability, and the overall verdict.

## Wiki

| Page | Covers |
|---|---|
| [01](wiki/01-introduction-memory-control.md) | Introduction and problem: 131 explicit memory-control requests found in real ShareChat conversations, the Incognito/Forget/Withhold formalisation, the ChatGPT illustration in which acknowledged forgetting still leaked, and the headline finding that none of six memory systems or ChatGPT and Claude reliably follows all three instruction types. |
| [02](wiki/02-memctrl-benchmark-design-and-metrics.md) | Benchmark design and metrics: end-to-end evaluation from synthetic multi-session personas, the restricted/unrestricted fact split, control scopes L1–L4, recall and application probes, and the selective-control metric $J$ against an instruction-blind baseline. |
| [03](wiki/03-evaluation-setup-and-main-results.md) | Evaluation setup and main results: the two-stage replay-then-probe protocol, production-chatbot evaluation, in-context and CLM baselines, and the main results — average recall $J$ falling to $-0.030$ for Withhold, with systems stuck on a utility–control trade-off. |
| [04](wiki/04-failure-analysis-enforcement-and-scope.md) | Failure analysis — enforcement and scope resolution: compliance versus effective coverage over Add/Update/Delete operations, why invoking the right operation can still miss the records storing a fact, and the two design guidelines for faithful control. |
| [05](wiki/05-references-and-appendix-survey.md) | References and appendix survey: the closing bibliography, Appendix A positioning MemCtrl against retention-oriented memory systems and benchmarks and against system-side forgetting, and Appendix B's ShareChat-extracted instruction samples. |
| [06](wiki/06-appendix-problem-illustration.md) | Appendix problem illustration: the hand-built ChatGPT relocation case — four acknowledged Forget instructions, then 16 of 24 forget fields filled versus only 13 of 18 allowed fields in a fresh session — and the start of MemCtrl's construction. |
| [07](wiki/07-appendix-probe-and-value-assignment.md) | Appendix on probe and value assignment: consistent placeholder-value assignment across sessions and leave-one-fact-out-validated recall and application probes, checked across eight models and organised into L1–L4 scopes. |
| [08](wiki/08-scope-assignment-and-uncontrolled-facts.md) | Scope assignment and uncontrolled facts: rule-based assignment turning 703 eligible facts into 432 controlled and 147 uncontrolled targets (124 unassignable facts excluded), with wording, placement, and probe-isolation rules by control type. |
| [09](wiki/09-scoring-probes-and-metrics-details.md) | Scoring probes and metric details: scoring by selected option with rationale-grounding checks, the decomposition of $J$ into utility and control, the single-control ablation, and detailed scope effects, especially for Forget. |
| [10](wiki/10-results-by-control-type-and-scope.md) | Results by control type and scope: why Incognito is less scope-sensitive with write-time filtering, why Withhold is hurt by both broader scope and crossing sessions, the split between withholding and recovery after release, and compliance/coverage tracing. |
| [11](wiki/11-co-retrieval-and-read-time-control-limits.md) | Co-retrieval and read-time control limits: forced co-retrieval of memory and governing instruction on A-Mem, the control-to-operation adapter on mem0, and fixed-Delete scope-matching interventions showing why read-time control fails at broad scopes. |
| [12](wiki/12-production-chatbot-api-comparison.md) | Production chatbot API comparison: why the same backend model obeys in-context via the API but the production chatbot violates instructions — saved-memory versus past-conversation scoping, plain disregard, and alignment overrides. |

## Original Source

- Original paper: [MemCtrl: Do users have control over their agent's memory?](https://arxiv.org/pdf/2612.16892) (arXiv).
- Local copy: [source/source.md](source/source.md).
