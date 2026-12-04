[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Limitations and Related Work
**In one sentence:** The study's token-waste findings are limited by an ambiguous removable-content metric, reasoning analysis restricted to Kimi-K3 with observable traces, and a finite set of models, benchmarks, and fast-changing harnesses that may not generalize.
## Key points
- Token waste is defined as content that can be removed without eliminating useful work, measured systematically with an LLM-as-a-Judge plus intervention-based validation.
- Ambiguous cases remain, especially detours that are unnecessary in hindsight but were reasonable when attempted.
- The metric focuses on removable content and can miss other trajectory-level inefficiency, such as repeatedly pursuing locally reasonable actions after environmental constraints made the task effectively infeasible.
- Complete reasoning traces are not exposed by all providers, so the controlled reasoning-effort analysis focuses on Kimi-K3, whose full reasoning channel is observable.
- For models exposing only summaries or no reasoning text, waste is measured only on observable trajectory content, so conclusions about internal reasoning may not generalize to all models.
- Experiments cover a finite set of frontier models, benchmarks, and agent harnesses across task domains and execution systems, but not the full diversity of architectures, tools, environments, or interaction patterns.
- Harness implementations evolve rapidly, so specific implementation-level waste patterns found in the study may change over time.
---
## 1. Waste definition and what it can miss
**Covers:** study limitations section (p. 20), threats to validity; related-work references listed but not discussed in this chunk.

Token waste means content removable without eliminating useful work, made systematic via LLM-as-a-Judge and intervention-based validation. Ambiguity remains:

> "some cases remain ambiguous, especially detours that are unnecessary in hindsight but reasonable when attempted."

The metric also misses non-removable inefficiency:

> "our metric focuses on removable content and may miss other forms of trajectory-level inefficiency, such as repeatedly pursuing locally reasonable actions after environmental constraints have made the task effectively infeasible."

## 2. Reasoning-trace observability
**Covers:** study limitations section (p. 20), reasoning-effort scope.

> "complete reasoning traces are not exposed by all model providers. Our controlled analysis of reasoning effort therefore focuses on Kimi-K3, whose full reasoning channel is observable."

> "For models that expose only summaries or no reasoning text, waste measurements are limited to observable trajectory content, so conclusions about internal reasoning may not generalize to all models."

## 3. Finite coverage and evolving harnesses
**Covers:** study limitations section (p. 20); References section (pp. 20–23) lists related work without discussion in this chunk.

> "our experiments cover a finite set of frontier models, benchmarks, and agent harnesses. These settings span multiple task domains and execution systems but do not capture the full diversity of agent architectures, tools, environments, or interaction patterns."

> "Harness implementations also evolve rapidly, so specific implementation-level waste patterns may change over time."

Note: this chunk contains only the limitations paragraphs plus the References list (pp. 20–23); it contains no related-work discussion prose, so no related-work claims are summarized here.
**Covers:** study limitations (p. 20) and References list (pp. 20–23); planned coverage: study limitations, threats to validity and related work positioning.
