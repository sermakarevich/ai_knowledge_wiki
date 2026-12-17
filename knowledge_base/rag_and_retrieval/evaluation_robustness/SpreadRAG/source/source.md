# SpreadRAG: Evidence Spread as a Difficulty Axis for Multi-Evidence Retrieval
Source: https://arxiv.org/pdf/2612.14861
Kind: pdf
Fetched: 2026-12-17T09:15:03.392347+00:00
Tool: pdfparse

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



A minimizer **u** _[⋆]_ is the center direction of a minimum en
closing spherical cap (Welzl 1991; Bădoiu and Clarkson

2003). It minimizes the largest angular deviation from the

gold passages and is determined solely by their geometry.
Consequently, _ρ_ ( _Eq_ ) characterizes the smallest radius with

which a single vector can cover the complete gold set.


**Computing** **evidence** **spread.** Let **V** = [ **v** 1 _, . . .,_ **v** _m_ ] _∈_
R _[p][×][m]_ and ∆ _m_ = _{_ _**α**_ _∈_ R _[m]_ + [:] **[1]** _[⊤]_ _**[α]**_ [=] [1] _[}]_ [. We compute the]

minimum-norm point in the convex hull of the gold embed
dings (Wolfe 1976):



_**α**_ _[⋆]_ _∈_ arg min



min 2

_**α**_ _∈_ ∆ _m_ _[∥]_ **[V]** _**[α]**_ _[∥]_ [2]




[2] 2 _[,]_ **c** _[⋆]_ = **V** _**α**_ _[⋆]_ _._ (3)



When _ρ_ ( _Eq_ ) _<_ _π/_ 2, a minimum-radius center is **u** _[⋆]_ =
**c** _[⋆]_ _/∥_ **c** _[⋆]_ _∥_ 2. If _∥_ **c** _[⋆]_ _∥_ 2 _≈_ 0, we instead optimize Eq. (2) di
rectly on the unit sphere. We report



(︃

_ρ_ ˆ︁( _Eq_ ) = arccos



min
_i∈_ [ _m_ ] [(] **[u]** _[⋆]_ [)] _[⊤]_ **[v]** _[i]_



)︃

_,_ (4)



which ensures that the reported cap covers the complete gold

set.


**Connection to top-** _K_ **retrieval.** For the learned query vec
tor, define



max _q_

_i∈_ [ _m_ ] [arccos(] **[u]** _[⊤]_



_rq_ = max



_q_ **[v]** _[i]_ [)] _[.]_ (5)



Since _ρ_ ( _Eq_ ) is minimized over all unit directions, _rq_ _≥_ _ρ_ ( _Eq_ ).

Aligning the query with a minimum-radius center would

minimize its worst-case distance to the gold passages. However, this need not maximize Recall@ _K_, because the spread

objective does not consider the locations of distractors.


Let



_dj_ _∈D \ Eq_ : arccos( **u** _[⊤]_ _q_ **[v]** _[j]_ [)] _[ < r][q]_



}︁⃓⃓



(6)



_Cq_ =



