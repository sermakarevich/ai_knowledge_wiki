> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Evidence Spread as a Difficulty Axis for Multi-Evidence Retrieval

**In one sentence:** Multi-evidence retrieval degrades systematically as the gold passages required by a query spread farther apart in embedding space, because a single query vector must cover all of them within a limited top-_K_ budget while distractors can outrank the least accessible gold passage — a dispersion quantified as *evidence spread*, the minimum angular radius of a spherical cap enclosing the gold-passage embeddings for a given encoder.

## Key points

- Multi-hop RAG is a set-coverage problem, not single-document relevance: a query may require several complementary passages, and success can be limited by the least accessible gold passage rather than by average query–passage relevance.
- A dense dual encoder maps the query and each passage to a single vector and ranks by inner product, so one query direction must place every required passage above competing distractors within the fixed top-_K_ budget.
- Evidence spread is defined per encoder as the minimum angular radius of a spherical cap containing all gold-passage embeddings; within an embedding space it is "the smallest coverage radius achievable by any single vector."
- Spread alone does not guarantee failure — the covering region may contain few competitors — but as the distractor pool grows, more distractors can outrank the least similar gold passage and consume the top-_K_ budget.
- Across existing multi-hop benchmarks and dense retrievers, Recall@_K_ generally declines as spread increases, including at fixed evidence count, yet those benchmarks sparsely cover the high-spread regime and represent spread levels unevenly.
- SpreadRAG is a Wikipedia-based controlled stress test with 31,089 audited queries over a 369,281-passage corpus, where each query requires _m_ ∈ {2, …, 7} passages from distinct articles and spread varies widely within every evidence count.
- According to the contributions stated in this chunk, dense single-vector retrievers are more sensitive to spread than sparse retrievers and become vulnerable as distractors grow; fine-tuning gives modest gains, reranking has limited or mixed effects, and query decomposition substantially improves high-spread robustness.

---

## Abstract

> "Multi-hop retrieval-augmented generation requires retrieving complementary passages within a limited top-_K_ budget. A single-vector dense retriever ranks all passages from one query direction, even when the required evidence lies far apart in embedding space. We quantify this dispersion using _evidence spread_, the minimum angular radius of a spherical cap enclosing the gold-passage embeddings for a given encoder."

The abstract reports that, across existing multi-hop benchmarks and dense retrievers, Recall@_K_ generally declines as spread increases, but existing benchmarks "sparsely cover high-spread cases and unevenly represent spread levels."

SpreadRAG therefore introduces a Wikipedia-based stress test with **31,089 audited queries** and "broad spread variation within each evidence count." Across retrievers, corpus scales, and retrieval interventions, performance is reported to degrade systematically along the spread axis, "with dense single-vector retrievers particularly affected at high spread."

Source dataset link given in the chunk: https://huggingface.co/datasets/Sahngmin/SpreadRAG

Authors and affiliations as printed: **Sahngmin Yoo** (Amazon Web Services; work done prior to joining Amazon) and **Sehyun Kwon** (Hanyang University ERICA; corresponding author).

## Introduction: why one query vector struggles

### From single-document retrieval to multi-evidence retrieval

Retrieval-augmented generation (RAG) enables language models to answer knowledge-intensive queries using evidence retrieved from an external corpus (Lewis et al. 2020). A common first-stage retriever is a dense dual encoder, which maps a query and each passage to a single vector and ranks passages by inner product (Karpukhin et al. 2020). This interface is scalable and compatible with approximate nearest-neighbor search.

The chunk argues that many compositional queries instead require multiple complementary passages rather than one individually relevant document:

> "Retrieval must therefore cover the required passages within a limited top-_K_ budget, since missing a passage can leave the generator with incomplete evidence. Unlike single-document retrieval, success depends on covering several distinct facts simultaneously and may be determined by the least accessible gold passage rather than average query–passage relevance."

The authors refer to "this set-coverage problem within multi-hop RAG" as _multi-evidence retrieval_, which motivates analysing "the geometry of the gold evidence set as a whole."

