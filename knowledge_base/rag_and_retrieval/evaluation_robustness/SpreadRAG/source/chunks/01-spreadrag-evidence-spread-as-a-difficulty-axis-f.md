# **SpreadRAG: Evidence Spread as a Difficulty Axis for Multi-Evidence Retrieval**

## **SpreadRAG: Evidence Spread as a Difficulty Axis for Multi-Evidence Retrieval**

**Sahngmin Yoo** [1][∗] **, Sehyun Kwon** [2][†]

1Amazon Web Services

2Hanyang University ERICA

sahngmin@amazon.com, sehyunk@hanyang.ac.kr

**Abstract**

Multi-hop retrieval-augmented generation requires retrieving
complementary passages within a limited top- _K_ budget. A

single-vector dense retriever ranks all passages from one query

direction, even when the required evidence lies far apart in
embedding space. We quantify this dispersion using _evidence_
_spread_, the minimum angular radius of a spherical cap en
closing the gold-passage embeddings for a given encoder.

Across existing multi-hop benchmarks and dense retrievers, Recall@ _K_ generally declines as spread increases. How
ever, existing benchmarks sparsely cover high-spread cases

and unevenly represent spread levels. We therefore introduce

SpreadRAG, a Wikipedia-based stress test with 31,089 au
dited queries and broad spread variation within each evidence

count. Experiments across retrievers, corpus scales, and re
trieval interventions show that performance degrades system
atically along this axis, with dense single-vector retrievers

particularly affected at high spread. These findings suggest

that evidence spread captures a previously underexamined

difficulty axis for dense multi-hop retrieval.

**Dataset** 

https://huggingface.co/datasets/Sahngmin/SpreadRAG

**Introduction**

Retrieval-augmented generation (RAG) enables language

models to answer knowledge-intensive queries using evi
dence retrieved from an external corpus (Lewis et al. 2020).

A common first-stage retriever is a dense dual encoder, which

maps a query and each passage to a single vector and ranks

passages by inner product (Karpukhin et al. 2020). This in
terface is scalable and compatible with approximate nearest
neighbor search. However, many compositional queries re
quire multiple complementary passages rather than one in
dividually relevant document. Retrieval must therefore cover
the required passages within a limited top- _K_ budget, since

missing a passage can leave the generator with incomplete

evidence. Unlike single-document retrieval, success depends

on covering several distinct facts simultaneously and may

∗Work done prior to joining Amazon.
†Corresponding author.
Copyright © 2027, Association for the Advancement of Artificial

Intelligence (www.aaai.org). All rights reserved.

![](../images/source-p1-1.png)

![](../images/source-p1-2.png)

![](../images/source-p1-3.png)

query vector

retrieved in top-K minimum radius covering all gold (ρ)

Figure 1: **Evidence spread and top-5 retrieval from a sin-**
**gle query vector.** The dashed boundary shows the minimum

radius covering all gold passages, while the solid boundary

encloses the top-5 results. With low spread (left), the gold

passages are compact and fully retrieved. With high spread

(right), the required coverage is wider, allowing distractors

to occupy the top-5 before all gold passages are reached.

be determined by the least accessible gold passage rather

than average query–passage relevance. We refer to this setcoverage problem within multi-hop RAG as _multi-evidence_
_retrieval_ . This motivates analyzing the geometry of the gold

evidence set as a whole.

This set-coverage requirement creates a geometric chal
lenge for single-vector retrieval. A single query vector in
duces one ranking over the corpus, although the passages

required by the query may represent distinct semantic facets

and lie far apart in embedding space. For example, answering the query _“Which city hosted the 2012 Summer Olympics_
_and is home to both the British Museum and the BBC?”_ may

require evidence about a sporting event, a museum, and a

media organization. These passages are jointly relevant to

the same query but need not form a compact neighborhood.

We characterize this challenge through the geometry of the
gold-passage set. We define _evidence spread_ as the minimum

angular radius of a spherical cap containing all gold-passage

