# _duction to information retrieval_ . Cambridge

_duction to information retrieval_ . Cambridge University Press.

[36] Suvodeep Mazumdar and Ziqi Zhang. 2016. Visualizing Semantic Table Annota
tions with TableMiner+. In _ISWC_, Vol. 1690.

[37] Renée J. Miller. 2018. Open Data Integration. _Proc. VLDB Endow._ 11, 12 (2018),

2130–2139.

[38] Renée J. Miller, Fatemeh Nargesian, Erkang Zhu, Christina Christodoulakis, Ken Q.

Pu, and Periklis Andritsos. 2018. Making Open Data Transparent: Data Discovery
on Open Data. _IEEE Data Eng. Bull._ 41, 2 (2018), 59–70.

[39] Fatemeh Nargesian, Erkang Zhu, Renée J. Miller, Ken Q. Pu, and Patricia C.

Arocena. 2019. Data Lake Management: Challenges and Opportunities. _Proc._
_VLDB Endow._ 12, 12 (2019), 1986–1989.

[40] Fatemeh Nargesian, Erkang Zhu, Ken Q. Pu, and Renée J. Miller. 2018. Table

Union Search on Open Data. _Proc. VLDB Endow._ 11, 7 (2018), 813–825.

[41] Masayo Ota, Heiko Mueller, Juliana Freire, and Divesh Srivastava. 2020. Data
Driven Domain Discovery for Structured Datasets. _Proc._ _VLDB_ _Endow._ 13, 7
(2020), 953–965.

[42] Nils Reimers and Iryna Gurevych. 2019. Sentence-BERT: Sentence Embeddings

using Siamese BERT-Networks. In _EMNLP_ . Association for Computational Linguistics, 3980–3990.

[43] Aécio S. R. Santos, Aline Bessa, Christopher Musco, and Juliana Freire. 2022. A

Sketch-based Index for Correlated Dataset Search. In _ICDE_ . 2928–2941.

[44] Anish Das Sarma, Lujun Fang, Nitin Gupta, Alon Y. Halevy, Hongrae Lee, Fei Wu,

Reynold Xin, and Cong Yu. 2012. Finding related tables. In _SIGMOD_ . 817–828.

[45] Yoshihiko Suhara, Jinfeng Li, Yuliang Li, Dan Zhang, Çagatay Demiralp, Chen

Chen, and Wang-Chiew Tan. 2022. Annotating Columns with Pre-trained Language Models. In _SIGMOD_ . 1493–1503.

[46] Ashish Vaswani, Noam Shazeer, Niki Parmar, Jakob Uszkoreit, Llion Jones,

Aidan N. Gomez, Lukasz Kaiser, and Illia Polosukhin. 2017. Attention is All
you Need. In _NeurIPS_ . 5998–6008.

[47] Petros Venetis, Alon Y. Halevy, Jayant Madhavan, Marius Pasca, Warren Shen,

Fei Wu, Gengxin Miao, and Chung Wu. 2011. Recovering Semantics of Tables on
the Web. _Proc. VLDB Endow._ 4, 9 (2011), 528–538.

[48] Daheng Wang, Prashant Shiralkar, Colin Lockard, Binxuan Huang, Xin Luna

Dong, and Meng Jiang. 2021. TCN: Table Convolutional Network for Web Table
Interpretation. In _WWW_ . 4020–4032.

[49] Jin Wang, Chunbin Lin, and Carlo Zaniolo. 2019. MF-Join: Efficient Fuzzy String

Similarity Join with Multi-level Filtering. In _ICDE_ . 386–397.

[50] Thomas Wolf, Lysandre Debut, Victor Sanh, and et al. 2020. Transformers: State
of-the-Art Natural Language Processing. In _EMNLP_ . 38–45.

[51] Jiacheng Wu, Yong Zhang, Jin Wang, Chunbin Lin, Yingjia Fu, and Chunxiao Xing.

2019. Scalable Metric Similarity Join Using MapReduce. In _ICDE_ . 1662–1665.

[52] Mohamed Yakout, Kris Ganjam, Kaushik Chakrabarti, and Surajit Chaudhuri.

2012. InfoGather: entity augmentation and attribute discovery by holistic matching with web tables. In _SIGMOD_ . ACM, 97–108.

