> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Task Categories: Fact Retrieval, Complex Reasoning, and Contextual Summarization
**In one sentence:** This chunk defines how GraphRAG-Bench constructs fact-retrieval, complex-reasoning, and contextual-summarization questions from localized subgraphs and multi-hop chains with strict check-and-correct validation and GPT-4.1 refinement, and reports Recall/Relevance retrieval scores plus Qwen2.5-14B generation scores across Novel and Medical datasets.
## Key points
- Evidence difficulty is quantified with objective graph metrics — entity density, path length, and inferential distance — where high-density subgraphs test filtering relevant facts in noisy context and long-chain dependencies test coherence across logical steps.
- Question types are aligned to evidence structure: retrieval targets isolated subgraphs to recall clustered facts, reasoning uses short-range chains to interpret relational predicates such as causality or contraindication, summarization synthesizes disjointed subgraphs into narratives, and creation extrapolates from global topology such as predicting policy impacts via regulatory, economic, and clinical subgraphs.
- Validation is strict: if no evidence triple can be inferred from the corpus the question is discarded, answers must be logically inferable from the evidence, and the process uses advanced models plus human checking for final confirmation.
- Refinement addresses overly direct questions by locating the source corpus segment for each question and using GPT-4.1 to integrate that background while preserving logical structure for clarity and rationality.
- In Table 11 generation evaluation with Qwen2.5-14B on the Novel dataset, Fast-GraphRAG leads Fact Retrieval ACC at 60.08 (ROUGE-L 41.31) and Complex Reasoning ACC at 53.81 (ROUGE-L 30.43), while MS-GraphRAG (local) leads Contextual Summarize ACC at 65.28.
- In Table 11 on the Medical dataset, LightRAG leads Contextual Summarize ACC at 69.37 and Creative Generation ACC at 63.25, HippoRAG2 leads Fact Retrieval ACC at 64.50 and Complex Reasoning ACC at 64.05, and Fast-GraphRAG leads Fact Retrieval ROUGE-L at 43.59.
- In the Recall/Relevance retrieval table, RAG (w/ rerank) leads Novel Fact Retrieval Recall at 83.21 and Medical Fact Retrieval Recall at 87.83, while HippoRAG2 leads Novel Fact Retrieval Relevance at 79.25 and Medical Fact Retrieval Relevance at 87.96; MS-GraphRAG (global) reaches the highest Recall on Novel Contextual Summarize at 89.69 and Novel Complex Reasoning at 86.68 but with low Relevance (15.35 and 14.36).
---
## Retrieval Recall/Relevance table (Novel and Medical)
**Covers:** Retrieval table preceding C.3: Fact Retrieval / Complex Reasoning / Contextual Summarize / Creative Generation, Recall and Relevance.

Columns verbatim: `Fact Retrieval Complex Reasoning Contextual Summarize Creative Generation` with `Recall Relevance` under each.

