[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Prefill and Decoding Analysis (Table 7)
**In one sentence:** Sequential Mixture-of-Loops decoding makes prefill very slow for long prompts (72.8810 s for MoLT-KV and 46.2151 s for U-MoLT at 4,096 tokens) while keeping decoding fast with one block traversal, and MoL-Hybrid fixes this with 1- or 2-loop parallel prefill followed by MoL decoding to keep total time near one second.
## Key points
- Times are seconds for prompt prefill followed by 64 single-token decoding steps on one H20 GPU in BF16 at batch size 1 for the 128-token entries and both 4,096-token Mixture-of-Loops entries.
- MoL-Hybrid-1 and MoL-Hybrid-2 use 1- and 2-loop parallel prefill followed by MoL decoding.
- MoL and MoL-Hybrid decoding approximately halve MoLT-KV decoding time by reducing block traversals from 24 to 12 per decoding step.
- U-MoLT reduces traversals from 18 to 12 because its fixed 2-loop schedule already omits the unused first-loop decoder and executes two 6-layer encoder traversals followed by one 6-layer decoder traversal, so its decoding-time reduction is smaller.
- At 4,096 tokens sequential MoL decoding totals 73.8402 s (MoLT-KV) and 47.1784 s (U-MoLT), while MoL-Hybrid totals remain 0.9895–1.0066 s and 0.9895–0.9966 s.
- Within the 4,096-token summary MoL-Hybrid totals are 49.2–50.0% lower than fixed 2-loop decoding for MoLT-KV and 32.1–32.6% lower for U-MoLT.
- With equal block traversals per step, single-traversal MoLT decoding reaches latencies close to non-looped OLMo3, consistent with small extra depth-attention and memory KV projection work.
---
## Table 7: Prefill and decoding latency for short and long prompts
**Covers:** Section 16 Table 7 prefill and decoding

Setup from the chunk:

> "Times are reported in seconds for prompt prefill followed by 64 single-token decoding steps. The 128-token entries and both 4,096-token Mixture-of-Loops entries run on one H20 GPU in BF16 at batch size 1."

> "MoL-Hybrid-1 and MoL-Hybrid-2 use 1- and 2-loop parallel prefill followed by MoL decoding."

| Method | Schedule | 128 tokens Prefill | 128 tokens Decode | 128 tokens Total | 4,096 tokens Prefill | 4,096 tokens Decode | 4,096 tokens Total |
|---|---|---|---|---|---|---|---|
| OLMo3 | Fixed 1-loop | 0.0129 | 0.9776 | 0.9905 | 0.0181 | 0.9825 | 1.0006 |
| Loop OLMo3 | Fixed 2-loop | 0.0245 | 1.9617 | 1.9862 | 0.0347 | 1.9396 | 1.9743 |
| MoLT-R | Fixed 2-loop | 0.0256 | 1.8707 | 1.8963 | 0.0356 | 1.9412 | 1.9768 |
| MoLT-KV | Fixed 2-loop | 0.0297 | 1.8290 | 1.8587 | 0.0362 | 1.9439 | 1.9801 |
| MoLT-KV | Mixture-of-Loops | 2.2539 | 0.9370 | 3.1909 | 72.8810 | 0.9592 | 73.8402 |
| MoLT-KV | MoL-Hybrid-1 | 0.0161 | 0.9542 | 0.9703 | 0.0193 | 0.9702 | 0.9895 |
| MoLT-KV | MoL-Hybrid-2 | 0.0328 | 0.9650 | 0.9978 | 0.0378 | 0.9688 | 1.0066 |
| U-MoLT | Fixed 2-loop | 0.0242 | 1.4291 | 1.4533 | 0.0245 | 1.4430 | 1.4675 |
| U-MoLT | Mixture-of-Loops | 1.4386 | 0.9509 | 2.3895 | 46.2151 | 0.9633 | 47.1784 |
| U-MoLT | MoL-Hybrid-1 | 0.0182 | 0.9674 | 0.9856 | 0.0183 | 0.9712 | 0.9895 |
| U-MoLT | MoL-Hybrid-2 | 0.0268 | 0.9675 | 0.9944 | 0.0265 | 0.9701 | 0.9966 |

The chunk states the 9 fixed-loop and MoL-Hybrid entries at 4,096 tokens match the summary timings in Fig. 2(b).

## Why decoding is faster with MoL
**Covers:** Section 16 Table 7 prefill and decoding

Verbatim mechanism:

> "MoL and MoL-Hybrid decoding approximately halve MoLT-KV's decoding time by reducing block traversals from 24 to 12 per decoding step."

> "U-MoLT reduces them from 18 to 12: its fixed 2-loop schedule already omits the unused first-loop decoder and executes two 6-layer encoder traversals followed by one 6-layer decoder traversal."

> "This difference explains the smaller reduction in decoding time for U-MoLT. Both architectures reach similar decoding times with a single traversal."

> "All models share the same backbone implementation, and MoLA layers use our fused MoLA kernel."

> "With equal block traversals per step, single-traversal MoLT decoding reaches latencies close to non-looped OLMo3, consistent with the small extra depth-attention and memory KV projection work in Section B.3."

## Parallel prefill keeps total latency low for long prompts
**Covers:** Section 16 Table 7 prefill and decoding

> "MoL-Hybrid decoding keeps prompt processing fast as context length grows."

Matched 128-token H20 measurements:

> "On the matched 128-token H20 measurements, MoL-Hybrid reduces total time relative to sequential MoL decoding from 3.1909 to 0.9703–0.9978 s for MoLT-KV and from 2.3895 to 0.9856–0.9944 s for U-MoLT."

At 4,096 tokens:

> "At 4,096 tokens, sequential MoL decoding grows to 73.8402 s for MoLT-KV and 47.1784 s for U-MoLT on H20, whereas MoL-Hybrid totals remain near one second in the Fig. 2(b) summary at 0.9895–1.0066 s and 0.9895–0.9966 s."

> "Within that 4,096-token summary, MoL-Hybrid totals are 49.2–50.0% lower than fixed 2-loop decoding for MoLT-KV and 32.1–32.6% lower for U-MoLT."

> "Under MoL-Hybrid-2, U-MoLT also achieves shorter 4,096-token prefill than MoLT-KV by omitting decoder blocks at non-final prompt positions."
