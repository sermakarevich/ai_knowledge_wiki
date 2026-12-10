[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Reader Effort Score Input (K/Q) Output
**In one sentence:** The chunk reports per-question reader-effort scaling details (mean nugget score with mean input/output/total tokens in thousands per question), LoCoMo accuracy-versus-cost results for memory methods with GPT-6 Luna, and per-question query cost (accuracy, calls, latency) for two readers.
## Key points
- Table 15 reports BEAM-100K scaling details per reader and effort level, where Score is mean nugget score (×100) and Input/Output/Total tokens are means per question in thousands.
- On the Table 15 BEAM-100K slice, GPT-6.1 Sol xHigh reaches the highest listed score of 95.00 at 98.204 input / 0.424 output / 98.628 total K/Q, while GPT-6 Luna scores stay at 91.00–93.00 across None–xHigh effort.
- Input tokens dominate output tokens by roughly two orders of magnitude: e.g. GPT-6 Luna xHigh uses 95.935 input vs 0.470 output K/Q, and Qwen 3.8 Flash xHigh uses 84.926 input vs 0.699 output K/Q in Table 15.
- The second scaling table lists per-question scores of 56.82–70.83 with much larger Qwen 3.8 Flash input usage (157.804–207.606 K/Q) versus GLM-5.3 Flash (20.188–46.652 K/Q).
- Figure 6 compares memory methods on the full LoCoMo benchmark with GPT-6 Luna as LJ accuracy (%) versus total reference cost in dollars on a log scale, plus input/output cost contributions priced at $1/$6 per million tokens.
- Figure 6 lists total reference costs of A-Mem $35.19, Mem0 $6.75, LightMem $6.46, and SoMem $229.73.
- Table 16 reports full LoCoMo query cost for two readers: GPT-5.6 Luna at 92.34% accuracy, 5.21 calls/Q, 21.59 s latency; DeepSeek V4 Flash at 93.18% accuracy, 7.40 calls/Q, 18.79 s latency.
---
## Table 15: BEAM-100K scaling details (Figure 3)
**Covers:** Table 15 rows for GPT-6 Luna, GPT-6.1 Sol, Qwen 3.8 Flash, GLM-5.3 Flash by effort level

"Score is mean nugget score (×100). Input, output, and total tokens are means per question in thousands."

| Reader | Effort | Score | Input (K/Q) | Output (K/Q) | Total (K/Q) |
|---|---|---:|---:|---:|---:|
| GPT-6 Luna | None | 93.00 | 76.609 | 0.210 | 76.819 |
| GPT-6 Luna | Low | 91.00 | 64.998 | 0.184 | 65.182 |
| GPT-6 Luna | Medium | 91.00 | 68.924 | 0.195 | 69.118 |
| GPT-6 Luna | High | 93.00 | 79.253 | 0.247 | 79.500 |
| GPT-6 Luna | xHigh | 91.00 | 95.935 | 0.470 | 96.405 |
| GPT-6.1 Sol | Low | 93.00 | 55.897 | 0.155 | 56.052 |
| GPT-6.1 Sol | Medium | 92.00 | 62.888 | 0.170 | 63.058 |
| GPT-6.1 Sol | High | 93.00 | 75.701 | 0.217 | 75.918 |
| GPT-6.1 Sol | xHigh | 95.00 | 98.204 | 0.424 | 98.628 |
| Qwen 3.8 Flash | Low | 92.00 | 54.760 | 0.384 | 55.144 |
| Qwen 3.8 Flash | Medium | 94.00 | 71.242 | 0.539 | 71.781 |
| Qwen 3.8 Flash | xHigh | 94.00 | 84.926 | 0.699 | 85.626 |
| GLM-5.3 Flash | Low | 93.00 | 48.503 | 0.236 | 48.739 |
| GLM-5.3 Flash | High | 94.00 | 50.010 | 0.303 | 50.313 |
| GLM-5.3 Flash | Max | 94.00 | 60.480 | 0.623 | 61.103 |

## Effectiveness and cost table (Figure 6 companion)
**Covers:** per-reader, per-effort score and K/Q input/output/total rows preceding Figure 6

| Reader | Effort | Score | Input (K/Q) | Output (K/Q) | Total (K/Q) |
|---|---|---:|---:|---:|---:|
| GPT-6 Luna | None | 57.85 | 115.989 | 0.557 | 116.547 |
| GPT-6 Luna | Low | 56.82 | 47.621 | 0.468 | 48.089 |
| GPT-6 Luna | Medium | 57.60 | 75.804 | 1.015 | 76.820 |
| GPT-6 Luna | High | 59.07 | 110.884 | 1.675 | 112.558 |
| GPT-6 Luna | xHigh | 61.79 | 102.774 | 1.637 | 104.411 |
| GPT-6.1 Sol | Low | 63.98 | 38.223 | 0.490 | 38.713 |
| GPT-6.1 Sol | Medium | 66.35 | 44.427 | 0.572 | 45.000 |
| GPT-6.1 Sol | High | 67.25 | 63.551 | 0.818 | 64.369 |
| GPT-6.1 Sol | xHigh | 70.42 | 101.481 | 1.849 | 103.330 |
| Qwen 3.8 Flash | None | 70.83 | 202.039 | 2.307 | 204.346 |
| Qwen 3.8 Flash | Low | 66.68 | 194.662 | 2.845 | 197.507 |
| Qwen 3.8 Flash | Medium | 69.60 | 157.804 | 2.429 | 160.233 |
| Qwen 3.8 Flash | xHigh | 70.35 | 207.606 | 2.684 | 210.290 |
| GLM-5.3 Flash | Low | 63.93 | 20.188 | 0.527 | 20.715 |
| GLM-5.3 Flash | High | 68.82 | 25.975 | 0.791 | 26.766 |
| GLM-5.3 Flash | Max | 70.43 | 46.652 | 1.999 | 48.651 |

## Figure 6: Accuracy and cost of memory methods on full LoCoMo
**Covers:** Figure 6 panels (a) effectiveness and cost, (b) input/output cost

"Figure 6: Accuracy and cost of memory methods on the full LoCoMo benchmark with GPT-6 Luna. (a) LJ accuracy versus total cost on a logarithmic axis. (b) Cost contributions of input and output tokens, priced at $1/$6 per million."

- Panel (a) plots LJ accuracy (%) against total reference cost ($, log scale), with methods labeled Mem0, LightMem, A-Mem, and SoMem.
- Panel (b) shows input versus output cost contributions in dollars; listed total reference costs are A-Mem $35.19, Mem0 $6.75, LightMem $6.46, and SoMem $229.73.

## Table 16: Query cost of two readers on full LoCoMo
**Covers:** Table 16 reader accuracy, calls/Q, latency/Q

"Table 16: Query cost of two Readers on the full LoCoMo benchmark: LJ accuracy, model calls per question (Calls/Q), and mean end-to-end latency per question."

| Reader | Acc. (%) | Calls/Q | Latency (s) |
|---|---:|---:|---:|
| GPT-5.6 Luna | 92.34 | 5.21 | 21.59 |
| DeepSeek V4 Flash | 93.18 | 7.40 | 18.79 |
