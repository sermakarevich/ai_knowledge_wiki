# For Task 1, we can see

For Task 1, we can see that the neural approach gets a much
better nDCG results than the Terrie-BM25 counterpart (0.852 vs.
0.551). It should be noted that this is not a fair comparison since we
used the default configuration for the Terrie-BM25 approach, which
obtains poor results on Japanese (due to non-Japanese specific preprocessing), thus significantly penalizing the averaged metric across
the overall data. The neural approach obtains nDCG scores in the
interval (0.840, 0.857), which are comparable across languages.

For the other two classification tasks, the BERT-based MLP classifier obtains results that are clearly better for English than for
Spanish and Japanese (e.g., for Task 2, compare the F1 for English
and Spanish, 0.685 vs. 0.580). In the future, we will investigate the
reason(s) for these substantial differences. In Task 3, the results are
still favorable to English but with smaller differences, half the size
compared to the difference seen in Task 2.

In all three tasks, but especially on classification tasks 2 and 3,
we can see that there is a large room for improvement on top of
the baseline models.

[8https://huggingface.co/sentence-transformers/all-mpnet-base-v1](https://huggingface.co/sentence-transformers/all-mpnet-base-v1)
[9https://www.sbert.net/docs/training/overview.html](https://www.sbert.net/docs/training/overview.html)
[10https://github.com/terrier-org/terrier-core](https://github.com/terrier-org/terrier-core)
[11https://huggingface.co/bert-base-multilingual-uncased](https://huggingface.co/bert-base-multilingual-uncased)

Shopping Queries Dataset

Product Search, Benchmark Paper,

**Table 4: nDCG and Micro F1 baselines scores on the public test for all the tasks.**

|Task|Model|Metric|Public Test|English|Spanish|Japanese|
|---|---|---|---|---|---|---|
|**T1**|BM25 (all locales together)<br>Fine-Tuned Cross-Encoder (EN) and MPNet (ES,JP)|nDCG|0.563<br>0.852|0.675<br>0.857|0.697<br>0.849|0.136<br>0.840|
|**T2**|Frozen BERT MLP Classifer|Micro F1|0.656|0.685|0.580|0.595|
|**T3**|Frozen BERT MLP Classifer|Micro F1|0.780|0.795|0.757|0.737|

e-commerce platforms. In _Proceedings of the 13th International Conference on Web_
_Search and Data Mining_ . 7–15.

[2] Payal Bajaj, Daniel Campos, Nick Craswell, Li Deng, Jianfeng Gao, Xiaodong

Liu, Rangan Majumder, Andrew McNamara, Bhaskar Mitra, Tri Nguyen, Mir
Rosenberg, Xia Song, Alina Stoica, Saurabh Tiwary, and Tong Wang. 2016. MS
MARCO: A Human Generated MAchine Reading COmprehension Dataset. [https:](https://doi.org/10.48550/ARXIV.1611.09268)
[//doi.org/10.48550/ARXIV.1611.09268](https://doi.org/10.48550/ARXIV.1611.09268)

[3] Mustafa Bilgic and Paul N. Bennett. 2012. Active Query Selection for Learning

Rankers. In _ACM SIGIR Conference on Research and Development in Information_
_Retrieval_ . [http://www.cs.iit.edu/~ml/pdfs/bilgic-sigir12.pdf](http://www.cs.iit.edu/~ml/pdfs/bilgic-sigir12.pdf)

[4] Nurendra Choudhary, Nikhil Rao, Sumeet Katariya, Karthik Subbian, and Chan
dan K. Reddy. 2022. ANTHEM: Attentive Hyperbolic Entity Model for Product
Search. In _Proceedings_ _of_ _the_ _Fifteenth_ _ACM_ _International_ _Conference_ _on_ _Web_
_Search and Data Mining_ (Virtual Event, AZ, USA) _(WSDM ’22)_ . Association for
Computing Machinery, New York, NY, USA, 161–171. [https://doi.org/10.1145/](https://doi.org/10.1145/3488560.3498456)
[3488560.3498456](https://doi.org/10.1145/3488560.3498456)

[5] Nurendra Choudhary, Nikhil Rao, Karthik Subbian, and Chandan K. Reddy. 2022.

Graph-based Multilingual Language Model: Leveraging Product Relations for
Search Relevance. In _Proceedings of the 21th ACM SIGKDD international conference_
_on_ _knowledge_ _discovery_ _and_ _data_ _mining_ (Washington, DC, USA) _(KDD_ _’22)_ .
Association for Computing Machinery.

[6] Nick Craswell, Bhaskar Mitra, Emine Yilmaz, Daniel Campos, Ellen M Voorhees,

and Ian Soboroff. 2021. TREC deep learning track: Reusable test collections in the
large data regime. In _Proceedings of the 44th International ACM SIGIR Conference_
_on Research and Development in Information Retrieval_ . 2369–2375.

[7] Kalervo Järvelin and Jaana Kekäläinen. 2002. Cumulated gain-based evaluation

of IR techniques. _ACM Transactions on Information Systems_ 20(4) (2002), 422–446.

[8] Jacob Devlin Ming-Wei Chang Kenton and Lee Kristina Toutanova. 2019. BERT:

![](../images/source-p5-1.png)

**Figure 1: MLP classifier whose input is the concatenation of**
**the representations provided by BERT multilingual base for**
**the query and title of the product.**

**5** **CONCLUSION**

In this paper, we introduce the Shopping Queries Dataset, a large–
scale benchmark to improve the state-of-the-art algorithms for ecommerce product search. We first provide details about the dataset
content and its main statistics. Then, we explain three evaluation
tasks, which are the ones proposed in the KDDCup’22 challenge,
and we provide some initial results from various baselines for reference. We hope the release of this dataset will spur research from the
machine learning and data mining communities into developing
scalable and high performing models for product search.

**REFERENCES**

[1] Aman Ahuja, Nikhil Rao, Sumeet Katariya, Karthik Subbian, and Chandan K

Reddy. 2020. Language-agnostic representation learning for product search on

Pre-training of Deep Bidirectional Transformers for Language Understanding. In
_Proceedings of NAACL-HLT_ . 4171–4186.

[9] Diederik P Kingma and Jimmy Ba. 2015. ADAM: A Method for Stochastic
Optimization. In _ICLR (Poster)_ .

[10] Craig Macdonald, Richard McCreadie, Rodrygo LT Santos, and Iadh Ounis. 2012.

From puppy to maturity: Experiences in developing Terrier. _Proc. of OSIR at SIGIR_
(2012), 60–63.

[11] Julian McAuley, Rahul Pandey, and Jure Leskovec. 2015. Inferring networks

of substitutable and complementary products. In _Proceedings of the 21th ACM_
_SIGKDD international conference on knowledge discovery and data mining_ . 785–
794.

[12] Tri Nguyen, Mir Rosenberg, Xia Song, Jianfeng Gao, Saurabh Tiwary, Rangan

Majumder, and Li Deng. 2016. MS MARCO: A human generated machine reading
comprehension dataset. In _CoCo@ NIPS_ .

[13] Andrea Papenmeier, Dagmar Kern, Daniel Hienert, Alfred Sliwa, Ahmet Aker,

and Norbert Fuhr. 2021. Dataset of Natural Language Queries for E-Commerce.
_Proceedings of the 2021 Conference on Human Information Interaction and Retrieval_
(2021).

[14] Nils Reimers and Iryna Gurevych. 2019. Sentence-BERT: Sentence Embeddings

using Siamese BERT-Networks. In _Proceedings of the 2019 Conference on Empirical_
_Methods in Natural Language Processing and the 9th International Joint Conference_
_on Natural Language Processing (EMNLP-IJCNLP)_ . 3982–3992.

[15] Keisuke Sakaguchi, Ronan Le Bras, Chandra Bhagavatula, and Yejin Choi. 2020.

Winogrande: An adversarial winograd schema challenge at scale. In _Proceedings_
_of the AAAI Conference on Artificial Intelligence_, Vol. 34. 8732–8740.

[16] Kaitao Song, Xu Tan, Tao Qin, Jianfeng Lu, and Tie-Yan Liu. 2020. Mpnet:

Masked and permuted pre-training for language understanding. _Advances in_
_Neural Information Processing Systems_ 33 (2020), 16857–16867.

[17] C. J. Van Rijsbergen. 1979. _Information Retrieval_ (2 ed.). Butterworth-Heinemann.
