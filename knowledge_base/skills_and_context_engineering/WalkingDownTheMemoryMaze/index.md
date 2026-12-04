---
type: research-paper
title: "Walking Down the Memory Maze: Beyond Context Limit through Interactive Reading"
description: "MemWalker builds a tree of summaries over a long text and lets an LLM navigate it like a maze, reading only the segments it needs, to answer questions beyond the context window."
generated:
  by: claude/claude-sonnet-5-5
  at: 2026-10-05T05:01:12Z
sources:
  - id: original
    resource: https://arxiv.org/abs/2310.05029
  - id: local-copy
    resource: source/source.md
tags: [long-context, llm-agents, summarization, retrieval, memory]
---

# Walking Down the Memory Maze: Beyond Context Limit through Interactive Reading

This paper (Princeton / Meta AI, 2023) introduces MemWalker. It splits a long text into segments, summarizes them into a tree of summaries, and then lets the LLM walk down the tree to find the answer to a question. It beats recurrence, retrieval and truncation on long inputs, but only when the base model reasons well.

## How to work through this

Start with the summary (~2 min), then the digest (~10 min), then dive into individual wiki pages for the parts you need.

## Read This Folder

- [Summary](summary.md): plain-language TL;DR and key results.
- [Digest](digest.md): one section per wiki page with key points and the argument in five moves.
- [Explainer](explainer.md): the ideas explained step by step.
- [Critical thinking](critical_thinking.md): strengths, weaknesses and open issues.
- [Questions](questions.md): retrieval-practice questions.

## Wiki

| Page | Covers |
|------|--------|
| [01](wiki/01-overview-and-memwalker-method.md) | Why fixed context windows fall short and the two-stage MemWalker idea |
| [02](wiki/02-method-and-experimental-setup.md) | Related work, tree construction, navigation prompts, datasets and baselines |
| [03](wiki/03-results-and-analysis.md) | Results on QuALITY, SummScreenFD and GovReport, plus reasoning and working-memory ablations |
| [04](wiki/04-recovery-ablations-and-conclusion.md) | Reverting from wrong paths, share of text read, tree trade-offs, conclusion and limitations |
| [05](wiki/05-references.md) | Reference list tail and Appendix A construction and navigation prompts |
| [06](wiki/06-appendix-navigation-trajectory.md) | Worked example of a navigation trajectory with a retraction |

## Original Source

- [arXiv:2310.05029](https://arxiv.org/abs/2310.05029)
- [Local copy](source/source.md)
