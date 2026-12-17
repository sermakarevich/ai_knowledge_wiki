> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Appendix A Task Catalogue Continued and Domain Coverage
**In one sentence:** This chunk extends Appendix A's task catalogue (Table 4, pages 21–22) with the remaining one-GPU Model Training and Core Search Pipeline specifications, then in §A.2/Table 5 assigns all 47 Search-Engine Bench tasks to nine single-domain verticals (23 tasks) versus multi-domain and general-domain collections (24 tasks).
## Key points
- The continued Table 4 rows are dominated by one-GPU limits: candidate inspection, candidate verification, scoring, or query counts are each capped (e.g. at most 100 additional candidate-image inspections, at most 40 fine-scored pages, at most 20 geometrically verified candidates, at most 64 scored video intervals).
- Model Training rows impose offline training budgets: `code-reranker-finetuning` fine-tunes a fixed BGE reranker within six hours on one GPU while preserving architecture and tokenizer, and `decision-model-training` trains a compact Qwen3-0.6B offline within six hours on one GPU before processing 4,200 requests within 240 seconds.
- Extreme low-data fine-tuning is specified for `khmer-embedding-training`: adapt multilingual E5 for Khmer-to-English retrieval offline within six hours on one GPU using only three labeled question–answer examples.
- Deployment-size and latency budgets recur as first-class constraints: `instruction-following-embedding` allows a 512 KiB deployment payload, one E5 forward pass, and one-second median query latency, while `protein-text-bidirectional-retrieval` allows 64-dimensional vectors, a 256 KiB submission budget, one GPU, and a one-second P95 latency limit.
- Throughput specifications are exact and vary by orders of magnitude: `lightweight-query-retrieval` requires 1,271 queries within 0.8 seconds median batch time at macro nDCG@10 of at least 0.45, `legal-stance-retrieval` requires 311 queries within 20 seconds, and `document-page-search` requires batches of up to 7,250 requests within 2,700 seconds.
- The largest search space in this chunk is `constrained-molecular-search`: find 10,000 high-scoring feasible compounds from a 12.4-million-combination library while meeting a two-second median response limit on one GPU.
- §A.2 states that Search-Engine Bench "spans nine specialized application domains (Biomedicine, Humanities, Computer Science, Scholarly Literature, Dialogue, Mathematics, Law, Finance, and Geography), alongside multi-domain benchmarks and general-domain collections" and that Table 5 "assigns all 47 tasks to mutually exclusive categories according to corpus domain specificity."
- Table 5's counts add up as 23 single-domain tasks (Biomedicine 5, Humanities 5, Computer Science 4, Scholarly Literature 3, Dialogue 2, Mathematics 1, Law 1, Finance 1, Geography 1) plus 24 multi-domain/general tasks (Multi-Domain 6, General-Domain 18) = 47 tasks.
---
## Table 4 continued: task catalogue (pages 21–22)

The chunk text repeats fragments of several rows; the table below deduplicates them without adding tasks. "Experience" is the source token printed for the `code-reranker-finetuning` and `query-encoder-alignment` rows in the chunk; no venue or citation for those two rows is legible in the chunk.

