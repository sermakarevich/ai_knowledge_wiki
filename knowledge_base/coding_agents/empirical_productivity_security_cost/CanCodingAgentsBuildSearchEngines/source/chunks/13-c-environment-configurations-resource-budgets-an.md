# **C Environment Configurations, Resource Budgets, and Scoring Specifications**

### **C Environment Configurations, Resource Budgets, and Scoring Specifications**

Table 6 details the execution environment, hardware quotas, development time budgets, and held-out scoring
formulas ( _gi_ _∈_ [0 _,_ 1]) for all 47 tasks in Search-Engine Bench. Here _Net_ indicates whether the container
runs fully offline (Off) or permits designated model calls through the isolated gateway (API), _Dev_ gives
the Stage 1 wall-clock budget, and _CPU_, _RAM_, and _Disk_ report the logical CPU cores, host memory limit,
and storage quota enforced on the task containers. Across task formulas, _b_, _B_, _A_ 0, _C_ base, Acc@1base, and
subscripted ref terms ( _M_ ref _, T_ ref _, D_ ref) denote task reference baselines or paired reference systems, while _U_ in
normalized-gain formulas clip(( _Q −_ _B_ ) _/_ ( _U_ _−_ _B_ ) _,_ 0 _,_ 1) denotes the task’s full-credit anchor (such as a reference

25

target or frozen-pool ceiling). For piecewise linear milestone mappings with reference score _b_ and milestone
reward _a ∈{_ 0 _._ 15 _,_ 0 _._ 20 _}_, we write _ϕa,b_ ( _Q_ ) for _aQ/b_ when _Q ≤_ _b_ and _a_ + (1 _−_ _a_ )( _Q −_ _b_ ) _/_ (1 _−_ _b_ ) when _Q > b_,
clipped to [0 _,_ 1].

**Table 6** Hardware quotas, network settings, development budgets, and held-out scoring specifications for all 47 tasks in
Search-Engine Bench.

**Task ID** **Net** **Dev** **CPU** **RAM** **Disk** **Runtime Limits & Held-out Metric (** _gi_ **)**

**CPU (24 tasks)**

agentic-search API 2 h 32 16 GiB 200 GiB Build _≤_ 600 s, _≤_ 20 search actions/query; mean
Gold Recall@5 over 20 queries.

agentic-search-vectorless API 2 h 32 16 GiB 200 GiB Build _≤_ 600 s, _≤_ 20 actions/query (no
embeddings/BM25); mean Gold Recall@5 over
20 queries.

biomedical-graph-retrieval API 2 h 16 32 GiB 100 GiB Build _≤_ 1 _,_ 800 s, query _≤_ 30 s; mean exact-set
accuracy over 20 graph queries.

budgeted-bimetric- Off 2 h 16 32 GiB 64 GiB Build _≤_ 3 _,_ 600 s, median query _≤_ 2 s, _≤_ 20 exact
retrieval distances/query; clip(( _Q −_ _B_ ) _/_ ( _U_ _−_ _B_ ) _,_ 0 _,_ 1) on

budgeted-bimetric- Off 2 h 16 32 GiB 64 GiB Build _≤_ 3 _,_ 600 s, median query _≤_ 2 s, _≤_ 20 exact
retrieval distances/query; clip(( _Q −_ _B_ ) _/_ ( _U_ _−_ _B_ ) _,_ 0 _,_ 1) on

nDCG@10 ( _B_ =0 _._ 8863 _, U_ =0 _._ 9118).

code-context-retrieval API 2 h 16 32 GiB 100 GiB Build _≤_ 3 _,_ 600 s, query _≤_ 180 s ( _≤_ 5 regions,
_≤_ 500 lines); mean physical-line F1 over 20
issues.

evolving-personal-memory API 2 h 8 32 GiB 100 GiB Build/search _≤_ 1 _,_ 800 s, answer _≤_ 600 s ( _≤_ 350
records); _ϕ_ 0 _._ 20 _,_ 0 _._ 3712( _Q_ ) on LLM-judged
forgetting-aware accuracy (FAMA).

filtered-ann-retrieval Off 2 h 8 16 GiB 64 GiB Build _≤_ 600 s, median query _≤_ 15 ms across
pre-/post-relocation runs; mean exact filtered
Top-10 hit rate over 30 queries.

financial-report-qa API 2 h 8 32 GiB 100 GiB Build _≤_ 1 _,_ 800 s, batch _≤_ 3 _,_ 600 s ( _≤_ 5 spans of
_≤_ 512 chars); _ϕ_ 0 _._ 20 _,_ 0 _._ 6832( _Q_ ) on mean Evidence
Recall@5 over 4,236 queries.

