# _5.1.3_ _Metrics._ For effectiveness, we perform

_5.1.3_ _Metrics._ For effectiveness, we perform evaluation based on
the ground truth from the first three benchmarks. For the TUS
benchmarks, the tables are synthetically-partitioned from tables
of distinct domains, so the ground truth is created in a generative
manner. As for the SANTOS Small benchmark, the tables have
been manually-annotated to create a ground truth listing expected
unionable tables to each query table. Then we follow previous
studies [2, 23, 35, 40] and use the Mean Average Precision at k
(MAP@k), Precision at k (P@k) and Recall at k (R@k) to evaluate

1https://github _._ [com/northeastern-datalab/santos](https://github.com/northeastern-datalab/santos)
2https://github _._ [com/RJMillerLab/table-union-search-benchmark](https://github.com/RJMillerLab/table-union-search-benchmark)

the effectiveness in returning the top-k results. We compute each
score by averaging 5 repeated runs. For efficiency, we measure the
average time per query.

_5.1.4_ _Baselines._ For effectiveness experiments, we compare our
approach, Starmie, with the following existing approaches.

- _𝐷_ [3] L [2] extends Table Union Search [40] for the problem of finding related tables by using table features such as column names,
value overlap, and formatting. To compare fairly with Starmie, we
omit the column name feature.

- SANTOS [23] proposes an approach that leverages both columns
and relationships between columns by using external and selfcurated knowledge bases.

- Sherlock [21] is a representation learning method that leverages
several column features such as table statistics and word embeddings to learn the embedding vector of a column.

- SATO [54] extends Sherlock by capturing the table context using
LDA, and thus performing a form of multi-column prediction.

- SingleCol is our column encoder proposed in Section 3.2 that only
uses a single column as the input of the encoder in the training
process. This is Starmie without the use of contextual information
from Section 3.3.

For efficiency experiments, we aim at exploring the benefits
brought by different design choices in the Starmie framework. Thus
we compare the performance of 4 methods: basic linear search
(Linear), pruning based on estimated bounds (Pruning), search with
an LSH index (LSH), and search with an HNSW index (HNSW).

_5.1.5_ _Column encoder settings._ We empirically choose the most
suitable sampling method (Section 3.4) and augmentation operator
(introduced in Section 3.3 and more details in Appendix A). For
sampling methods, we find that Starmie achieves the best performance when pre-trained with the cell-level TF-IDF scoring function on the SANTOS Small and TUS Large benchmarks, and with a
column-ordered sampling method, alphaHead, that sorts tokens in
alphabetical order performs the best, on TUS Small. For augmentation operators, we find that the drop_col operator performs the best
on SANTOS Small while drop_cell achieves the best performance
on the two TUS benchmarks.

**5.2** **Results for Effectiveness**

Table 3 reports the results of MAP@k and R@k on the three benchmarks for all methods. Note that the results for SANTOS are unavailable for TUS Large because SANTOS, which requires the labeled
query table intent columns [23], have not been evaluated on this
benchmark due to the absence of annotated intent columns. We run
the experiments up to k=10 on SANTOS Small following [23], and
up to k=60 on the TUS benchmarks, which is consistent with [40].
Note the recall cannot reach 100% when _𝑘_ is smaller than the number of correct unionable tables from the labeled ground truth as
reported in previous studies [23, 40]. For example, for SANTOS
Small where _𝑘_ is 10, the ground truth includes on average around
13 tables for different queries, so even the best technique can return (recall) at most 75% or k of 10 of these. Table 3 indicates the
maximum recall as IDEAL for each setting.

We can observe that Starmie outperforms the baselines across
all three benchmarks. On the SANTOS Small benchmark, Starmie

**Table 3: MAP@k and R@k results on all benchmarks with ground**
**truth, where k=10 for SANTOS Small benchmark and k=60 for the**
**TUS benchmarks. The IDEAL R@k for SANTOS Small is 0.75, IDEAL**
**R@k for TUS Small is 0.341, and IDEAL R@k for TUS Large is 0.277.**

SANTOS Small TUS Small TUS Large
Method MAP@k R@k MAP@k R@k MAP@k R@k

SingleCol 0.891 0.588 0.954 0.255 0.902 0.208
SATO 0.878 0.594 0.966 0.271 0.930 0.223
Sherlock 0.782 0.493 0.984 0.265 0.744 0.119
SANTOS 0.930 0.690 0.885 0.230 - _𝐷_ [3] _𝐿_ 0.523 0.422 0.794 0.215 0.484 0.124
Starmie **0.993** **0.737** **0.991** **0.277** **0.965** **0.238**