Novel Dataset:
| Category | Model | Fact Retrieval Recall | Fact Retrieval Relevance | Complex Reasoning Recall | Complex Reasoning Relevance | Contextual Summarize Recall | Contextual Summarize Relevance | Creative Generation Recall | Creative Generation Relevance |
|---|---|---|---|---|---|---|---|---|---|
| Basic RAG | RAG (w/o rerank) | 61.37 | 74.66 | 59.80 | 80.82 | 69.08 | 80.05 | 32.48 | 82.84 |
| Basic RAG | RAG (w/ rerank) | 83.21 | 77.77 | 64.47 | 82.08 | 73.38 | 83.10 | 39.59 | 78.73 |
| Graph RAG | MS-GraphRAG (local)(Edge et al., 2024) | 61.04 | 27.30 | 73.03 | 39.09 | 82.02 | 43.13 | 53.55 | 35.07 |
| Graph RAG | MS-GraphRAG (global)(Edge et al., 2024) | 42.27 | 09.37 | 86.68 | 14.36 | 89.69 | 15.35 | 83.14 | 19.40 |
| Graph RAG | HippoRAG(Gutiérrez et al., 2024) | 80.44 | 56.34 | 87.91 | 58.75 | 90.95 | 59.46 | 65.51 | 46.64 |
| Graph RAG | HippoRAG2(Gutiérrez et al., 2025) | 70.29 | 79.25 | 69.77 | 85.75 | 82.50 | 87.82 | 42.18 | 79.10 |
| Graph RAG | LightRAG(Guo et al., 2024) | 73.69 | 33.08 | 85.52 | 37.46 | 87.59 | 38.02 | 71.72 | 38.06 |
| Graph RAG | Fast-GraphRAG(CircleMind-AI, 2024) | 64.48 | 47.86 | 73.51 | 55.21 | 78.58 | 49.74 | 56.31 | 46.27 |
| Graph RAG | RAPTOR(Sarthi et al., 2024) | 62.14 | 54.08 | 67.80 | 61.26 | 75.79 | 63.00 | 58.66 | 58.46 |
| Graph RAG | Lazy-GraphRAG (Darren Edge, 2024) | 59.25 | 30.76 | 57.73 | 42.98 | 77.38 | 43.62 | 55.24 | 31.94 |
| Graph RAG | KGP (Wang et al., 2024b) | 55.71 | 23.71 | 63.51 | 31.96 | 61.54 | 64.20 | 67.57 | 35.52 |
| Graph RAG | StructRAG (Li et al., 2024) | 55.38 | 27.53 | 56.17 | 34.79 | 62.48 | 65.66 | 60.21 | 42.35 |
| Graph RAG | KET-RAG (Huang et al., 2025) | 63.55 | 39.11 | 56.93 | 32.59 | 67.35 | 39.05 | 53.40 | 36.74 |

Medical Dataset:
| Category | Model | Fact Retrieval Recall | Fact Retrieval Relevance | Complex Reasoning Recall | Complex Reasoning Relevance | Contextual Summarize Recall | Contextual Summarize Relevance | Creative Generation Recall | Creative Generation Relevance |
|---|---|---|---|---|---|---|---|---|---|
| Basic RAG | RAG (w/o rerank) | 86.24 | 63.71 | 84.97 | 84.11 | 84.14 | 89.94 | 44.88 | 58.73 |
| Basic RAG | RAG (w rerank) | 87.83 | 64.73 | 86.49 | 85.56 | 85.87 | 91.35 | 45.23 | 60.50 |
| Graph RAG | MS-GraphRAG (local)(Edge et al., 2024) | 38.06 | 05.67 | 61.32 | 04.25 | 59.66 | 05.24 | 66.59 | 02.76 |
| Graph RAG | MS-GraphRAG (global)(Edge et al., 2024) | 65.98 | 07.46 | 78.46 | 11.72 | 89.06 | 11.72 | 85.28 | 02.73 |
| Graph RAG | HippoRAG (Gutiérrez et al., 2024) | 87.25 | 52.44 | 83.80 | 42.19 | 83.46 | 49.13 | 81.66 | 45.03 |
| Graph RAG | HippoRAG2 (Gutiérrez et al., 2025) | 78.70 | 87.96 | 77.00 | 80.94 | 77.40 | 86.85 | 61.12 | 78.64 |
| Graph RAG | LightRAG (Guo et al., 2024) | 80.32 | 41.27 | 82.91 | 42.79 | 85.71 | 43.11 | 81.34 | 45.17 |
| Graph RAG | Fast-GraphRAG (CircleMind-AI, 2024) | 66.82 | 45.86 | 74.93 | 38.80 | 77.27 | 47.58 | 62.99 | 25.15 |
| Graph RAG | RAPTOR (Sarthi et al., 2024) | 85.40 | 69.38 | 89.70 | 53.20 | 88.86 | 58.73 | 72.70 | 52.71 |
| Graph RAG | Lazy-GraphRAG (Darren Edge, 2024) | 74.29 | 19.90 | 78.65 | 17.50 | 78.72 | 21.35 | 83.41 | 15.09 |
| Graph RAG | KGP (Wang et al., 2024b) | 57.51 | 27.34 | 53.51 | 26.59 | 59.38 | 56.20 | 68.42 | 43.85 |
| Graph RAG | StructRAG (Li et al., 2024) | 63.25 | 37.26 | 61.75 | 35.68 | 62.55 | 32.01 | 62.76 | 46.75 |
| Graph RAG | KET-RAG (Huang et al., 2025) | 86.44 | 57.07 | 80.62 | 30.86 | 89.07 | 44.59 | 44.06 | 32.38 |

