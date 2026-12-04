[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Suffix KV Reuse Prefill Savings (Figure 13)
**In one sentence:** Reusing KV cache for the unchanged suffix after a context edit cuts prefill compute by 4–15% per request versus standard prefix caching with no measurable accuracy loss.
## Key points
- Figure 13 compares suffix KV reuse versus standard prefix caching on Qwen3.6-27B at 32K context.
- It tests two management styles: model-driven (NOOA's context API) and harness-driven (summarize, keep the last 10 events).
- Across MLE-bench Lite, OfficeQA Pro, and DeepSWE, it cut prefill compute by 4–15% per request versus standard prefix caching.
- Task accuracy showed no measurable impact while saving that prefill compute.
- Savings are largest on OfficeQA Pro because the surviving suffix is large: about 10K tokens, roughly 60% of the prompt on average.
- The reason the suffix is large on OfficeQA Pro is that tool calls retrieve long documents that remain in context.
- The prototype was evaluated with one open model (Qwen3.6-27B) in one serving engine, and measured prefill compute, not end-to-end latency or cost.
---
## Figure 13 setup
**Covers:** Figure 13 caption and experiment setup

| Setting | Value from chunk |
|---|---|
| Comparison | Suffix KV reuse versus standard prefix caching |
| Model | Qwen3.6-27B |
| Context length | 32K context |
| Model-driven condition | NOOA's context API |
| Harness-driven condition | Summarize, keep the last 10 events |
| Left panel | Reduction in prefilled input tokens per request |
| Right panel | Change in reward, in each benchmark's own metric |

Reward metrics named in the chunk:

| Benchmark | Reward metric |
|---|---|
| DeepSWE | fail-to-pass rate |
| MLE-bench Lite | mean leaderboard percentile |
| OfficeQA Pro | task score |

Verbatim setup quote:
> "Figure 13 | Suffix KV reuse versus standard prefix caching, Qwen3.6-27B at 32K context, under model-driven (NOOA's context API) and harness-driven (summarize, keep the last 10 events) context management. Left: reduction in prefilled input tokens per request. Right: change in reward, measured in each benchmark's own metric (DeepSWE: fail-to-pass rate; MLE-bench Lite: mean leaderboard percentile; OfficeQA Pro: task score)."

## Prefill savings and accuracy effect
**Covers:** Section 7 result fragment on DeepSWE, MLE-bench Lite, OfficeQA Pro

- Benchmarks covered: "MLE-bench Lite, OfficeQA Pro and the agentic coding benchmark DeepSWE (Datacurve, 2026)".
- Saving: "it cut prefill compute by 4–15% per request compared with standard prefix caching".
- Accuracy: "with no measurable impact on task accuracy (Figure 13)".

## Why OfficeQA Pro saves the most
**Covers:** Section 7 explanation of suffix size

- Claim: "Savings are largest on OfficeQA Pro because the suffix text that survives an edit is large, about 10K tokens or roughly 60% of the prompt on average".
- Mechanism: "because the agent's tool calls retrieve long documents that remain in context."

## Limits and related serving work
**Covers:** Limitations, Related Work, Discussion fragments in chunk

- Small benchmarks: "OfficeQA Pro v2 has 90 questions and MLE-bench Lite has 22 competitions, so small differences between strategies or models may not be significant."
- Single open model for KV reuse: "The suffix KV-reuse prototype was evaluated with one open model (Qwen3.6-27B) in one serving engine."
- Approximation and metric limit: "It is an approximation to full recomputation, and we measured prefill compute, not end-to-end latency or cost."
- Why standard prefix caching wastes work: "Standard prefix caching reuses cached states only for a matching prefix, so edits within the history can require re-prefilling the retained suffix."
- Related approaches: "Context Language Models (Shao et al., 2026) introduce Suffix Cache Reuse", "SideQuest (Kariyappa and Suh, 2026) removes selected cache content", and "Cache Engineering for Agents (Fu et al., 2026) co-designs cache operations and a serving engine to avoid re-prefilling retained context."
- Co-design takeaway: "Inference engines can make the resulting edits cheaper by reusing the KV cache of the unchanged suffix."
- Design direction quoted: "Connect the harness to the inference engine. Design serving so that context edits preserve reusable computation and release KV cache entries that are no longer needed."
