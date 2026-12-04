> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Answer generation, conclusion and datasets
**In one sentence:** Chunking in RAG is a difficult and fragile problem where only a few methods complete reliably, results depend strongly on document type and implementation, and evaluation must weigh robustness, scalability and computational cost alongside retrieval metrics.
## Key points
- Only a subset of methods — Recursive Semantic, Fixed-size, Sequential HAC, Max-min — consistently completes processing across datasets, while many others fail in practice due to timeouts, memory issues, or poor scalability.
- Chunking results vary strongly depending on document type and implementation constraints, so performance cannot be judged from retrieval metrics alone.
- Execution-time differences between methods are substantial and must be considered together with robustness and efficiency.
- Future work should systematically and fairly evaluate chunking across diverse datasets and document types, and extend evaluation to multiple embedding models and reranking strategies to test generalisability across retrieval components.
- Literature comparisons are often limited and potentially biased toward specific scenarios, so a unified taxonomy including robustness, scalability, and computational cost is needed.
- Chunking should be treated as a core RAG research problem rather than a simple preprocessing step.
- Dataset selection for fair chunking evaluation must balance three factors: (1) sufficiently long documents, (2) availability of answer-grounded annotations, and (3) diversity of domains and structures.
---
## Conclusion: chunking is difficult and fragile
**Covers:** Conclusion section (lines 3–15)

> "Our experiments show that chunking in RAG systems is a much more difficult and fragile problem than is often assumed."

- Many methods fail in practice due to timeouts, memory issues, or poor scalability.
- Only a subset — "Recursive Semantic, Fixed-size, Sequential HAC, Max-min" — consistently completes processing across datasets.
- Results vary strongly by document type and implementation constraints; execution-time differences between methods are substantial.
- Verbatim position: "This indicates that chunking performance cannot be assessed without considering robustness and efficiency, not only retrieval metrics."
- Future work (verbatim):
  - "further systematic and fair evaluation of chunking methods across diverse datasets and document types"
  - "extending evaluations to multiple embedding models and reranking strategies to assess generalisability across retrieval components"
- Literature critique (verbatim): "Comparisons in literature are often limited and potentially biased toward specific scenarios. A unified taxonomy that includes robustness, scalability, and computational cost is needed."
- Closing claim (verbatim): "Overall, chunking should be treated as a core research problem in RAG systems rather than a simple preprocessing step. Only such a comprehensive and standardized comparison will make it possible to answer whether chunking methods have a meaningful impact on RAG quality, or whether observed differences are mainly driven by dataset selection and implementation effects."

Note: this chunk does not contain end-to-end answer-generation scores or a chunk-count-vs-quality discussion despite the plan label; no such numbers are invented here.

## Acknowledgements
**Covers:** Acknowledgements (lines 17–21)

Financed by: CLARIN-PL project financed as part of the investment "CLARIN ERIC – European Research Infrastructure Consortium: Common Language Resources and Technology Infrastructure (2024-2026), funded by the Polish Ministry of Science and Higher Education (2024/WK/01)."

## Appendix A. Datasets
**Covers:** Appendix A, dataset selection rationale and Table A.5 (lines 23–66)

Selection rationale:

- Goal was "a meaningful and fair evaluation of chunking strategies across diverse domains and document structures."
- Document length is critical: "Chunking is inherently irrelevant for short texts, as there is little to no need for segmentation," so many widely used QA datasets were excluded or deemphasized because their documents are too short.
- Most existing datasets lack explicit golden-chunk annotations; the authors selected datasets mostly including answer annotations grounded in source documents (e.g., answer spans, supporting passages, or evidence labels) to approximate gold chunks indirectly.
- Dataset groups:
  - Narrative/literary: GutenQA [6], LiteraryQA [1], NovelQA [26] — long-form narrative texts, often from books (e.g., Project Gutenberg), lengths "from several thousand characters to entire novels"; suitable for story-based QA where relevant information "may be distributed across distant parts of the text."
  - Scientific/structured: Qasper [5] — scientific papers with structured sections (headings, paragraphs) plus explicit evidence annotations; valuable for section-aware or hierarchical chunking.
  - Open-domain/multi-domain: TriviaQA [11], SQuAD [21], PoQuAD [24], Natural Questions [15].
- Summary rule: balancing (1) sufficiently long documents, (2) answer-grounded annotations, (3) diversity of domains and structures.

Table A.5 — Datasets statistics (exact numbers as in chunk):

| Dataset | Documents | Min document length | Max document length | Avg document length |
|---|---|---:|---:|---:|
| GutenQA | 36,917 | 4 | 32,767 | 1,814 |
| GutenQA merged | 1 | 67,058,241 | 67,058,241 | 67,058,241 |
| LiteraryQA | 138 | 1,459 | 1,833,987 | 411,471 |
| Natural Questions | 300 | 82 | 215,119 | 45,634 |
| NovelQA | 60 | 322,441 | 6,839,619 | 1,007,786 |
| PoQuAd | 1,449 | 501 | 3,860 | 922 |
| Qasper | 416 | 314 | 2,003 | 1,014 |
| SQuAD | 100 | 3,715 | 92,637 | 29,971 |
| TriviaQA | 1,000 | 113 | 430,874 | 14,239 |
| TriviaQA merged | 1 | 14,241,172 | 14,241,172 | 14,241,172 |

## References (partial, as present in chunk)
**Covers:** References [1]–[15] fragment (lines 68–113)

The chunk includes the start of the bibliography ([1] LiteraryQA, [2] LangChain, [3] Dense X retrieval, [4] PIRB, [5] Qasper, [6] LumberChunker, [7] clinical chunking evaluation, [8] Late chunking, [9] TextTiling, [10] AutoChunker, [11] TriviaQA, [12] 5 levels of text splitting, [13] DPR, [14] Max-min semantic chunking, [15] Natural Questions fragment). Full bibliography belongs to page 05-references.md.
