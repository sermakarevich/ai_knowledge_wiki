---
type: index
title: "Simplicity is Enough: ReAct Agents for Prompt Optimization"
description: "Folder guide to ReAPO, a simple ReAct-agent loop for prompt optimization that matches GEPA/MIPROv2 with far fewer rollouts."
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-12-04T06:38:00Z
sources:
  - id: original
    resource: https://arxiv.org/abs/2611.36061
  - id: local-copy
    resource: source/source.md
tags: [prompt-optimization, react-agents, llm-evaluation, enterprise-ai]
---

# Simplicity is Enough: ReAct Agents for Prompt Optimization

ReAPO reframes prompt optimization as a lightweight ReAct agent loop: evaluate on the training set, diagnose worst-case failures, and revise a single prompt lineage. This folder distills the paper across four reading levels plus 22 wiki pages, with emphasis on efficiency evidence, ablations, and reusable protocol rules.

## How to work through this

Read in order, from short to deep: [Summary](summary.md) (~2 min) for the headline claims, [Beginner](beginner.md) (~5 min) for plain-language mechanics, [Intermediate](intermediate.md) (~10 min) for method and results detail, [Expert](expert.md) (~10 min) for claims-vs-evidence scrutiny — then dip into the wiki pages below for protocol text, ablations, and task-specific prompt rules.

## Read This Folder

- [Summary](summary.md) — TL;DR, problem, main ideas, key findings, and future directions.
- [Beginner](beginner.md) — plain-language walkthrough of the test-and-fix loop and where it applies.
- [Intermediate](intermediate.md) — problem setup, method, evidence, application guidance, and limits.
- [Expert](expert.md) — claims vs evidence, novelty, blind spots, applicability, and verdict.
- [X post](x_post.md) — the draft post for X about this source (short post, long version, reply, media note).

## Wiki

| Page | Covers |
| --- | --- |
| [01 — ReAPO Overview and Claims](wiki/01-reapo-overview-and-claims.md) | ReAPO loop framing and the sufficiency-plus-efficiency thesis vs GEPA/MIPROv2 |
| [02 — Related Work: Prompt Optimization](wiki/02-related-work-prompt-optimization.md) | Single-prompt, compound-system, and search-heavy baselines and the open credit-assignment gap |
| [03 — ReAPO Method: ReAct Loop](wiki/03-reapo-method-react-loop.md) | THINK/ACT loop, per-round evaluation, diagnostics distillation, attribution, anti-memorization |
| [04 — Cost Efficiency Results](wiki/04-cost-efficiency-results.md) | Rollouts, tokens, API cost, and wall-time vs GEPA on six public benchmarks |
| [05 — Results Analysis Ablation](wiki/05-results-analysis-ablation.md) | Traces and diagnostics vs score-only across GPT-4.1 Mini, GPT-5, and enterprise tasks |
| [06 — References and Model Cards](wiki/06-references-and-model-cards.md) | References tail, GPT-5 system card, GPT-4.1 Mini optimizer results, MCP implementation details |
| [07 — Qwen3.5-9B on Enterprise Tasks](wiki/07-open-source-enterprise-agentic-tasks.md) | Qwen3.5-9B as system and optimizer model on enterprise agentic tasks |
| [08 — Selection and Generalization](wiki/08-selection-and-generalization.md) | Best-on-train selection with no held-out data and test-set generalization |
| [09 — Claim History Task Schema](wiki/09-claim-history-task-schema.md) | Claim History inputs, mutually exclusive outputs, and lookup tool |
| [10 — Agent Tool Interface](wiki/10-agent-tool-interface.md) | MCP tool inventory: inspection, editing, execution, results, logging, usage |
| [11 — Optimization Protocol Rules](wiki/11-optimization-protocol-rules.md) | Guardrails, worst-case focus, failure taxonomy, pipeline awareness, generalization |
| [12 — Optimization Rounds Loop](wiki/12-optimization-rounds-loop.md) | Fixed six-step round cycle, accept-or-revert rule, and final summary |
| [13 — Prompt Revision Rules](wiki/13-prompt-revision-rules.md) | Targeted cumulative edits, stochastic-task awareness, anti-memorization, validation |
| [14 — Prompt Content Guidelines](wiki/14-prompt-content-guidelines.md) | Multi-hop summary inclusions, bridge terms, and exclusions with good-practice patterns |
| [15 — General Output Instructions](wiki/15-general-output-instructions.md) | Summary-only output rules, entity inference, and the AIME answer schema |
| [16 — Math Identities and Facts](wiki/16-math-identities-and-facts.md) | Reusable math identities, validation rules, LiveBench-Math and IFBench settings |
| [17 — Response Module: Instruction Following](wiki/17-response-module-instruction-following.md) | Strict final-response rules: repetition, counts, wrappers, endings, conflict priority |
| [18 — Privacy-Preserving Request Module](wiki/18-privacy-preserving-request-module.md) | Redacted external requests with placeholders plus faithful local reconstruction |
| [19 — Prompt Examples for Style](wiki/19-prompt-examples-style.md) | Style examples, privacy reminders, and Claim History optimized prompts |
| [20 — Historical Claim-Search Task](wiki/20-historical-claim-search-task.md) | Claim-search task instruction, success content, formatting rules, code pairs |
| [21 — Scheduling Behavior](wiki/21-scheduling-behavior.md) | Meeting scheduling preconditions, collision handling, and tool-call budget |
| [22 — Output-Format Specification](wiki/22-output-format-spec.md) | Scheduling JSON shapes, eval alignment, and Product-Questions and SQL prompts |

## Original Source

- arXiv: [Simplicity is Enough: ReAct Agents for Prompt Optimization](https://arxiv.org/abs/2611.36061)
- Local copy: [source/source.md](source/source.md)
