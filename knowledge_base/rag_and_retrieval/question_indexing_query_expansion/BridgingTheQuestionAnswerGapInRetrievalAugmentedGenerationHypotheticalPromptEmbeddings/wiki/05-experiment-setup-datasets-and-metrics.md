> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Experiment Setup: Datasets and Metrics
**In one sentence:** All pipelines use consistent chunking with retrieval tested at k ∈ {1, 3, 5, 10} using bge-m3 embeddings and a Mistral-NeMo generator, scored by context precision and claim recall across six datasets and three retrieval methods.
## Key points
- All pipelines used consistent chunking for the experiments, with the caveat that different pipelines might benefit from tailored chunking strategies.
- Retrieval depth was tested at k ∈ {1, 3, 5, 10} for all pipelines, with an additional cosine-similarity vs Euclidean-distance comparison at k = 5.
- The dense embedding model for all pipelines was bge-m3 [24] for dense vector representations.
- The generator LLM for all pipelines was Mistral-NeMo, chosen because its openly released weights make it downloadable and runnable without a commercial API.
- At the time of testing, Mistral-NeMo's published benchmark scores placed it in the top tier of 7–13 B open-source LLMs for instruction following and QA, giving competitive generation quality while remaining fully replicable.
- Each Table 3 cell reports context precision (how many retrieved chunks directly match the query's needs) and claim recall (how many relevant pieces of information are captured) across six datasets.
- On average HyPE improves recall by about 16 percentage points and precision by about 20 percentage points over Naive RAG, with larger gaps such as >40 percentage points precision at k = 1 and 44.6 percentage points recall at k = 10 on Single-Topic RAG.
---
## Pipelines and chunking consistency
The chunk states that pipelines were kept consistent for the experiments, adding:

> "different pipelines might benefit from tailored chunking strategies."

Chunk size, overlap, and other segmentation heuristics were left as future research:

> "We leave an in-depth exploration of chunk size, overlap, and other segmentation heuristics as a direction for future research."

## Evaluation metrics and retrieval depths
Under "B. EVALUATION METRICS":

- Retrieval depths tested: k ∈ {1, 3, 5, 10} for all pipelines.
- At k = 5, cosine similarity and Euclidean distance were additionally compared to assess impact on chunk relevance ranking.
- Table 3 compares three retrieval methods across six datasets and varying k.
- Each cell reports context precision and claim recall, defined in-chunk as:
  - context precision: "how many of the retrieved chunks directly match the query's needs"
  - claim recall: "how many relevant pieces of information are captured"

| Setting | Value from chunk |
|---|---|
| Retrieval depths | k ∈ {1, 3, 5, 10} |
| Distance-function comparison | cosine similarity vs Euclidean distance at k = 5 |
| Methods compared | three retrieval methods (Naive RAG vs HyPE named; figure legend also lists HyDE) |
| Datasets | six datasets; named in chunk: Single-Topic RAG, MS MARCO, RAGBench, Ragas-WikiQA |

## Embedding model and generator LLM
- Embedding model for all pipelines: bge-m3 [24] for dense vector representations.
- Generator LLM: Mistral-NeMo.
- Reproducibility rationale, verbatim in substance:

> "We chose Mistral-NeMo because its openly released weights make the model easy for anyone to download and run, ensuring that every result in this paper can be reproduced without relying on a commercial API."

- Quality rationale: "published benchmark scores place it in the top tier of 7-13 B open-source LLMs for instruction following and QA, so it provides competitive generation quality while remaining fully replicable."
- Source link given in chunk footnote: https://mistral.ai/news/mistral-nemo/

## Results preview stated in this chunk
Under "V. RESULTS WITH ANALYSIS," the chunk summarizes Table 3 before the figures:

- Overall, "HyPE improves recall by about 16 percentage points and precision by about 20 percentage points compared to Naive RAG, on average."
- On Single-Topic RAG at k = 1, "HyPE surpasses Naive RAG by more than 40 percentage points in precision."
- On Single-Topic RAG at k = 10, HyPE surpasses Naive RAG "by 44.6 percentage points in recall."
- On MS MARCO at k = 1, HyPE "performs slightly below Naive RAG," but "catches up or exceeds Naive RAG at deeper retrieval."
- For RAGBench and Ragas-WikiQA, "HyPE also achieves strong gains, especially at lower k values, indicating its ability to retrieve the correct chunks accurately."

**Covers:** Experiment setup: Naive vs HyDE vs HyPE pipelines, six datasets, chunking, RAGChecker metrics