[53] Pengcheng Yin, Graham Neubig, Wen-tau Yih, and Sebastian Riedel. 2020.

TaBERT: Pretraining for Joint Understanding of Textual and Tabular Data. In
_ACL_ . 8413–8426.

[54] Dan Zhang, Yoshihiko Suhara, Jinfeng Li, Madelon Hulsebos, Çagatay Demiralp,

and Wang-Chiew Tan. 2020. Sato: Contextual Semantic Type Detection in Tables.
_PVLDB_ 13, 11 (2020), 1835–1848.

[55] Yi Zhang and Zachary G. Ives. 2020. Finding Related Tables in Data Lakes for

Interactive Data Science. In _SIGMOD_ . 1951–1966.

[56] Ziqi Zhang. 2017. Effective and efficient Semantic Table Interpretation using

TableMiner [+] . _Semantic Web_ 8, 6 (2017), 921–957.

[57] Zixuan Zhao and Raul Castro Fernandez. 2022. Leva: Boosting Machine Learning

Performance with Relational Embedding Data Augmentation. In _SIGMOD_ . 1504–
1517.

[58] Erkang Zhu, Dong Deng, Fatemeh Nargesian, and Renée J. Miller. 2019. JOSIE:

Overlap Set Similarity Search for Finding Joinable Tables in Data Lakes. In
_SIGMOD_ . 847–864.

[59] Erkang Zhu, Fatemeh Nargesian, Ken Q. Pu, and Renée J. Miller. 2016. LSH

Ensemble: Internet-Scale Domain Search. _Proc. VLDB Endow._ 9, 12 (2016), 1185–
1196.

1.00

0.98

0.96

0.94

0.92

0.90

**B** **COMPARING DIFFERENT OPERATORS**

**B.1** **Augmentation Operators**

To find the most effective augmentation operator used in pretraining (Section 3.3) on the SANTOS Small benchmark, we conduct
experiments comparing the MAP@k scores of different op’s, shown
in Figure 12. Specifically, we experiment with augmentation operators at different table levels, including some of the operators listed
in Table 1:

**Cell-Level:**

  - drop_cell: drops a random cell in a column

**Row-Level:**

  - sample_row: samples a random percentage of the rows

  - sample_row_ordered: samples random percentage of the
rows, while preserving the original order of the rows

  - shuffle_row: shuffles the row order

**Column-Level:**

  - shuffle_col: shuffles the column order

  - drop_col: drops a random subset of column

  - drop_nan_col: drops columns consisting mostly of NaN’s

  - drop_num_col: drops a random subset of numeric columns

From this ablation study, we find that the column-level operator
drop_col leads to the highest MAP@k of 98%, and thus conduct the
effectiveness experiments with the drop_col op.

**B.2** **Sampling Methods**

1.00

0.98

0.96

0.94

0.92

0.90

Sampling Methods

**Figure** **13:** **MAP@10** **results** **on** **SANTOS** **Small** **benchmark**
**using different sampling methods.**

We also conduct an empirical study comparing different sampling methods to find the method that best preserves the most
meaningful tokens in table preprocessing. Specifically, we experiment with the following sampling methods, categorized by the
level of the table. Note that all methods preserve the original order
of the tokens/cells/rows, while taking unique samples:

**Column-Based, Token-Level:**

  - head: sample first N tokens

  - random: randomly sample tokens

  - everyN: sample every Nth token

  - uniform: sample most frequently-occurring tokens

  - tfidf_token: sample tokens with highest TF-IDF

  - alphaHead: sample first N tokens sorted alphabetically scores

**Column-Based, Cell-Level:**

  - tfidf_entity: sample cells in a column with highest average
TF-IDF scores over its tokens

![](../images/source-p15-1.png)

**Row-Level:**

  - tfidf_row: samples rows with highest average TF-IDF scores
over tokens in a row

  - row_ordered: sample and serialize tokens in a row

For the design space listed in Section A, we reach the following
conclusions from the results shown in Figure 13:

**Row-ordered vs. column-ordered:** Out of all the sampling methods, the only row-ordered method is “row_ordered" (tfidf_row is
column-ordered but selects cells based on the highest average TFIDF score across the row). The column-ordered methods outperform
row_ordered, with the highest column-ordered method tfidf_entity
achieving a MAP@k of 99.3% while row_ordered has a MAP@k of
97.9%, thus confirming the original hypothesis.

