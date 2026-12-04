[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Limitations, Future Work and Reproducibility
**In one sentence:** The authors list five follow-on investigations — domain-adapted encoders, per-dataset tuning, cross-judge evaluation, chunking variation, and larger-corpus extension — and release the full pipeline, configs, outputs, and visualization scripts for reproducibility.
## Key points
- Replacing text-embedding-3-small with domain-adapted biomedical encoders could alter the relative ordering of strategies, particularly for Hybrid and Cross-Encoder approaches.
- Dataset-specific tuning of the BM25 weight, MMR diversity parameter, and cross-encoder candidate pool size may narrow performance gaps that fixed-configuration evaluation cannot resolve.
- Cross-judge evaluation using a model distinct from the answer generator would establish whether the precision advantage of Cross-Encoder Reranking persists under independent assessment.
- Varying the chunking configuration (chunk size and overlap) would clarify how ingestion granularity interacts with each retrieval strategy.
- Extending the benchmark to larger corpora and additional biomedical task types would test the generalizability of the strategy rankings reported here.
- The complete pipeline code, all hyperparameter configurations, raw evaluation outputs, and visualization scripts are publicly available at https://github.com/deviprasadbal/RAGHealthcareRetrievalStrategies.
- Portions of the software implementation were developed with AI-based programming tools, while experimental design, methodology, results interpretation, and all scientific conclusions are solely the work of the authors; the BioASQ subset is available under its original license via HuggingFace and computing costs were covered by the authors' OpenAI API credits.
---
## Future work directions
**Covers:** chunk 05, future-work paragraph (lines 3–11)

Five directions are named, each stated as a conditional mechanism:

1. Encoder swap: replacing text-embedding-3-small with domain-adapted biomedical encoders could alter relative strategy ordering, particularly for Hybrid and Cross-Encoder approaches.
2. Per-dataset tuning: tuning BM25 weight, MMR diversity parameter, and cross-encoder candidate pool size may narrow gaps that fixed-configuration evaluation cannot resolve.
3. Independent judge: cross-judge evaluation with a model distinct from the answer generator would test whether the Cross-Encoder precision advantage persists.
4. Ingestion granularity: varying chunk size and overlap would clarify how chunking interacts with each retrieval strategy.
5. Generalizability: larger corpora and additional biomedical task types would test whether the reported strategy rankings generalize.

> "Several directions merit follow-on investigation. Replacing text-embedding-3-small with domain-adapted biomedical encoders could alter the relative ordering of strategies, particularly for Hybrid and Cross-Encoder approaches. Dataset-specific tuning of the BM25 weight, MMR diversity parameter, and cross-encoder candidate pool size may narrow performance gaps that fixed-configuration evaluation cannot resolve. Cross-judge evaluation—using a model distinct from the answer generator—would establish whether the precision advantage of Cross-Encoder Reranking persists under independent assessment. Varying the chunking configuration (chunk size and overlap) would clarify how ingestion granularity interacts with each retrieval strategy. Finally, extending this benchmark to larger corpora and additional biomedical task types would test the generalizability of the strategy rankings reported here."

## Reproducibility and acknowledgements
**Covers:** chunk 05, reproducibility / acknowledgements paragraphs (lines 13–21)

- Reproducibility artifact: complete pipeline code, all hyperparameter configurations, raw evaluation outputs, and visualization scripts at https://github.com/deviprasadbal/RAGHealthcareRetrievalStrategies.
- Implementation note: portions of the software implementation were developed with the assistance of AI-based programming tools.
- Authorship scope: experimental design, research methodology, results interpretation, and all scientific conclusions are solely the work of the authors.
- Data and compute: the BioASQ subset used is available under its original license via HuggingFace; computing costs were covered by the authors' OpenAI API credits.

> "To support reproducibility and community extension, the complete pipeline code, all hyperparameter configurations, raw evaluation outputs, and visualization scripts are publicly available at https://github.com/deviprasadbal/RAGHealthcareRetrievalStrategies."
