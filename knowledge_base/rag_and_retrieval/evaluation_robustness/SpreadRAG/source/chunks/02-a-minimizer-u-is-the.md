# A minimizer **u** _[⋆]_ is the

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
