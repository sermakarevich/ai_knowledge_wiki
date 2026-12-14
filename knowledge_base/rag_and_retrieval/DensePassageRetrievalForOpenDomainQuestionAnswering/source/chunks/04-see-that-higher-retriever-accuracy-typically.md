# see that higher retriever accuracy typically

see that higher retriever accuracy typically leads to
better final QA results: in all cases except SQuAD,
answers extracted from the passages retrieved by
DPR are more likely to be correct, compared to
those from BM25. For large datasets like NQ and
TriviaQA, models trained using multiple datasets
(Multi) perform comparably to those trained using
the individual training set (Single). Conversely,
on smaller datasets like WQ and TREC, the multidataset setting has a clear advantage. Overall, our
DPR-based models outperform the previous stateof-the-art results on four out of the five datasets,
with 1% to 12% absolute differences in exact match
accuracy. It is interesting to contrast our results to
those of ORQA (Lee et al., 2019) and also the
concurrently developed approach, REALM (Guu
et al., 2020). While both methods include additional pretraining tasks and employ an expensive
end-to-end training regime, DPR manages to outperform them on both NQ and TriviaQA, simply
by focusing on learning a strong passage retrieval
model using pairs of questions and answers. The
additional pretraining tasks are likely more useful
only when the target training sets are small. Although the results of DPR on WQ and TREC in the
single-dataset setting are less competitive, adding
more question–answer pairs helps boost the performance, achieving the new state of the art.

To compare our pipeline training approach with
joint learning, we run an ablation on Natural Questions where the retriever and reader are jointly

trained, following Lee et al. (2019). This approach
obtains a score of 39.8 EM, which suggests that our
strategy of training a strong retriever and reader in
isolation can leverage effectively available supervision, while outperforming a comparable joint training approach with a simpler design (Appendix D).

One thing worth noticing is that our reader does
consider more passages compared to ORQA, although it is not completely clear how much more
time it takes for inference. While DPR processes
up to 100 passages for each question, the reader
is able to fit all of them into one batch on a single 32GB GPU, thus the latency remains almost
identical to the single passage case (around 20ms).
The exact impact on throughput is harder to measure: ORQA uses 2-3x longer passages compared
to DPR (288 word pieces compared to our 100
tokens) and the computational complexity is superlinear in passage length. We also note that we
found _k_ = 50 to be optimal for NQ, and _k_ = 10
leads to only marginal loss in exact match accuracy (40.8 vs. 41.5 EM on NQ), which should be
roughly comparable to ORQA’s 5-passage setup.

**7** **Related Work**

Passage retrieval has been an important component for open-domain QA (Voorhees, 1999). It
not only effectively reduces the search space for
answer extraction, but also identifies the support
context for users to verify the answer. Strong sparse
vector space models like TF-IDF or BM25 have

been used as the standard method applied broadly
to various QA tasks (e.g., Chen et al., 2017; Yang
et al., 2019a,b; Nie et al., 2019; Min et al., 2019a;
Wolfson et al., 2020). Augmenting text-based re
trieval with external structured information, such
as knowledge graph and Wikipedia hyperlinks, has
also been explored recently (Min et al., 2019b; Asai
et al., 2020).

The use of dense vector representations for retrieval has a long history since Latent Semantic
Analysis (Deerwester et al., 1990). Using labeled
pairs of queries and documents, discriminatively
trained dense encoders have become popular recently (Yih et al., 2011; Huang et al., 2013; Gillick
et al., 2019), with applications to cross-lingual
document retrieval, ad relevance prediction, Web
search and entity retrieval. Such approaches complement the sparse vector methods as they can potentially give high similarity scores to semantically
relevant text pairs, even without exact token matching. The dense representation alone, however, is
typically inferior to the sparse one. While not the
focus of this work, dense representations from pretrained models, along with cross-attention mechanisms, have also been shown effective in passage
or dialogue re-ranking tasks (Nogueira and Cho,
2019; Humeau et al., 2020). Finally, a concurrent
work (Khattab and Zaharia, 2020) demonstrates
the feasibility of full dense retrieval in IR tasks.
Instead of employing the dual-encoder framework,
they introduced a late-interaction operator on top
of the BERT encoders.