### The geometric challenge, in one example

A single query vector induces one ranking over the corpus, although the required passages may represent distinct semantic facets and lie far apart in embedding space. The defining example given verbatim is:

> "Which city hosted the 2012 Summer Olympics and is home to both the British Museum and the BBC?"

Answering it may require evidence about a sporting event, a museum, and a media organization. Those passages are jointly relevant to the same query but "need not form a compact neighborhood."

### Figure 1: compact versus dispersed gold sets

![Figure 1, component 1](images/source-p1-1.png)

![Figure 1, component 2](images/source-p1-2.png)

![Figure 1, component 3](images/source-p1-3.png)

Figure 1 caption, verbatim in substance: "**Evidence spread and top-5 retrieval from a single query vector.** The dashed boundary shows the minimum radius covering all gold passages, while the solid boundary encloses the top-5 results. With low spread (left), the gold passages are compact and fully retrieved. With high spread (right), the required coverage is wider, allowing distractors to occupy the top-5 before all gold passages are reached."

### Evidence spread as a diagnostic

Evidence spread is the minimum angular radius of a spherical cap containing all gold-passage embeddings for a given encoder. Although spread is model-dependent, it has a clear operational meaning: it is the smallest coverage radius achievable by any single vector. Compact gold passages can be covered by one local neighborhood, whereas dispersed passages require a wider coverage region.

Two qualifications frame the whole argument:

- **Large spread is not sufficient for retrieval failure**, since the region may contain few competing passages.
- As the distractor pool grows, however, more distractors can outrank the least similar gold passage and consume the fixed top-_K_ budget.

### Model-side fixes versus changing the retrieval interface

The chunk separates two classes of remedy:

- **Model-side / first-stage-preserving:** fine-tuning may move the query vector or reshape the embedding space; reranking can reorder candidates retrieved by the first stage. Both "nevertheless retain the requirement that one initial vector cover all query facets."
- **Interface-changing:** multi-query methods instead distribute the coverage burden across several targeted searches.

Three questions are posed: whether retrieval performance declines with evidence spread, whether distractor growth amplifies this decline, and which interventions are most effective for high-spread queries.

### Why existing benchmarks are not enough

Existing multi-hop benchmarks provide natural questions and annotated evidence, and the authors observe a consistent negative relationship between spread and Recall@_K_ within these datasets, including at fixed evidence count. But they were not designed to examine this geometric factor in isolation: high-spread examples are sparse, spread levels are unevenly represented, and evidence count varies alongside spread. They therefore provide observational evidence but "limited resolution in the high-spread regime."

### SpreadRAG by the numbers

| Property | Value in this chunk |
|---|---|
| Audited queries | 31,089 |
| Corpus | 369,281 passages (Wikipedia-based) |
| Passages required per query | _m_ ∈ {2, …, 7}, from distinct articles |
| Spread coverage | Wide spread variation within every evidence count |
| Evidence-set selection | Selected using embedding geometry rather than retrieval outcomes |
| Label audit | Two-sided audit removes queries with plausible unlabeled positives or invalid gold passages |
| Purpose of construction | Enables matched-_m_ comparisons across spread levels |
| Generalisation check | Pattern tested with encoders unused in benchmark construction |

### Stated contributions

1. Introduce _evidence spread_ as a geometric diagnostic of the minimum angular radius needed to cover a query's gold passages in a given embedding space; connect spread to distractor competition under top-_K_ retrieval and show Recall@_K_ declines with spread across existing multi-hop benchmarks, even at fixed evidence count.
2. Introduce SpreadRAG, a controlled stress test with dense coverage of the high-spread regime and wide spread variation within each evidence count.
3. Show that dense single-vector retrievers are more sensitive to spread than sparse retrievers and become vulnerable as the distractor population grows; fine-tuning provides modest gains and reranking has limited or mixed effects, whereas query decomposition substantially improves high-spread robustness; missing source passages account for most omitted answer claims.