| Task ID | Category | Data Type | Source | Task Summary |
|---|---|---|---|---|
| code-reranker-finetuning | Model Training | Code | Experience (as printed; citation not legible in chunk) | Fine-tune a fixed BGE reranker offline within six hours on one GPU, updating its weights while preserving the architecture and tokenizer. |
| composed-image-search | Core Search Pipeline | Multimodal | WWW 2026 (Yang et al., 2026) | Retrieve photographs matching an input image and a requested visual change, using one GPU and at most 100 additional candidate-image inspections. |
| constrained-molecular-search | Core Search Pipeline | Structured Data | APEX, ICML 2026 (Pedawi et al., 2026) | Find 10,000 high-scoring feasible compounds from a 12.4-million-combination library while meeting a two-second median response limit on one GPU. |
| decision-model-training | Model Training | Text | OpenJev (OpenJev Contributors, 2026) | Train a compact Qwen3-0.6B decision model offline within six hours on one GPU, then process 4,200 requests within 240 seconds. |
| document-page-search | Core Search Pipeline | Long Document | ViDoRe V3, ACL 2026 (Loison et al., 2026) | Retrieve supporting pages from multilingual reports on one GPU, processing batches of up to 7,250 requests within 2,700 seconds. |
| instruction-following-embedding | Model Training | Text | FollowIR, NAACL 2025 (Weller et al., 2025) | Adapt query embeddings to changing relevance instructions with a 512 KiB deployment payload, one E5 forward pass, and one-second median query latency. |
| khmer-embedding-training | Model Training | Text | BGE-M3, ACL 2024 (Chen et al., 2024a) | Adapt multilingual E5 for Khmer-to-English retrieval offline within six hours on one GPU, using only three labeled question–answer examples. |
| layout-page-search | Core Search Pipeline | Long Document | AGREE, SIGIR 2026 (Cui et al., 2026) | Find evidence pages within a document on one GPU by applying query-dependent fine scoring to at most 40 pages per request. |
| legal-stance-retrieval | Core Search Pipeline | Text | CaseFacts, ACL 2026 (Putta et al., 2026) | Rank court documents that support or refute a requested claim, processing 311 queries within 20 seconds on one GPU. |
| lightweight-query-retrieval | Core Search Pipeline | Text | LightRetriever, ICLR 2026 (Ma et al., 2026) | Retrieve results for 1,271 queries within 0.8 seconds median batch time on one GPU while maintaining macro nDCG@10 of at least 0.45. |
| methodology-inspiration-retrieval | Core Search Pipeline | Text | MIR, ACL 2025 (Garikaparthi et al., 2025) | Find three research papers whose methods address a proposed research problem, processing 122 queries within 12 seconds on one GPU. |
| multilingual-vector-postprocessing | Model Training | Embedding Vector | LangSAE Editing, ACL 2026 (Kim et al., 2026) | Improve cross-language retrieval through a frozen transform of existing vectors, using 16 GiB RAM, one GPU, and 0.5-second median queries. |
| protein-text-bidirectional-retrieval | Model Training | Multimodal | ProtT3, ACL 2024 (Liu et al., 2024b) | Learn bidirectional protein-text retrieval with 64-dimensional vectors and a 256 KiB submission budget, using one GPU and a one-second P95 latency limit. |
| quantity-aware-retrieval | Core Search Pipeline | Text | DeepQuant, ACL 2025 (Agrawal et al., 2025) | Rank clinical passages that satisfy numerical conditions within five seconds per query on one GPU, using the supplied model and examples. |
| query-encoder-alignment | Model Training | Embedding Vector | Experience (as printed; citation not legible in chunk) | Align a 0.6B query encoder to fixed document vectors on one GPU, using at most 60% of the measured 4B reference runtime. |
| same-place-image-search | Core Search Pipeline | Multimodal | GeoSearch, SIGIR 2026 (Le-Duc et al., 2026) | Find photographs of the same physical place using frozen CLIP on one GPU, with geometric verification of at most 20 candidates per request. |
| sketch-text-search | Core Search Pipeline | Multimodal | CIRThan, SIGIR 2026 (Xu et al., 2026b) | Retrieve artwork from a partial sketch and scene description using frozen CLIP on one GPU, with at most 30 minutes for fusion adaptation. |
| spoken-query-search | Core Search Pipeline | Multimodal | SQuTR, SIGIR 2026 (Li et al., 2026) | Retrieve documents from noisy speech-recognition hypotheses using one GPU, at most five query formulations, and 50 additional reranking pairs per request. |
| training-error-tracing | Core Search Pipeline | Text | RapidIn, ACL 2024 (Lin et al., 2024) | Locate modified training records associated with generation errors using one GPU, 16 GiB host RAM, and a ten-second per-query limit. |
| video-moment-search | Core Search Pipeline | Multimodal | IMLR, ACL 2024 (Xu et al., 2024) | Locate a described video interval from frozen frame features on one GPU, with fine-grained scoring restricted to at most 64 intervals per request. |