embeddings for a given encoder. Although spread is model
dependent, within an embedding space it has a clear opera
tional meaning: it is the smallest coverage radius achievable

by any single vector. As illustrated in Fig. 1, compact gold

passages can be covered by one local neighborhood, whereas

dispersed passages require a wider coverage region. Large

spread is not sufficient for retrieval failure, since the region

may contain few competing passages. As the distractor pool

grows, however, more can outrank the least similar gold passage and consume the fixed top- _K_ budget.

This view also separates model-side improvements from

changes to the retrieval interface. Fine-tuning may move the

query vector or reshape the embedding space, while rerank
ing can reorder candidates retrieved by the first stage. Both

nevertheless retain the requirement that one initial vector

cover all query facets. Multi-query methods instead dis
tribute the coverage burden across several targeted searches.

We investigate whether retrieval performance declines with

evidence spread, whether distractor growth amplifies this

decline, and which interventions are most effective for high
spread queries.

Existing multi-hop benchmarks provide natural questions

and annotated evidence, and we observe a consistent negative relationship between spread and Recall@ _K_ within these

datasets, including at fixed evidence count. However, they

were not designed to examine this geometric factor in iso
lation: high-spread examples are sparse, spread levels are

unevenly represented, and evidence count varies alongside

spread. They provide observational evidence of the phe
nomenon but limited resolution in the high-spread regime.

To support controlled evaluation, we introduce

SpreadRAG, a Wikipedia-based stress test containing

31,089 audited queries over a 369,281-passage corpus. Each
query requires _m_ _∈{_ 2 _, . . .,_ 7 _}_ passages from distinct ar
ticles, and the benchmark provides wide spread variation

within every evidence count. Evidence sets are selected us
ing embedding geometry rather than retrieval outcomes, and

a two-sided label audit removes queries with plausible un
labeled positives or invalid gold passages. This construction
enables matched- _m_ comparisons across spread levels. We

test whether the pattern persists with encoders unused in

benchmark construction. Our contributions are threefold:

 - We introduce _evidence spread_ as a geometric diagnostic

of the minimum angular radius needed to cover a query’s

gold passages in a given embedding space. We connect
spread to distractor competition under top- _K_ retrieval and
show that Recall@ _K_ declines with spread across existing

multi-hop benchmarks, even at fixed evidence count.

 - We introduce SpreadRAG, a controlled stress test with

dense coverage of the high-spread regime and wide spread

variation within each evidence count.

 - We show that dense single-vector retrievers are more sen
sitive to spread than sparse retrievers and become vulner
able as the distractor population grows. Fine-tuning pro
vides modest gains and reranking has limited or mixed

effects, whereas query decomposition substantially im
proves high-spread robustness. We show that missing

source passages account for most omitted answer claims.

**Related Work**

**Single-vector** **retrieval** **and** **representation** **bottlenecks.**

Dense retrievers map each query and passage to a fixed
dimensional vector, supporting efficient retrieval across large

corpora, tasks, and domains (Izacard et al. 2022; Wang et al.

2022; Thakur et al. 2021; Muennighoff et al. 2023). This

efficiency comes with a restrictive interface: one query vec
tor must induce a ranking that places every required pas
sage above competing distractors. Recent theoretical work
studies which relevance patterns and top- _K_ document sets

embedding-based retrieval can realize at a given dimen
sion (Weller et al. 2026). Late-interaction models such as

ColBERT reduce this compression by retaining token-level

representations, while recent work accelerates multi-vector

search by reducing it to single-vector search (Khattab and Za
haria 2020; Jääsaari, Hyvönen, and Roos 2026). Rather than

characterizing worst-case capacity or proposing a richer ar
chitecture, we study the instance-level geometry of a query’s

gold-passage set and how it relates to retrieval performance.

**Retrieval interfaces for multi-hop reasoning.** Multi-hop

retrieval systems gather complementary evidence through it
erative retrieval, generated document identifiers, and query