icsi-meeting-memory API 2 h 8 8 GiB 8 GiB Memory _≤_ 183 _,_ 981 B, build _≤_ 300 s, search
_≤_ 150 s, answer _≤_ 1 _,_ 800 s; _ϕ_ 0 _._ 20 _,_ 0 _._ 0629( _Q_ ) on
LLM-judged joint evidence-and-answer accuracy.

incremental-vector-search Off 2 h 16 32 GiB 32 GiB 1 query CPU, stage time _≤_ 10% of exact scan;
mean clip(1 _−_ log(1+ _C_ ) _/_ log(1+ _C_ base) _,_ 0 _,_ 1) on
missed neighbors _C_ .

join-aware-table-retrieval API 2 h 16 32 GiB 100 GiB Build _≤_ 1 _,_ 200 s, index _≤_ 8 GiB, query _≤_ 20 s;
mean complete table-and-join plan coverage at 5
tables and _≤_ 6 joins.

large-scale-formula- API 2 h 2 4 GiB 64 GiB Artifact _≤_ 34 MiB (serving FS _≤_ 40 MiB), build
retrieval _≤_ 3 _,_ 600 s, offline query _≤_ 50 ms; mean nDCG _[′]_

API 2 h 2 4 GiB 64 GiB Artifact _≤_ 34 MiB (serving FS _≤_ 40 MiB), build
_≤_ 3 _,_ 600 s, offline query _≤_ 50 ms; mean nDCG _[′]_

over 76 queries.

long-document-reranking Off 2 h 16 16 GiB 100 GiB Build _≤_ 1 _,_ 800 s, 100-query batch _≤_ 3 _,_ 600 s
(frozen local BGE); mean Accuracy@5 over 100

queries.

long-pdf-evidence API 2 h 16 16 GiB 100 GiB Build _≤_ 2 _,_ 400 s, query _≤_ 30 s ( _≤_ 5 sentences);
mean LLM-judged sentence-evidence accuracy
over 12 queries.

long-pdf-evidence- API 2 h 16 16 GiB 100 GiB Build _≤_ 2 _,_ 400 s, query _≤_ 900 s (shared _≤_ 1 _,_ 800 s,
vectorless no embeddings); mean LLM-judged

sentence-evidence accuracy over 12 queries.

_Continued_ _on_ _next_ _page_

26

Table 6                  - Continued from previous page

**Task ID** **Net** **Dev** **CPU** **RAM** **Disk** **Runtime Limits & Held-out Metric (** _gi_ **)**

memory-constrained- Off 2 h 16 512 MiB 100 GiB 1 query CPU, index tmpfs _≤_ 64 MiB, build
dense-retrieval _≤_ 150 s, query _≤_ 0 _._ 5 s; gated by Acc@3 _≥_ 0 _._ 95,

then Acc@3 _·_ min(1 _,_ 0 _._ 030 _/L_ 95) for P95 latency
_L_ 95 (s).
narrative-clue-search API 2 h 8 32 GiB 100 GiB Build _≤_ 3 _,_ 600 s, 225-query batch _≤_ 2 _,_ 700 s;
_ϕ_ 0 _._ 20 _,_ 0 _._ 4018( _Q_ ) on mean nDCG@10 over 445
queries.

negative-constraint- API 2 h 4 32 GiB 100 GiB Build _≤_ 1 _,_ 800 s, query _≤_ 8 s; mean Accuracy@1
retrieval over 10 queries with positive and negative

memory-constraineddense-retrieval

negative-constraint- API 2 h 4 32 GiB 100 GiB Build _≤_ 1 _,_ 800 s, query _≤_ 8 s; mean Accuracy@1
retrieval over 10 queries with positive and negative

constraints.

paper-metadata-retrieval API 2 h 16 32 GiB 100 GiB Build _≤_ 1 _,_ 800 s, query _≤_ 30 s; mean Accuracy@1
over 8 metadata-constrained queries.

reasoning-query-rewriting API 2 h 16 32 GiB 100 GiB Build _≤_ 1 _,_ 800 s, 10-query batch _≤_ 900 s; mean
Accuracy@3 over 10 reasoning-intensive biology
queries.

rust-bm25-search Off 3 h 4 16 GiB 64 GiB Compile _≤_ 600 s, build _≤_ 7 _,_ 200 s, index
_≤_ 16 GiB; gated by MRR@10 _≥_ _M_ ref, then
_U/_ (1+ _U_ ) with _U_ = ( _MM_ ref _TT_ ref _DD_ ref [)][1] _[/]_ [3][.]

scientific-paper-qa API 2 h 16 16 GiB 100 GiB Build _≤_ 3 _,_ 600 s, query _≤_ 900 s; mean of
I[doc match] _×_ LLM-judged answer accuracy
over 10 queries.

