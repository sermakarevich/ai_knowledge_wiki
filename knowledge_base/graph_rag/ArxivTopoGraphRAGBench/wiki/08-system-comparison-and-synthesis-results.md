[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# System Comparison and Synthesis Results
**In one sentence:** On the extension set with fixed construction, configurations, and evaluation protocol, RAG-Anything leads answer accuracy and step coverage in the same ordering as MMDocIR, supporting generalizability of the methodology and of the multimodal GraphRAG advantage, with stated bounds on corpus, topologies, systems, and data use.
## Key points
- RAG-Anything achieves the highest answer accuracy at 0.5842, compared with 0.5356 for LightRAG and 0.3800 for VisRAG.
- RAG-Anything achieves the highest step coverage at 0.7632, compared with 0.5716 for LightRAG and 0.5021 for VisRAG.
- Both metrics reproduce the ordering observed on MMDocIR: RAG-Anything outperforms LightRAG, which in turn outperforms VisRAG.
- With construction procedure, system configurations, and evaluation protocol held fixed across corpora, the results support applicability of the methodology beyond MMDocIR.
- The advantage of multimodal GraphRAG in final-answer correctness and coverage of required reasoning content persists on the extension set for the three representative systems evaluated.
- The benchmark is bounded by its sampled MMDocIR subset: document domains, layout styles, and evidence distributions are limited, with future extension to scientific papers, reports, manuals, and real-world enterprise documents.
- Evaluation covers only three controlled topologies — single-hop retrieval, bridge-chain reasoning, and multi-source synthesis — and evaluated paradigms — text-only GraphRAG, page-level visual retrieval, and multimodal GraphRAG — under controlled generation/embedding settings with substantial offline indexing costs noted.
- The benchmark uses 201 documents plus layout-grounded units from the MMDocIR evaluation dataset, with source materials under upstream MMDocIR terms and new questions, answers, topology labels, bridge entities, synthesis points, and validation metadata released for academic and noncommercial research use with citation of both works.
---
## Extension-set results (Table 15)
**Covers:** Results — Table 15 extension-set comparison

| System | Answer accuracy | Step coverage |
|---|---|---|
| RAG-Anything | 0.5842 | 0.7632 |
| LightRAG | 0.5356 | 0.5716 |
| VisRAG | 0.3800 | 0.5021 |

- "Table 15 shows that RAG-Anything achieves the highest answer accuracy and step coverage among the three systems."
- "Its answer accuracy is 0.5842, compared with 0.5356 for LightRAG and 0.3800 for VisRAG."
- "Its step coverage reaches 0.7632, compared with 0.5716 and 0.5021, respectively."
- "Both metrics therefore reproduce the ordering observed on MMDocIR: RAG-Anything outperforms LightRAG, which in turn outperforms VisRAG."
- "With the construction procedure, system configurations, and evaluation protocol held fixed across corpora, these results support the applicability of our methodology beyond MMDocIR."
- "They also show that the advantage of multimodal GraphRAG in final-answer correctness and coverage of required reasoning content persists on the extension set for the three representative systems evaluated here."

## Limitations
**Covers:** Section D — Limitations

- Built on a sampled subset of MMDocIR, so "document domains, layout styles, and evidence distributions are bounded by the source corpus"; future work could extend to "scientific papers, reports, manuals, and real world enterprise documents."
- Focuses on "three controlled evidence topologies: single hop retrieval, bridge chain reasoning, and multi source synthesis"; these enable targeted evaluation of evidence structure recovery but "do not cover all possible forms of document reasoning or longer dependency chains."
- Evaluated systems "represent major retrieval paradigms, including text only GraphRAG, page level visual retrieval, and multimodal GraphRAG," but do not exhaust "parsers, retrievers, graph construction strategies, or generation backends"; experiments compare "retrieval and indexing paradigms under controlled generation and embedding configurations, rather than systematically assessing sensitivity to backbone choice."
- GraphRAG systems "can incur substantial offline indexing costs because entities, relations, communities, or multimodal graph structures must be constructed before retrieval"; future work could study "additional system designs, quality cost tradeoffs, and incremental indexing strategies for large scale multimodal GraphRAG deployment."

## License and Data Use
**Covers:** Section E — License and Data Use

- Benchmark built on "a sampled subset of the MMDocIR evaluation dataset [1]" using "201 documents and their associated layout-grounded document units as the source corpus for constructing new questions, evidence-topology annotations, and answers."
- "The original documents, page images, OCR outputs, layout units, and MMDocIR annotations remain subject to the license and usage terms of the upstream MMDocIR dataset"; no ownership claimed over source materials.
- New annotations — "including the generated questions, gold answers, evidence topology labels, bridge entities, synthesis evidence points, and validation metadata, are released for academic and noncommercial research use."
- Users are "responsible for complying with the upstream MMDocIR license and any applicable terms for the original documents" and "should cite both MMDocIR and this work" when redistributing or using the benchmark.

**Covers:** Results Table 15 extension-set comparison; Section D Limitations; Section E License and Data Use (p. 20)
