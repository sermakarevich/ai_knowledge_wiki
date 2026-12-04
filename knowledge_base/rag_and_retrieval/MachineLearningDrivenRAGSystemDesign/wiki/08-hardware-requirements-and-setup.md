[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Hardware Requirements and Setup (Table 5)
**In one sentence:** Reproducing the experiments needs at minimum 24 GB GPU VRAM, 32 GB system RAM, 8 CPU cores, and 100 GB SSD storage to run quantized 20B-scale models plus PostgreSQL, Meilisearch, MinIO, Marker PDF, and application servers.
## Key points
- GPU VRAM minimum is 24 GB because GPT-OSS-20B and Mistral-Small-3.2-24B need ~12–14 GB at 4-bit quantization.
- System RAM minimum is 32 GB, with ~16–20 GB for Ollama model weights and the rest for services.
- PostgreSQL needs ~2 GB, Meilisearch ~1 GB, MinIO ~512 MB, and Marker PDF server ~2 GB, plus the application server.
- CPU minimum is 8 cores to support parallel ingestion, chunking, and serving of containerized services.
- Storage minimum is 100 GB SSD for raw PDFs, extracted images in MinIO, PostgreSQL data and HNSW indexes, and Meilisearch index.
- The SPECTRA corpus in the same chunk holds 333 articles: 224 directly referenced by at least one question and 109 additional topically related distractors.
- Questions span 6 scenarios and 3 orthogonal modifications, with 2,007 total questions distributed across the scenario-modification matrix.
---
## Table 5: Minimum hardware requirements for reproducing experiments
**Covers:** Table 5: Minimum hardware requirements for reproducing experiments

| Resource | Minimum | Notes |
|---|---|---|
| GPU VRAM | 24 GB | GPT-OSS-20B and Mistral-Small-3.2-24B require ~12–14 GB at 4-bit quantization |
| System RAM | 32 GB | ~16–20 GB for Ollama model weights; remaining memory for PostgreSQL (~2 GB), Meilisearch (~1 GB), MinIO (~512 MB), Marker PDF server (~2 GB), and application server |
| CPU | 8 cores | Supports parallel ingestion, chunking, and serving of containerized services |
| Storage | 100 GB SSD | Raw PDFs, extracted images (MinIO), PostgreSQL data and HNSW indexes, and Meilisearch index |

## SPECTRA document corpus
**Covers:** Section B.1 Document Corpus, Table 6

- All questions are grounded in facts from open-access scientific publications (Gold or Diamond access based on OpenAlex [54]).
- The corpus spans 8 chemical domains covering numerical measurements, molecular structures, spectroscopic data, reaction schemes, and research areas.

| Domain | Description | Articles | Questions |
|---|---|---|---|
| Nanoparticle Antibacterials | Antibacterial activity of inorganic nanoparticles against standard and multidrug-resistant bacterial strains, characterized by MIC and zone-of-inhibition data | 41 | 245 |
| Antibiotic-NP Synergy | Combined antibacterial effects of nanoparticles and conventional antibiotics, including synergy metrics (FIC, fold increase) across standard and MDR strains | 40 | 254 |
| Nanozymes | Catalytic properties of enzyme-mimicking nanoparticles, covering composition, morphology, substrate specificity, and kinetic parameters | 40 | 240 |
| Benzimidazole Antibiotics | Structures and minimum inhibitory concentrations of benzimidazole-based antibiotics against various bacterial species | 40 | 239 |
| Oxazolidinone Antibiotics | Oxazolidinone-class antibiotic structures and inhibitory concentrations against various bacterial species, with extraction provenance metadata | 40 | 246 |
| Chelate Metal Complexes | Thermodynamic stability constants (log K) of metal-ligand chelate complexes (Ga, Gd, Tc, Lu) for MRI contrast agent design | 62 | 275 |
| Eye Drops | Ophthalmic therapy of the corneal surface and tissues | 30 | 263 |
| Supramolecular Drug Systems | Photostability of pharmaceutical co-crystals and cyclodextrin inclusion complexes, relating crystal form and host-guest chemistry to degradation resistance | 40 | 245 |

- Retrieval database contains 333 articles: 224 directly referenced by at least one question, and 109 additional topically related articles that serve as retrieval distractors.

## Question scenarios
**Covers:** Section B.2 Question Scenarios

1. Direct Fact Retrieval (Single-hop): extraction of a specific value or statement from a single source.
2. Sequential Retrieval (Multi-hop): the answer to a first sub-question serves as the search key for a second source.
3. Conditional Retrieval: multiple conditions from different sources must be satisfied simultaneously.
4. Comparison: entities extracted from separate sources must be compared quantitatively or qualitatively.
5. Aggregation (Set Query): all entities satisfying a condition must be collected from across the corpus.
6. Multi-turn Dialogue: a sequence of thematically linked questions that may draw on different source articles within the same domain.

## Question modifications and distribution
**Covers:** Section B.3 Question Modifications, Table 7

- Multimodal: the answer is obtainable only from a non-textual source and is not duplicated in the article body; subtypes are table and image (spectra, microscopy images, reaction schemes, plots).
- Constrained: metadata-level conditions restrict relevant sources — theme, temporal (publication dates or time periods), and source (journals, authors, or article titles) constraints.
- Negative (Null/Quality): conflicting sources, incorrect queries with factually invalid premises, and unanswerable queries with no answer in the corpus.

| Scenario | Base (%) | Multimodal (%) | Constrained (%) | Negative (%) | Total |
|---|---|---|---|---|---|
| 1. Single-hop | 47.5 | 29.9 | 25.1 | 8.4 | 646 |
| 2. Multi-hop | 20.3 | 42.4 | 53.8 | 9.5 | 158 |
| 3. Conditional | 39.1 | 33.7 | 39.1 | 9.5 | 169 |
| 4. Comparison | 35.5 | 45.8 | 21.7 | 13.3 | 166 |
| 5. Aggregation | 49.1 | 17.4 | 41.9 | 4.2 | 167 |
| 6. Multi-turn | 42.2 | 29.5 | 31.8 | 6.4 | 701 |
| Total | 42.0 | 31.3 | 32.0 | 7.9 | 2007 |

## Corpus-level features
**Covers:** Section C Corpus-Level Features through C.3 Linguistic Features

- Corpus-level features are computed once per domain from processed Markdown articles and chunk embeddings, with N documents, Li tokens, Ci characters, and ei normalized document embedding from averaged chunk embeddings.
- Statistical features: number of documents, mean and standard deviation of token lengths (Eq. 1), total token corpus size, and mean/standard deviation/total character-level size.
- Structure features: fraction of documents with at least one table and average tables per document; fraction with at least one figure and average figures per document; average meaningful Markdown headings per document; average bibliography entries per document.
- Linguistic features: mean tokens per sentence from sentence tokenization, and vocabulary size as unique lemmas across the dataset.
