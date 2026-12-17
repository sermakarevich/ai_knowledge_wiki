# code-reranker- Model Training Code Experience Fine-tune

code-reranker- Model Training Code Experience Fine-tune a fixed BGE reranker offline within
finetuning six hours on one GPU, updating its weights

while preserving the architecture and tokenizer.
composed-image- Core Search Pipeline Multimodal _X_ _[R]_, Retrieve photographs matching an input image
search WWW 2026 and a requested visual change, using one GPU

Core Search Pipeline Multimodal _X_ _[R]_,
WWW 2026

(Yang et al., 2026)

Retrieve photographs matching an input image
and a requested visual change, using one GPU
and at most 100 additional candidate-image
inspections.

_Continued_ _on_ _next_ _page_

21

Table 4                    - Continued from previous page

**Task ID** **Category** **Data Type** **Source** **Task Summary**

constrained- Core Search Pipeline Structured APEX, Find 10,000 high-scoring feasible compounds
molecular-search Data ICML 2026 from a 12.4-million-combination library while

(Pedawi et al., 2026) meeting a two-second median response limit on

one GPU.
decision-model- Model Training Text OpenJev Train a compact Qwen3-0.6B decision model
training (OpenJev offline within six hours on one GPU, then

APEX,
ICML 2026

(Pedawi et al., 2026)

constrainedmolecular-search

Core Search Pipeline Structured
Data

decision-model- Model Training Text OpenJev Train a compact Qwen3-0.6B decision model
training (OpenJev offline within six hours on one GPU, then

Contributors, 2026) process 4,200 requests within 240 seconds.

document-page- Core Search Pipeline Long ViDoRe V3, Retrieve supporting pages from multilingual
search Document ACL 2026 reports on one GPU, processing batches of

Model Training Text OpenJev

(OpenJev

Contributors, 2026)

document-page- Core Search Pipeline Long ViDoRe V3, Retrieve supporting pages from multilingual
search Document ACL 2026 reports on one GPU, processing batches of up

(Loison et al., 2026) to 7,250 requests within 2,700 seconds.

instruction- Model Training Text FollowIR, Adapt query embeddings to changing relevance
following- NAACL 2025 instructions with a 512 KiB deployment
embedding (Weller et al., 2025) payload, one E5 forward pass, and one-second

Core Search Pipeline Long
Document

ACL 2026

(Loison et al., 2026)

ViDoRe V3,

instruction- Model Training Text FollowIR, Adapt query embeddings to changing relevance
following- NAACL 2025 instructions with a 512 KiB deployment
embedding (Weller et al., 2025) payload, one E5 forward pass, and one-second

median query latency.
khmer-embedding- Model Training Text BGE-M3, Adapt multilingual E5 for Khmer-to-English
training ACL 2024 retrieval offline within six hours on one GPU,

Model Training Text FollowIR,
NAACL 2025

(Weller et al., 2025)

khmer-embedding- Model Training Text BGE-M3, Adapt multilingual E5 for Khmer-to-English
training ACL 2024 retrieval offline within six hours on one GPU,

(Chen et al., 2024a) using only three labeled question-answer

examples.
layout-page-search Core Search Pipeline Long AGREE, Find evidence pages within a document on
Document SIGIR 2026 GPU by applying query-dependent fine scoring

Model Training Text BGE-M3,
ACL 2024

(Chen et al., 2024a)

layout-page-search Core Search Pipeline Long AGREE, Find evidence pages within a document on one
Document SIGIR 2026 GPU by applying query-dependent fine scoring

(Cui et al., 2026) to at most 40 pages per request.

legal-stance- Core Search Pipeline Text CaseFacts, Rank court documents that support or refute a
retrieval ACL 2026 requested claim, processing 311 queries within

AGREE,
SIGIR 2026

(Cui et al., 2026)

Core Search Pipeline Text CaseFacts,
ACL 2026

(Putta et al., 2026)

legal-stance- Core Search Pipeline Text CaseFacts, Rank court documents that support or refute a
retrieval ACL 2026 requested claim, processing 311 queries within

(Putta et al., 2026) 20 seconds on one GPU.

lightweight-query- Core Search Pipeline Text LightRetriever, Retrieve results for 1,271 queries within 0.8
retrieval ICLR 2026 seconds median batch time on one GPU while

lightweight-query- Core Search Pipeline Text LightRetriever, Retrieve results for 1,271 queries within 0.8
retrieval ICLR 2026 seconds median batch time on one GPU while

(Ma et al., 2026) maintaining macro nDCG@10 of at least 0.45.

methodology- Core Search Pipeline Text MIR, Find three research papers whose methods
inspiration- ACL 2025 address a proposed research problem, processing
retrieval (Garikaparthi et al., 122 queries within 12 seconds on one GPU.

Core Search Pipeline Text LightRetriever,

ICLR 2026

(Ma et al., 2026)

Core Search Pipeline Text MIR,
ACL 2025

(Garikaparthi et al.,

Find three research papers whose methods
address a proposed research problem, processing
122 queries within 12 seconds on one GPU.

2025)

multilingual- Model Training Embedding LangSAE Editing, Improve cross-language retrieval through a
vector- Vector ACL 2026 frozen transform of existing vectors, using
postprocessing (Kim et al., 2026) 16 GiB RAM, one GPU, and 0.5-second median

queries.
protein-text- Model Training Multimodal ProtT3, Learn bidirectional protein-text retrieval with
bidirectional- ACL 2024 64-dimensional vectors and a 256 KiB
retrieval (Liu et al., 2024b) submission budget, using one GPU and a

LangSAE Editing,

ACL 2026

(Kim et al., 2026)

multilingualvectorpostprocessing

Model Training Embedding
Vector

protein-text- Model Training Multimodal ProtT3, Learn bidirectional protein-text retrieval with
bidirectional- ACL 2024 64-dimensional vectors and a 256 KiB
retrieval (Liu et al., 2024b) submission budget, using one GPU and a

one-second P95 latency limit.
quantity-aware- Core Search Pipeline Text DeepQuant, Rank clinical passages that satisfy numerical
retrieval ACL 2025 conditions within five seconds per query on

Model Training Multimodal ProtT3,
ACL 2024

(Liu et al., 2024b)

Core Search Pipeline Text DeepQuant,

ACL 2025

(Agrawal et al.,

Rank clinical passages that satisfy numerical
conditions within five seconds per query on one
GPU, using the supplied model and examples.

2025)

query-encoder- Model Training Embedding Experience Align a 0.6B query encoder to fixed document
alignment Vector vectors on one GPU, using at most 60% of the

measured 4B reference runtime.
same-place-image- Core Search Pipeline Multimodal GeoSearch, Find photographs of the same physical place
search SIGIR 2026 using frozen CLIP on one GPU, with geometric

query-encoderalignment

Model Training Embedding
Vector

same-place-image- Core Search Pipeline Multimodal GeoSearch, Find photographs of the same physical place
search SIGIR 2026 using frozen CLIP on one GPU, with geometric

(Le-Duc et al., 2026) verification of at most 20 candidates per

request.
sketch-text-search Core Search Pipeline Multimodal CIRThan, Retrieve artwork from a partial sketch and
SIGIR 2026 scene description using frozen CLIP on one
(Xu et al., 2026b) GPU, with at most 30 minutes for fusion

Core Search Pipeline Multimodal GeoSearch,
SIGIR 2026

(Le-Duc et al., 2026)

sketch-text-search Core Search Pipeline Multimodal CIRThan, Retrieve artwork from a partial sketch and
SIGIR 2026 scene description using frozen CLIP on one
(Xu et al., 2026b) GPU, with at most 30 minutes for fusion

adaptation.
spoken-query- Core Search Pipeline Multimodal SQuTR, Retrieve documents from noisy
search SIGIR 2026 speech-recognition hypotheses using one

spoken-query- Core Search Pipeline Multimodal SQuTR, Retrieve documents from noisy
search SIGIR 2026 speech-recognition hypotheses using one GPU,

(Li et al., 2026) at most five query formulations, and 50

additional reranking pairs per request.
training-error- Core Search Pipeline Text RapidIn, Locate modified training records associated
tracing ACL 2024 with generation errors using one GPU, 16 GiB

Core Search Pipeline Multimodal SQuTR,
SIGIR 2026

(Li et al., 2026)

Core Search Pipeline Text RapidIn,
ACL 2024

(Lin et al., 2024)

Locate modified training records associated
with generation errors using one GPU, 16 GiB
host RAM, and a ten-second per-query limit.

_Continued_ _on_ _next_ _page_

22

Table 4                    - Continued from previous page

**Task ID** **Category** **Data Type** **Source** **Task Summary**

Locate a described video interval from frozen
frame features on one GPU, with fine-grained
scoring restricted to at most 64 intervals per
request.

video-momentsearch

Core Search Pipeline Multimodal IMLR,
ACL 2024

(Xu et al., 2024)

**A.2** **Domain Coverage**

Complementing the overview in Figure 2b and Section 2.2, Search-Engine Bench spans nine specialized
application domains ( _Biomedicine_, _Humanities_, _Computer Science_, _Scholarly Literature_, _Dialogue_, _Mathematics_,
_Law_, _Finance_, and _Geography_ ), alongside multi-domain benchmarks and general-domain collections. Table 5

assigns all 47 tasks to mutually exclusive categories according to corpus domain specificity. Several multidomain tasks also incorporate specialized domain subsets, including FinRAGBench-V financial reports
in visual-document-qa, biomedical, scientific, and financial corpora (NFCorpus, SciFact, and FiQA) in
lightweight-query-retrieval, and eight multilingual document domains in document-page-search.

**Table 5** Corpus domain breakdown across all 47 tasks in Search-Engine Bench, grouped by domain specificity into nine
single-domain verticals alongside multi-domain and general-domain collections.

**Domain** **Tasks** **Corpus Scope** **Task IDs**

_Single-Domain_ _(9_ _domains,_ _23_ _tasks)_

Biomedicine 5 Biomedical knowledge graphs,
molecular libraries, proteins,
clinical passages, and biology
QA

biomedical-graph-retrieval, constrained-molecular-search,
protein-text-bidirectional-retrieval, quantity-aware-retrieval,
reasoning-query-rewriting

Humanities 5 Classical Chinese historical chunqiu-temporal-retrieval, long-document-reranking,
annals, literary novels, scripts, long-pdf-evidence, long-pdf-evidence-vectorless,
and fine artwork sketch-text-search

Computer Science 4 Source-code repositories, code code-context-retrieval, code-embedding-finetuning,
search, and LLM training-data code-reranker-finetuning, training-error-tracing
attribution

Humanities 5 Classical Chinese historical
annals, literary novels, scripts,
and fine artwork

code-context-retrieval, code-embedding-finetuning,
code-reranker-finetuning, training-error-tracing

Scholarly Literature 3 Scientific papers, bibliographic
metadata, and methodology
inspiration

Dialogue 2 Evolving personal conversations
and meeting transcripts

Mathematics 1 Mathematical formula
collections

Law 1 Court holdings and legal
precedents

methodology-inspiration-retrieval, paper-metadata-retrieval,
scientific-paper-qa

evolving-personal-memory, icsi-meeting-memory

large-scale-formula-retrieval

legal-stance-retrieval

Finance 1 Corporate financial reports financial-report-qa
Geography 1 Physical places and landmark same-place-image-search
buildings

_Multi-Domain_ _and_ _General_ _(24_ _tasks)_

Multi-Domain 6 Cross-domain document,
relational-table, multi-task, and
BEIR/ViDoRe suites

Multi-Domain 6 Cross-domain document, decision-model-training, document-page-search,
relational-table, multi-task, and join-aware-table-retrieval, layout-page-search,
BEIR/ViDoRe suites lightweight-query-retrieval, visual-document-qa

General-Domain 18 Open-domain web, Wikipedia, agentic-search, agentic-search-vectorless,
news, film, speech, image, video, budgeted-bimetric-retrieval,
and general vector corpora composed-image-search, filtered-ann-retrieval,