No numeric effect sizes for fine-tuning, reranking, or query decomposition are given in this chunk; those claims are stated qualitatively in the contributions.

## Related Work

### Single-vector retrieval and representation bottlenecks

Dense retrievers map each query and passage to a fixed-dimensional vector, supporting efficient retrieval across large corpora, tasks, and domains, but "one query vector must induce a ranking that places every required passage above competing distractors." Recent theoretical work studies which relevance patterns and top-_K_ document sets embedding-based retrieval can realize at a given dimension (Weller et al. 2026). Late-interaction models such as ColBERT reduce this compression by retaining token-level representations, while recent work accelerates multi-vector search by reducing it to single-vector search. Rather than characterising worst-case capacity or proposing a richer architecture, this paper studies "the instance-level geometry of a query's gold-passage set and how it relates to retrieval performance."

### Retrieval interfaces for multi-hop reasoning

Multi-hop retrieval systems gather complementary evidence through iterative retrieval, generated document identifiers, and query decomposition. These methods replace a single global search with multiple targeted or evidence-conditioned searches, allowing different representations to capture different facets of the information need. Added flexibility typically requires more retrieval, generation, or reasoning steps, and its benefit may depend on how dispersed the required evidence is. Prior work primarily evaluates aggregate multi-hop performance; instead, _evidence spread_ is used here "to identify when the single-vector interface is most vulnerable and when multi-query retrieval provides the largest gains."

### Benchmarks for multi-evidence retrieval

| Benchmarks named in this chunk | Role as described |
|---|---|
| HotpotQA, WikiHop, 2WikiMultiHopQA, MuSiQue, HoVer | Representative multi-hop QA and verification benchmarks |
| QASC, StrategyQA | Require combining multiple facts |
| FRAMES, GRADE, MultiHop-RAG, FanOutQA | Extend multi-document evaluation to RAG and language-model settings |

These benchmarks provide broad, naturalistic evaluation, but they were not constructed to control the geometry of the gold evidence. Their high-spread regions are therefore sparsely and unevenly populated, and spread coverage varies with evidence-set size. SpreadRAG complements them with a controlled stress test providing wide spread variation within each evidence count and dense coverage of the high-spread regime, enabling comparisons at matched evidence counts.

## Problem Formulation

### Single-vector multi-evidence retrieval

Let _D_ = {_d_1, …, _d_n_} be a passage corpus and _E_q_ ⊆ _D_ the set of gold passages for query _q_, with _m_ = |_E_q_|.

A dense dual encoder maps _q_ and each passage _d_j_ to unit-normalized embeddings **u**_q_, **v**_j_ ∈ ℝ^p. Passages are ranked by

_s_(_q_, _d_j_) = **u**_q_^⊤ **v**_j_,

equivalently by increasing angular distance. Let _R_K_(_q_) be the set of the _K_ highest-scoring passages. Retrieval performance is measured by

Recall@_K_(_q_) = |_R_K_(_q_) ∩ _E_q_| / |_E_q_| (1)

### Evidence spread

Let **v**_1, …, **v**_m_ be the normalized embeddings of the gold passages, and let [_m_] = {1, …, _m_}. Evidence spread is defined as the minimum angular radius of a spherical cap containing the complete gold set:

_ρ_(_E_q_) = min_{‖**u**‖₂=1} max_{i∈[_m_]} arccos(**u**^⊤ **v**_i_)  
= arccos( max_{‖**u**‖₂=1} min_{i∈[_m_]} **u**^⊤ **v**_i_ ) (2)

The chunk also contains a chart fragment with a 0–2000 axis naming SpreadRAG (ours), the high-spread regime, 2Wiki, FanOutQA, HotpotQA, MuSiQue, and MultiHopRAG; no per-benchmark counts are legible in the chunk text, so no values are transcribed from it.

**Covers:** Title, abstract, introduction, related work, and the start of problem formulation (single-vector multi-evidence retrieval and the definition of evidence spread, equations 1–2) of "SpreadRAG: Evidence Spread as a Difficulty Axis for Multi-Evidence Retrieval."
