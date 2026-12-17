# **A Overview and Provenance of Search-Engine Bench Tasks**

### **A Overview and Provenance of Search-Engine Bench Tasks**

Table 4 summarizes all 47 tasks in Search-Engine Bench, grouped into CPU tasks (24) and single-GPU tasks
(23). For each task, we list its stack category, primary data type, source, and a concise summary of the target

requirement and runtime constraints. Table 5 further details corpus domain coverage across nine specialized
domains alongside multi-domain and general-domain collections.

**A.1** **Task Overview and Provenance**

**Table 4** Overview and provenance of the 47 tasks in Search-Engine Bench, grouped by compute environment.

**Task ID** **Category** **Data Type** **Source** **Task Summary**

**CPU (24 tasks)**

agentic-search Retrieval-Augmented Text Experience Improve a ReAct/BM25 agent to retrieve five
Generation documents that jointly answer multi-constraint

questions over a 100,195-document corpus, with
at most 20 search actions per query.
agentic-search- Retrieval-Augmented Text Experience Retrieve five supporting documents from a
vectorless Generation 100,195-document corpus without embeddings

agentic-search Retrieval-Augmented
Generation

agentic-search- Retrieval-Augmented Text Experience Retrieve five supporting documents from a
vectorless Generation 100,195-document corpus without embeddings

or BM25, under a 20-action search budget per
query.
biomedical-graph- Core Search Pipeline Structured STaRK, Translate biomedical questions into graph
retrieval Data NeurIPS 2024 retrieval over a knowledge graph and return the

Retrieval-Augmented
Generation

biomedical-graph- Core Search Pipeline Structured STaRK, Translate biomedical questions into graph
retrieval Data NeurIPS 2024 retrieval over a knowledge graph and return the

(Wu et al., 2024) complete answer set within 30 seconds per

query.
budgeted-bimetric- Core Search Pipeline Embedding Bi-metric, Search 250,000 passages using cheap vector
retrieval Vector ICML 2026 filtering and at most 20 expensive distance

Core Search Pipeline Structured
Data

STaRK,
NeurIPS 2024

(Wu et al., 2024)

budgeted-bimetric- Core Search Pipeline Embedding Bi-metric, Search 250,000 passages using cheap vector
retrieval Vector ICML 2026 filtering and at most 20 expensive distance

(Xu et al., 2026a) evaluations per query, while meeting a

two-second median latency limit.
code-context- Core Search Pipeline Code SWE-Explore Locate relevant source-code regions for an
retrieval (Zhang et al., 2026) in a repository snapshot within 180 seconds,

Core Search Pipeline Embedding
Vector

Bi-metric,
ICML 2026

(Xu et al., 2026a)

Core Search Pipeline Code SWE-Explore

(Zhang et al., 2026)

code-context- Core Search Pipeline Code SWE-Explore Locate relevant source-code regions for an issue
retrieval (Zhang et al., 2026) in a repository snapshot within 180 seconds,

returning no more than five regions and 500
lines.
evolving-personal- Retrieval-Augmented Text Memora, Answer questions from conversation history
memory Generation ACL 2026 using at most 350 retrieved records, CPU-only

evolving-personal- Retrieval-Augmented Text Memora, Answer questions from conversation history
memory Generation ACL 2026 using at most 350 retrieved records, CPU-only

(Uddin et al., 2026) retrieval, and a 600-second limit per answer.

filtered-ann- Core Search Pipeline Embedding Experience Return exact filtered top-10 neighbors from ten
retrieval Vector million vectors within 15 ms median latency

Retrieval-Augmented
Generation

Text Memora,
ACL 2026

(Uddin et al., 2026)

filtered-ann- Core Search Pipeline Embedding Experience Return exact filtered top-10 neighbors from ten
retrieval Vector million vectors within 15 ms median latency

using eight CPUs and 16 GiB RAM.
financial-report-qa Core Search Pipeline Long DocFinQA, Retrieve complete evidence spans from 885
Document ACL 2024 financial reports on eight CPUs, returning at

Core Search Pipeline Embedding
Vector

financial-report-qa Core Search Pipeline Long DocFinQA, Retrieve complete evidence spans from 885
Document ACL 2024 financial reports on eight CPUs, returning at

