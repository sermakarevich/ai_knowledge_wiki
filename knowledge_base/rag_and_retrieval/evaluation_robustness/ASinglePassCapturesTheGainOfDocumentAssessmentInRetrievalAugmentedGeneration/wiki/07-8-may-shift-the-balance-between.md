> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# What may shift the balance between assessment cost and accuracy
**In one sentence:** The chunk's stated limits are that cost is measured in model calls rather than tokens or latency, the score-entropy recipe's threshold is tied to one six-level rubric and one retrieval setting, and document assessment alone does not guarantee a reliable answer.
## Key points
- The text frames an open factor ("8 may shift the balance") between assessment cost and accuracy.
- Inference work is measured in model calls, not in token counts or latency.
- Token counts and latency are noted to also depend on input lengths, batching, and hardware.
- The score-entropy pilot uses a six-level relevance rubric.
- The pilot recommends one recipe for a whole retrieval setting.
- Its threshold should be recalibrated for a different rubric or a different assessor.
- Misleading passages in the controlled comparisons are evaluation material within fixed candidate pools, not factual sources.
- Document assessment can reduce exposure to irrelevant or misleading evidence but does not by itself make a generated answer reliable (cited as Lee et al., 2026d).
---
## Limitations and scope
**Covers:** chunk lines 4–12 plus Ethics Statement

Cost is discussed only in model calls:

> "We measure inference work in model calls, while token counts and latency also depend on input lengths, batching, and hardware."

The score-entropy pilot's scope is restricted:

> "the score-entropy pilot uses a six-level relevance rubric and recommends one recipe for a whole retrieval setting, so its threshold should be recalibrated for a different rubric or assessor."

## Ethics statement
**Covers:** chunk lines 14–26

- Work uses public question-answering datasets and open model checkpoints under their release terms.
- Misleading passages in controlled comparisons "serve only as evaluation material within fixed candidate pools and are not presented as factual sources."
- Safety caveat, verbatim: "Document assessment can reduce exposure to irrelevant or misleading evidence, but it does not by itself make a generated answer reliable (Lee et al., 2026d)."