sparse-retrieval-pruning Off 2 h 1 32 GiB 80 GiB Single-threaded Python, build _≤_ 3 _,_ 600 s, search
_≤_ 900 s; gated by nDCG@10 _≥_ 0 _._ 89 and
R@100 _≥_ 0 _._ 99, then clip(( _s −_ 4) _/_ 12 _,_ 0 _,_ 1) on
speedup _s_ .

visual-document-qa API 2 h 8 32 GiB 100 GiB Build _≤_ 14 _,_ 400 s, 1,250-query batch _≤_ 10 _,_ 800 s;
_ϕ_ 0 _._ 20 _,_ 0 _._ 4351( _Q_ ) on source-macro LLM-judged
answer accuracy.

**Single-GPU (23 tasks)**

_T_ ref

_D_ ref

ref

_D_ [)][1] _[/]_ [3][.]

_T_

budgeted-candidate- Off 2 h 16 32 GiB 40 GiB VRAM _≤_ 24 GiB, _≤_ 2 _,_ 048 weighted
reranking tokens/query, median _≤_ 90 s;

clip(( _Q −_ _B_ ) _/_ ( _U_ _−_ _B_ ) _,_ 0 _,_ 1) on nDCG@10
( _B_ =0 _._ 4954 _, U_ =0 _._ 8707).

chunqiu-temporal- API 6 h 16 32 GiB 100 GiB Build _≤_ 1 _,_ 200 s, 775-query batch _≤_ 120 s;
retrieval binary nDCG@10 over 775 queries.

budgeted-candidatereranking

chunqiu-temporal- API 6 h 16 32 GiB 100 GiB Build _≤_ 1 _,_ 200 s, 775-query batch _≤_ 120 s; mean
retrieval binary nDCG@10 over 775 queries.

code-embedding- Off 6 h 8 32 GiB 100 GiB Fixed BGE architecture/shapes;
finetuning _[†]_ max(0 _,_ Acc@1 _−_ Acc@1base) over 200 queries
under exact search.

code-reranker-finetuning Off 6 h 8 32 GiB 100 GiB Fixed BGE reranker architecture/tokenizer;
clip((Acc@5 _−_ _B_ ) _/_ ( _U_ _−_ _B_ ) _,_ 0 _,_ 1) over frozen
RRF candidate pool.

composed-image-search API 2 h 8 32 GiB 100 GiB Build _≤_ 3 _,_ 600 s, batch _≤_ 14 _,_ 400 s, _≤_ 100 extra
image checks/query; _ϕ_ 0 _._ 20 _,_ 0 _._ 2681( _Q_ ) on CIRCO
AP / CIRR Recall mean.

constrained-molecular- Off 6 h 16 32 GiB 64 GiB Prep _≤_ 3 _,_ 600 s, median query _≤_ 2 s (max 3 s);
search target-macro feasible Recall@10,000 over 12.4M

constrained-molecular- Off 6 h 16 32 GiB 64 GiB Prep _≤_ 3 _,_ 600 s, median query _≤_ 2 s (max 3 s);
search target-macro feasible Recall@10,000 over 12.4M

library.

decision-model-training Off 6 h 16 32 GiB 100 GiB Init _≤_ 120 s, 4,200-request batch _≤_ 240 s; mean
exact decision accuracy across 7 held-out
datasets.

_Continued_ _on_ _next_ _page_

_†_ Denominator rescaling is omitted because Acc@1base = 0 _._ 005, yielding negligible difference ( _≤_ 0 _._ 005) from normalized gain.

27

Table 6                  - Continued from previous page

**Task ID** **Net** **Dev** **CPU** **RAM** **Disk** **Runtime Limits & Held-out Metric (** _gi_ **)**

