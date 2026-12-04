# Plan — Mixture-of-Loops Transformer

Source: https://arxiv.org/pdf/2611.34923v1
Research dir: /Users/sergii/.ai/knowledge/research/MixtureOfLoopsTransformer

| Chunk slug | Planned wiki page | Covers |
|---|---|---|
| 01-mixture-of-loops-transformer-lianghui-zhu1-2-shi | 01-mixture-of-loops-overview.md | Covers paper header, MoLT family figure and abstract claims |
| 02-7-64-59-9-u-molt-mol-hybrid-1-pes2o | 02-model-quality-and-inference-efficiency.md | Covers quality/efficiency results figure and latency comparison |
| 03-kv-sharing-and-efficient-looped-decoding | 03-kv-sharing-and-efficient-decoding.md | Covers related work on KV sharing and efficient looped decoding |
| 04-3-1-loop-residual-and-loop-kv | 04-loop-residual-and-loop-kv.md | Covers feedback interfaces: loop residual vs loop KV |
| 05-molt-encoder-molt-decoder-layer | 05-u-molt-encoder-decoder-architecture.md | Covers U-MoLT encoder/decoder blocks and architecture |
| 06-9-multi-loop-objective-all-loops-share | 06-multi-loop-training-objective.md | Covers multi-loop objective shared across loops |
| 07-method-num-feedback-mola-kernel-decoder | 07-method-feedback-mola-kernel-decoder.md | Covers method details: feedback count, MoLA kernel, decoder |
| 08-depth-sources-and-decoder-kv-configuration | 08-depth-sources-and-decoder-kv.md | Covers depth sources and decoder KV configuration |
| 09-16-table-7-prefill-and-decoding | 09-prefill-and-decoding-analysis.md | Covers prefill/decoding cost analysis table |
| 10-molt-improves-all-11-domains-over | 10-eleven-domain-improvements.md | Covers per-domain gains over baseline |
| 11-references-1-joshua-ainslie-james-lee-thorp | 11-references-part-1.md | Covers references first half |
| 12-23-60-johannes-welbl-nelson-f | 12-references-part-2.md | Covers references second half |
| 13-figure-7-per-domain-validation-ce-trajectories | 13-per-domain-ce-trajectories.md | Covers per-domain validation CE trajectory figure |
| 14-b-1-strictly-triangular-recurrence-and-single-tr | 14-triangular-recurrence-single-traversal.md | Covers appendix on strictly triangular recurrence and single-traversal decoding |
| 15-extension-to-sparse-feedback-placement-the | 15-sparse-feedback-placement.md | Covers extension to sparse feedback placement |
| 16-repeated-block-traversals-under-loop-residual | 16-repeated-block-traversals.md | Covers repeated block traversals under loop residual |
| 17-depth-attention-accounts-for-only-an | 17-depth-attention-cost.md | Covers depth-attention cost note |
