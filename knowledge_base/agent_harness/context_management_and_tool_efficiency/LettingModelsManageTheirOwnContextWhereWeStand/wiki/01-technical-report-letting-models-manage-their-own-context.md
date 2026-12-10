[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Technical Report: Letting Models Manage Their Own Context
**In one sentence:** The report compares harness-driven compaction (harness summarizes history when the window fills) against model-driven compaction (the model itself decides when and what to compact via NOOA's context API) on document research and ML engineering across 8K–512K budgets, finding effective API use raises accuracy with fewer tokens especially at tight budgets, with up to 15% prefill savings from suffix KV-cache reuse.
## Key points
- Agent harnesses today manage context for the model: when the window fills, the harness triggers a compaction that summarizes the history; the alternative studied is model-driven management where the model decides when and what to compact through a context API.
- Tests ran in NOOA, NVIDIA's open source agent harness, on document research (OfficeQA Pro v2) and machine learning engineering (MLE-bench Lite) across context budgets from 8K to 512K tokens.
- Effective context-API use reaches higher accuracy, often with fewer input tokens, especially at tight budgets: GPT 6.1 (Sol) nearly triples its score at a 32K budget on OfficeQA Pro v2 (21% → 56%), and Kimi gains with up to 41% fewer input tokens.
- Models differ widely in how often they use the API, how aggressively they compact, and when they start compacting, and prompt changes shift that timing.
- Inference-engine optimization — reusing the KV cache of the unchanged suffix after an edit — cuts prefill compute by up to 15% per request with no measurable change in accuracy.
- The authors frame this as a co-design frontier: models trained to manage their own context, served by inference engines that support KV cache editing.
- NOOA was built around six core ideas, one being model control over the harness through APIs including context compaction, motivated by letting the agent decide what to keep, summarize, and retrieve (Cabral and Furgale, 2026).
---
## Abstract
**Covers:** Report header (arXiv:2611.34147v1 [cs.AI] 25 Nov 2026) and abstract

Authors: Alessio Devoto, Avinash Vem, Tara Safavi, Sanjay Kariyappa, Yu-Hsuan Tseng, Paul Furgale, Ricardo Silveira Cabral. © 2026 NVIDIA. All rights reserved. NVIDIA Technical Report.

> "Agent harnesses today manage context on the model's behalf: when the window fills, the harness triggers a compaction that summarizes the history. We study the alternative, model-driven context management, in which the model itself decides when and what to compact through a context API."

Setup stated in abstract: models given control over their own context in NOOA and the two strategies compared "on document research and machine learning engineering across context budgets from 8K to 512K tokens."

Headline numbers from abstract:

| Claim | Numbers |
|---|---|
| GPT 6.1 at 32K budget on OfficeQA Pro v2 | 21% → 56% ("nearly triples") |
| Kimi input-token saving | up to 41% fewer input tokens |
| Suffix KV-cache reuse prefill saving | up to 15% per request, no measurable accuracy change |

## 1. Introduction
**Covers:** Section 1 (NOOA motivation, related work, research questions, four takeaways)

NOOA (Furgale et al., 2026) built around six core ideas; one was direct model control over the harness through APIs, including context compaction. Motivation:

> "an agent should be able to decide which parts of its history to keep in context, which to summarize, and which to retrieve when needed (Cabral and Furgale, 2026)."

Related work named: SideQuest (Kariyappa and Suh, 2026), Context Language Models (Shao et al., 2026), and Codex experimental context-management mode combining "history and notes with a new_context tool for starting a fresh context window" (OpenAI Codex, 2026b).

Research questions: "Can current models manage their own context effectively? Does it improve task performance? And can inference engines turn model-managed context into cheaper inference?"

Four takeaways (Section 4 / 5+6 / 7 / 10 pointers in source):
- Model-driven management "can push the accuracy-efficiency frontier" — effective API users reach higher accuracy, often with fewer input tokens, especially at tight budgets (GPT-6.1 Sol 21% → 56% at 32K on OfficeQA Pro v2; Section 4).
- Models differ in API use and compaction timing; some barely use it, some compact in large aggressive steps, some compact earlier than needed; prompt changes shift timing (Sections 5 and 6).
- Inference engines can make edits cheaper: today's engines reuse KV cache only up to the first prompt change (vLLM Team), so every edit forces recompute of everything after it; reusing the unchanged suffix cuts prefill up to 15% with no measurable accuracy change (Section 7).
- Co-design frontier: full promise needs "models trained to manage their own context and inference engines built to serve it efficiently at scale" (Section 10).

## Figure 1 — Harness-driven vs model-driven
**Covers:** Figure 1 caption and diagram text

Harness-driven (harness decides when to compact): before — Task + e1–e12; usage crosses 80% → harness asks a model to summarize. After — Task + "Summary of e1–e2" + e3–e12. "Initial instructions and the 10 most recent events are kept verbatim."

Model-driven (model decides when and what to compact): before — Task + e1–e12 with usage indicator 85%; model picks e3–e9 and writes a summary. After — Task + e1–e2 + "Summary of e3–e9" + e10–e12 + archive (by tag).

Caption: "In harness-driven context management (top), the harness triggers compaction when context usage reaches a threshold. In model-driven context management (bottom), the model edits its own context along the way."

## 2. From Harness-Driven to Model-Driven Context Management
**Covers:** Section 2

Problem: agent history (tool calls, outputs, model turns) grows, causing "context rot (Chroma Research, 2025)" — harder to find/use relevant information and eventually exceeding the window.

Harness-driven: when usage crosses a threshold, the harness summarizes history (Figure 1, top) — "compaction." The harness heuristic decides when and what; the model only generates the summary. "While simple, this approach can be lossy and lead to loss of key task-relevant information in the model's context."

Model-driven: model decides when and what to compact (Figure 1, bottom). In NOOA the model inspects history and replaces a range of events with a summary via the context API (the `collapse` call). Compacted events are archived, retrievable by tag. Listing 2:

```python
# Replace events 3..17 with a summary; returns the summary tag "3..17"
summary_tag = self.events.collapse(
    "3", "17", summary_text="Explored the repo layout; tests live in tests/unit."
)

# The originals are archived, not deleted: retrieve any event by its original tag
original = self.events["9"]
```

Caption: "Collapsing events and retrieving an archived event by its original tag through NOOA's context API."

## 3. Experimental Setup
**Covers:** Section 3 (benchmarks, two strategies, budgets, models; figure fragment at chunk end excluded)

Benchmarks:

| Benchmark | Size | Task | Why it stresses context |
|---|---|---|---|
| OfficeQA Pro v2 (Databricks AI Research Team, 2026) | 90 questions on U.S. federal receipts and expenditures | Search and read a large pre-parsed document corpus | Reading documents fills context quickly; tests retaining evidence across research |
| MLE-bench Lite (Chan et al., 2024; OpenAI) | 22 Kaggle competitions | Inspect datasets, write/debug code, evaluate, submit predictions | Must track experiments, implementation choices, execution feedback while iterating |

Strategies compared:

| Strategy | Rule |
|---|---|
| Harness-driven | At 80% of context budget, harness summarizes earlier history, preserving initial instructions and 10 most recent events |
| Model-driven | Model gets NOOA context API + live usage indicator + instruction to consider compacting only once usage reaches 85% + context-pressure warning when context approaches its limit |

Budgets: sweep 8K to 512K tokens; shrinking budget raises "context pressure, the ratio of what the task needs to what the window holds," simulating much longer tasks. Each budget is a hard request-size limit; over-budget requests fall back to removing oldest events and retrying; after three failures the run counts as a wrong answer.

Models evaluated (four): GPT-6.1 Sol (OpenAI, 2026), Kimi K3 (Kimi Team, 2026), DeepSeek V4 Pro (DeepSeek AI, 2026), Claude Opus 5.5 (Anthropic, 2026).

**Covers:** Report header through Section 3 (chunk pp. 1–3; trailing score-vs-budget figure fragment belongs to chunk 02)