## C.3 Evidence Collection
**Covers:** Appendix C.3.

> "Real-world reasoning complexity arises not only from the number of “hops“ but from the structural and semantic properties of the knowledge being traversed."

- Method: isolating evidence into localized subgraphs (dense concept clusters) and multi-hop chains (logically linked sequences) to quantify difficulty through `entity density, path length, and inferential distance`.
- Verbatim mechanism: `a subgraph with high entity density tests a model’s ability to filter relevant facts within a noisy context, while a long-chain dependency tests its capacity to maintain coherence across logical steps.`
- Claim: `This stage ensures that “difficulty“ is not arbitrarily defined but rooted in the ontology’s verifiable properties, aligning question design with the cognitive demands of real analytical tasks.`
- Distinguishing property: `even simple retrieval questions are anchored in contextually rich subgraphs, while complex reasoning tasks demand traversal of interconnected chains that reflect real-world problem-solving, such as diagnosing a patient by integrating symptoms, lab results, and comorbidities.`

## C.4 Question Generation
**Covers:** Appendix C.4.

> "Questions are generated by aligning their cognitive demands with the structural properties of the underlying evidence."

- `Retrieval-focused questions target isolated subgraphs, requiring models to recall clustered facts.`
- `Reasoning questions leverage short-range chains, demanding interpretation of relational predicates (e.g., causality or contraindication).`
- `Summarization tasks synthesize disjointed subgraphs into narratives, while creation questions extrapolate hypotheses from global graph topology (e.g., predicting policy impacts by traversing regulatory, economic, and clinical subgraphs).`
- Difficulty rule: `Difficulty is calibrated by the depth of contextual synthesis required—retrieval relies on localized subgraphs, whereas creation necessitates integrating hierarchical, relational, and topological cues.`
- Scaling rule: `The ontology’s explicit logic ensures question complexity scales with measurable graph properties, like inferential distance between chain endpoints, avoiding the ambiguity of hop-count-based metrics.`

## C.5 Check & Correct
**Covers:** Appendix C.5, p. 21, Figure 8 caption, p. 22 header.

- Process: `To ensure the accuracy of both evidence and answers, we perform verification and correction.`
- Evidence validation definition: `given the original corpus and the constructed evidence, we assess whether the evidence can be logically derived from the corpus.`
- Strict criterion: `given a question, if no evidence triple can be inferred from the corpus, the corresponding question is discarded.`
- Answer correction: `we check whether the provided answer can be logically inferred from the evidence.`
- Support: `This verification and correction process is supported by advanced models combined with human checking for final confirmation.`
- Venue/pagination strings in chunk: `21`, `Published as a conference paper at ICLR 2026`, `Figure 8: Example prompts used for constructing the Novel Dataset in GraphRAG-Bench.`, `22`, `Published as a conference paper at ICLR 2026`.

## Table 11: Generation Evaluation using Qwen2.5-14B
**Covers:** Table 11 with Novel and Medical datasets for Fact Retrieval, Complex Reasoning, Contextual Summarize, Creative Generation.

Header verbatim: `Table 11: Results of Generation Evaluation using Qwen2.5-14B, covering tasks of varying complexity.` Columns: `Fact Retrieval ACC ROUGE-L`, `Complex Reasoning ACC ROUGE-L`, `Contextual Summarize ACC Cov`, `Creative Generation ACC FS Cov`.