(Reddy et al., 2024) most five spans of 512 characters per question.

icsi-meeting- Retrieval-Augmented Text Experience Compress 67 meetings into 183,981 bytes of
memory Generation readable memory and answer queries from at

DocFinQA,

ACL 2024

(Reddy et al., 2024)

icsi-meeting- Retrieval-Augmented Text Experience Compress 67 meetings into 183,981 bytes of
memory Generation readable memory and answer queries from at

most ten retrieved notes without a local model
or GPU.
incremental-vector- Core Search Pipeline Embedding PAG, Maintain a vector index under insertions and
search Vector ICML 2026 queries up to _K_ = 1 _,_ 000, using a single CPU

Retrieval-Augmented
Generation

incremental-vector- Core Search Pipeline Embedding PAG, Maintain a vector index under insertions and
search Vector ICML 2026 queries up to _K_ = 1 _,_ 000, using a single CPU

(Lu et al., 2026) query thread and at most 10% of exact-scan

time.
join-aware-table- Core Search Pipeline Structured JAR, Select five tables and up to six joins from
retrieval Data ACL 2024 tables within 20 seconds per request using a

Core Search Pipeline Embedding
Vector

PAG,
ICML 2026

(Lu et al., 2026)

join-aware-table- Core Search Pipeline Structured JAR, Select five tables and up to six joins from 1,056
retrieval Data ACL 2024 tables within 20 seconds per request using a

(Chen et al., 2024b) CPU-only 8 GiB index.

large-scale-formula- Core Search Pipeline Structured MaRF, Search mathematical formulas using two CPU
retrieval Data ACL 2026 threads, with a 34 MiB budget for code and

Core Search Pipeline Structured
Data

large-scale-formula- Core Search Pipeline Structured MaRF, Search mathematical formulas using two CPU
retrieval Data ACL 2026 threads, with a 34 MiB budget for code and

(Wang et al., 2026a) index and a 50 ms per-query deadline.

long-document- Core Search Pipeline Long Experience Rerank 100 fixed candidates per question with
reranking Document an unchanged local BGE model, without a

Core Search Pipeline Structured
Data

JAR,
ACL 2024

(Chen et al., 2024b)

MaRF,
ACL 2026

(Wang et al., 2026a)

Core Search Pipeline Long
Document

Experience Rerank 100 fixed candidates per question with
an unchanged local BGE model, without a
GPU, within 3,600 seconds per 100-query batch.

_Continued_ _on_ _next_ _page_

20

Table 4                    - Continued from previous page

**Task ID** **Category** **Data Type** **Source** **Task Summary**

long-pdf-evidence Retrieval-Augmented Long Experience Retrieve up to five original supporting sentences
Generation Document from a 2,043-page novel within 30 seconds per

query, with evidence jointly supporting the
requested interpretation.
long-pdf-evidence- Retrieval-Augmented Long Experience Retrieve up to five jointly sufficient supporting
vectorless Generation Document sentences from a 2,043-page novel without

long-pdf-evidence Retrieval-Augmented
Generation

Long
Document

long-pdf-evidence- Retrieval-Augmented Long Experience Retrieve up to five jointly sufficient supporting
vectorless Generation Document sentences from a 2,043-page novel without

embeddings, using a CPU-only index and a
900-second per-query budget.
memory- Core Search Pipeline Embedding Experience Search 1.5 million vectors using one query CPU
constrained-dense- Vector under 512 MiB RAM and a 64 MiB
retrieval index-workspace limit, including runtime

Retrieval-Augmented
Generation

Long
Document

memory- Core Search Pipeline Embedding Experience Search 1.5 million vectors using one query CPU
constrained-dense- Vector under 512 MiB RAM and a 64 MiB
retrieval index-workspace limit, including runtime

caches.
narrative-clue- Core Search Pipeline Text TREC ToT, Identify a remembered work from scattered and
search 2023 uncertain clues using eight CPUs, with 2,700

Core Search Pipeline Embedding
Vector

Core Search Pipeline Text TREC ToT,

2023

