# FLOPS

# FLOPS



**Figure** **2:** **Performance** **vs** **average** **document** **length** **(num-**
**ber** **of** **non-zero** **dimensions** **in** **document** **representations)**
**for** **SPLADE-doc** **models** **trained** **with** **different** **regulariza-**
**tion strength** _𝜆𝑑_ **on MS MARCO.**


32 _._ 0


31 _._ 5


31 _._ 0


30 _._ 5


30 _._ 0



29 _._ 5


29 _._ 0


|SPL|ADE-doc|Col3|Col4|Col5|
|---|---|---|---|---|
||||||
||||||
||||||
||||||
||||||
||||||



50 100 150 200
avg. document length (# of non-zero entries)

**Table** **2:** **NDCG@10** **results** **on** **BEIR** **(subset** **containing** **all**
**the readily available datasets).**

|Baselines SPLADE<br>Corpus<br>ColBERT BM25 TAS-B sum [8] max distil|SPLADE|
|---|---|
|Corpus<br>Baselines<br>SPLADE<br>ColBERT BM25 TAS-B sum [8] max distil|sum [8] max distil|
|MS MARCO<br>0.425<br>0.228<br>0.408<br>ArguAna<br>0.233<br>0.315<br>0.427<br>Climate-FEVER<br>0.184<br>0.213<br>0.228<br>DBPedia<br>0.392<br>0.273<br>0.384<br>FEVER<br>0.771<br>0.753<br>0.700<br>FiQA-2018<br>0.317<br>0.236<br>0.300<br>HotpotQA<br>0.593<br>0.603<br>0.584<br>NFCorpus<br>0.305<br>0.325<br>0.319<br>NQ<br>**0.524**<br>0.329<br>0.463<br>Quora<br>**0.854**<br>0.789<br>0.835<br>SCIDOCS<br>0.145<br>**0.158** 0.149<br>SciFact<br>0.671<br>0.665<br>0.643<br>TREC-COVID<br>0.677<br>0.656<br>0.481<br>Touché-2020 (v1)<br>0.275<br>**0.614** 0.173|0.387<br>0.402 **0.433**<br>0.447<br>0.439 **0.479**<br>0.162<br>0.199 **0.235**<br>0.343<br>0.366 **0.435**<br>0.728<br>0.730 **0.786**<br>0.258<br>0.287 **0.336**<br>0.635<br>0.636 **0.684**<br>0.311<br>0.313 **0.334**<br>0.438<br>0.469 0.521<br>0.829<br>0.835 0.838<br>0.141<br>0.145 **0.158**<br>0.626<br>0.628 **0.693**<br>0.655<br>0.673 **0.710**<br>0.289<br>0.316 0.364|
|Avg. all<br>0.455<br>0.440<br>0.435<br>Avg. zero-shot<br>0.457<br>0.456<br>0.437<br>Best on dataset<br>2<br>2<br>0|0.446<br>0.460 **0.500**<br>0.451<br>0.464 **0.506**<br>0<br>0<br>**11**|



values of FLOPS (0 _._ 368 MRR@10 for ≈ 4 FLOPS), but are still very
efficient in low regime (0 _._ 35 MRR for ≈ 0.3 FLOPS). Furthermore,
DistilSPLADE-max is able to outperform all other methods in most
datasets of the BEIR benchmark (cf Table 2).


**5** **CONCLUSION**

In this paper, we have built on the SPLADE model by reconsidering
its pooling mechanism, and by using standard training techniques
such as distillation for neural IR models. Our experiments have
shown that the max pooling technique indeed provides a substantial
improvement. Secondly, the document encoder is an interesting
model for faster retrieval conditions. Finally, the distilled SPLADE
model leads to close to state-of-the-art models on MS MARCO and
TREC DL 2019, while clearly outperforming recent dense models
on zero-shot evaluation.


**REFERENCES**

[1] Yang Bai, Xiaoguang Li, Gang Wang, Chaoliang Zhang, Lifeng Shang, Jun Xu,

Zhaowei Wang, Fangshan Wang, and Qun Liu. 2020. SparTerm: Learning Termbased Sparse Representation for Fast Text Retrieval. [arXiv:2010.00768 [cs.IR]](https://arxiv.org/abs/2010.00768)

[2] Leonid Boytsov. 2018. _Efficient and Accurate Non-Metric k-NN Search with Appli-_

_cations to Text Matching_ . Ph.D. Dissertation. Carnegie Mellon University.

[3] Nick Craswell, Bhaskar Mitra, Emine Yilmaz, Daniel Campos, and Ellen M

Voorhees. 2020. Overview of the trec 2019 deep learning track. _arXiv preprint_
_arXiv:2003.07820_ (2020).

[4] Zhuyun Dai and Jamie Callan. 2019. Context-Aware Sentence/Passage Term

Importance Estimation For First Stage Retrieval. [arXiv:1910.10687 [cs.IR]](https://arxiv.org/abs/1910.10687)

[5] Zhuyun Dai and Jamie Callan. 2020. _Context-Aware Document Term Weighting_

_for Ad-Hoc Search_ . Association for Computing Machinery, New York, NY, USA,
1897–1907. [https://doi.org/10.1145/3366423.3380258](https://doi.org/10.1145/3366423.3380258)

[6] Zhuyun Dai and Jamie Callan. 2020. _Context-Aware Term Weighting For First_

_Stage Passage Retrieval_ . Association for Computing Machinery, New York, NY,
USA, 1533–1536. [https://doi.org/10.1145/3397271.3401204](https://doi.org/10.1145/3397271.3401204)

[7] Jacob Devlin, Ming-Wei Chang, Kenton Lee, and Kristina Toutanova. 2018. BERT:

Pre-training of Deep Bidirectional Transformers for Language Understanding.
_CoRR_ abs/1810.04805 (2018). [arXiv:1810.04805](https://arxiv.org/abs/1810.04805) [http://arxiv.org/abs/1810.04805](http://arxiv.org/abs/1810.04805)




[8] Thibault Formal, Benjamin Piwowarski, and Stéphane Clinchant. 2021. SPLADE:

Sparse Lexical and Expansion Model for First Stage Ranking. In _Proceedings_
_of_ _the_ _44th_ _International_ _ACM_ _SIGIR_ _Conference_ _on_ _Research_ _and_ _Development_
_in_ _Information_ _Retrieval_ (Virtual Event, Canada) _(SIGIR_ _’21)_ . Association for
Computing Machinery, New York, NY, USA, 2288–2292. [https://doi.org/10.1145/](https://doi.org/10.1145/3404835.3463098)
[3404835.3463098](https://doi.org/10.1145/3404835.3463098)

[9] Luyu Gao, Zhuyun Dai, and Jamie Callan. 2021. COIL: Revisit Exact Lexical Match

in Information Retrieval with Contextualized Inverted List. In _Proceedings of the_
_2021 Conference of the North American Chapter of the Association for Computa-_
_tional Linguistics: Human Language Technologies_ . Association for Computational
Linguistics, Online, 3030–3042. [https://doi.org/10.18653/v1/2021.naacl-main.241](https://doi.org/10.18653/v1/2021.naacl-main.241)

[10] Kelvin Guu, Kenton Lee, Zora Tung, Panupong Pasupat, and Ming-Wei

Chang. 2020. REALM: Retrieval-Augmented Language Model Pre-Training.
[arXiv:2002.08909 [cs.CL]](https://arxiv.org/abs/2002.08909)

[11] Sebastian Hofstätter, Sheng-Chieh Lin, Jheng-Hong Yang, Jimmy Lin, and Allan

Hanbury. 2021. Efficiently Teaching an Effective Dense Retriever with Balanced
Topic Aware Sampling. In _Proc. of SIGIR_ .

[12] Sebastian Hofstätter, Sophia Althammer, Michael Schröder, Mete Sertkan, and

Allan Hanbury. 2020. Improving Efficient Neural Ranking Models with CrossArchitecture Knowledge Distillation. [arXiv:2010.02666 [cs.IR]](https://arxiv.org/abs/2010.02666)

[13] Vladimir Karpukhin, Barlas Oğuz, Sewon Min, Patrick Lewis, Ledell Wu, Sergey

Edunov, Danqi Chen, and Wen tau Yih. 2020. Dense Passage Retrieval for OpenDomain Question Answering. [arXiv:2004.04906 [cs.CL]](https://arxiv.org/abs/2004.04906)

[14] Omar Khattab and Matei Zaharia. 2020. ColBERT: Efficient and Effective Passage

Search via Contextualized Late Interaction over BERT. In _Proceedings of the 43rd_
_International ACM SIGIR Conference on Research and Development in Information_
_Retrieval_ (Virtual Event, China) _(SIGIR ’20)_ . Association for Computing Machinery,
New York, NY, USA, 39–48. [https://doi.org/10.1145/3397271.3401075](https://doi.org/10.1145/3397271.3401075)

[15] Siu Kwan Lam, Antoine Pitrou, and Stanley Seibert. 2015. Numba: A llvm-based

python jit compiler. In _Proceedings of the Second Workshop on the LLVM Compiler_
_Infrastructure in HPC_ . 1–6.

[16] Sheng-Chieh Lin, Jheng-Hong Yang, and Jimmy Lin. 2021. In-Batch Negatives

for Knowledge Distillation with Tightly-Coupled Teachers for Dense Retrieval.
In _Proceedings of the 6th Workshop on Representation Learning for NLP (RepL4NLP-_
_2021)_ . Association for Computational Linguistics, Online, 163–173. [https://doi.](https://doi.org/10.18653/v1/2021.repl4nlp-1.17)
[org/10.18653/v1/2021.repl4nlp-1.17](https://doi.org/10.18653/v1/2021.repl4nlp-1.17)

[17] Sean MacAvaney, Franco Maria Nardini, Raffaele Perego, Nicola Tonellotto, Nazli

Goharian, and Ophir Frieder. 2020. Expansion via Prediction of Importance with
Contextualization. _Proceedings of the 43rd International ACM SIGIR Conference on_
_Research and Development in Information Retrieval_ (Jul 2020). [https://doi.org/10.](https://doi.org/10.1145/3397271.3401262)
[1145/3397271.3401262](https://doi.org/10.1145/3397271.3401262)

[18] Antonio Mallia, Omar Khattab, Torsten Suel, and Nicola Tonellotto. 2021. Learn
ing Passage Impacts for Inverted Indexes. In _Proceedings of the 44th International_
_ACM_ _SIGIR_ _Conference_ _on_ _Research_ _and_ _Development_ _in_ _Information_ _Retrieval_
(Virtual Event, Canada) _(SIGIR ’21)_ . Association for Computing Machinery, New
York, NY, USA, 1723–1727. [https://doi.org/10.1145/3404835.3463030](https://doi.org/10.1145/3404835.3463030)

[19] Rodrigo Nogueira and Kyunghyun Cho. 2019. Passage Re-ranking with BERT.

[arXiv:1901.04085 [cs.IR]](https://arxiv.org/abs/1901.04085)

[20] Rodrigo Nogueira and Jimmy Lin. 2019. From doc2query to docTTTTTquery.

[21] Rodrigo Nogueira, Wei Yang, Jimmy Lin, and Kyunghyun Cho. 2019. Document

Expansion by Query Prediction. [arXiv:1904.08375 [cs.IR]](https://arxiv.org/abs/1904.08375)

[22] Biswajit Paria, Chih-Kuan Yeh, Ian E. H. Yen, Ning Xu, Pradeep Ravikumar, and

Barnabás Póczos. 2020. Minimizing FLOPs to Learn Efficient Sparse Representations. [arXiv:2004.05665 [cs.LG]](https://arxiv.org/abs/2004.05665)

[23] Adam Paszke, Sam Gross, Francisco Massa, Adam Lerer, James Bradbury, Gregory

Chanan, Trevor Killeen, Zeming Lin, Natalia Gimelshein, Luca Antiga, et al. 2019.
PyTorch: An Imperative Style, High-Performance Deep Learning Library.. In
_NeurIPS_ .

[24] Yingqi Qu, Yuchen Ding, Jing Liu, Kai Liu, Ruiyang Ren, Wayne Xin Zhao,

Daxiang Dong, Hua Wu, and Haifeng Wang. 2021. RocketQA: An Optimized
Training Approach to Dense Passage Retrieval for Open-Domain Question Answering. In _Proceedings of the 2021 Conference of the North American Chapter_
_of_ _the_ _Association_ _for_ _Computational_ _Linguistics:_ _Human_ _Language_ _Technolo-_
_gies_ . Association for Computational Linguistics, Online, 5835–5847. [https:](https://doi.org/10.18653/v1/2021.naacl-main.466)
[//doi.org/10.18653/v1/2021.naacl-main.466](https://doi.org/10.18653/v1/2021.naacl-main.466)

[25] Nils Reimers and Iryna Gurevych. 2019. Sentence-BERT: Sentence Embeddings

using Siamese BERT-Networks. In _Proceedings_ _of_ _the_ _2019_ _Conference_ _on_ _Em-_
_pirical Methods in Natural Language Processing_ . Association for Computational
Linguistics. [http://arxiv.org/abs/1908.10084](http://arxiv.org/abs/1908.10084)

[26] Nandan Thakur, Nils Reimers, Andreas Rücklé, Abhishek Srivastava, and Iryna

Gurevych. 2021. BEIR: A Heterogenous Benchmark for Zero-shot Evaluation
of Information Retrieval Models. _CoRR_ abs/2104.08663 (2021). [arXiv:2104.08663](https://arxiv.org/abs/2104.08663)
[https://arxiv.org/abs/2104.08663](https://arxiv.org/abs/2104.08663)

[27] Zhengkai Tu, Wei Yang, Zihang Fu, Yuqing Xie, Luchen Tan, Kun Xiong, Ming

Li, and Jimmy Lin. 2020. Approximate Nearest Neighbor Search and Lightweight
Dense Vector Reranking in Multi-Stage Retrieval Architectures. In _Proceedings of_
_the 2020 ACM SIGIR on International Conference on Theory of Information Retrieval_ .
97–100.

[28] Thomas Wolf, Lysandre Debut, Victor Sanh, Julien Chaumond, Clement Delangue,

Anthony Moi, Pierric Cistac, Tim Rault, Rémi Louf, Morgan Funtowicz, Joe
Davison, Sam Shleifer, Patrick von Platen, Clara Ma, Yacine Jernite, Julien Plu,
Canwen Xu, Teven Le Scao, Sylvain Gugger, Mariama Drame, Quentin Lhoest,
and Alexander M. Rush. 2020. HuggingFace’s Transformers: State-of-the-art
Natural Language Processing. [arXiv:1910.03771 [cs.CL]](https://arxiv.org/abs/1910.03771)

[29] Lee Xiong, Chenyan Xiong, Ye Li, Kwok-Fung Tang, Jialin Liu, Paul Bennett,

Junaid Ahmed, and Arnold Overwijk. 2020. Approximate Nearest Neighbor
Negative Contrastive Learning for Dense Text Retrieval. [arXiv:2007.00808 [cs.IR]](https://arxiv.org/abs/2007.00808)

[30] Lee Xiong, Chenyan Xiong, Ye Li, Kwok-Fung Tang, Jialin Liu, Paul N. Bennett,

Junaid Ahmed, and Arnold Overwikj. 2021. Approximate Nearest Neighbor Negative Contrastive Learning for Dense Text Retrieval. In _International Conference_
_on Learning Representations_ . [https://openreview.net/forum?id=zeFrfgyZln](https://openreview.net/forum?id=zeFrfgyZln)




[31] Wei Yang, Kuang Lu, Peilin Yang, and Jimmy Lin. 2019. Critically Examining the

“Neural Hype”. _Proceedings of the 42nd International ACM SIGIR Conference on_

_Research and Development in Information Retrieval_ (Jul 2019). [https://doi.org/10.](https://doi.org/10.1145/3331184.3331340)
[1145/3331184.3331340](https://doi.org/10.1145/3331184.3331340)

[32] Hamed Zamani, Mostafa Dehghani, W. Bruce Croft, Erik Learned-Miller, and

Jaap Kamps. 2018. From Neural Re-Ranking to Neural Ranking: Learning a
Sparse Representation for Inverted Indexing. In _Proceedings_ _of_ _the_ _27th_ _ACM_
_International_ _Conference_ _on_ _Information_ _and_ _Knowledge_ _Management_ (Torino,
Italy) _(CIKM ’18)_ . Association for Computing Machinery, New York, NY, USA,
497–506. [https://doi.org/10.1145/3269206.3271800](https://doi.org/10.1145/3269206.3271800)

[33] Tiancheng Zhao, Xiaopeng Lu, and Kyusong Lee. 2020. SPARTA: Efficient
Open-Domain Question Answering via Sparse Transformer Matching Retrieval.
[arXiv:2009.13013 [cs.CL]](https://arxiv.org/abs/2009.13013)