Novel Dataset:
| Category | Model | Fact Retrieval ACC | Fact Retrieval ROUGE-L | Complex Reasoning ACC | Complex Reasoning ROUGE-L | Contextual Summarize ACC | Contextual Summarize Cov | Creative Generation ACC | Creative Generation FS | Creative Generation Cov |
|---|---|---|---|---|---|---|---|---|---|---|
| Basic RAG | RAG (w rerank) | 46.74 | 19.11 | 42.36 | 11.90 | 51.55 | 83.00 | 38.23 | 52.27 | 38.76 |
| Graph RAG | MS-GraphRAG (local) (Edge et al., 2024) | 39.89 | 25.93 | 46.12 | 27.70 | 65.28 | 69.10 | 39.57 | 54.64 | 32.42 |
| Graph RAG | MS-GraphRAG (global) (Edge et al., 2024) | 39.89 | 11.54 | 42.22 | 19.10 | 60.41 | 75.45 | 36.59 | 84.60 | 34.30 |
| Graph RAG | HippoRAG2 (Gutiérrez et al., 2025) | 54.79 | 30.16 | 50.45 | 30.30 | 61.14 | 68.99 | 40.52 | 52.24 | 32.05 |
| Graph RAG | LightRAG (Guo et al., 2024) | 44.00 | 12.22 | 40.27 | 9.91 | 52.07 | 86.20 | 39.74 | 78.73 | 39.67 |
| Graph RAG | Fast-GraphRAG (CircleMind-AI, 2024) | 60.08 | 41.31 | 53.81 | 30.43 | 62.82 | 74.45 | 47.60 | 57.99 | 30.31 |
| Graph RAG | RAPTOR (Sarthi et al., 2024) | 41.12 | 11.91 | 41.15 | 9.58 | 52.03 | 81.04 | 38.56 | 63.10 | 34.77 |

Medical Dataset:
| Category | Model | Fact Retrieval ACC | Fact Retrieval ROUGE-L | Complex Reasoning ACC | Complex Reasoning ROUGE-L | Contextual Summarize ACC | Contextual Summarize Cov | Creative Generation ACC | Creative Generation FS | Creative Generation Cov |
|---|---|---|---|---|---|---|---|---|---|---|
| Basic RAG | RAG (w/ rerank) | 57.56 | 21.14 | 56.01 | 12.71 | 61.95 | 79.32 | 60.91 | 53.84 | 47.91 |
| Graph RAG | MS-GraphRAG (local) (Edge et al., 2024) | 49.24 | 29.17 | 61.64 | 27.40 | 59.01 | 37.12 | 61.70 | 33.39 | 42.24 |
| Graph RAG | MS-GraphRAG (global) (Edge et al., 2024) | 40.04 | 17.01 | 61.40 | 21.08 | 51.10 | 38.69 | 59.20 | - | 43.17 |
| GraphRAG | HippoRAG2 (Gutiérrez et al., 2025) | 64.50 | 33.92 | 64.05 | 33.02 | 64.71 | 48.27 | 60.77 | 39.33 | 36.76 |
| GraphRAG | LightRAG (Guo et al., 2024) | 64.43 | 40.37 | 64.66 | 28.26 | 69.37 | 59.81 | 63.25 | 70.84 | 45.12 |
| GraphRAG | Fast-GraphRAG (CircleMind-AI, 2024) | 62.03 | 43.59 | 62.40 | 29.42 | 65.09 | 46.29 | 62.98 | 31.98 | 35.83 |
| GraphRAG | RAPTOR (Sarthi et al., 2024) | 50.48 | 13.49 | 52.86 | 12.96 | 58.94 | 78.63 | 61.45 | 49.91 | 54.46 |

Note verbatim: `*Due to time and resource constraints, we tested our benchmark on a representative set of GraphRAG models.`

## C.6 Refinement
**Covers:** Appendix C.6.

> "We observe that some generated questions may be overly direct, lacking sufficient contextual information, which may affect effective retrieval."

- Fix: `we further enrich and refine the question by incorporating relevant background knowledge.`
- Procedure: `for each question, we locate the corpus segment from which the evidence was derived and employ GPT-4.1 to refine the original question by integrating this segment.`
- Guarantee sought: `This ensures that each question not only retains the necessary logical structure but also provides relevant background context, thereby enhancing the overall clarity and rationality of the question.`

## D Extending GraphRAG-Bench to New Domains
**Covers:** Appendix D header only in this chunk.

- Chunk contains only the heading `D E XTENDING G RAPH RAG-B ENCH TO N EW D OMAINS` with no body text in the provided range.

**Covers:** Appendix C.3–C.6 plus Table 11 and Recall/Relevance retrieval table (Fact Retrieval, Complex Reasoning, Contextual Summarize, Creative Generation; Novel and Medical datasets), pp. 21–22, ICLR 2026.