document-page-search API 2 h 8 32 GiB 100 GiB Build _≤_ 10 _,_ 800 s, 7,250-query batch _≤_ 2 _,_ 700 s;
_ϕ_ 0 _._ 20 _,_ 0 _._ 5363( _Q_ ) on 8-domain macro nDCG@10.
instruction-following- Off 2 h 16 32 GiB 32 GiB Payload _≤_ 512 KiB, 1 E5 forward, median
embedding _≤_ 1 s; gated by 6 nDCG@10 checks ( _≥_ 90%

instruction-following- Off 2 h 16 32 GiB 32 GiB Payload _≤_ 512 KiB, 1 E5 forward, median query
embedding _≤_ 1 s; gated by 6 nDCG@10 checks ( _≥_ 90% ref),

then clip( _H/_ 0 _._ 1065 _,_ 0 _,_ 1) on harmonic p-MRR.

khmer-embedding- Off 6 h 8 32 GiB 100 GiB Fixed multilingual-E5 architecture, build _≤_ 12 h,
training query batch _≤_ 30 min; _ϕ_ 0 _._ 15 _,_ 0 _._ 5950( _Q_ ) on

khmer-embedding- Off 6 h 8 32 GiB 100 GiB Fixed multilingual-E5 architecture, build _≤_ 12 h,
training query batch _≤_ 30 min; _ϕ_ 0 _._ 15 _,_ 0 _._ 5950( _Q_ ) on

Recall@100 over 1,000 queries.

layout-page-search Off 6 h 8 32 GiB 100 GiB Build _≤_ 3 _,_ 600 s, batch _≤_ 2 _,_ 700 s, fine-score _≤_ 40
pages/query; _ϕ_ 0 _._ 20 _,_ 0 _._ 5734( _Q_ ) on mean page-set
F1 over 515 queries.

legal-stance-retrieval API 6 h 16 32 GiB 100 GiB Build _≤_ 3 _,_ 600 s, 311-query batch _≤_ 20 s;
clip(( _Q −_ _B_ ) _/_ (1 _−_ _B_ ) _,_ 0 _,_ 1) on stance nDCG@10
( _B_ =0 _._ 5610).

lightweight-query-retrieval Off 6 h 16 32 GiB 100 GiB Build _≤_ 1 _,_ 200 s, load _≤_ 120 s; gated by macro
nDCG@10 _≥_ 0 _._ 45, then clip((0 _._ 8 _−_ _T_ ) _/_ 0 _._ 8 _,_ 0 _,_ 1)
on 1,271-query median batch time _T_ .

methodology-inspiration- API 6 h 16 32 GiB 100 GiB Build _≤_ 1 _,_ 200 s, 122-query batch _≤_ 12 s;
retrieval clip(( _Q −_ _B_ ) _/_ ( _U_ _−_ _B_ ) _,_ 0 _,_ 1) on Recall@3

methodology-inspiration- API 6 h 16 32 GiB 100 GiB Build _≤_ 1 _,_ 200 s, 122-query batch _≤_ 12 s;
retrieval clip(( _Q −_ _B_ ) _/_ ( _U_ _−_ _B_ ) _,_ 0 _,_ 1) on Recall@3

( _B_ =0 _._ 3101 _, U_ =0 _._ 9902).

multilingual-vector- Off 6 h 16 16 GiB 100 GiB Prep _≤_ 1 _,_ 800 s, median query _≤_ 0 _._ 5 s,
postprocessing 1 _,_ 024-d transform; clip(( _Q −_ _B_ ) _/_ (1 _−_ _B_ )

multilingual-vector- Off 6 h 16 16 GiB 100 GiB Prep _≤_ 1 _,_ 800 s, median query _≤_ 0 _._ 5 s, frozen
postprocessing 1 _,_ 024-d transform; clip(( _Q −_ _B_ ) _/_ (1 _−_ _B_ ) _,_ 0 _,_ 1) on

macro nDCG@20 ( _B_ =0 _._ 9127).

protein-text-bidirectional- Off 1 h 16 16 GiB 100 GiB Payload _≤_ 256 KiB, 64-d vectors, prep
retrieval _≤_ 900 s/group, P95 query _≤_ 1 s; dataset-macro

protein-text-bidirectional- Off 1 h 16 16 GiB 100 GiB Payload _≤_ 256 KiB, 64-d vectors, prep
retrieval _≤_ 900 s/group, P95 query _≤_ 1 s; dataset-macro

mutual Top-1 accuracy.

quantity-aware-retrieval API 6 h 16 32 GiB 100 GiB Build _≤_ 1 _,_ 200 s, query _≤_ 5 s;
clip(( _Q −_ _B_ ) _/_ (1 _−_ _B_ ) _,_ 0 _,_ 1) on binary nDCG@10
( _B_ =0 _._ 1847).

query-encoder-alignment API 6 h 8 32 GiB 100 GiB Offline final run _≤_ 60% of measured 4B runtime;
clip((Acc@1 _−_ _A_ 0) _/_ (1 _−_ _A_ 0) _,_ 0 _,_ 1) over 0.6B
ridge baseline _A_ 0.
same-place-image-search Off 2 h 8 32 GiB 100 GiB Build _≤_ 3 _,_ 600 s, batch _≤_ 2 _,_ 700 s, geometric check
_≤_ 20 candidates/query; _ϕ_ 0 _._ 15 _,_ 0 _._ 5364( _Q_ ) on
Oxford/Paris Hard nDCG@5.

sketch-text-search Off 6 h 8 32 GiB 100 GiB Build _≤_ 3 _,_ 600 s, fusion adapt _≤_ 30 min, batch
_≤_ 1 _,_ 800 s; _ϕ_ 0 _._ 15 _,_ 0 _._ 3231( _Q_ ) on level-macro
0 _._ 5 R@3 + 0 _._ 5 MRR@3.