**Token/cell scoring functions:** So far we have experimented with
simple scoring functions (e.g. head, random), with the most complex
scoring function being TF-IDF. However, we can see that the TFIDF-based methods, specifically tfidf_entity performs the best.

**Deterministic** **vs.** **non-deterministic:** All methods except for
“random" are deterministic. Since the best-performing deterministic

method, tfidf_entity, outperforms the non-deterministic method
“random" (which achieves a MAP@k of 97.3%) we conclude that

deterministic methods are more effective.

**Row alignment:** Methods tfidf_row and row-ordered preserve
the row alignment. We can see that column alignment is still more
effective, but this design space requires further experimentation.

All in all, this ablation study on the SANTOS Small benchmark
shows that the sampling method tfidf_entity performs the best, with
a MAP@k of 99.3%. Thus, we conduct our effectiveness experiments
on the SANTOS Small benchmark with tfidf_entity as the sampling
method.

**C** **IN-DEPTH ANALYSIS ON EFFECTIVENESS**

Similar to the in-depth analyses conducted for SANTOS Small
benchmark, shown in Figure 9, we conduct experiments on both
TUS benchmarks to analyze Starmie’s performance compared to
the baselines SATO and Sherlock. With the same three analyses per
benchmark, and the same division of tables into 5 buckets, we first
explore the MAP@k results on the TUS Small benchmark. In Figure
14, Starmie again outperforms the baselines and is robust to data
containing large numbers of columns, rows, and high percentage
of numeric columns. The baselines also show relatively consistent
results across all buckets in the three analyses, which can be attributed to the fact that the TUS Small benchmark is derived from only
10 seed tables, and thus may not exhibit much heterogeneity. This
hypothesis requires further analysis.

Conducting the same analyses on the TUS Large benchmark, we
see in Figure 15 that Starmie also outperforms the baselines and
is consistent across all buckets. On this larger benchmark, even
when the baselines’ MAP@k performance drops as the number of
rows increases or as the percentage of numeric columns increases,
Starmie MAP@k remains consistently high, proving again that
Starmie performs well across tables of various sizes and columns
of different types.

**D** **FULL RESULTS FOR EFFICIENCY**
**EXPERIMENTS**

**D.1** **Efficiency Techniques impact on**
**Performance**

**Table** **8:** **Efficiency** **Techniques’** **impact** **on** **query** **time** **and**
**performance on the SANTOS labeled benchmark**

Method Technique MAP@10 P@10 R@10 Q. Time (sec)

Starmie Linear 0.993 0.984 0.737 96
Pruning 0.993 0.984 0.737 61
LSH Index 0.932 0.780 0.580 12
HNSW Index 0.945 0.810 0.606 4

SATO Linear 0.878 0.806 0.594 252
Pruning 0.878 0.806 0.594 125
LSH Index 0.818 0.712 0.528 89
HNSW Index 0.730 0.520 0.378 69

Sherlock Linear 0.782 0.672 0.493 264
Pruning 0.782 0.672 0.493 145
LSH Index 0.737 0.612 0.449 100
HNSW Index 0.705 0.550 0.406 120

SingleCol Linear 0.891 0.798 0.588 108
Pruning 0.891 0.798 0.588 100
LSH Index 0.801 0.538 0.406 11
HNSW Index 0.803 0.550 0.418 2

As we experiment with different efficiency techniques in Section
5.3, we also explore their effects on not only the runtimes but also
the effectiveness scores. Table 5 explores the different efficiency
techniques for the Starmie method, showing that they lead to great
speedup while preserving the Starmie performance. In Table 8, we
expand on this experiment and apply the efficiency techniques to
other embeddings, specifically those of the baselines SATO, Sherlock, and SingleCol. We see that the Pruning technique speeds up
the query time by 1.1-2X, while consistently preserving the performance scores perfectly. For indexing techniques, LSH index and
HNSW index speed up the query times by 2.6-10X and 2-24X, respectively. Even with the fastest speedup from HNSW index, the
baselines SATO and Sherlock are still slower than Starmie while
having worse performance scores. As expected, SingleCol is faster
as it does not have the cost from the table context. However, even
with the fastest query times from the approximation technique
HNSW index, Starmie still outperforms all baselines.

**D.2** **k-Scalability on WDC Benchmark**