Dense retrieval for open-domain QA has been
explored by Das et al. (2019), who propose to retrieve relevant passages iteratively using reformulated question vectors. As an alternative approach
that skips passage retrieval, Seo et al. (2019) propose to encode candidate answer phrases as vectors
and directly retrieve the answers to the input questions efficiently. Using additional pretraining with
the objective that matches surrogates of questions
and relevant passages, Lee et al. (2019) jointly train
the question encoder and reader. Their approach
outperforms the BM25 plus reader paradigm on
multiple open-domain QA datasets in QA accuracy,
and is further extended by REALM (Guu et al.,
2020), which includes tuning the passage encoder
asynchronously by re-indexing the passages during training. The pretraining objective has also
recently been improved by Xiong et al. (2020b).
In contrast, our model provides a simple and yet

effective solution that shows stronger empirical performance, without relying on additional pretraining
or complex joint training schemes.

DPR has also been used as an important module in very recent work. For instance, extending
the idea of leveraging hard negatives, Xiong et al.
(2020a) use the retrieval model trained in the previous iteration to discover new negatives and construct a different set of examples in each training
iteration. Starting from our trained DPR model,
they show that the retrieval performance can be
further improved. Recent work (Izacard and Grave,
2020; Lewis et al., 2020b) have also shown that
DPR can be combined with generation models
such as BART (Lewis et al., 2020a) and T5 (Raffel et al., 2019), achieving good performance on
open-domain QA and other knowledge-intensive
tasks.

**8** **Conclusion**

In this work, we demonstrated that dense retrieval
can outperform and potentially replace the traditional sparse retrieval component in open-domain
question answering. While a simple dual-encoder
approach can be made to work surprisingly well,
we showed that there are some critical ingredients
to training a dense retriever successfully. Moreover,
our empirical analysis and ablation studies indicate
that more complex model frameworks or similarity
functions do not necessarily provide additional values. As a result of improved retrieval performance,
we obtained new state-of-the-art results on multiple
open-domain question answering benchmarks.

**Acknowledgments**

We thank the anonymous reviewers for their helpful

comments and suggestions.

**References**

Akari Asai, Kazuma Hashimoto, Hannaneh Hajishirzi,

Richard Socher, and Caiming Xiong. 2020. Learning to retrieve reasoning paths over Wikipedia graph
for question answering. In _International Conference_
_on Learning Representations (ICLR)_ .

