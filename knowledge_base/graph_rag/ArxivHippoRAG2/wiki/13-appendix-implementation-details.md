[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Appendix Implementation Details: Comparison Methods and Hyperparameters (G.2)
**In one sentence:** The appendix specifies the implementation stack and GraphRAG/LightRAG baseline configuration used for consistent evaluation, with PyTorch plus HuggingFace for dense retrievers, BM25s for BM25, default indexing hyperparameters, HippoRAG's QA prompt applied to graph baselines, and QA tuning on the same 100 samples as Appendix G.1.
## Key points
- Dense retrievers are implemented with PyTorch (Paszke et al., 2019) and HuggingFace (Wolf et al., 2019).
- BM25 is implemented with BM25s (Lù, 2024).
- GraphRAG (Edge et al., 2024) and LightRAG (Guo et al., 2024) use their default hyperparameters and prompts.
- The same QA prompt that HippoRAG 2 adopts from HippoRAG (Gutiérrez et al., 2024) is applied to rephrase the original responses of GraphRAG and LightRAG for consistent evaluation.
- Default indexing hyperparameters are kept for GraphRAG and LightRAG.
- QA hyperparameter tuning is performed on the same 100 samples as Appendix G.1.
- Table 14 records identical QA/indexing settings for both baselines on Mode (Local), Response Type (Short phrase), Top-k Phrases for QA (60), Chunk Token Size (1,200), and Chunk Overlap Token Size (100), with graph-specific extras only on one side.
---
## Comparison methods
**Covers:** G.2. Comparison Methods

- "We use PyTorch (Paszke et al., 2019) and HuggingFace (Wolf et al., 2019) for dense retrievers and BM25s (Lù, 2024) for the BM25 implementation."
- "For GraphRAG (Edge et al., 2024) and LightRAG (Guo et al., 2024), we adhere to their default hyperparameters and prompts."
- "To ensure a consistent evaluation, the same QA prompt that HippoRAG 2 adopts from HippoRAG (Gutiérrez et al., 2024) is applied to rephrase the original response of GraphRAG and LightRAG."

## Hyperparameters
**Covers:** G.2. Hyperparameters; Table 14

- "We keep the default indexing hyperparameters for GraphRAG and LightRAG."
- "For QA, we perform hyperparameter tuning on the same 100 samples as Appendix G.1."

Table 14. Hyperparameters set on GraphRAG and LightRAG:

| Hyperparameters | GraphRAG | LightRAG |
|---|---|---|
| Mode | Local | Local |
| Response Type | Short phrase | Short phrase |
| Top-k Phrases for QA | 60 | 60 |
| Chunk Token Size | 1,200 | 1,200 |
| Chunk Overlap Token Size | 100 | 100 |
| Community Report Max Length | 2,000 | − |
| Max Input Length | 8,000 | − |
| Max Cluster Size | 10 | − |
| Entity Summary Max Tokens | − | 500 |
