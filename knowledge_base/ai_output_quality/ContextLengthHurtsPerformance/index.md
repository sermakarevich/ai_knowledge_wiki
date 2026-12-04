---
type: Research Paper Index
title: Context Length Alone Hurts LLM Performance Despite Perfect Retrieval
description: Paper showing that longer input hurts LLM accuracy by 13.9%–85% even when retrieval is perfect, whitespace-only, or masked, plus a "Retrieve then Solve" fix.
generated:
  by: claude/claude-sonnet-5-5
  at: 2026-10-06T13:57:00Z
sources:
  - id: original
    resource: https://arxiv.org/abs/2510.05381
  - id: local-copy
    resource: source/source.md
tags: [long-context, llm-evaluation, retrieval, reasoning, prompting]
---

# Context Length Alone Hurts LLM Performance Despite Perfect Retrieval

Many people think models fail on long inputs because they cannot find the right facts. This paper tests that idea: the models copy out every needed fact exactly, yet accuracy still falls as the input grows, even when the extra text is blank spaces or is hidden from the model. A simple fix is to have the model copy out the facts first, then answer in a fresh, short prompt.

## How to work through this

Start with the [summary](summary.md) (~2 min), then read the [digest](digest.md) (~10 min), then open the wiki pages below for the details you need.

## Read This Folder

- [Summary](summary.md): short overview of the problem, ideas, findings and limits.
- [Digest](digest.md): one-sentence summary and key points for every wiki page.
- [Explainer](explainer.md): plain-language walkthrough of the paper.
- [Critical thinking](critical_thinking.md): strengths, weaknesses and open questions.
- [Questions](questions.md): retrieval-practice questions to test your memory.
- [X post](x_post.md): draft post for X about this paper.

## Wiki

| Page | Covers |
|------|--------|
| [01](wiki/01-context-length-alone-hurts-performance.md) | Core claim: length alone degrades performance 13.9%–85%, and reciting evidence first helps |
| [02](wiki/02-experimental-design.md) | Related work, the controlled benchmark, strict exact-match retrieval, four tasks, three distraction types |
| [03](wiki/03-results-on-problem-solving-tasks.md) | Accuracy versus retrieval on VarSum, GSM8K, MMLU, HumanEval; whitespace results; closed-source models |
| [04](wiki/04-gsm8k-analysis-and-appendix.md) | Distance control, masking, Retrieve then Solve results, conclusions and limitations |
| [05](wiki/05-appendix-problem-description.md) | Prompt templates and the two-step Retrieval before Reasoning prompt |
| [06](wiki/06-appendix-document-examples.md) | RULER example, full result tables 6–9, compute and licence notes |

## Original Source

- [arXiv: Context Length Alone Hurts LLM Performance Despite Perfect Retrieval](https://arxiv.org/abs/2510.05381)
- [Local copy](source/source.md)
