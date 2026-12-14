> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Storage Footprint and Limitations
**In one sentence:** On the representational side the work focuses on reducing storage cost with residual compression that strongly reduces footprint while largely preserving quality, while leaving more sophisticated residual compression and combination with token dropping for future reductions.
## Key points
- The representational-side focus is reducing storage cost, not changing the retrieval interaction itself.
- The mechanism used for that reduction is residual compression.
- Residual compression achieves strong gains in reducing footprint.
- Quality is largely preserved despite the footprint reduction.
- The space of more sophisticated optimizations has not been exhausted.
- More sophisticated forms of residual compression are expected to enable further footprint reductions.
- Composing the approach with dropping tokens (Zhou and Devlin, 2021) is expected to open up possibilities for further reductions in space footprint.
---
## Representational focus: residual compression
**Covers:** Concluding paragraph on the representational side plus bibliography tail in chunk 04

On the representational side, the chunk states its focus as reducing storage cost using residual compression:

> "On the representational side, we focus on reducing the storage cost using residual compression, achieving strong gains in reducing footprint while largely preserving quality."

No exact compression ratio, index size, dimensionality, or quality metric is given in this chunk.

## Limitations and future directions
The chunk explicitly presents the current result as non-exhaustive:

> "Nonetheless, we have not exhausted the space of more sophisticated optimizations possible, and we would expect more sophisticated forms of residual compression and composing our approach with dropping tokens (Zhou and Devlin, 2021) to open up possibilities for further reductions in space footprint."

Thus the chunk names two future paths:
1. More sophisticated forms of residual compression.
2. Composing the approach with dropping tokens, citing Zhou and Devlin (2021).

## References tail in this chunk
The remainder of the chunk body consists of bibliography entries, beginning with the Stack Exchange Data Dump and continuing through retrieval, compression, and pretraining literature. Those entries are catalogued separately and are not restated here beyond noting their presence in the source chunk.
