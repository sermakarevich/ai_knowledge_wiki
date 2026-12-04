[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# System throughput
**In one sentence:** System optimizations cut the 2B-step time on a TPU v5p-64 slice from 42.5 s to 5.8 s, and custom Pallas FlashAttention-2 cut single-chip vision self-attention forward+backward latency from 15.7 ms to 6.7 ms.
## Key points
- Measurement setup is a TPU v5p-64 slice (32 chips, 4,096-pair 2B step) for step latency and single-chip vision self-attention forward+backward latency on 4 × 4,096-patch images.
- Initial multi-host implementation (4,096 pairs, 32 chips) took 42.5 s per step.
- Adding a parallel host loader and per-dataset fixed-shape bins reduced latency to 10.4 s.
- Adding stashed-activation GradCache, custom Pallas kernels, and device prefetch further reduced latency to 5.8 s.
- Vision self-attention forward+backward with materialized dense attention took 15.7 ms per chip.
- The same vision self-attention work with custom Pallas FlashAttention-2 took 6.7 ms per chip.
---
## Table S19: system throughput on TPU v5p-64
**Covers:** Table S19. System throughput on a TPU v5p-64 slice (32 chips, 4,096-pair 2B step) and single-chip vision self-attention forward+backward latency (4 × 4,096-patch images).

| Configuration | Latency |
|---|---|
| Initial multi-host implementation (4,096 pairs, 32 chips) | 42.5 s |
| + parallel host loader and per-dataset fixed-shape bins | 10.4 s |
| + stashed-activation GradCache, custom Pallas kernels, device prefetch | 5.8 s |
| Vision self-attention fwd+bwd, materialized dense (per chip) | 15.7 ms |
| Vision self-attention fwd+bwd, custom Pallas FlashAttention-2 (per chip) | 6.7 ms |