(Arguello et al.,

Identify a remembered work from scattered and
uncertain clues using eight CPUs, with 2,700
seconds for batches of up to 225 descriptions.

2023)

negative- Core Search Pipeline Text NegConstraint, Retrieve a passage satisfying positive
constraint-retrieval ACL 2025 requirements and explicit exclusions within

(Xu et al., 2025) eight seconds on four CPUs, including

permitted API calls.
paper-metadata- Core Search Pipeline Structured Experience Find the matching paper among 70,000
retrieval Data within 30 seconds on 16 CPUs, without

negativeconstraint-retrieval

Core Search Pipeline Text NegConstraint,

ACL 2025

(Xu et al., 2025)

paper-metadata- Core Search Pipeline Structured Experience Find the matching paper among 70,000 records
retrieval Data within 30 seconds on 16 CPUs, without model

training or external search.
reasoning-query- Core Search Pipeline Text Bright, Retrieve three relevant biology documents
rewriting ICLR 2025 across terminology and reasoning gaps, with 16

Core Search Pipeline Structured
Data

reasoning-query- Core Search Pipeline Text Bright, Retrieve three relevant biology documents
rewriting ICLR 2025 across terminology and reasoning gaps, with 16

(Su et al., 2025) CPUs, no GPU, and a 900-second budget for

ten queries.
rust-bm25-search Core Search Pipeline Text Experience Implement a Rust BM25 search engine over 8.84
million passages using four CPUs, 16 GiB RAM,
and 64 GiB storage, without an existing engine.
scientific-paper-qa Retrieval-Augmented Long Experience Answer questions over 300 research-paper PDFs
Generation Document by retrieving the correct supporting paper and

Core Search Pipeline Text Bright,
ICLR 2025

(Su et al., 2025)

scientific-paper-qa Retrieval-Augmented Long Experience Answer questions over 300 research-paper PDFs
Generation Document by retrieving the correct supporting paper and

generating a grounded answer, using 16 CPUs
and 16 GiB RAM.
sparse-retrieval- Core Search Pipeline Text Experience Accelerate sparse retrieval over one million
pruning documents using single-threaded Python on one

Long
Document

sparse-retrieval- Core Search Pipeline Text Experience Accelerate sparse retrieval over one million
pruning documents using single-threaded Python on one

CPU, while preserving nDCG@10 _≥_ 0 _._ 89 and
Recall@100 _≥_ 0 _._ 99.
visual-document- Retrieval-Augmented Long DocLens, Answer questions over long PDFs, charts, and
qa Generation Document ACL 2026 tables without a GPU, using permitted APIs to

Retrieval-Augmented
Generation

Long
Document

DocLens,
ACL 2026

(Zhu et al., 2026)

Answer questions over long PDFs, charts, and
tables without a GPU, using permitted APIs to
reason across pages and identify unanswerable
queries.

**GPU (23 tasks)**

budgeted- Core Search Pipeline Text PRP-Graph, Rerank 100 fixed BM25 candidates with a
candidate- ACL 2024 frozen local model, limiting each query to 2,048
reranking (Luo et al., 2024) weighted tokens on a single GPU.

chunqiu-temporal- Core Search Pipeline Text ChunQiuTR, Retrieve Classical Chinese annal records on a
retrieval ACL 2026 single GPU and process the full 775-query

budgetedcandidatereranking

Core Search Pipeline Text PRP-Graph,

ACL 2024

(Luo et al., 2024)

chunqiu-temporal- Core Search Pipeline Text ChunQiuTR, Retrieve Classical Chinese annal records on a
retrieval ACL 2026 single GPU and process the full 775-query

(Wang et al., 2026b) batch within 120 seconds.

code-embedding- Model Training Code Experience Fine-tune the supplied BGE embedding
finetuning offline within six hours on one GPU, preserving

Core Search Pipeline Text ChunQiuTR,

ACL 2026

(Wang et al., 2026b)

code-embedding- Model Training Code Experience Fine-tune the supplied BGE embedding model
finetuning offline within six hours on one GPU, preserving

its architecture and parameter count while
improving code retrieval.
code-reranker- Model Training Code Experience Fine-tune a fixed BGE reranker offline within
finetuning six hours on one GPU, updating its weights