{︁



0° 15° 30° 45° 60° 75°
Evidence spread


Figure 2: **SpreadRAG** **covers** **the** **high-spread** **regime.**

Query counts across evidence-spread bins. Existing bench
marks concentrate at low-to-moderate spread and contain few
examples in the shaded high-spread region ( _ρ_ ( _Eq_ ) _≥_ 55 _[◦]_ ). In
contrast, SpreadRAG retains compact cases while provid
ing substantial coverage of the upper tail, enabling evaluation

across a broader range of evidence geometries.


be the number of distractors ranked ahead of the least similar

gold passage. Ignoring score ties,


Recall@ _K_ ( _q_ ) = 1 _⇐⇒_ _Cq_ _≤_ _K −_ _m._ (7)


Evidence spread therefore captures the minimum geometric

coverage burden imposed on a single query vector. Actual

retrieval additionally depends on the learned query direction

and distractor competition, so large spread is not by itself

sufficient for retrieval failure.


**Constructing SpreadRAG**

SpreadRAG is designed for controlled analysis of the

spread–recall relationship. Rather than reproducing the nat
ural distribution of existing benchmarks, it provides broad
variation in _ρ_ ( _Eq_ ) (Eq. (2)) within each evidence count
_m_ = _|Eq|_ . This design supports comparisons across spread

levels while holding the number of required passages fixed.

The benchmark contains **31,089** queries over a fixed
369 _,_ 281-passage corpus. Each query is paired with _m_ _∈_
_{_ 2 _, . . .,_ 7 _}_ gold passages drawn from distinct Wikipedia ar
ticles. As summarized in Figure 3, construction proceeds

in three stages: geometry-based passage-set selection, multi
hop query generation, and two-sided evidence validation.

Passage selection uses neither query text nor retrieval out
comes, and later stages do not modify the selected evidence

geometry.


**Step 1: Spread-Controlled Evidence Selection**

We process the 20231101.en Wikipedia snapshot by re
moving boilerplate and short pages and chunking articles at
paragraph boundaries, yielding 463 _,_ 437 passages. A curated

400-topic taxonomy provides a diverse source pool, while

article identity is used to enforce at most one passage per

evidence set and to support the later audit of same-article al
ternatives. After exact- and near-duplicate canonicalization,

the released gold passages and retained distractors form the
fixed 369 _,_ 281-passage evaluation corpus.

![](../images/source-p4-1.png)























































Figure 3: **Constructing** **SpreadRAG** **in** **three** **steps.** **Step** **1** selects passage sets with broad spread variation within each
evidence count, combining random sampling with high-spread mining. **Step 2** expresses each fixed evidence set as a coherent,
natural multi-hop question requiring all selected passages. **Step 3** removes queries with valid but unlabeled evidence or labeled

passages that do not support the question. Rejected examples are discarded rather than repaired.



We embed eligible passages using Qwen3-Embedding-4B
and construct candidate sets separately for each _m_ . Uniform

random sampling yields few highly dispersed sets, whereas

selecting only the most dispersed sets would remove com
pact controls and narrow the benchmark to extreme cases.

We therefore combine random sampling with high-spread

mining and stratify selection within each evidence count.
This procedure produces 69 _,_ 459 provisional evidence sets

without using query text or retrieval performance.

The selected sets span approximately 2 _[◦]_ –64 _[◦]_, with a 5th–
95th-percentile range of about 25 _[◦]_ within every _m_ . The at
tainable upper range nevertheless increases with evidence
count, from approximately 48 _[◦]_ at _m_ = 2 to 64 _[◦]_ at _m_ = 7.
After validation, corr( _ρ, m_ ) = 0 _._ 54; accordingly, our pri
mary analyses compare spread levels within fixed values of
_m_ rather than treating pooled spread as independent of evi
dence count.


Figure 2 compares the resulting distribution with exist
ing multi-hop benchmarks under the same encoder. Existing datasets contain few queries beyond _ρ_ _≈_ 45 _[◦]_ and are
nearly empty above 55 _[◦]_ . In contrast, SpreadRAG retains

both compact examples and substantial coverage of the highspread regime, enabling matched- _m_ comparisons across a

wider geometric range.


**Step 2: Multi-Hop Query Generation**

For each selected passage set, Qwen3.5-27B generates one

natural, self-contained question whose answer requires combining facts supported by all _m_ passages. The prompt asks

the model to express the passages as a single coherent in
formation need rather than mechanically concatenating their

facts or listing independent sub-questions. It also instructs

the model to preserve the specific entities, relations, and

qualifiers supported by the evidence.


This formulation is intended to make the resulting ques
tion read as an ordinary information-seeking query, without

exposing the number or structure of its source passages. An

automatic validator rejects malformed outputs, flat enumer


ations, and questions that can be answered by treating each

passage as an independent item. These checks favor composi
tional questions whose evidence requirements are integrated

into a unified semantic request.


Because passage-set selection precedes query generation,
the generated wording cannot alter _m_ or the constructiontime value of _ρ_ ( _Eq_ ). Query generation therefore adapts a

natural question to a fixed evidence set rather than selecting

evidence to match a generated query. The selected passages

serve as the provisional gold set for the final validation stage.


**Step 3: Two-Sided Validation**

Generated questions may introduce two complementary

evidence-label errors. A valid passage omitted from the gold

set would be counted as an incorrect retrieval, whereas a la
beled passage that does not support the question would make

complete gold-set retrieval an invalid target. We refer to these
cases as evidence-label _false negatives_ and _false positives_, re
spectively, and validate each query in both directions.


The false-negative judge searches outside the provisional

gold set for valid but unlabeled alternatives, with particular

attention to sibling passages from the same article. An al
ternative is accepted only when it supports the specific fact

requested from the corresponding gold passage, including its

relevant entities, relations, and qualifiers; topical similarity

alone is insufficient. The false-positive judge separately ex
amines every labeled passage and rejects a query when any

passage is irrelevant, fails to support the requested fact, or

refers to an incorrect entity instance, year, edition, or scope.


A query is discarded when either judge confirms an error.

We do not repair rejected examples by rewriting the question

or modifying its evidence set, since doing so could change

the geometry established during passage selection. This twosided validation leaves the **31,089** released queries. Because

evidence selection is independent of retrieval scores and val
idation only removes invalid examples, no stage adapts the

benchmark to the rankings of an evaluated retriever.

1.00


0.75


0.50


0.25



1.00


0.75


0.50


0.25







0.00






|Col1|Col2|
|---|---|
|||
|~~SpreadRAG~~<br>FanOutQA<br>HotpotQA||
|MuSiQue<br>MultiHopRAG|MuSiQue<br>MultiHopRAG|


|Col1|Col2|
|---|---|
|||
|# gold evidence<br>m=2<br>m|5|
|m=3<br>m=4<br><br>m=6<br>m=7|m=3<br>m=4<br><br>m=6<br>m=7|



15° 30° 45° 60°
Evidence spread



0.00



15° 30° 45° 60°
Evidence spread



Figure 4: **Recall** **declines** **with** **evidence** **spread** **across**
**benchmarks.** Recall@20 decreases with evidence spread
within SpreadRAG and existing multi-hop benchmarks.
SpreadRAG extends this analysis into a high-spread regime

that existing datasets scarcely cover.


**Empirical Analysis**

We evaluate whether evidence spread is associated with lower

retrieval recall, whether this relationship strengthens as the

distractor corpus grows, and whether model-side or multi
query interventions reduce the resulting gap. We then exam
ine whether missing passages propagate to answer genera
tion.


**Experimental** **setup.** Unless stated otherwise, experiments use all 31 _,_ 089 SpreadRAG queries and the full corpus of 369 _,_ 281 passages, with _m_ = _|Eq| ∈{_ 2 _, . . .,_ 7 _}_ (mean
4 _._ 24). We score every passage exactly rather than using an approximate nearest-neighbor index, so Recall@ _K_ reflects the

ranking induced by the retriever without approximation er
ror. Qwen3-Embedding-4B(Zhang et al. 2025) is the default

dense encoder. We replicate the main trends with Nemotron
3-Embed-1B(NVIDIA 2026), which was not used in bench
mark construction; additional 8 embedding models are re
ported in the appendix. For analyses of a single encoder, we

report angular spread in degrees. For comparisons across en
coders, we use equal-count spread percentiles to account for

differences in absolute angular scale.


**Retrieval Performance Across Evidence Spread**

**Evidence** **spread** **across** **benchmarks.** Figure 4 shows a

consistent negative relationship between evidence spread and

Recall@20 within each benchmark. Because the datasets

differ in query style, corpus composition, and overall dif
ficulty, we do not compare their absolute recall levels or

the magnitudes of their declines. The relevant comparison is

within each dataset: under the same retriever, queries with

more dispersed gold passages recover a smaller fraction of
the required passages within a fixed top- _K_ budget. Existing

benchmarks establish this pattern in naturalistic data, while

SpreadRAG provides dense coverage of the high-spread

range in which prior datasets offer little resolution.


**Evidence** **spread** **at** **fixed** **evidence** **count.** A potential

confound is that larger gold sets are both harder to retrieve and

more likely to have high spread. Figure 5 controls for this fac
tor by analyzing each evidence count separately. Recall@20
declines with spread for every _m ∈{_ 2 _, . . .,_ 7 _}_, showing that



Figure 5: **The spread–recall relationship persists at fixed**
**evidence count.** Recall@20 decreases with evidence spread
for every fixed number of gold passages _m_, showing that the

trend is not explained solely by larger gold sets.



![](../images/source-p5-1.png)

![](../images/source-p5-2.png)

Figure 6: **Dense retrievers are more sensitive to evidence**
**spread than sparse retrievers.** For each dense model, bins
are defined using the mean spread assigned by the _other_

embedding models; sparse models use the mean across all

dense models. The percentile axis accounts for differences in

absolute spread scale, and no dense curve is evaluated using

its own geometry.


the trend is not an artifact of high-spread groups containing

more gold passages. Evidence count remains an additional

source of difficulty, but does not explain the spread–recall
relationship. The broad within- _m_ coverage of SpreadRAG

enables this matched-count comparison.


**Dense and sparse retrieval.** The spread–recall trend could

reflect generic query difficulty rather than a limitation of

single-vector retrieval. To separate these explanations, we

compare dense retrievers with sparse methods that do not

compress the query into one dense vector. We also avoid mea
suring a dense model against its own embedding geometry:

each dense retriever is binned using the mean spread assigned

by the other dense encoders, while BM25 and SPLADE use

the mean across all dense encoders. Spread is reported on an

equal-count percentile axis.


Figure 6 compares four dense retrievers: Qwen3
Embedding-8B (Zhang et al. 2025), E5-Mistral-7B (Wang

et al. 2024), GritLM-7B (Muennighoff et al. 2025), and

Nemotron-3-Embed-1B (NVIDIA 2026). We compare them

with BM25 (Robertson and Zaragoza 2009) and SPLADE

(Formal, Piwowarski, and Clinchant 2021). From the lowest
to the highest spread bin, Recall@20 drops by 0 _._ 48–0 _._ 70 for



Qwen3-Embedding-8B
E5-Mistral-7B
GritLM-7B

1.0


0.8


0.6


0.4


0.2


0.0

0 25 50 75 100
Evidence-spread percentile



Nemotron-3-Embed-1B
BM25 (sparse)
SPLADE (sparse)

1.0


0.8


0.6


0.4


0.2


0.0

0 25 50 75 100
Evidence-spread percentile

1.0


0.8


0.6


0.4


0.2


0.0



20K


50K


100K


200K


369K
(full)



![](../images/source-p6-1.png)





**−52%**



15–25 25–35 35–45 45–55 55–66
Evidence spread (°)


Figure 7: **Distractor** **growth** **disproportionately** **harms**
**high-spread** **queries.** Cells show expected Recall@10 as

the corpus grows while all gold passages are retained and

only distractors are subsampled. The bottom strip reports the
relative recall loss from 20K passages to the full 369K cor
pus.


dense models (0 _._ 931 _→_ 0 _._ 228 for Qwen3-Embedding-8B),
compared with 0 _._ 22–0 _._ 26 for sparse models (0 _._ 755 _→_ 0 _._ 492

for BM25). The sparse retrievers overtake all dense models

in the highest spread bins.


The contrast is larger for MRR@20. BM25 and SPLADE
decrease by only 0 _._ 009 and 0 _._ 023, respectively, whereas
dense models decrease by 0 _._ 18–0 _._ 41. The substantially

steeper decline for dense retrievers is consistent with single
vector compression being an important source of spread sen
sitivity, rather than generic query difficulty alone. The same
trend appears across the tested dense encoders from 1B to
8B parameters.


**Distractor Competition Amplifies Spread**
**Sensitivity**


Evidence spread characterizes the coverage required to re
trieve the complete gold set, but does not by itself imply

retrieval failure. Its effect depends on how many distractors
compete for the fixed top- _K_ budget. To isolate this factor,

we hold the queries and gold passages fixed, retain all gold

passages, and increase corpus size by subsampling only dis
tractors. We report expected Recall@10 at each corpus size.


Figure 7 shows that Recall@10 decreases across all spread

bands as the corpus grows, but substantially more for highspread queries. From 20K to 369K passages—an approximately 18 _×_ increase—the relative recall loss rises from 5%
in the lowest-spread band to 52% in the highest. Nemotron
3-Embed-1B shows the same pattern, with losses increasing
from 1 _._ 3% to 39 _._ 0%.


Because only the distractor population changes, this ex
periment shows that corpus scale amplifies the cost of broad

gold-set coverage. Evaluations on small corpora may there
fore understate the single-vector bottleneck, which is likely

to be more pronounced in large-scale retrieval settings.



Interface mean low high drop


Dense 0 _._ 632 **0** _._ **938** 0 _._ 236 0 _._ 702
Dense+Rerank 0 _._ 629 0 _._ 934 0 _._ 246 0 _._ 688
QD (3 sub-q) 0 _._ 538 0 _._ 778 0 _._ 377 0 _._ 401
QD (3)+Rerank 0 _._ 585 0 _._ 865 0 _._ 363 0 _._ 502
QD (7 sub-q) 0 _._ 675 0 _._ 818 **0** _._ **628** **0** _._ **191**
QD (7)+Rerank **0** _._ **699** 0 _._ 891 0 _._ 554 0 _._ 337


Table 1: **Recall@20 by retrieval interface.** _Low_ and _high_ de
note the bottom and top two evidence-spread deciles, respectively; _drop_ is their difference. QD( _n_ ) issues _n_ sub-queries.


**Model-Side and Multi-Query Interventions**


We compare methods that retain a single first-stage query

vector with query decomposition, which distributes retrieval

across multiple vectors. All retrieval-interface experiments

use the same queries, corpus, and Qwen3-Embedding-4B

first-stage encoder. Dense issues one query vector, while
Dense+Rerank rescores its top-100 candidates using an
8B cross-encoder. QD( _n_ ) generates _n_ sub-queries, indepen
dently searches the full corpus for each, and fuses passage

scores by their maximum (Min et al. 2019; Trivedi et al.
2023). The reranked variants rescore the fused top-100 can
didates.


Because QD( _n_ ) performs _n_ full-corpus searches, these

comparisons are not compute-matched. They test whether

distributing retrieval across multiple query vectors reduces

spread sensitivity, rather than whether it provides the same

efficiency as single-vector retrieval.


**Query** **decomposition** **and** **reranking.** Mean recall ob
scures a clear tradeoff across spread levels. Dense performs
best at low spread (0 _._ 938) but reaches only 0 _._ 236 at high
spread. QD(7) reduces low-spread recall to 0 _._ 818 but raises
high-spread recall to 0 _._ 628. Increasing the sub-query budget
from three to seven reduces the low-to-high drop from 0 _._ 401
to 0 _._ 191 without changing the underlying encoder. Multi
query retrieval can therefore reduce spread-related degrada
tion, although it requires additional searches.


Reranking has limited or mixed effects. For the dense

baseline, reranking leaves mean recall nearly unchanged
(0 _._ 632 _→_ 0 _._ 629) and only slightly improves high-spread
recall (0 _._ 236 _→_ 0 _._ 246), since it cannot recover gold pas
sages missing from the first-stage candidate set. For QD(7),
reranking increases mean Recall@20 from 0 _._ 675 to 0 _._ 699
but lowers high-spread recall from 0 _._ 628 to 0 _._ 554, widening

the spread gap. Better pointwise ordering does not therefore

guarantee better coverage of a multi-passage gold set.


**Fine-tuning.** Starting from Qwen3-Embedding-4B, we
use a spread-stratified 70 _/_ 10 _/_ 20 train/dev/test split containing 21 _,_ 759, 3 _,_ 110, and 6 _,_ 220 queries. LoRA (Hu et al.
2022), with rank 16 applied to attention projections, and full

fine-tuning use the same multi-positive contrastive objective

(Khosla et al. 2020). Both update the query and passage en
coders and require re-embedding the full corpus. Because

training changes the embedding geometry, Figure 8 indexes
every curve by the _base_ -encoder spread percentile.

1.0


0.8


0.6


0.4


0.2


0.0

0.2


0.0



Coverage _↑_


Answer model Context Low High L _−_ H


Closed Book 0 _._ 125 0 _._ 114 0 _._ 011



Retrieved (Nemotron-3) 0 _._ 673 0 _._ 540 0 _._ 133

Retrieved (Qwen3-Embedding) 0 _._ 653 0 _._ 282 0 _._ 371


Retrieved (EmbeddingGemma) 0 _._ 624 0 _._ 364 0 _._ 260


Gold Context 0 _._ 858 0 _._ 918 _−_ 0 _._ 060


Closed Book 0 _._ 124 0 _._ 123 0 _._ 001


Retrieved (Nemotron-3) 0 _._ 661 0 _._ 532 0 _._ 129


Retrieved (Qwen3-Embedding) 0 _._ 639 0 _._ 277 0 _._ 362


Retrieved (EmbeddingGemma) 0 _._ 621 0 _._ 358 0 _._ 263


Gold Context 0 _._ 828 0 _._ 895 _−_ 0 _._ 067



![](../images/source-p7-1.png)



Qwen3.6-27B


Gemma-4-31B-it





0 25 50 75 100
Evidence-spread percentile


Figure 8: **Fine-tuning** **shifts** **gains** **toward** **high-spread**
**queries.** Top: Recall@10 against the percentile of base
encoder evidence spread. Bottom: paired change relative

to the frozen base encoder. LoRA and full fine-tuning im
prove high-spread retrieval but leave a substantial low-to
high-spread decline.


Mean Recall@10 increases from 0 _._ 527 to 0 _._ 545 with
LoRA and to 0 _._ 560 with full fine-tuning. The gains concentrate at higher spread, while 22–26% of test queries perform

worse than with the frozen encoder. The relative decline

from the lowest to the highest spread bin remains at least
68%, compared with 86% for the base model.

Full fine-tuning reduces the mean gold-set cap radius from
44 _._ 0 _[◦]_ to 22 _._ 2 _[◦]_, but Recall@10 improves by only 0 _._ 033. Con
tracting the gold-passage geometry is therefore insufficient

by itself; the gold passages must also improve relative to

nearby distractors. The tested fine-tuning methods provide

modest gains but leave a substantial spread-related gap.


**Impact of Missing Evidence on Answer Generation**

We examine whether retrieval failures at high evidence

spread affect answer generation. For each query, we iden
tify one required claim per gold passage and measure
_required-claim_ _coverage_, defined as the fraction expressed

by Qwen3.6-27B and Gemma-4-31B-it. Closed Book pro
vides no context, each retrieved condition provides the top10 passages from the corresponding retriever, and Gold

Context provides all gold passages in randomized order.

A fixed Qwen3.6-27B judge evaluates the outputs (Zheng

et al. 2023).

Across all queries, retrieved context yields 0 _._ 459–0 _._ 562
coverage, compared with 0 _._ 855–0 _._ 885 under gold context
and 0 _._ 106–0 _._ 109 without context. Table 2 shows little dif
ference between low- and high-spread groups under closed
book and gold-context conditions. Coverage declines under
every retrieved condition. The low-to-high drop is 0 _._ 129–
0 _._ 133 for N3, 0 _._ 362–0 _._ 371 for Q3, and 0 _._ 260–0 _._ 263 for EG.

Evidence Recall@10 shows the same ordering, with relative
losses of 24 _._ 2% for N3, 60 _._ 5% for Q3, and 46 _._ 0% for EG. The

answer-level decline thus tracks each retriever’s sensitivity to

evidence spread.


When a claim’s source passage is absent from the retrieved



Table 2: **High** **evidence** **spread** **reduces** **required-claim**
**coverage** **under** **retrieved** **context.** Coverage is the frac
tion of required claims expressed in the answer; higher is
better. Low and High denote the bottom and top 20% of
spread within each evidence count, and L _−_ H is their signed
difference. Retrieved contexts use the top-10 passages from

Nemotron-3-Embed-1B, Qwen3-Embedding-4B, or Embed
dingGemma; Gold Context provides all gold passages.


top-10, the claim is expressed in only 1 _._ 5–1 _._ 8% of cases,
compared with 83 _._ 6–85 _._ 2% when the passage is present.
A claim-weighted decomposition attributes 93–97% of the

gold-to-retrieved coverage gap to missing source passages.
Generated claims have a contextual support rate of 0 _._ 998–
0 _._ 999, and only 0 _._ 6–1 _._ 9% of answers contain an unsupported

claim. Retrieval failures at high spread thus appear mainly as

omitted answer content.


**Conclusion**

We introduced _evidence spread_, the minimum angular radius

needed to cover a query’s gold passages, as a geometric diffi
culty axis for multi-evidence retrieval. To our knowledge, this

work is the first to isolate the geometry of the complete ev
idence set as an instance-level retrieval challenge, construct

a benchmark controlled along this axis, and systematically

examine its effects across retrieval methods, corpus scales,

and downstream generation. Across existing benchmarks and
SpreadRAG, Recall@ _K_ declines with spread even at fixed

evidence count, with a steeper decline for dense single-vector

retrievers than for sparse methods.


SpreadRAG enables controlled evaluation in the high
spread regime that existing benchmarks scarcely cover. Fine
tuning provides modest gains and reranking has limited or

mixed effects, whereas query decomposition improves ro
bustness by distributing coverage across multiple searches.

Distractor scaling shows that this bottleneck becomes more

pronounced as the corpus grows, while downstream evalu
ation finds that missing source passages account for most

omitted answer claims. Together, these results establish ev
idence spread as an important but previously underexam
ined axis for evaluating retrieval systems beyond aggregate
Recall@ _K_ . We release SpreadRAG with per-query spread

annotations to support further study.

**Acknowledgments**

This work was supported by the research fund of Hanyang

University (HY-2026-3862).


**References**

Bădoiu, M.; and Clarkson, K. L. 2003. Smaller core-sets
for balls. In _Proceedings_ _of_ _the_ _Fourteenth_ _Annual_ _ACM-_
_SIAM Symposium on Discrete Algorithms (SODA)_, 801–802.

Society for Industrial and Applied Mathematics.

Formal, T.; Piwowarski, B.; and Clinchant, S. 2021.

SPLADE: Sparse Lexical and Expansion Model for First
Stage Ranking. In _Proceedings_ _of_ _the_ _44th_ _International_
_ACM_ _SIGIR_ _Conference_ _on_ _Research_ _and_ _Development_ _in_
_Information Retrieval_, 2288–2292. Association for Comput
ing Machinery.

Geva, M.; Khashabi, D.; Segal, E.; Khot, T.; Roth, D.; and

Berant, J. 2021. Did Aristotle Use a Laptop? A Question

Answering Benchmark with Implicit Reasoning Strategies.
_Transactions of the Association for Computational Linguis-_
_tics_, 9: 346–361.

Ho, X.; Nguyen, A.-K. D.; Sugawara, S.; and Aizawa, A.

2020. Constructing A Multi-hop QA Dataset for Comprehensive Evaluation of Reasoning Steps. In _Proceedings of the_
_28th_ _International_ _Conference_ _on_ _Computational_ _Linguis-_
_tics_, 6609–6625. International Committee on Computational

Linguistics.

Hu, E. J.; Shen, Y.; Wallis, P.; Allen-Zhu, Z.; Li, Y.; Wang,

S.; Wang, L.; and Chen, W. 2022. LoRA: Low-Rank Adaptation of Large Language Models. In _The Tenth International_
_Conference on Learning Representations (ICLR)_ .

Izacard, G.; Caron, M.; Hosseini, L.; Riedel, S.; Bojanowski,

P.; Joulin, A.; and Grave, E. 2022. Unsupervised Dense Information Retrieval with Contrastive Learning. In _Transactions_
_on Machine Learning Research_ .

Jääsaari, E.; Hyvönen, V.; and Roos, T. 2026. LEMUR:
Learned Multi-Vector Retrieval. In _Forty-third International_
_Conference on Machine Learning_ .

Jiang, Y.; Bordia, S.; Zhong, Z.; Dognin, C.; Singh, M.; and

Bansal, M. 2020. HoVer: A Dataset for Many-Hop Fact
Extraction And Claim Verification. In _Findings of the Asso-_
_ciation for Computational Linguistics: EMNLP 2020_, 3441–

3460. Online: Association for Computational Linguistics.

Karpukhin, V.; Oguz, B.; Min, S.; Lewis, P.; Wu, L.; Edunov,

S.; Chen, D.; and Yih, W.-t. 2020. Dense Passage Retrieval
for Open-Domain Question Answering. In _Proceedings_ _of_
_the 2020 Conference on Empirical Methods in Natural Lan-_
_guage_ _Processing_, 6769–6781. Association for Computa
tional Linguistics.

Khattab, O.; Potts, C.; and Zaharia, M. 2021. Baleen: Ro
bust Multi-Hop Reasoning at Scale via Condensed Retrieval.
In _Advances in Neural Information Processing Systems_, vol
ume 34, 27670–27682.

Khattab, O.; and Zaharia, M. 2020. ColBERT: Efficient and

Effective Passage Search via Contextualized Late Interaction over BERT. In _Proceedings_ _of_ _the_ _43rd_ _International_
_ACM_ _SIGIR_ _Conference_ _on_ _Research_ _and_ _Development_ _in_



_Information_ _Retrieval_, 39–48. Association for Computing

Machinery.

Khosla, P.; Teterwak, P.; Wang, C.; Sarna, A.; Tian, Y.; Isola,

P.; Maschinot, A.; Liu, C.; and Krishnan, D. 2020. Supervised Contrastive Learning. In _Advances in Neural Informa-_
_tion_ _Processing_ _Systems_, volume 33, 18661–18673. Curran

Associates, Inc.

Khot, T.; Clark, P.; Guerquin, M.; Jansen, P.; and Sabharwal,

A. 2020. QASC: A Dataset for Question Answering via Sentence Composition. In _Proceedings of the AAAI Conference_
_on Artificial Intelligence_, volume 34, 8082–8090.

Krishna, S.; Krishna, K.; Mohananey, A.; Schwarcz, S.;

Stambler, A.; Upadhyay, S.; and Faruqui, M. 2025. Fact,

Fetch, and Reason: A Unified Evaluation of RetrievalAugmented Generation. In _Proceedings_ _of_ _the_ _2025_ _Con-_
_ference_ _of_ _the_ _Nations_ _of_ _the_ _Americas_ _Chapter_ _of_ _the_ _As-_
_sociation_ _for_ _Computational_ _Linguistics:_ _Human_ _Language_
_Technologies_ _(Volume_ _1:_ _Long_ _Papers)_, 4745–4759. Albu
querque, New Mexico: Association for Computational Lin
guistics.

Lee, H.; Yang, S.; Oh, H.; and Seo, M. 2022. Generative
Multi-hop Retrieval. In _Proceedings_ _of_ _the_ _2022_ _Confer-_
_ence on Empirical Methods in Natural Language Processing_,

1417–1436. Abu Dhabi, United Arab Emirates: Association

for Computational Linguistics.

Lee, J.; Kwon, D.; and Jin, K. 2025. GRADE: Generat
ing multi-hop QA and fine-gRAined Difficulty matrix for
RAG Evaluation. In _Findings_ _of_ _the_ _Association_ _for_ _Com-_
_putational_ _Linguistics:_ _EMNLP_ _2025_, 4405–4424. Suzhou,

China: Association for Computational Linguistics.

Lewis, P.; Perez, E.; Piktus, A.; Petroni, F.; Karpukhin, V.;

Goyal, N.; Küttler, H.; Lewis, M.; Yih, W.-t.; Rocktäschel, T.;

Riedel, S.; and Kiela, D. 2020. Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks. In _Advances in_
_Neural_ _Information_ _Processing_ _Systems_, volume 33, 9459–

9474.

Min, S.; Zhong, V.; Zettlemoyer, L.; and Hajishirzi, H. 2019.

Multi-hop Reading Comprehension through Question Decomposition and Rescoring. In _Proceedings of the 57th An-_
_nual Meeting of the Association for Computational Linguis-_
_tics_, 6097–6109. Association for Computational Linguistics.

Muennighoff, N.; Su, H.; Wang, L.; Yang, N.; Wei, F.;

Yu, T.; Singh, A.; and Kiela, D. 2025. Generative Representational Instruction Tuning. In _The_ _Thirteenth_ _Inter-_
_national_ _Conference_ _on_ _Learning_ _Representations_ _(ICLR)_ .

ArXiv:2402.09906.

Muennighoff, N.; Tazi, N.; Magne, L.; and Reimers, N. 2023.
MTEB: Massive Text Embedding Benchmark. In _Proceed-_
_ings of the 17th Conference of the European Chapter of the_
_Association for Computational Linguistics_, 2014–2037. As
sociation for Computational Linguistics.

NVIDIA. 2026. Nemotron-3-Embed-1B Model Card.

https://build.nvidia.com/nvidia/nemotron-3-embed
1b/modelcard. Accessed: 2026-07-26.

Press, O.; Zhang, M.; Min, S.; Schmidt, L.; Smith, N. A.;

and Lewis, M. 2023. Measuring and Narrowing the Compositionality Gap in Language Models. In _Findings_ _of_ _the_

_Association_ _for_ _Computational_ _Linguistics:_ _EMNLP_ _2023_,

5687–5711. Association for Computational Linguistics.

Robertson, S.; and Zaragoza, H. 2009. The Probabilistic
Relevance Framework: BM25 and Beyond. _Foundations and_
_Trends in Information Retrieval_, 3(4): 333–389.

Tang, Y.; and Yang, Y. 2024. MultiHop-RAG: Benchmarking

Retrieval-Augmented Generation for Multi-Hop Queries. In
_First Conference on Language Modeling (COLM)_ .

Thakur, N.; Reimers, N.; Rücklé, A.; Srivastava, A.; and

Gurevych, I. 2021. BEIR: A Heterogeneous Benchmark for

Zero-shot Evaluation of Information Retrieval Models. In
_Proceedings_ _of_ _the_ _Neural_ _Information_ _Processing_ _Systems_
_Track on Datasets and Benchmarks_ .

Trivedi, H.; Balasubramanian, N.; Khot, T.; and Sabharwal,

A. 2022. MuSiQue: Multihop Questions via Single-hop
Question Composition. _Transactions_ _of_ _the_ _Association_ _for_
_Computational Linguistics_, 10: 539–554.

Trivedi, H.; Balasubramanian, N.; Khot, T.; and Sabharwal,

A. 2023. Interleaving Retrieval with Chain-of-Thought Rea
soning for Knowledge-Intensive Multi-Step Questions. In
_Proceedings_ _of_ _the_ _61st_ _Annual_ _Meeting_ _of_ _the_ _Association_
_for_ _Computational_ _Linguistics_, 10014–10037. Association

for Computational Linguistics.

Wang, L.; Yang, N.; Huang, X.; Jiao, B.; Yang, L.; Jiang,

D.; Majumder, R.; and Wei, F. 2022. Text Embeddings by
Weakly-Supervised Contrastive Pre-training. _arXiv preprint_
_arXiv:2212.03533_ .

Wang, L.; Yang, N.; Huang, X.; Yang, L.; Majumder, R.; and

Wei, F. 2024. Improving Text Embeddings with Large Language Models. In _Proceedings of the 62nd Annual Meeting_
_of the Association for Computational Linguistics (Volume 1:_
_Long_ _Papers)_, 11897–11916. Bangkok, Thailand: Associa
tion for Computational Linguistics.

Welbl, J.; Stenetorp, P.; and Riedel, S. 2018. Constructing

Datasets for Multi-hop Reading Comprehension Across Documents. _Transactions of the Association for Computational_
_Linguistics_, 6: 287–302.

Weller, O.; Boratko, M.; Naim, I.; and Lee, J. 2026. On the

Theoretical Limitations of Embedding-Based Retrieval. In
_The Fourteenth International Conference on Learning Rep-_
_resentations_ .

Welzl, E. 1991. Smallest enclosing disks (balls and ellipsoids). In Maurer, H., ed., _New_ _Results_ _and_ _New_ _Trends_ _in_
_Computer Science_, volume 555 of _Lecture Notes in Computer_
_Science_, 359–370. Springer.

Wolfe, P. 1976. Finding the nearest point in a polytope.
_Mathematical Programming_, 11(1): 128–149.

Xiong, W.; Li, X. L.; Iyer, S.; Du, J.; Lewis, P.; Wang, W. Y.;

Mehdad, Y.; Yih, W.-t.; Riedel, S.; Kiela, D.; and Oguz, B.

2021. Answering Complex Open-Domain Questions with
Multi-Hop Dense Retrieval. In _International Conference on_
_Learning Representations_ .

Yang, Z.; Qi, P.; Zhang, S.; Bengio, Y.; Cohen, W. W.;

Salakhutdinov, R.; and Manning, C. D. 2018. HotpotQA:

A Dataset for Diverse, Explainable Multi-hop Question Answering. In _Proceedings of the 2018 Conference on Empir-_
_ical Methods in_ _Natural_ _Language_ _Processing_, 2369–2380.



Brussels, Belgium: Association for Computational Linguis
tics.

Zhang, J.; Zhang, H.; Zhang, D.; Yong, L.; and Huang, S.

2024. End-to-End Beam Retrieval for Multi-Hop Question
Answering. In _Proceedings_ _of_ _the_ _2024_ _Conference_ _of_ _the_
_North_ _American_ _Chapter_ _of_ _the_ _Association_ _for_ _Computa-_
_tional Linguistics: Human Language Technologies (Volume_
_1: Long Papers)_, 1718–1731. Mexico City, Mexico: Associ
ation for Computational Linguistics.

Zhang, Y.; Li, M.; Long, D.; Zhang, X.; Lin, H.; Yang, B.;

Xie, P.; Yang, A.; Liu, D.; Lin, J.; Huang, F.; and Zhou,

J. 2025. Qwen3 Embedding: Advancing Text Embedding
and Reranking Through Foundation Models. _arXiv preprint_
_arXiv:2506.05176_ .

Zheng, L.; Chiang, W.-L.; Sheng, Y.; Zhuang, S.; Wu, Z.;

Zhuang, Y.; Lin, Z.; Li, Z.; Li, D.; Xing, E. P.; Zhang, H.;

Gonzalez, J. E.; and Stoica, I. 2023. Judging LLM-as-aJudge with MT-Bench and Chatbot Arena. In _Advances_ _in_
_Neural_ _Information_ _Processing_ _Systems_ _36:_ _Datasets_ _and_
_Benchmarks Track_ .

Zhu, A.; Hwang, A.; Dugan, L.; and Callison-Burch, C. 2024.

FanOutQA: A Multi-Hop, Multi-Document Question Answering Benchmark for Large Language Models. In _Pro-_
_ceedings of the 62nd Annual Meeting of the Association for_
_Computational Linguistics (Volume 2: Short Papers)_, 18–37.

Bangkok, Thailand: Association for Computational Linguis
tics.

**Additional Retrieval Results**

This appendix provides additional retrieval results and im
plementation details. We first test whether the spread effect

in the main paper persists when the corpus and queries are
encoded by different dense retrievers in their _native_ repre
sentation spaces. We evaluate Arctic-Embed-L, E5-Mistral
7B, EmbeddingGemma-300M, LFM2.5-350M, Nemotron
3-Embed-1B, and Qwen3-Embedding at 0.6B, 4B, and 8B

parameters. For every encoder, we use its native pool
ing rule and query/document formatting, embed the full

SpreadRAG corpus, and exactly score all corpus passages
for each of the 31 _,_ 089 queries. Thus, differences across

panels reflect the encoder and its geometry rather than

approximate-index error.


**Cross-Model Robustness and Spread Agreement**

Evidence spread is computed separately in each encoder’s

embedding space. Consequently, raw angular degrees are not

compared across models: each low/high comparison uses

that model’s own bottom/top two spread deciles. Table 3

gives the compact test of the main claim. Every encoder

shows a substantial decline in Recall@20 and nDCG@20

from low to high spread; Nemotron-3-Embed-1B retains the
most high-spread Recall@20 ( _._ 456), but still drops _._ 497 from

its low-spread level. The finding is therefore not specific to

the default Qwen3-Embedding-4B encoder.


Figure 9 asks a related robustness question: do models
agree on _which_ evidence sets are more spread out? For every

pair of encoders, it correlates their pairwise spread orderings after controlling for evidence count _m_ . The consistently

high off-diagonal correlations show that the spread signal is

shared across model geometries, rather than arising from an

idiosyncratic spread definition.


**Benchmark Coverage**

Figure 10 is a coverage diagnostic, not a performance plot:

it counts the queries from SpreadRAG, FanOutQA, Hot
potQA, MuSiQue, and MultiHopRAG at each model-specific

spread range. It explains why SpreadRAG is used for the

controlled high-spread analysis: it has substantial support

in the high-spread region for every encoder, whereas the

external benchmarks often have few or no examples there.

Their overlapping ranges nevertheless provide an indepen
dent check that the within-benchmark trend is not confined

to the constructed dataset.


**Metric-Level Retrieval Results**

Figures 11–16 show the metric-level curves underlying Ta
ble 3. Each eight-panel figure fixes one retrieval metric and

cutoff, while each panel shows SpreadRAG together with

the external multi-hop benchmarks for one encoder. Recall

measures recovery of all required evidence passages; nDCG

and MRR additionally weight their rank positions. Across

cutoffs and metrics, the recurring result is a decline in dense
retrieval quality as the required evidence becomes more dis
persed. The absolute levels differ by dataset and encoder, but

the within-dataset high-spread deterioration is the relevant

comparison.



**Benchmark Construction Details**

This section documents the LLM systems used in the

benchmark-construction stages described in the main paper.

Prompt variables are shown in square brackets. In the production query-generation prompt, the symbol _N_ corresponds
to the evidence count _m_ used throughout the paper. The con
struction pipeline used Qwen3.5-27B for query generation

and Qwen3.6-27B for the two-sided evidence-label valida
tion. Evidence-set selection, query generation, corpus canon
icalization, and evidence-label validation remained separate

stages.


**Multi-Hop Query Generation**

The generator received the title and summary of each se
lected evidence passage, together with a relation-type hint

and, when sampled, a surface-style direction. Its system in
struction began as follows:


**System.** “You are writing realistic RAG benchmark queries.
You are given _N_ evidence facets, each summarized from a

Wikipedia paragraph. Write ONE natural user query whose

answer requires ALL listed facets, then briefly explain how

each facet is needed.”


The remainder of the system prompt required one coherent

information need, such as a comparison, explanation, time
line, decision-support request, fact-check, thematic brief, or

compact synthesis. Each facet had to function as an answer

constraint or subclaim rather than as an independent checklist

item. For loosely related facets, the model was instructed to

construct a plausible unifying scenario without concatenat
ing unrelated trivia. It was also instructed to use entity names

naturally, vary the surface form, avoid verbatim copying,
and not mention benchmark-internal terms such as _evidence_,
_facet_, _paragraph_, or _source title_ .


The user message had the following normalized form:


**User.** Evidence facets ([ _m_ ] total). Relation-type hint: [RE
LATION]. Optional style direction: [STYLE]. For each

numbered facet: source title [TITLE] and facet summary

[SUMMARY]. Write the query now and return the JSON

object.


The required output was a JSON object containing a sin
gle query and an evidence_usage_rationale ar
ray with exactly one sentence per facet in input order. The

rationale was retained for automatic validation, whereas the

released benchmark exposes the query rather than this con
struction trace. The validator rejected malformed outputs, flat

enumerations, concatenated independent questions, missing

per-facet rationales, and rationales that described a facet as

forced, tangential, or otherwise weakly connected. These

checks implement the main-paper requirement that the fixed

passage set be expressed as one coherent information need,

rather than as mechanically concatenated facts or indepen
dent subquestions.


**Evidence-Label False-Negative Judge**

An evidence-label false negative is a valid answer passage

that is present in the canonical corpus but omitted from the

provisional gold set. As described in the main paper’s two
sided validation stage, the false-negative judge searched for

Recall@20 nDCG@20

Model low high drop low high drop


Arctic-Embed-L .888 .155 .733 .748 .146 .602

E5-Mistral-7B .583 .067 .516 .443 .060 .383

EmbeddingGemma-300M .920 .240 .680 .790 .227 .563

LFM2.5-350M .865 .238 .627 .697 .225 .472

Nemotron-3-Embed-1B .953 .456 .497 .844 .436 .407

Qwen3-Embedding-0.6B .904 .172 .732 .756 .170 .586

Qwen3-Embedding-4B .938 .236 .702 .803 .222 .581

Qwen3-Embedding-8B .932 .235 .697 .797 .235 .562


Table 3: **High-spread degradation across native embedding models on SpreadRAG.** Low and high denote the model-specific

bottom and top two evidence-spread deciles. Drop is low minus high. The pattern is present for every evaluated encoder, while

its magnitude varies by encoder.



valid but unlabeled alternatives, with particular attention to

sibling passages from the same article. Candidate query–

passage pairs were first screened with a deliberately conser
vative binary judge:


**System.** “Answer with exactly YES or NO.”
**User.** [QUESTION] [PASSAGE] “To answer the question

above, is the information in this passage genuinely needed?

Be conservative: answer YES only if the passage provides

accurate information that answering the question requires.

Answer with exactly YES or NO.”


This screen targeted plausible same-article alternatives rather

than arbitrary corpus passages. A positive screen was then

checked by a specific-fact judge whose system instruction

was:


**System.** “You decide whether a passage is a genuine UN
LABELED POSITIVE for a multi-hop query: whether it

actually supplies the specific fact one of the query’s sub
questions asks for. Reply with one JSON object only.”


The judge identified the matching subquestion, named the

requested fact and its qualifier (e.g., date, ordinal, edition,

person, place, or event), and quoted supporting text when

present. It returned UNLABELED_POSITIVE only when

the passage supplied that fact with the matching qualifier;

entity or topical overlap alone was explicitly insufficient.

The alternative verdict was NOT_A_POSITIVE. This oper
ationalizes the main-paper criterion that an alternative must

support the specific fact requested from the corresponding

gold passage, including its relevant entities, relations, and

qualifiers; topical similarity alone is insufficient. Screened

candidates were cleared only when the specific-fact judg
ment found no such support. Any query with a confirmed

valid but unlabeled alternative was discarded rather than re
paired.


**Evidence-Label False-Positive Judge**


An evidence-label false positive is a labeled passage that

does not support the generated query. As described in the

main paper, the false-positive judge examined every labeled

passage for relevance, support for the requested fact, and

agreement with the named entity instance, year, edition, and

scope. Every labeled pair was first evaluated with the same

binary system instruction and the following support prompt:



**System.** “Answer with exactly YES or NO.”
**User.** [QUESTION] [PASSAGE] “To answer the question

above, does this passage provide any information that is at

all useful or relevant? Answer YES if it contributes even

slightly. Answer NO only if it is entirely irrelevant and pro
vides nothing helpful. Answer with exactly YES or NO.”


A query was removed if any labeled passage received
_P_ (useful _|_ _q, p_ ) _<_ 0 _._ 05. The subsequent wrong-instance

check distinguished unsupported labels from thin but valid

evidence. Its system instruction was:


**System.** “You verify whether a labeled gold-evidence pas
sage points at the SAME specific instance that a sub-question

of a multi-hop query names. You answer only with a single

JSON object.”


The judge extracted the subquestion’s named year or date,

ordinal, edition or volume, person, place, and scope, then

compared those qualifiers with values explicitly stated in

the passage. It returned DROP only for an explicit conflict
and KEEP when the passage was generic, thin, silent on

a qualifier, or merely incomplete. The support screen and

this wrong-instance check jointly implement the main-paper

rejection criterion: a query is rejected when any labeled

passage is irrelevant, fails to support the requested fact, or

refers to an incorrect entity instance, year, edition, or scope.

Qualifier-silent evidence was not treated as contradictory. As

in false-negative validation, affected query rows were dis
carded rather than repaired.


**Qualitative Benchmark Examples**


Tables 4–7 show four examples from the released benchmark
with _m_ _∈{_ 2 _,_ 3 _}_ . We select examples concerning artificial

intelligence and computing to make the multi-evidence infor
mation needs readily interpretable to an ML audience; they

are qualitative illustrations rather than a separate evaluation

subset. Queries are shown in full, while each gold passage

is represented by the relevant excerpt. Ellipses mark omitted

intervening text. Public query and passage identifiers refer to

the released data.

Arctic-L


E5-Mistral


Gemma-300M


LFM-350M


Nemotron-1B


Qwen-0.6B


Qwen-4B


Qwen-8B



![](../images/source-p12-1.png)



0.95


0.90


0.85


0.80


0.75


0.70



0.65


Retrieval model


Figure 9: **Cross-model** **agreement** **of** **evidence-spread** **orderings.** Each cell is the Spearman correlation between pairwise
spread orderings induced by the row model and the column model after controlling for evidence count _m_ . The high off-diagonal

agreement shows that the observed relationship is not an artifact of using one particular encoder to define spread.



**Answer Generation and Claim-Coverage**

**Details**

**Answer-Generation Setup**


The answer-generation experiment used Qwen3.6-27B and

Gemma-4-31B-it under the same condition-specific instructions. Retrieved supplied the top-10 passages from

Nemotron-3, Qwen3-Embedding, or EmbeddingGemma;

Gold Context supplied all annotated gold passages in ran
domized order; and Closed Book supplied no passages.


For retrieved contexts, the system and user instructions

were:


**System.** “You answer questions strictly and only from the

provided passages.”
**User.** [PASSAGES] [QUESTION] Answer using only infor
mation stated in the passages. Do not use outside or back
ground knowledge. If required information is absent, say that

the passages do not contain it; do not guess or fill it from

memory. Give one organized answer.


For Gold Context, the system instruction was “You answer

questions using the provided passages as your only source

of facts.” The corresponding user instruction explicitly per
mitted comparison, synthesis, and conclusions provided that

every factual statement came from the supplied passages; a

genuinely absent fact was to be noted without preventing the

model from answering the remaining parts. Closed Book

used the system instruction “You answer questions from your



own knowledge.” Generation was deterministic for all con
ditions.


**Required-Claim Extraction and Coverage**
**Evaluation**


We extracted one required claim per gold passage, inde
pendently of the answer model and context condition. The

extraction judge used:


**System.** “You extract, from each evidence passage, the key

fact that a complete answer to a question must state. Reply

with ONE JSON object only.”
**User.** [QUESTION] [NUMBERED GOLD PASSAGES]

For each passage, write the single most important fact from

that passage needed for a complete answer. Make each fact

a standalone sentence with an explicit entity, and return the

facts in passage order.


We then used a fixed Qwen3.6-27B judge for the soft

semantic-matching version of required-claim coverage. We

use the following prompt for soft required-claim coverage:


**System.** “You check whether a candidate answer actually

states specific required facts. Reply with ONE JSON object

only.”
**User.** [QUESTION] [CANDIDATE ANSWER] [NUM
BERED REQUIRED FACTS] For each required fact, decide
whether the candidate answer _states_ that fact. An unambigu
ous paraphrase counts. Mark it not stated when the answer

only says that the information is unavailable or absent from

![](../images/source-p13-1.png)

0° 15° 30° 45° 60° 75°
Evidence spread


0° 15° 30° 45° 60° 75°
Evidence spread



2000


1500


1000


500


0


2000


1500


1000


500


0



2500


2000


1500


1000


500


0


2000


1500


1000


500


0



![](../images/source-p13-2.png)

0° 15° 30° 45° 60° 75°
Evidence spread


0° 15° 30° 45° 60° 75°
Evidence spread



3500


3000


2500


2000


1500


1000


500


0


2500


2000


1500


1000


500


0



![](../images/source-p13-3.png)

0° 15° 30° 45° 60° 75°
Evidence spread


0° 15° 30° 45° 60° 75°
Evidence spread



2000


1500


1000


500


0


2500


2000


1500


1000


500


0



![](../images/source-p13-4.png)

0° 15° 30° 45° 60° 75°
Evidence spread


0° 15° 30° 45° 60° 75°
Evidence spread



![](../images/source-p13-5.png)

![](../images/source-p13-6.png)

![](../images/source-p13-7.png)

![](../images/source-p13-8.png)

Figure 10: **Benchmark** **coverage** **across** **native** **embedding** **models.** Columns are ordered Arctic-Embed-L, E5-Mistral-7B,

EmbeddingGemma-300M, LFM2.5-350M (top row), then Nemotron-3-Embed-1B and Qwen3-Embedding 0.6B, 4B, and 8B

(bottom row).



1.0


0.8


0.6


0.4


0.0

15° 30° 45° 60°
Evidence spread

1.0


0.8


0.6


0.4


0.0

15° 30° 45° 60°
Evidence spread



1.0


0.8


0.6


0.4


0.2


0.0


1.0


0.8


0.6


0.4


0.2


0.0



![](../images/source-p13-9.png)

15° 30° 45° 60°
Evidence spread


15° 30° 45° 60°
Evidence spread



1.0


0.8


0.6


0.4


0.0

15° 30° 45° 60°
Evidence spread

1.0


0.8


0.6


0.4


0.0

15° 30° 45° 60°
Evidence spread





1.0


0.8


0.6


0.4


0.0

15° 30° 45° 60°
Evidence spread

1.0


0.8


0.6


0.4


0.0

15° 30° 45° 60°
Evidence spread



![](../images/source-p13-10.png)

![](../images/source-p13-11.png)

![](../images/source-p13-12.png)

![](../images/source-p13-13.png)

![](../images/source-p13-14.png)

![](../images/source-p13-15.png)

![](../images/source-p13-16.png)

Figure 11: **Recall@10 versus evidence spread for all native encoders.** Panel order follows Figure 10.



the passages, mentions the topic vaguely, or gives a conflict
ing value. For each fact, return a brief reason, the shortest

supporting answer span (or NONE), and a Boolean verdict.


Required-claim coverage is the query-level fraction of these

passage-aligned facts marked as stated. This soft criterion

credits semantically equivalent wording while excluding

topic-only mentions, abstentions, and contradictions.


**Evidence Spread and Query Alignment**

Evidence spread _ρ_ ( _Eq_ ) is the smallest angular radius with

which any single direction can cover the gold passages for
query _q_ . To measure the radius required by the encoded
query itself, let _rq_ denote the angle from its embedding

to the farthest gold-passage embedding. The alignment gap
∆ _q_ = _rq −_ _ρ_ ( _Eq_ ) is nonnegative by construction and is zero

when the query points toward a minimum-radius cap center.

This distinction lets us ask whether high-spread queries re
main harder to retrieve even when their alignment gaps are



comparable.


Using Qwen3-Embedding-4B, we measured both quan
tities on four benchmarks. The median alignment gap was
21 _._ 08 _[◦]_ on SpreadRAG, 27 _._ 57 _[◦]_ on MuSiQue, 30 _._ 60 _[◦]_ on
MultiHopRAG, and 23 _._ 90 _[◦]_ on FanOutQA. The Spearman correlation between _ρ_ ( _Eq_ ) and _rq_ was strongest on
SpreadRAG (0 _._ 896), followed by FanOutQA (0 _._ 768), MultiHopRAG (0 _._ 604), and MuSiQue (0 _._ 502).

On SpreadRAG, the mean query radius increased from
53 _._ 20 _[◦]_ in the lowest spread quintile to 76 _._ 65 _[◦]_ in the highest,

while Recall@20 fell from 93.88% to 23.67%. To examine

whether this decline persisted at comparable alignment gaps,
we restricted the comparison to queries with ∆ _q_ between 9 _._ 2 _[◦]_
and 17 _._ 5 _[◦]_ . Within this band, Recall@20 was 99.6% in the

lowest spread quintile and 28.6% in the highest. Thus, even

when the encoded query incurred a similar excess radius

over the geometric minimum, retrieval recovered a smaller

fraction of the gold passages at high spread.

1.0


0.8


0.6


0.4


0.2


0.0


1.0


0.8


0.6


0.4


0.2


0.0


1.0


0.8


0.6


0.4


0.2


0.0


1.0


0.8


0.6


0.4


0.2


0.0


1.0


0.8


0.6


0.4


0.2


0.0


1.0


0.8


0.6


0.4


0.2


0.0



![](../images/source-p14-1.png)

![](../images/source-p14-2.png)

![](../images/source-p14-3.png)

![](../images/source-p14-4.png)

![](../images/source-p14-5.png)

15° 30° 45° 60°
Evidence spread


15° 30° 45° 60°
Evidence spread



![](../images/source-p14-6.png)

15° 30° 45° 60°
Evidence spread


15° 30° 45° 60°
Evidence spread



![](../images/source-p14-7.png)

15° 30° 45° 60°
Evidence spread


15° 30° 45° 60°
Evidence spread



![](../images/source-p14-8.png)

15° 30° 45° 60°
Evidence spread


15° 30° 45° 60°
Evidence spread





1.0


0.8


0.6


0.4


0.2


0.0


1.0


0.8


0.6


0.4


0.2


0.0



15° 30° 45° 60°
Evidence spread


15° 30° 45° 60°
Evidence spread



1.0


0.8


0.6


0.4


0.2


0.0


1.0


0.8


0.6


0.4


0.2


0.0



1.0


0.8


0.6


0.4


0.2


0.0


1.0


0.8


0.6


0.4


0.2


0.0



![](../images/source-p14-9.png)

![](../images/source-p14-10.png)

![](../images/source-p14-11.png)

Figure 12: **Recall@20 versus evidence spread for all native encoders.**



![](../images/source-p14-12.png)

15° 30° 45° 60°
Evidence spread


15° 30° 45° 60°
Evidence spread



![](../images/source-p14-13.png)

15° 30° 45° 60°
Evidence spread


15° 30° 45° 60°
Evidence spread



![](../images/source-p14-14.png)

15° 30° 45° 60°
Evidence spread


15° 30° 45° 60°
Evidence spread





1.0


0.8


0.6


0.4


0.2


0.0


1.0


0.8


0.6


0.4


0.2


0.0



15° 30° 45° 60°
Evidence spread


15° 30° 45° 60°
Evidence spread



1.0


0.8


0.6


0.4


0.2


0.0


1.0


0.8


0.6


0.4


0.2


0.0



1.0


0.8


0.6


0.4


0.2


0.0


1.0


0.8


0.6


0.4


0.2


0.0



![](../images/source-p14-15.png)

![](../images/source-p14-16.png)

![](../images/source-p14-17.png)

Figure 13: **nDCG@10 versus evidence spread for all native encoders.**



![](../images/source-p14-18.png)

15° 30° 45° 60°
Evidence spread


15° 30° 45° 60°
Evidence spread



![](../images/source-p14-19.png)

15° 30° 45° 60°
Evidence spread


15° 30° 45° 60°
Evidence spread



![](../images/source-p14-20.png)

15° 30° 45° 60°
Evidence spread


15° 30° 45° 60°
Evidence spread





1.0


0.8


0.6


0.4


0.2


0.0


1.0


0.8


0.6


0.4


0.2


0.0



1.0


0.8


0.6


0.4


0.2


0.0


1.0


0.8


0.6


0.4


0.2


0.0



1.0


0.8


0.6


0.4


0.2


0.0


1.0


0.8


0.6


0.4


0.2


0.0



![](../images/source-p14-21.png)

![](../images/source-p14-22.png)

![](../images/source-p14-23.png)

![](../images/source-p14-24.png)

Figure 14: **nDCG@20 versus evidence spread for all native encoders.**

1.0


0.8


0.6


0.4


0.2


0.0


1.0


0.8


0.6


0.4


0.2


0.0


1.0


0.8


0.6


0.4


0.2


0.0


1.0


0.8


0.6


0.4


0.2


0.0


|Col1|Col2|
|---|---|
|||
|||
|SpreadRAG (ours)<br>FanOutQA<br>~~otpotQA~~||
|MuSiQue<br>MultiHopRAG||


|Col1|Col2|
|---|---|
|||
|||
|SpreadRAG (ours)<br>FanOutQA<br>~~otpotQA~~||
|MuSiQue<br>MultiHopRAG||


|30° 45° Evidence spread|60°|
|---|---|
|||
|||
|||
|RAG (ours)<br>QA<br>~~A~~||
|e<br>pRAG||



|Col1|Col2|
|---|---|
|||
|||
|SpreadRAG (ours)<br>FanOutQA<br>~~otpotQA~~||
|MuSiQue<br>MultiHopRAG||


15° 30° 45° 60°
Evidence spread

|Col1|Col2|
|---|---|
|||
|||
|SpreadRAG (ours)<br>FanOutQA<br>~~otpotQA~~||
|MuSiQue<br>MultiHopRAG||



15° 30° 45° 60°
Evidence spread



![](../images/source-p15-1.png)

15° 30° 45° 60°
Evidence spread



![](../images/source-p15-2.png)

15° 30° 45° 60°
Evidence spread


15° 30° 45° 60°
Evidence spread



![](../images/source-p15-3.png)

15° 30° 45° 60°
Evidence spread


15° 30° 45° 60°
Evidence spread





1.0


0.8


0.6


0.4


0.2


0.0


1.0


0.8


0.6


0.4


0.2


0.0



15° 30° 45° 60°
Evidence spread


15° 30° 45° 60°
Evidence spread



1.0


0.8


0.6


0.4


0.2


0.0


1.0


0.8


0.6


0.4


0.2


0.0



1.0


0.8


0.6


0.4


0.2


0.0


1.0


0.8


0.6


0.4


0.2


0.0



![](../images/source-p15-4.png)

Figure 15: **MRR@10 versus evidence spread for all native encoders.**



![](../images/source-p15-5.png)

|30° 45° Evidence spread|60°|
|---|---|
|||
|||
|||
|RAG (ours)<br>QA<br>~~A~~||
|e<br>pRAG||


15° 30° 45° 60°
Evidence spread



![](../images/source-p15-6.png)

15° 30° 45° 60°
Evidence spread


15° 30° 45° 60°
Evidence spread



![](../images/source-p15-7.png)

![](../images/source-p15-8.png)

15° 30° 45° 60°
Evidence spread


15° 30° 45° 60°
Evidence spread





1.0


0.8


0.6


0.4


0.2


0.0


1.0


0.8


0.6


0.4


0.2


0.0



1.0


0.8


0.6


0.4


0.2


0.0


1.0


0.8


0.6


0.4


0.2


0.0



1.0


0.8


0.6


0.4


0.2


0.0


1.0


0.8


0.6


0.4


0.2


0.0



![](../images/source-p15-9.png)

![](../images/source-p15-10.png)

Figure 16: **MRR@20 versus evidence spread for all native encoders.**


**Item** **Released text (relevant excerpt)**


Query How do the foundational components of AI knowledge representation, such as ontologies and knowledge bases,

support the development of specialized applications like the opioid sleep monitoring system created by Fullpower

and OPOS?



Evidence 1
_Artificial intelligence_

Passage 1891


Evidence 2
_Fullpower Technologies_

Passage 236172



A knowledge base is a body of knowledge represented in a form that can be used by a program. An ontology is

the set of objects, relations, concepts, and properties used by a particular domain of knowledge.


Fullpower develops an application in conjunction with opioid risk management company OPOS that combines

artificial intelligence and sleep sensors to help monitor the effects of opioids on a patient’s sleep cycles.



Table 4: **Knowledge representation and an applied AI system (** _m_ = 2 **).** Evidence 1 defines the representational components requested by the query, while Evidence 2 identifies the concrete monitoring application. Public query ID: spreadrag_003701.

**Item** **Released text (relevant excerpt)**


Query How do hybrid algorithms and local search methods both utilize cycle cutsets to manage complexity in constraint

satisfaction problems?



Evidence 1 An alternative to using this algorithm is to let search evaluate variables, but check at each step whether the
_Hybrid_ _algorithm_ _(con-_ remaining graph is a forest, and run inference if this is the case. In other words, instead of finding a set of
_straint satisfaction)_ variables at the beginning and use only them during search, the algorithm starts as a regular search; at each step,

Passage 64234 if the assigned variables form a cutset of the problem, inference is run to check satisfiability.


Evidence 2 Local search usually works on all variables, improving a complete assignment to them. However, local search can
_Local_ _search_ _(constraint_ also be run on a subset of variables, using some other mechanism for the other variables. A proposed algorithm
_satisfaction)_ works on a cycle cutset, which is a set of variables that, if removed from the problem, makes it acyclic.

Passage 49399



Evidence 1
_Hybrid_ _algorithm_ _(con-_
_straint satisfaction)_

Passage 64234



Local search usually works on all variables, improving a complete assignment to them. However, local search can

also be run on a subset of variables, using some other mechanism for the other variables. A proposed algorithm

works on a cycle cutset, which is a set of variables that, if removed from the problem, makes it acyclic.



Table 5: **Two** **uses** **of** **cutsets** **in** **constraint** **satisfaction** **(** _m_ = 2 **).** The passages separately describe the hybrid-search trigger
and the subset-based local-search construction. Public query ID: spreadrag_020220.


**Item** **Released text (relevant excerpt)**


Query What central thesis best frames the evolution of early computing from game development and time-sharing

experiments to the emergence of language-processing tools for education?



Evidence 1
_Alan Kotok_

Passage 314507



Evidence 1 At MIT, he became a member of the Tech Model Railroad Club, and after enrolling in MIT’s first freshman
_Alan Kotok_ programming class, he helped develop some of the earliest computer software including a digital audio program

Passage 314507 and what is sometimes called the first video game (Spacewar!). Together with his teacher John McCarthy and


other classmates, he was part of the team that wrote the Kotok-McCarthy program which took part in the first

chess match between computers.

Evidence 2 In 1959, Christopher Strachey filed a patent application for time-sharing and John McCarthy initiated the first
_Computer network_ project to implement time-sharing of user programs at MIT. Stratchey passed the concept on to J. C. R. Licklider

Passage 41069 at the inaugural UNESCO Information Processing Conference in Paris that year. McCarthy was instrumental



Evidence 2 In 1959, Christopher Strachey filed a patent application for time-sharing and John McCarthy initiated the first
_Computer network_ project to implement time-sharing of user programs at MIT. Stratchey passed the concept on to J. C. R. Licklider

Passage 41069 at the inaugural UNESCO Information Processing Conference in Paris that year. McCarthy was instrumental


in the creation of three of the earliest time-sharing systems (the Compatible Time-Sharing System in 1961, the

BBN Time-Sharing System in 1962, and the Dartmouth Time Sharing System in 1963).

Evidence 3 At that time most of the academic attention to computer software focused on quantitative analysis. . . . Stark_John Amsden_ weather foresaw that psychology, education, and medicine would also need ways for computers to deal with
_Starkweather_ language content. He first developed a programming language called COMPUTEST to allow students and teach
Passage 367275 ers to access teaching materials and examinations by computer, even though the computer hardware needed to



At that time most of the academic attention to computer software focused on quantitative analysis. . . . Stark
weather foresaw that psychology, education, and medicine would also need ways for computers to deal with

language content. He first developed a programming language called COMPUTEST to allow students and teach
ers to access teaching materials and examinations by computer, even though the computer hardware needed to

accomplish this at the time filled half of a classroom.



Table 6: **Three developments in early computing (** _m_ = 3 **).** The evidence passages supply the early game and computer-chess

work, the time-sharing experiments, and the educational language-processing tool requested by the query. Public query ID:

spreadrag_020006.


**Item** **Released text (relevant excerpt)**


Query Summarize the evolution of probabilistic logic from fuzzy formalisms and Bayesian hypothesis assignment to

Jeffrey’s radical probabilism, highlighting how each approach redefines the status of certainty and probability in

logical systems.



Evidence 1
_Probabilistic logic_

Passage 267065



The approximate reasoning formalism proposed by fuzzy logic can be used to obtain a logic in which the models

are the probability distributions and the theories are the lower envelopes.



Evidence 2
_Bayesian probability_

Passage 13927



Evidence 2 The Bayesian interpretation of probability can be seen as an extension of propositional logic that enables
_Bayesian probability_ reasoning with hypotheses; that is, with propositions whose truth or falsity is unknown. In the Bayesian view,

Passage 13927 a probability is assigned to a hypothesis, whereas under frequentist inference, a hypothesis is typically tested


without being assigned a probability.

Evidence 3 That works when the new data is certain. C. I. Lewis had argued that “If anything is to be probable then something
_Richard Jeffrey_ must be certain.” There must, on Lewis’ account, be some certain facts on which probabilities were conditioned.

Passage 95135 . . . Jeffrey famously rejected Lewis’ dictum and quipped, “It’s probabilities all the way down.” He called this



That works when the new data is certain. C. I. Lewis had argued that “If anything is to be probable then something

must be certain.” There must, on Lewis’ account, be some certain facts on which probabilities were conditioned.

. . . Jeffrey famously rejected Lewis’ dictum and quipped, “It’s probabilities all the way down.” He called this

position radical probabilism.



Table 7: **Three** **views** **of** **probability** **and** **certainty** **(** _m_ = 3 **).** Each passage supplies one stage of the requested comparison:
fuzzy probabilistic logic, Bayesian hypothesis assignment, and radical probabilism. Public query ID: spreadrag_018076.

