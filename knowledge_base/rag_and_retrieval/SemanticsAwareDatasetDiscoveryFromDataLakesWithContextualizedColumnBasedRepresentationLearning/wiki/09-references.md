[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# References and Appendix: Operators, Sampling, Effectiveness and Efficiency Details
**In one sentence:** This chunk lists references [36]–[59] and reports appendix ablations showing column-level `drop_col` augmentation reaches 98% MAP@k, `tfidf_entity` sampling reaches 99.3% MAP@k on SANTOS Small, and Table 8 efficiency trade-offs where pruning preserves scores while LSH/HNSW indexes trade small effectiveness drops for large speedups.
## Key points
- Column-level augmentation operator `drop_col` leads to the highest MAP@k of 98% on the SANTOS Small benchmark, so effectiveness experiments use `drop_col`.
- Column-based cell-level sampling method `tfidf_entity` performs best on SANTOS Small with MAP@k of 99.3%, so effectiveness experiments use `tfidf_entity`.
- Column-ordered methods outperform the only row-ordered method `row_ordered` (99.3% for `tfidf_entity` vs 97.9% for `row_ordered`), confirming the column-ordered hypothesis.
- Among scoring/sampling choices, TF-IDF-based methods perform best, and the best deterministic method `tfidf_entity` beats non-deterministic `random` (97.3%), so deterministic methods are judged more effective.
- On TUS Small and TUS Large, Starmie outperforms SATO and Sherlock and stays robust across buckets of column count, row count, and numeric-column percentage, while baselines drop on TUS Large as rows or numeric percentage increase.
- On SANTOS, Pruning preserves MAP@10/P@10/R@10 exactly while speeding query time 1.1–2X; LSH Index speeds up 2.6–10X and HNSW Index 2–24X with effectiveness drops, and even with HNSW Starmie still outperforms all baselines.
---
## References [36]–[59]
**Covers:** References [36]–[59]

Cited background sources include:

- [36] Suvodeep Mazumdar and Ziqi Zhang. 2016. Visualizing Semantic Table Annotations with TableMiner+. In *ISWC*, Vol. 1690.
- [37] Renée J. Miller. 2018. Open Data Integration. *Proc. VLDB Endow.* 11, 12 (2018), 2130–2139.
- [38] Renée J. Miller, Fatemeh Nargesian, Erkang Zhu, Christina Christodoulakis, Ken Q. Pu, and Periklis Andritsos. 2018. Making Open Data Transparent: Data Discovery on Open Data. *IEEE Data Eng. Bull.* 41, 2 (2018), 59–70.
- [39] Fatemeh Nargesian, Erkang Zhu, Renée J. Miller, Ken Q. Pu, and Patricia C. Arocena. 2019. Data Lake Management: Challenges and Opportunities. *Proc. VLDB Endow.* 12, 12 (2019), 1986–1989.
- [40] Fatemeh Nargesian, Erkang Zhu, Ken Q. Pu, and Renée J. Miller. 2018. Table Union Search on Open Data. *Proc. VLDB Endow.* 11, 7 (2018), 813–825.
- [41] Masayo Ota, Heiko Mueller, Juliana Freire, and Divesh Srivastava. 2020. Data Driven Domain Discovery for Structured Datasets. *Proc. VLDB Endow.* 13, 7 (2020), 953–965.
- [42] Nils Reimers and Iryna Gurevych. 2019. Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks. In *EMNLP*. Association for Computational Linguistics, 3980–3990.
- [43] Aécio S. R. Santos, Aline Bessa, Christopher Musco, and Juliana Freire. 2022. A Sketch-based Index for Correlated Dataset Search. In *ICDE*. 2928–2941.
- [44] Anish Das Sarma, Lujun Fang, Nitin Gupta, Alon Y. Halevy, Hongrae Lee, Fei Wu, Reynold Xin, and Cong Yu. 2012. Finding related tables. In *SIGMOD*. 817–828.
- [45] Yoshihiko Suhara, Jinfeng Li, Yuliang Li, Dan Zhang, Çagatay Demiralp, Chen Chen, and Wang-Chiew Tan. 2022. Annotating Columns with Pre-trained Language Models. In *SIGMOD*. 1493–1503.
- [46] Ashish Vaswani, Noam Shazeer, Niki Parmar, Jakob Uszkoreit, Llion Jones, Aidan N. Gomez, Lukasz Kaiser, and Illia Polosukhin. 2017. Attention is All you Need. In *NeurIPS*. 5998–6008.
- [47] Petros Venetis, Alon Y. Halevy, Jayant Madhavan, Marius Pasca, Warren Shen, Fei Wu, Gengxin Miao, and Chung Wu. 2011. Recovering Semantics of Tables on the Web. *Proc. VLDB Endow.* 4, 9 (2011), 528–538.
- [48] Daheng Wang, Prashant Shiralkar, Colin Lockard, Binxuan Huang, Xin Luna Dong, and Meng Jiang. 2021. TCN: Table Convolutional Network for Web Table Interpretation. In *WWW*. 4020–4032.
- [49] Jin Wang, Chunbin Lin, and Carlo Zaniolo. 2019. MF-Join: Efficient Fuzzy String Similarity Join with Multi-level Filtering. In *ICDE*. 386–397.
- [50] Thomas Wolf, Lysandre Debut, Victor Sanh, and et al. 2020. Transformers: State-of-the-Art Natural Language Processing. In *EMNLP*. 38–45.
- [51] Jiacheng Wu, Yong Zhang, Jin Wang, Chunbin Lin, Yingjia Fu, and Chunxiao Xing. 2019. Scalable Metric Similarity Join Using MapReduce. In *ICDE*. 1662–1665.
- [52] Mohamed Yakout, Kris Ganjam, Kaushik Chakrabarti, and Surajit Chaudhuri. 2012. InfoGather: entity augmentation and attribute discovery by holistic matching with web tables. In *SIGMOD*. ACM, 97–108.
- [53] Pengcheng Yin, Graham Neubig, Wen-tau Yih, and Sebastian Riedel. 2020. TaBERT: Pretraining for Joint Understanding of Textual and Tabular Data. In *ACL*. 8413–8426.
- [54] Dan Zhang, Yoshihiko Suhara, Jinfeng Li, Madelon Hulsebos, Çagatay Demiralp, and Wang-Chiew Tan. 2020. Sato: Contextual Semantic Type Detection in Tables. *PVLDB* 13, 11 (2020), 1835–1848.
- [55] Yi Zhang and Zachary G. Ives. 2020. Finding Related Tables in Data Lakes for Interactive Data Science. In *SIGMOD*. 1951–1966.
- [56] Ziqi Zhang. 2017. Effective and efficient Semantic Table Interpretation using TableMiner [+]. *Semantic Web* 8, 6 (2017), 921–957.
- [57] Zixuan Zhao and Raul Castro Fernandez. 2022. Leva: Boosting Machine Learning Performance with Relational Embedding Data Augmentation. In *SIGMOD*. 1504–1517.
- [58] Erkang Zhu, Dong Deng, Fatemeh Nargesian, and Renée J. Miller. 2019. JOSIE: Overlap Set Similarity Search for Finding Joinable Tables in Data Lakes. In *SIGMOD*. 847–864.
- [59] Erkang Zhu, Fatemeh Nargesian, Ken Q. Pu, and Renée J. Miller. 2016. LSH Ensemble: Internet-Scale Domain Search. *Proc. VLDB Endow.* 9, 12 (2016), 1185–1196.

The chunk header fragment is *"...duction to information retrieval_. Cambridge University Press."*

## B.1 Augmentation Operators
**Covers:** Appendix B.1

To find the most effective augmentation operator used in pretraining (Section 3.3) on the SANTOS Small benchmark, the authors compare MAP@k scores of different operators, shown in Figure 12. Tested operators, including some listed in Table 1, are:

**Cell-Level:**

- drop_cell: drops a random cell in a column

**Row-Level:**

- sample_row: samples a random percentage of the rows
- sample_row_ordered: samples random percentage of the rows, while preserving the original order of the rows
- shuffle_row: shuffles the row order

**Column-Level:**

- shuffle_col: shuffles the column order
- drop_col: drops a random subset of column
- drop_nan_col: drops columns consisting mostly of NaN's
- drop_num_col: drops a random subset of numeric columns

Verbatim finding:

> "From this ablation study, we find that the column-level operator drop_col leads to the highest MAP@k of 98%, and thus conduct the effectiveness experiments with the drop_col op."

## B.2 Sampling Methods
**Covers:** Appendix B.2, Figure 13

The authors compare sampling methods to find the method that best preserves the most meaningful tokens in table preprocessing. All methods preserve the original order of tokens/cells/rows, while taking unique samples:

**Column-Based, Token-Level:**

- head: sample first N tokens
- random: randomly sample tokens
- everyN: sample every Nth token
- uniform: sample most frequently-occurring tokens
- tfidf_token: sample tokens with highest TF-IDF
- alphaHead: sample first N tokens sorted alphabetically scores

**Column-Based, Cell-Level:**

- tfidf_entity: sample cells in a column with highest average TF-IDF scores over its tokens

**Row-Level:**

- tfidf_row: samples rows with highest average TF-IDF scores over tokens in a row
- row_ordered: sample and serialize tokens in a row

![MAP@10 results on SANTOS Small benchmark using different sampling methods](images/source-p15-1.png)

Figure caption in chunk: "**Figure 13:** **MAP@10** **results** **on** **SANTOS** **Small** **benchmark** **using different sampling methods.**"

Conclusions stated for the design space in Section A:

- **Row-ordered vs. column-ordered:** "Out of all the sampling methods, the only row-ordered method is 'row_ordered' (tfidf_row is column-ordered but selects cells based on the highest average TFIDF score across the row). The column-ordered methods outperform row_ordered, with the highest column-ordered method tfidf_entity achieving a MAP@k of 99.3% while row_ordered has a MAP@k of 97.9%, thus confirming the original hypothesis."
- **Token/cell scoring functions:** TF-IDF-based methods perform best; "specifically tfidf_entity performs the best."
- **Deterministic vs. non-deterministic:** "All methods except for 'random' are deterministic. Since the best-performing deterministic method, tfidf_entity, outperforms the non-deterministic method 'random' (which achieves a MAP@k of 97.3%) we conclude that deterministic methods are more effective."
- **Row alignment:** "Methods tfidf_row and row-ordered preserve the row alignment. We can see that column alignment is still more effective, but this design space requires further experimentation."

Verbatim conclusion:

> "All in all, this ablation study on the SANTOS Small benchmark shows that the sampling method tfidf_entity performs the best, with a MAP@k of 99.3%. Thus, we conduct our effectiveness experiments on the SANTOS Small benchmark with tfidf_entity as the sampling method."

## C In-depth Analysis on Effectiveness
**Covers:** Appendix C, Figures 14–15

Similar to the in-depth analyses for SANTOS Small in Figure 9, the authors run the same three analyses per benchmark with tables divided into 5 buckets on both TUS benchmarks, comparing Starmie to baselines SATO and Sherlock:

- TUS Small (Figure 14): "Starmie again outperforms the baselines and is robust to data containing large numbers of columns, rows, and high percentage of numeric columns. The baselines also show relatively consistent results across all buckets in the three analyses, which can be attributed to the fact that the TUS Small benchmark is derived from only 10 seed tables, and thus may not exhibit much heterogeneity. This hypothesis requires further analysis."
- TUS Large (Figure 15): "Starmie also outperforms the baselines and is consistent across all buckets. On this larger benchmark, even when the baselines' MAP@k performance drops as the number of rows increases or as the percentage of numeric columns increases, Starmie MAP@k remains consistently high, proving again that Starmie performs well across tables of various sizes and columns of different types."

## D.1 Efficiency Techniques impact on Performance
**Covers:** Appendix D.1, Table 8

Table 8 title in chunk: "**Table 8:** **Efficiency Techniques' impact on query time and performance on the SANTOS labeled benchmark**"

| Method | Technique | MAP@10 | P@10 | R@10 | Q. Time (sec) |
|---|---|---:|---:|---:|---:|
| Starmie | Linear | 0.993 | 0.984 | 0.737 | 96 |
| Starmie | Pruning | 0.993 | 0.984 | 0.737 | 61 |
| Starmie | LSH Index | 0.932 | 0.780 | 0.580 | 12 |
| Starmie | HNSW Index | 0.945 | 0.810 | 0.606 | 4 |
| SATO | Linear | 0.878 | 0.806 | 0.594 | 252 |
| SATO | Pruning | 0.878 | 0.806 | 0.594 | 125 |
| SATO | LSH Index | 0.818 | 0.712 | 0.528 | 89 |
| SATO | HNSW Index | 0.730 | 0.520 | 0.378 | 69 |
| Sherlock | Linear | 0.782 | 0.672 | 0.493 | 264 |
| Sherlock | Pruning | 0.782 | 0.672 | 0.493 | 145 |
| Sherlock | LSH Index | 0.737 | 0.612 | 0.449 | 100 |
| Sherlock | HNSW Index | 0.705 | 0.550 | 0.406 | 120 |
| SingleCol | Linear | 0.891 | 0.798 | 0.588 | 108 |
| SingleCol | Pruning | 0.891 | 0.798 | 0.588 | 100 |
| SingleCol | LSH Index | 0.801 | 0.538 | 0.406 | 11 |
| SingleCol | HNSW Index | 0.803 | 0.550 | 0.418 | 2 |

Stated interpretation:

- Table 5 covers efficiency techniques for Starmie, "showing that they lead to great speedup while preserving the Starmie performance"; Table 8 expands the experiment to SATO, Sherlock, and SingleCol embeddings.
- "We see that the Pruning technique speeds up the query time by 1.1-2X, while consistently preserving the performance scores perfectly."
- "For indexing techniques, LSH index and HNSW index speed up the query times by 2.6-10X and 2-24X, respectively."
- "Even with the fastest speedup from HNSW index, the baselines SATO and Sherlock are still slower than Starmie while having worse performance scores."
- "As expected, SingleCol is faster as it does not have the cost from the table context. However, even with the fastest query times from the approximation technique HNSW index, Starmie still outperforms all baselines."
