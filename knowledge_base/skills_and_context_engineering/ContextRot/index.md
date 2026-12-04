---
type: Folder Index
title: "Context Rot: How Increasing Input Tokens Impacts LLM Performance | Chroma"
description: Chroma's 2025 technical report showing that 18 LLMs get worse as input length grows, even on very simple tasks, and what that means for context engineering.
generated:
  by: claude/claude-sonnet-5-5
  at: 2026-10-05T04:55:00Z
sources:
  - id: original
    resource: https://research.trychroma.com/context-rot
  - id: local-copy
    resource: source/source.md
tags: [context-rot, long-context, llm-evaluation, context-engineering]
---

# Context Rot: How Increasing Input Tokens Impacts LLM Performance | Chroma

Chroma (Hong, Troynikov, Huber, July 2025) tests 18 language models and shows that they get worse as the input grows longer, even when the task stays equally easy. The popular Needle in a Haystack benchmark hides this, because it only tests simple lexical lookup. The report looks at needle-question similarity, distractors, haystack structure, LongMemEval chat memory and a repeated-words copy task, and concludes that how information is presented matters as much as whether it is present.

## How to work through this

1. Read the [summary](summary.md) first (about 2 minutes) for the plain-language idea and the main findings.
2. Then read the [digest](digest.md) (about 10 minutes) for one section per wiki page with the key points.
3. Open the wiki pages below when you need detail on a specific experiment.

## Read This Folder

- [Summary](summary.md): TL;DR, motivation, main ideas, findings and limits.
- [Digest](digest.md): condensed key points from every wiki page.
- [Explainer](explainer.md): the topic explained in simple terms.
- [Critical thinking](critical_thinking.md): strengths, weaknesses and open questions.
- [Questions](questions.md): retrieval practice with answers.

## Wiki

| Page | Covers |
|---|---|
| [01](wiki/01-context-rot-overview.md) | Why NIAH is not enough, the fixed-difficulty design, the 18 models and the six experiments |
| [02](wiki/02-needle-question-similarity-and-distractors.md) | Needle-question similarity, distractors, needle-haystack similarity, and hallucination vs abstention by model family |
| [03](wiki/03-haystack-structure-and-longmemeval.md) | Shuffled vs coherent haystacks, focused vs full LongMemEval prompts, start of the repeated-words task |
| [04](wiki/04-repeated-words-and-model-behaviors.md) | How each model family fails on repeated words, and the authors' conclusion on context engineering |
| [05](wiki/05-appendix-models-and-figures.md) | Appendix: judge alignment, the model and embedding rosters, and the figure index |

## Original Source

- Original article: [https://research.trychroma.com/context-rot](https://research.trychroma.com/context-rot)
- Local copy: [source/source.md](source/source.md)