achieves the highest MAP@10 of 99.3% and highest R@10 of 73.7%
(which is close to the IDEAL), outperforming SATO, Sherlock,
SANTOS, _𝐷_ [3] L baselines by large margins of 13%, 27%, 6.8%, and 90%
respectively. Also, Starmie outperforms its SingleCol variation by
11%, showing that a multi-column approach is necessary. Similarly,
on the TUS Small benchmark, Starmie outperforms the highestachieving baseline, Sherlock, by 0.7% and SingleCol variation by
4% in MAP@k. On the TUS Large benchmark, Starmie outperforms
SATO by 4% and SingleCol by 7% in MAP@k. Thus, the Starmie
approach, by capturing column context and leveraging contrastive
learning in pre-training, is very effective in solving the table union
search problem.

Figure 8 shows the P@k and R@k of Starmie and the baselines as
k increases on all benchmarks. Throughout all values of k, Starmie
outperforms all baselines for both P@k and R@k. In Figures 8(b),
(d), and (f), Starmie is closest to IDEAL, with R@10 only 1.8% below
IDEAL on SANTOS Small, R@60 18.8% below IDEAL on TUS Small,
and R@60 14.1% below IDEAL on TUS Large.

To better understand the influence of datasets on the performance of Starmie, we conducted an in-depth analysis to look at
its performance for different settings of arity, cardinality, and percentage of numerical columns in query tables. We evenly split
the query tables into five groups for each setting. We compare
Starmie with alternative representation methods SATO, Sherlock,
and SingleCol that also use deep learning to encode columns into
high-dimensional vectors. As shown in Figure 9(a)/(c), Starmie consistently outperforms the baselines as the number of columns are
varied and as the percentage of numeric columns varies. As the
number of rows increases (Figure 9(b)), the results of Starmie remain consistently high while the performances of SATO, Sherlock,
and SingleCol generally decrease. We believe this is due to our efforts table preprocessing techniques (Section 3.4). Meanwhile, the
performance of SingleCol is much worse than Starmie under all
settings, which illustrates the importance of contextual information
in training the column encoders. The methods have similar trends
on the TUS Small and TUS Large (Appendix B).

_5.2.1_ _Micro Benchmarking Experiment._ To evaluate the effect of
self-supervision, specifically randomly drawing two tables to create
negative examples on the effectiveness of Starmie, we create a
microbenchmark consisting of eight data lakes drawn from TUS
Small benchmark. In each data lake, there are 470 tables, of which
25% of tables have the same class as the query table while the
remaining 75% of tables are evenly divided among 2-9 negative

1.00

0.90

0.80

0.70

0.60

0.50

|Col1|Col2|Col3|Col4|Col5|
|---|---|---|---|---|
||||||
||||||
||||||
||||||
||||||
||||||

k

**(a)** _𝑃_ @ _𝑘_ **on SANTOS Small**

1.00

0.95

0.90

0.85

0.80

k

**(c)** _𝑃_ @ _𝑘_ **on TUS Small**

1.00

0.90

0.80

0.70

0.60

0.50

k

**(e)** _𝑃_ @ _𝑘_ **on TUS Large**

0.70

0.60

0.50

0.40

0.30

0.20

0.10

|Col1|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|||||||
|||||||
|||||||
|||||||
|||||||
|||||||

k

**(b)** _𝑅_ @ _𝑘_ **on SANTOS Small**

0.35

0.30

0.25

0.20

0.15

0.10

0.05

k

**(d)** _𝑅_ @ _𝑘_ **on TUS Small**

0.25

0.20

0.15

0.10

0.05

k

**(f)** _𝑅_ @ _𝑘_ **on TUS Large**

![](../images/source-p9-1.png)

![](../images/source-p9-2.png)

![](../images/source-p9-3.png)

![](../images/source-p9-4.png)

**Figure 8:** _𝑃_ @ _𝑘_ **and** _𝑅_ @ _𝑘_ **results on different benchmarks.**

classes of tables. As shown in Table 4, for data lakes with fewer
classes, it is less likely that two random tables are not unionable
(counterexamples), thus resulting in lower MAP scores compared to
those with more classes. Still, the MAP remains high, showing that
effect of assuming random tables are not unionable is negligible

- even in the extreme case of a data lake with only 3 classes of

tables. We report MAP for K of 60, which is consistent with other
experiments on TUS Small benchmark, and K of 120, which shows
a clearer trend of MAP increasing and stabilizing as the number of
classes increases. Note that this benchmark contains up to only 10
class labels, so the fluctuating trend is only among a limited set of
classes. Real lakes would contain many magnitudes more classes.

**Table 4: Effectiveness of** Starmie **on data lakes with different**
**numbers of classes of tables.**
