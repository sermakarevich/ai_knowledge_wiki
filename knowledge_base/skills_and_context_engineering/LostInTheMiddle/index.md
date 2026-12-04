---
type: research
title: "Lost in the Middle: How Language Models Use Long Contexts"
description: "Liu et al. (2023) show that language models use long inputs unevenly: accuracy is best when the relevant passage is at the start or end and worst in the middle, and longer windows do not fix this."
generated: { by: claude/claude-sonnet-5-5, at: 2026-10-05T04:56:00Z }
sources:
  - { id: original, resource: https://arxiv.org/abs/2307.03172 }
  - { id: local-copy, resource: source/source.md }
tags: [long-context, rag, position-bias, llm-evaluation]
---

# Lost in the Middle: How Language Models Use Long Contexts

This paper asks whether language models really use everything in a long input. By moving one relevant passage around inside a long prompt, the authors find a U-shaped accuracy curve: models do best when the answer is at the start or end and worst in the middle. Longer context windows do not remove the problem, and retrieving more documents often adds cost without much gain.

## How to work through this

1. Start with the [summary](summary.md) (~2 min) for the main finding and its numbers.
2. Read the [digest](digest.md) (~10 min) for one section per wiki page, with key points.
3. Open the wiki pages below when you need detail on a specific experiment or table.

## Read This Folder

- [summary](summary.md): short overview of the problem, ideas and findings
- [digest](digest.md): all wiki pages condensed, plus the five-move argument
- [explainer](explainer.md): plain-language walkthrough
- [critical_thinking](critical_thinking.md): strengths, limits and open questions
- [questions](questions.md): retrieval practice questions linked to wiki pages

## Wiki

| Page | Covers |
|------|--------|
| [01](wiki/01-overview-and-main-finding.md) | Title block and the start of the abstract |
| [02](wiki/02-introduction-and-multi-document-qa.md) | Introduction, the U-shape, and the multi-document QA setup |
| [03](wiki/03-prompt-examples-and-key-value-retrieval.md) | Prompt examples, position and length changes, models tested, Figure 5 |
| [04](wiki/04-model-results-and-context-length.md) | Model results, extended-context models, key-value retrieval |
| [05](wiki/05-why-it-happens-architecture-and-instruction-tuning.md) | Why it happens: encoder-decoder vs decoder-only, query-aware contextualization starts |
| [06](wiki/06-query-aware-contextualization.md) | Query-aware contextualization results and the instruction-tuning question |
| [07](wiki/07-instruction-tuning-and-open-domain-qa-case-study.md) | Instruction tuning, Llama-2 size effects, open-domain QA case study |
| [08](wiki/08-conclusion-and-references-a.md) | References (middle) and Figure 12 (unambiguous questions) |
| [09](wiki/09-references-b-and-appendix.md) | References (end) and appendix robustness checks |
| [10](wiki/10-appendix-token-statistics.md) | Token statistics and full multi-document QA result tables |

## Original Source

- Paper: [arXiv 2307.03172](https://arxiv.org/abs/2307.03172)
- Local copy: [source/source.md](source/source.md)