decomposition (Xiong et al. 2021; Khattab, Potts, and Za
haria 2021; Lee et al. 2022; Zhang et al. 2024; Min et al.

2019; Press et al. 2023; Trivedi et al. 2023). These meth
ods replace a single global search with multiple targeted or

evidence-conditioned searches, allowing different represen
tations to capture different facets of the information need.

This added flexibility typically requires more retrieval, gen
eration, or reasoning steps, and its benefit may depend on

how dispersed the required evidence is. Prior work primar
ily evaluates improvements in aggregate multi-hop performance. We instead use _evidence spread_ to identify when the

single-vector interface is most vulnerable and when multi
query retrieval provides the largest gains.

**Benchmarks for multi-evidence retrieval.** Multi-hop QA

and verification benchmarks annotate evidence distributed

across multiple documents, facts, or reasoning steps. Rep
resentative datasets include HotpotQA (Yang et al. 2018),

WikiHop (Welbl, Stenetorp, and Riedel 2018), 2WikiMul
tiHopQA (Ho et al. 2020), MuSiQue (Trivedi et al. 2022),

and HoVer (Jiang et al. 2020). QASC (Khot et al. 2020)

and StrategyQA (Geva et al. 2021) likewise require com
bining multiple facts, while FRAMES (Krishna et al. 2025),

GRADE (Lee, Kwon, and Jin 2025), MultiHop-RAG (Tang

and Yang 2024), and FanOutQA (Zhu et al. 2024) extend

multi-document evaluation to RAG and language-model set
tings. These benchmarks provide broad, naturalistic evalua
tion, but they were not constructed to control the geometry

of the gold evidence. Their high-spread regions are there
fore sparsely and unevenly populated, and spread coverage

varies with evidence-set size. SpreadRAG complements

them with a controlled stress test that provides wide spread

variation within each evidence count and dense coverage of

the high-spread regime, enabling comparisons at matched

evidence counts.

**Problem Formulation**
**Single-vector** **multi-evidence** **retrieval.** Let _D_ =
_{d_ 1 _, . . ., dn}_ be a passage corpus and _Eq_ _⊆D_ the set of
gold passages for query _q_, with _m_ = _|Eq|_ . A dense dual encoder (Karpukhin et al. 2020) maps _q_ and each passage _dj_
to unit-normalized embeddings **u** _q,_ **v** _j_ _∈_ R _[p]_ . Passages are

ranked by

_s_ ( _q, dj_ ) = **u** _[⊤]_ _q_ **[v]** _[j][,]_

equivalently by increasing angular distance. Let _RK_ ( _q_ ) be
the set of the _K_ highest-scoring passages. We measure re
trieval performance by

Recall@ _K_ ( _q_ ) = _[|R][K]_ [(] _[q]_ [)] _[ ∩E][q][|]_ _._ (1)

_|Eq|_

**Evidence spread.** Let **v** 1 _, . . .,_ **v** _m_ be the normalized embeddings of the gold passages, and let [ _m_ ] = _{_ 1 _, . . ., m}_ .
We define _evidence_ _spread_ as the minimum angular radius

of a spherical cap containing the complete gold set:

2000

1500

1000

500

0

|SpreadRAG (ours)|High-spread<br>regime|
|---|---|
|~~2Wiki~~<br>FanOutQA<br>HotpotQA<br>~~MuSiQue~~||
|MultiHopRAG||
|||
|||

**u** _[⊤]_ **v** _i_ )︁

_ρ_ ( _Eq_ ) = min
_∥_ **u** _∥_ 2=1 _i_ [max] _∈_ [ _m_ ] [arccos]

(︁

(︃

_i_ [min] _∈_ [ _m_ ] **[u]** _[⊤]_ **[v]** _[i]_

)︃

(2)

= arccos

max
_∥_ **u** _∥_ 2=1 _i_ [min] _∈_ [ _m_ ] **[u]** _[⊤]_ **[v]** _[i]_

_._
