# trend is not explained solely by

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