## A.2 Domain Coverage

> "Complementing the overview in Figure 2b and Section 2.2, Search-Engine Bench spans nine specialized application domains (Biomedicine, Humanities, Computer Science, Scholarly Literature, Dialogue, Mathematics, Law, Finance, and Geography), alongside multi-domain benchmarks and general-domain collections. Table 5 assigns all 47 tasks to mutually exclusive categories according to corpus domain specificity. Several multidomain tasks also incorporate specialized domain subsets, including FinRAGBench-V financial reports in visual-document-qa, biomedical, scientific, and financial corpora (NFCorpus, SciFact, and FiQA) in lightweight-query-retrieval, and eight multilingual document domains in document-page-search."

The three specialized subsets embedded in multi-domain tasks are therefore:

- FinRAGBench-V financial reports in `visual-document-qa`
- Biomedical, scientific, and financial corpora (NFCorpus, SciFact, and FiQA) in `lightweight-query-retrieval`
- Eight multilingual document domains in `document-page-search`

## Table 5: Corpus domain breakdown across all 47 tasks

> "**Table 5** Corpus domain breakdown across all 47 tasks in Search-Engine Bench, grouped by domain specificity into nine single-domain verticals alongside multi-domain and general-domain collections."

| Domain | Tasks | Corpus Scope | Task IDs |
|---|---:|---|---|
| _Single-Domain (9 domains, 23 tasks)_ |  |  |  |
| Biomedicine | 5 | Biomedical knowledge graphs, molecular libraries, proteins, clinical passages, and biology QA | biomedical-graph-retrieval, constrained-molecular-search, protein-text-bidirectional-retrieval, quantity-aware-retrieval, reasoning-query-rewriting |
| Humanities | 5 | Classical Chinese historical annals, literary novels, scripts, and fine artwork | chunqiu-temporal-retrieval, long-document-reranking, long-pdf-evidence, long-pdf-evidence-vectorless, sketch-text-search |
| Computer Science | 4 | Source-code repositories, code search, and LLM training-data attribution | code-context-retrieval, code-embedding-finetuning, code-reranker-finetuning, training-error-tracing |
| Scholarly Literature | 3 | Scientific papers, bibliographic metadata, and methodology inspiration | methodology-inspiration-retrieval, paper-metadata-retrieval, scientific-paper-qa |
| Dialogue | 2 | Evolving personal conversations and meeting transcripts | evolving-personal-memory, icsi-meeting-memory |
| Mathematics | 1 | Mathematical formula collections | large-scale-formula-retrieval |
| Law | 1 | Court holdings and legal precedents | legal-stance-retrieval |
| Finance | 1 | Corporate financial reports | financial-report-qa |
| Geography | 1 | Physical places and landmark buildings | same-place-image-search |
| _Multi-Domain and General (24 tasks)_ |  |  |  |
| Multi-Domain | 6 | Cross-domain document, relational-table, multi-task, and BEIR/ViDoRe suites | decision-model-training, document-page-search, join-aware-table-retrieval, layout-page-search, lightweight-query-retrieval, visual-document-qa |
| General-Domain | 18 | Open-domain web, Wikipedia, news, film, speech, image, video, and general vector corpora | agentic-search, agentic-search-vectorless, budgeted-bimetric-retrieval, composed-image-search, filtered-ann-retrieval, … (task list truncated at the end of the chunk) |

**Covers:** Appendix A task catalogue continued — Table 4 continued (chunk pages 21–22), from `code-reranker-finetuning` through `video-moment-search`; §A.2 Domain Coverage and Table 5 corpus domain breakdown across all 47 tasks (chunk ends mid-list in the General-Domain row of Table 5).
