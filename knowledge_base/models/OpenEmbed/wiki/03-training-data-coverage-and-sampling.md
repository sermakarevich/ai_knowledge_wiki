[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Training Data Coverage and Sampling
**In one sentence:** OpenEmbed builds same-source training sets for 13 OOD tasks from public training splits, adds a separate 1.47B-record web pool used only by the 9B model, and samples the 109-dataset curated mixture with per-dataset weights capped at six passes (26.1M stage-1 plus 9.7M stage-2 pairs at 2B).
## Key points
- Same-source training sets are built for 13 OOD tasks from the public training splits of their underlying datasets, following MMEB-V2's pair-construction rules for VizWiz and Visual7W-Pointing.
- Only the test-only ImageNet-A, ImageNet-R, and ObjectNet benchmarks lack same-source training data, so the other 13 OOD tasks are not strictly zero-shot for these models (marked in Tab. S2).
- Domain coverage is further broadened with related public sources including GeoDE, OpenStreetView-5M, and MapQA (Tab. S21).
- Beyond the 109 curated datasets, a 13-dataset web pool (122 datasets in total) contains 1.47B records: roughly 1.06B retrieval captions and questions generated with Gemma 4 over approximately 200M DataComp-1B images, plus raw alt-texts and recaptions.
- The web pool is kept separate from the curated mixture: the 0.8B, 2B, and 4B models do not sample it because it yielded no gain in a matched 2B comparison (Sec. D), while the 9B model draws 7.0M of its 33.1M stage-1 training pairs from it and none in stage 2.
- At each training step, one dataset is sampled according to its configured weight and a mini-batch is drawn from it, with each dataset capped at six passes over its records to prevent overfitting on small datasets and excess weight redistributed to uncapped datasets within the same family.
- Accounting for repetitions, the final 2B stage 1 presents 26.1M pairs (ranging from 0.03 passes over large image-editing corpora to six passes over small MMEB-V2 splits), while stage 2 presents another 9.7M pairs from the same curated mixture (Tab. S22).
- Per-dataset configurations specify each source's sampling weight, negative-sampling policy, and visual-token budget, and the release includes the exact processed training records plus sampling configurations, overlap exclusion lists, and a license manifest (Sec. L).
---
## Same-source OOD coverage
**Covers:** Curated 109-dataset mixture, same-source OOD coverage, web pool, and sampling weights

> "We build same-source training sets for 13 of them from the public training splits of their underlying datasets (following MMEB-V2's pair-construction rules for VizWiz and Visual7W-Pointing). Only the test-only ImageNet-A, ImageNet-R, and ObjectNet benchmarks lack same-source training data, meaning the other 13 OOD tasks are not strictly zero-shot for our models (marked in Tab. S2)."

Related public sources added for broader domain coverage include GeoDE, OpenStreetView-5M, and MapQA (Tab. S21).

## The web pool
> "Beyond the 109 curated datasets, we construct a 13-dataset web pool (122 datasets in total) containing 1.47B records: roughly 1.06B retrieval captions and questions generated with Gemma 4 over approximately 200M DataComp-1B images, alongside raw alt-texts and recaptions."

| Item | Exact value from chunk |
|---|---|
| Curated datasets | 109 |
| Web-pool datasets | 13 (122 datasets in total) |
| Web-pool records | 1.47B |
| Gemma-4-generated retrieval captions and questions | roughly 1.06B |
| DataComp-1B images used | approximately 200M |
| Models sampling the web pool | 9B only (0.8B, 2B, and 4B models do not sample it; no gain in matched 2B comparison, Sec. D) |
| 9B stage-1 web-pool pairs | 7.0M of its 33.1M stage-1 training pairs, and none in stage 2 |

## Sampling the mixture
> "At each training step, we sample one dataset according to its configured weight and draw a mini-batch from it. To prevent overfitting on small datasets, each dataset is capped at six passes over its records, with excess weight redistributed to uncapped datasets within the same family."

| Item | Exact value from chunk |
|---|---|
| Per-dataset cap | six passes |
| 2B stage 1 presented pairs | 26.1M pairs (0.03 passes over large image-editing corpora to six passes over small MMEB-V2 splits) |
| Stage 2 presented pairs | another 9.7M pairs from the same curated mixture (Tab. S22) |
| Per-dataset configuration fields | sampling weight, negative-sampling policy, and visual-token budget |
| Reproduction release | exact processed training records, sampling configurations, overlap exclusion lists, license manifest (Sec. L) |
