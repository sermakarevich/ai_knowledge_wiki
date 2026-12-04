> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Task-Level Performance of Memory Systems (RQ1)
**In one sentence:** Memory-enabled systems give significantly higher partial task progress than the stateless baseline — Mem0 (+0.079) and Hindsight (+0.074) most, Acontext (+0.023) least — but full-task completion stays near zero, with Pass@3 at most 2.5%.
## Key points
- Mem0 achieves the highest mean progress_score at 0.316, a gain of +0.079 over the stateless baseline mean of 0.238 (dz = 0.79, Holm p < 0.001).
- Hindsight achieves mean progress_score 0.311, a gain of +0.074 over stateless (dz = 0.81, Holm p < 0.001).
- Acontext produces a smaller gain of +0.023 over stateless, still statistically significant under the task-aware analysis (dz = 0.41, Holm p = 0.0125).
- Full-task success remains rare: Pass@1 is below 1.5% for every memory-enabled system, and Pass@3 reaches only 2.5% for Mem0 and Hindsight.
- Neither the stateless baseline nor Acontext completes any task across the three repeated executions.
- Pooled results conceal substantial variation across LLM and memory-system combinations, examined directly in RQ3.
- Task-level effects use paired memory-versus-stateless contrasts with task-level dz and Holm correction across the six contrasts; all tests are two-sided with α = 0.05.
---
## Analysis method used for task-level contrasts
**Covers:** statistical preamble before Section 4

- Reports task-level dz for the contrasts, with correction across the six contrasts.
- Associations with task progress use Pearson correlations on complete-case observations after subtracting the corresponding task mean from both variables.
- Significance is assessed using the residual degrees of freedom from the corresponding task-fixed-effects model, with Holm correction across the 11 estimable associations.
- "Acontext non-contradiction is constant, so its correlation is undefined."
- "Failure-category frequencies are reported descriptively."
- "Missing diagnostic values caused by empty retrieval are excluded rather than converted to zero."
- "Incomplete event traces were replaced by complete reruns under the same protocol, while task-level analyses retain the original observations."
- "All 120 Hindsight and GPT-5.5 observations invoked the adapter's local token-overlap fallback at least once. Because its trigger was not logged, we retain this configuration and repeat the relevant analyses without it."
- "The replication package documents execution, substitution, and version details. All tests are two-sided with α = 0.05."

## Task-level performance results (RQ1)
**Covers:** Section 4 intro + Section 4.1

- "Table 1 summarises overall performance for each memory condition, whereas Figure 2 shows performance by LLM and the pooled gain over the stateless baseline."
- Memory-enabled configurations achieve higher partial task progress: Mem0 mean 0.316, Hindsight 0.311, stateless baseline 0.238.
- Gains of +0.079 (Mem0) and +0.074 (Hindsight) are statistically significant with medium-to-large paired effect sizes (Mem0: dz = 0.79, Holm p < 0.001; Hindsight: dz = 0.81, Holm p < 0.001).
- Acontext gain of +0.023 remains statistically significant under the task-aware analysis (dz = 0.41, Holm p = 0.0125).
- "Higher partial progress does not translate into reliable end-to-end completion. Pass@1 remains below 1.5% for every memory-enabled system, while Pass@3 reaches only 2.5% for Mem0 and Hindsight. Neither the stateless baseline nor Acontext completes any task across the three repeated executions."
- "Figure 2 shows that the pooled results conceal substantial variation across LLM and memory-system combinations."

## Figure 2 as described in the chunk
**Covers:** Fig. 2 caption and panels

- "Fig. 2. Task-level performance across memory conditions. Panel (a) reports the mean progress_score of each memory condition for each LLM. Panel (b) reports the pooled gain in mean progress_score of each memory-enabled system relative to the stateless baseline across all LLMs."
- Panel (b) pooled gains: Mem0 +0.079, Hindsight +0.074, Acontext +0.023.
- Panel (a) covers GPT-5.5, Claude Opus 4.8, and Gemini 3.5 Flash; the text extraction of the plotted bar values is garbled in this chunk, so exact per-LLM bar values are not stated here beyond what the body text reports.

## Verbatim answer to RQ1
**Covers:** RQ1 answer box

> "Answer to RQ1: Memory-enabled configurations achieve higher partial task progress than the stateless baseline, but they do not provide reliable full-task completion. Mem0 and Hindsight produce the largest gains, while Acontext provides a smaller but statistically significant gain. Pass@3 reaches only 2.5%, showing that memory helps configurations advance through dependent tasks but remains insufficient for dependable end-to-end success."
