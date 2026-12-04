---
type: Index
title: Context Language Models
description: Index of the distilled folder for the paper "Context Language Models" (arXiv 2609.37725), which lets a model manage its own context as an editable file.
generated:
  by: claude/claude-sonnet-5-5
  at: 2026-10-06T13:45:00Z
sources:
  - id: original
    resource: https://arxiv.org/pdf/2609.37725
  - id: local-copy
    resource: source/source.md
tags: [context-management, long-horizon-agents, reinforcement-learning, kv-cache]
---

# Context Language Models

This paper gives an AI agent its working memory as a text file that it can edit freely, instead of using fixed human-written rules for what to keep. Models that did this scored higher and used less compute on web research, coding and long optimization tasks. The paper also shows how to teach this skill (skill documents, reinforcement learning) and how to serve edited contexts more cheaply.

## How to work through this

1. Read the [summary](summary.md) (about 2 minutes) for the problem, ideas and findings.
2. Read the [digest](digest.md) (about 10 minutes) for one-sentence takeaways and key points from every wiki page.
3. Open the wiki pages below for the detail on any topic, then test yourself with [questions](questions.md).

## Read This Folder

- [summary](summary.md): short overview of the paper
- [digest](digest.md): key points of all wiki pages in one file
- [explainer](explainer.md): plain-language explanation
- [critical_thinking](critical_thinking.md): strengths, weaknesses and open questions
- [questions](questions.md): retrieval practice questions with answers

## Wiki

| Page | Covers |
|---|---|
| [01](wiki/01-overview-and-clm-idea.md) | Core CLM idea, headline results, emergent behaviors |
| [02](wiki/02-clm-design-and-context-file.md) | Related work, ContextBench pilot, context-as-a-file design |
| [03](wiki/03-compute-accounting-prefix-reuse.md) | Prefix-reuse FLOPs, steering, skill evolution, stepwise GRPO, SCR, zero-shot results |
| [04](wiki/04-open-discovery-long-horizon-tasks.md) | Open discovery testbeds: math problems, EdgeBench-10, agent swarms |
| [05](wiki/05-results-best-score-and-speedup.md) | Best-score and held-out speedup figure (garbled extraction) |
| [06](wiki/06-clm-vs-codex-style-summary.md) | CLM versus Codex-style summarization on repository optimization |
| [07](wiki/07-reinforcement-learning-for-clms.md) | RL on Qwen3.5-9B for BrowseComp-Plus, efficiency reward |
| [08](wiki/08-related-work.md) | End of reference list and Appendix A: extended related work, and how CLMs differ |
| [09](wiki/09-discussion-and-limitations.md) | End of related work (cache reuse, RL, efficiency rewards, memory) and Appendix B on Suffix Cache Reuse |
| [10](wiki/10-appendix-prefix-cache-reasoning-stripping.md) | SCR in ordinary chat serving, remaining re-prefill waste, cost of edits and reasoning-token stripping |
| [11](wiki/11-appendix-needle-retention.md) | ContextBench tasks, context pressure and sample operations |
| [12](wiki/12-appendix-summary-baseline-mechanism.md) | Summary and Base prompts for KV Store, detailed setups for TerminalBench, BrowseComp-Plus and others |
| [13](wiki/13-appendix-experiment-setup.md) | RL training and evaluation settings, CLM gains growing with model ability |
| [14](wiki/14-appendix-heilbronn-triangle-results.md) | Heilbronn triangle chart panel (garbled extraction) |
| [15](wiki/15-appendix-circle-packing-sum-of-radii.md) | Four open optimization panels (Figure 18, garbled) and the 128K comparison |
| [16](wiki/16-appendix-subagent-comparison-qwen.md) | 128K EdgeBench-10 comparison and evolved-skill results on ContextBench |
| [17](wiki/17-appendix-accuracy-tables.md) | RL training curves and context-length awareness diagnostic |

## Original Source

- Paper: [https://arxiv.org/pdf/2609.37725](https://arxiv.org/pdf/2609.37725)
- Local copy: [source/source.md](source/source.md)