Petr Baudiˇs and Jan Sediv`y. [ˇ] 2015. Modeling of the
question answering task in the yodaqa system. In _In-_
_ternational Conference of the Cross-Language Eval-_
_uation_ _Forum_ _for_ _European_ _Languages_, pages 222–
228. Springer.

Jonathan Berant, Andrew Chou, Roy Frostig, and Percy

Liang. 2013. Semantic parsing on Freebase from

question-answer pairs. In _Empirical Methods in Nat-_
_ural Language Processing (EMNLP)_ .

Jane Bromley, Isabelle Guyon, Yann LeCun, Eduard

S¨ackinger, and Roopak Shah. 1994. Signature verification using a “Siamese” time delay neural network.
In _NIPS_, pages 737–744.

Chris Burges, Tal Shaked, Erin Renshaw, Ari Lazier,

Matt Deeds, Nicole Hamilton, and Greg Hullender.
2005. Learning to rank using gradient descent. In
_Proceedings of the 22nd international conference on_
_Machine learning_, pages 89–96.

Danqi Chen, Adam Fisch, Jason Weston, and Antoine

Bordes. 2017. Reading Wikipedia to answer opendomain questions. In _Association_ _for_ _Computa-_
_tional Linguistics (ACL)_, pages 1870–1879.

Rajarshi Das, Shehzaad Dhuliawala, Manzil Zaheer,

and Andrew McCallum. 2019. Multi-step retrieverreader interaction for scalable open-domain question
answering. In _International_ _Conference_ _on_ _Learn-_
_ing Representations (ICLR)_ .

Scott Deerwester, Susan T Dumais, George W Fur
nas, Thomas K Landauer, and Richard Harshman.
1990. Indexing by latent semantic analysis. _Jour-_
_nal of the American society for information science_,
41(6):391–407.

Jacob Devlin, Ming-Wei Chang, Kenton Lee, and

Kristina Toutanova. 2019. BERT: Pre-training of
deep bidirectional transformers for language understanding. In _North_ _American_ _Association_ _for_ _Com-_
_putational Linguistics (NAACL)_ .

David A Ferrucci. 2012. Introduction to “This is Wat
son”. _IBM_ _Journal_ _of_ _Research_ _and_ _Development_,
56(3.4):1–1.

Daniel Gillick, Sayali Kulkarni, Larry Lansing,
Alessandro Presta, Jason Baldridge, Eugene Ie, and
Diego Garcia-Olano. 2019. Learning dense representations for entity retrieval. In _Computational Nat-_
_ural Language Learning (CoNLL)_ .

Ruiqi Guo, Sanjiv Kumar, Krzysztof Choromanski, and

David Simcha. 2016. Quantization based fast inner
product search. In _Artificial Intelligence and Statis-_
_tics_, pages 482–490.

Kelvin Guu, Kenton Lee, Zora Tung, Panupong Pa
supat, and Ming-Wei Chang. 2020. REALM:
Retrieval-augmented language model pre-training.
_ArXiv_, abs/2002.08909.

Matthew Henderson, Rami Al-Rfou, Brian Strope, Yun
hsuan Sung, L´aszl´o Luk´acs, Ruiqi Guo, Sanjiv Kumar, Balint Miklos, and Ray Kurzweil. 2017. Efficient natural language response suggestion for smart
reply. _ArXiv_, abs/1705.00652.

Po-Sen Huang, Xiaodong He, Jianfeng Gao, Li Deng,

Alex Acero, and Larry Heck. 2013. Learning deep
structured semantic models for Web search using

clickthrough data. In _ACM_ _International_ _Confer-_
_ence_ _on_ _Information_ _and_ _Knowledge_ _Management_
_(CIKM)_, pages 2333–2338.

Samuel Humeau, Kurt Shuster, Marie-Anne Lachaux,

and Jason Weston. 2020. Poly-encoders: Architectures and pre-training strategies for fast and accurate
multi-sentence scoring. In _International Conference_
_on Learning Representations (ICLR)_ .

Gautier Izacard and Edouard Grave. 2020. Leveraging

passage retrieval with generative models for open domain question answering. _ArXiv_, abs/2007.01282.

Jeff Johnson, Matthijs Douze, and Herv´e J´egou. 2017.

Billion-scale similarity search with GPUs. _ArXiv_,
abs/1702.08734.

Mandar Joshi, Eunsol Choi, Daniel Weld, and Luke

Zettlemoyer. 2017. TriviaQA: A large scale distantly supervised challenge dataset for reading comprehension. In _Association_ _for_ _Computational_ _Lin-_
_guistics (ACL)_, pages 1601–1611.

Omar Khattab and Matei Zaharia. 2020. ColBERT:
Efficient and effective passage search via contextualized late interaction over BERT. In _ACM_ _SIGIR_
_Conference_ _on_ _Research_ _and_ _Development_ _in_ _Infor-_
_mation Retrieval (SIGIR)_, pages 39–48.

Brian Kulis. 2013. Metric learning: A survey. _Foun-_

_dations and Trends in Machine Learning_, 5(4):287–
364.

Tom Kwiatkowski, Jennimaria Palomaki, Olivia Red
field, Michael Collins, Ankur Parikh, Chris Alberti,
Danielle Epstein, Illia Polosukhin, Matthew Kelcey,
Jacob Devlin, Kenton Lee, Kristina N. Toutanova,
Llion Jones, Ming-Wei Chang, Andrew Dai, Jakob
Uszkoreit, Quoc Le, and Slav Petrov. 2019. Natural questions: a benchmark for question answering
research. _Transactions of the Association of Compu-_
_tational Linguistics (TACL)_ .

Kenton Lee, Ming-Wei Chang, and Kristina Toutanova.
