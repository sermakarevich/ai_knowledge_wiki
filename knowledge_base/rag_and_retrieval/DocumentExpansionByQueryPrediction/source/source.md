# Document Expansion by Query Prediction
Source: https://arxiv.org/abs/1904.08375
Kind: pdf
Fetched: 2026-10-17T08:16:25.158823+00:00
Tool: pdftotext
Research-Target: /Users/sergii/.ai/knowledge/research_topics/rag_and_retrieval/research/2026-10-17
Topic: rag_and_retrieval

                                                                  Document Expansion by Query Prediction

                                                    Rodrigo Nogueira,1 Wei Yang,2 Jimmy Lin,2 and Kyunghyun Cho3,4,5,6
                                                              1
                                                                Tandon School of Engineering, New York University
                                                     2
                                                       David R. Cheriton School of Computer Science, University of Waterloo
                                                        3
                                                          Courant Institute of Mathematical Sciences, New York University
                                                                 4
                                                                   Center for Data Science, New York University
                                                            5
                                                              Facebook AI Research 6 CIFAR Azrieli Global Scholar


                                                               Abstract                                          Input: Document
                                                                                                                                                                 Output: Predicted Query
                                                                                                             Researchers are finding
                                                                                                             that cinnamon reduces
                                                                                                                                                                     does cinnamon
                                                                                                             blood sugar levels                 Doc2query
                                             One technique to improve the retrieval effec-                   naturally when taken
                                                                                                                                                                   lower blood sugar?
                                                                                                             daily...
                                             tiveness of a search engine is to expand docu-




arXiv:1904.08375v2 [cs.IR] 25 Sep 2019
                                             ments with terms that are related or represen-
                                                                                                                                                     +
                                             tative of the documents’ content. From the                                                                    Concatenate

                                             perspective of a question answering system,                                      Researchers are finding that cinnamon reduces
                                                                                                                              blood sugar levels naturally when taken daily...
                                             this might comprise questions the document                  Expanded Doc:
                                                                                                                              does cinnamon lower blood sugar?
                                             can potentially answer. Following this obser-
                                             vation, we propose a simple method that pre-                                                                Index
                                                                                                                                                                    Better Retrieved Docs
                                             dicts which queries will be issued for a given                    User's Query

                                                                                                         foods and supplements to
                                             document and then expands it with those pre-                    lower blood sugar
                                                                                                                                              Search Engine

                                             dictions with a vanilla sequence-to-sequence
                                             model, trained using datasets consisting of             Figure 1: Given a document, our Doc2query model
                                             pairs of query and relevant documents. By               predicts a query, which is appended to the document.
                                             combining our method with a highly-effective            Expansion is applied to all documents in the corpus,
                                             re-ranking component, we achieve the state of           which are then indexed and searched as before.
                                             the art in two retrieval tasks. In a latency-
                                             critical regime, retrieval results alone (without       term match between queries and documents to per-
                                             re-ranking) approach the effectiveness of more          form initial retrieval. Query expansion is about en-
                                             computationally expensive neural re-rankers             riching the query representation while holding the
                                             but are much faster.
                                                                                                     document representation static. In this paper, we
                                             Code to reproduce experiments and trained               explore an alternative approach based on enrich-
                                             models can be found at https://github.                  ing the document representation (prior to index-
                                             com/nyu-dl/dl4ir-doc2query.
                                                                                                     ing). Focusing on question answering, we train
                                                                                                     a sequence-to-sequence model, that given a docu-
                                         1   Introduction
                                                                                                     ment, generates possible questions that the docu-
                                         The “vocabulary mismatch” problem, where users              ment might answer. An overview of the proposed
                                         use query terms that differ from those used in rele-        method is shown in Figure 1.
                                         vant documents, is one of the central challenges in            We view this work as having several contribu-
                                         information retrieval. Prior to the advent of neu-          tions: This is the first successful application of
                                         ral retrieval models, this problem has most often           document expansion using neural networks that
                                         been tackled using query expansion techniques,              we are aware of. On the recent MS MARCO
                                         where an initial round of retrieval can provide use-        dataset (Bajaj et al., 2016), our approach is com-
                                         ful terms to augment the original query. Contin-            petitive with the best results on the official leader-
                                         uous vector space representations and neural net-           board, and we report the best-known results on
                                         works, however, no longer depend on discrete one-           TREC CAR (Dietz et al., 2017). We further show
                                         hot representations, and thus offer an exciting new         that document expansion is more effective than
                                         approach to tackling this challenge.                        query expansion on these two datasets. We ac-
                                            Despite the potential of neural models to match          complish this with relatively simple models using
                                         documents at the semantic level for improved                existing open-source toolkits, which allows easy
                                         ranking, most scalable search engines use exact             replication of our results. Document expansion



                                                                                                 1
also presents another major advantage, since the           ity of applying inference over every document in
enrichment is performed prior to indexing: Al-             response to a query, nearly all implementations
though retrieved output can be further re-ranked           today deploy neural networks as re-rankers over
using a neural model to greatly enhance effective-         initial candidate sets retrieved using standard in-
ness, the output can also be returned as-is. These         verted indexes and a term-based ranking model
results already yield a noticeable improvement in          such as BM25 (Robertson et al., 1994). Our work
effectiveness over a “bag of words” baseline with-         fits into this broad approach, where we take ad-
out the need to apply expensive and slow neural            vantage of neural networks to augment document
network inference at retrieval time.                       representations prior to indexing; term-based re-
                                                           trieval then happens exactly as before. Of course,
2   Related Work                                           retrieved results can still be re-ranked by a state-
                                                           of-the-art neural model (Nogueira and Cho, 2019),
Prior to the advent of continuous vector space             but the output of term-based ranking already ap-
representations and neural ranking models, in-             pears to be quite good. In other words, our docu-
formation retrieval techniques were mostly lim-            ment expansion approach can leverage neural net-
ited to keyword matching (i.e., “one-hot” repre-           works without their high inference-time costs.
sentations). Alternatives such as latent semantic
indexing (Deerwester et al., 1990) and its vari-           3       Method: Doc2query
ous successors never really gained significant trac-
tion. Approaches to tackling the vocabulary mis-           Our proposed method, which we call
match problem within these constraints include             “Doc2query”, proceeds as follows: For each
relevance feedback (Rocchio, 1971), query expan-           document, the task is to predict a set of queries
sion (Voorhees, 1994; Xu and Croft, 2000), and             for which that document will be relevant. Given
modeling term relationships using statistical trans-       a dataset of (query, relevant document) pairs,
lation (Berger and Lafferty, 1999). These tech-            we use a sequence-to-sequence transformer
niques share in their focus on enhancing query             model (Vaswani et al., 2017) that takes as an input
representations to better match documents.                 the document terms and produces a query. The
   In this work, we adopt the alternative approach         document and target query are segmented using
of enriching document representations (Tao et al.,         BPE (Sennrich et al., 2015) after being tokenized
2006; Pickens et al., 2010; Efron et al., 2012),           with the Moses tokenizer.1 To avoid excessive
which works particularly well for speech (Sing-            memory usage, we truncate each document to 400
hal and Pereira, 1999) and multi-lingual retrieval,        tokens and queries to 100 tokens. Architecture
where terms are noisy. Document expansion tech-            and training details of our transformer model are
niques have been less popular with IR researchers          described in Appendix A.
because they are less amenable to rapid experi-               Once the model is trained, we predict 10 queries
mentation. The corpus needs to be re-indexed ev-           using top-k random sampling (Fan et al., 2018)
ery time the expansion technique changes (typi-            and append them to each document in the cor-
cally, a costly process); in contrast, manipulations       pus. We do not put any special markup to dis-
to query representations can happen at retrieval           tinguish the original document text from the pre-
time (and hence are much faster). The success of           dicted queries. The expanded documents are in-
document expansion has also been mixed; for ex-            dexed, and we retrieve a ranked list of documents
ample, Billerbeck and Zobel (2005) explore both            for each query using BM25 (Robertson et al.,
query expansion and document expansion in the              1994). We optionally re-rank these retrieved doc-
same framework and conclude that the former is             uments using BERT (Devlin et al., 2018) as de-
consistently more effective.                               scribed by Nogueira and Cho (2019).
   A new generation of neural ranking models of-
                                                           4       Experimental Setup
fer solutions to the vocabulary mismatch problem
based on continuous word representations and the           To train and evaluate the models, we use the fol-
ability to learn highly non-linear models of rele-         lowing two datasets:
vance; see recent overviews by Onal et al. (2018)
                                                           MS MARCO (Bajaj et al., 2016) is a passage
and Mitra and Craswell (2019a). However, due
                                                               1
to the size of most corpora and the impractical-                   http://www.statmt.org/moses/




                                                       2
                                                           TREC-CAR              MS MARCO         Retrieval Time
                                                             MAP                  MRR@10            ms/query
                                                              Test               Test Dev
       Single Duet v2 (Mitra and Craswell, 2019b)                   -            24.5   24.3           650?
       Co-PACRR♠ (MacAvaney et al., 2017)                          14.8           -      -               -
       BM25                                                        15.3          18.6   18.4            50
       BM25 + RM3                                                  12.7           -     16.7            250
       BM25 + Doc2query (Ours)                                     18.3          21.8   21.5            90
       BM25 + Doc2query + RM3 (Ours)                               15.5           -     20.0            350
       BM25 + BERT (Nogueira and Cho, 2019)                        34.8          35.9   36.5           3400†
       BM25 + Doc2query + BERT (Ours)                              36.5          36.8   37.5           3500†
Table 1: Main results on TREC-CAR and MS MARCO datasets. ? Our measurement, in which Duet v2 takes
600ms per query, and BM25 retrieval takes 50ms. ♠ Best submission of TREC-CAR 2017. † We use Google’s
TPUs to re-rank with BERT.

re-ranking dataset with 8.8M passages2 obtained                RM3: To compare document expansion with
from the top-10 results retrieved by the Bing                  query expansion, we applied the RM3 query ex-
search engine (from 1M queries). The training set              pansion technique (Abdul-Jaleel et al., 2004). We
contains approximately 500k pairs of query and                 apply query expansion to both unexpanded doc-
relevant documents. Each query has one relevant                uments (BM25 + RM3) as well as the expanded
passage, on average. The development and test                  documents (BM25 + Doc2query + RM3).
sets contain approximately 6,900 queries each, but             BM25 + BERT: We index and retrieve documents
relevance labels are made public only for the de-              as in the BM25 condition and further re-rank the
velopment set.                                                 documents with BERT as described in Nogueira
TREC-CAR (Dietz et al., 2017) is a dataset where               and Cho (2019).
the input query is the concatenation of a Wikipedia            BM25 + Doc2query + BERT: We expand, in-
article title with the title of one of its sections. The       dex, and retrieve documents as in the BM25 +
ground-truth documents are the paragraphs within               Doc2query condition and further re-rank the doc-
that section. The corpus consists of all English               uments with BERT.
Wikipedia paragraphs except the abstracts. The                 To evaluate the effectiveness of the methods
released dataset has five predefined folds, and we             on MS MARCO, we use its official metric,
use the first four as a training set (approx. 3M               mean reciprocal rank of the top-10 documents
queries), and the remaining as a validation set (ap-           (MRR@10). For TREC-CAR, we use mean av-
prox. 700k queries). The test set is the same as the           erage precision (MAP).
one used to evaluate submissions to TREC-CAR
2017 (approx. 2,250 queries).                                  5       Results
We evaluate the following ranking methods:                     Results on both datasets are shown in Table 1.
BM25: We use the Anserini open-source IR                       BM25 is the baseline. Document expansion with
toolkit (Yang et al., 2017, 2018)3 to index the orig-          our method (BM25 + Doc2query) improves re-
inal (non-expanded) documents and BM25 to rank                 trieval effectiveness by ∼15% for both datasets.
the passages. During evaluation, we use the top-               When we combine document expansion with a
1000 re-ranked passages.                                       state-of-the-art re-ranker (BM25 + Doc2query +
                                                               BERT), we achieve the best-known results to date
BM25 + Doc2query: We first expand the docu-
                                                               on TREC CAR; for MS MARCO, we are near
ments using the proposed Doc2query method. We
                                                               the state of the art.4 Our full re-ranking condi-
then index and rank the expanded documents ex-
                                                               tion (BM25 + Doc2query + BERT) beats BM25 +
actly as in the BM25 method above.
                                                               BERT alone, which verifies that the contribution
   2                                                               4
       https://github.com/dfcf93/MSMARCO/                           The top leaderboard entries do not come with system de-
tree/master/Ranking                                            scriptions, and so it is not possible to compare our approach
  3
    http://anserini.io/                                        with theirs.




                                                           3
 Input Document:    July is the hottest month in Washington DC with an average temperature of 27C (80F) and the coldest
                    is January at 4C (38F) with the most daily sunshine hours at 9 in July. The wettest month is May with
                    an average of 100mm of rain.
 Predicted Query:   weather in washington dc
 Target query:      what is the temperature in washington
 Input Document:    The Delaware River flows through Philadelphia into the Delaware Bay. It flows through and aqueduct
                    in the Roundout Reservoir and then flows through Philadelphia and New Jersey before emptying into
                    the Delaware Bay.
 Predicted Query:   what river flows through delaware
 Target Query:      where does the delaware river start and end
 Input Document:    sex chromosome - (genetics) a chromosome that determines the sex of an individual; mammals normally
                    have two sex chromosomes chromosome - a threadlike strand of DNA in the cell nucleus that carries the
                    genes in a linear order; humans have 22 chromosome pairs plus two sex chromosomes.
 Predicted Query:   what is the relationship between genes and chromosomes
 Target Query:      which chromosome controls sex characteristics

             Table 2: Examples of query predictions on MS MARCO compared to real user queries.

of Doc2query is indeed orthogonal to that from                  top of the ranked list, thus improving the overall
post-indexing re-ranking.                                       MRR.
   Where exactly are these better scores coming                    As a contrastive condition, we find that query
from? We show in Table 2 examples of queries                    expansion with RM3 hurts in both datasets,
produced by our Doc2query model trained on MS                   whether applied to the unexpanded corpus (BM25
MARCO. We notice that the model tends to copy                   + RM3) or the expanded version (BM25 +
some words from the input document (e.g., Wash-                 Doc2query + RM3). This is a somewhat surpris-
ington DC, River, chromosome), meaning that it                  ing result because query expansion usually im-
can effectively perform term re-weighting (i.e., in-            proves effectiveness in document retrieval, but this
creasing the importance of key terms). Neverthe-                can likely be explained by the fact that both MS
less, the model also produces words not present in              MARCO and CAR are precision oriented. This re-
the input document (e.g., weather, relationship),               sult shows that document expansion can be more
which can be characterized as expansion by syn-                 effective than query expansion, most likely be-
onyms and other related terms.                                  cause there are more signals to exploit as docu-
                                                                ments are much longer.
   To quantify this analysis, we measured the pro-
                                                                   Finally, for production retrieval systems, la-
portion of predicted words that exist (copied) vs.
                                                                tency is often an important factor. Our method
not-exist (new) in the original document. Exclud-
                                                                without a re-ranker (BM25 + Doc2query) adds a
ing stop words, which corresponds to 51% of the
                                                                small latency increase over baseline BM25 (50
predicted query words, we found that 31% are new
                                                                ms vs. 90 ms) but is approximately seven times
while the rest (69%) are copied. If we expand MS
                                                                faster than a neural re-ranker that has a three points
MARCO documents using only new words and re-
                                                                higher MRR@10 (Single Duet v2, which is pre-
trieve the development set queries with BM25, we
                                                                sented as a baseline in MS MARCO by the orga-
obtain an MRR@10 of 18.8 (as opposed to 18.4
                                                                nizers). For certain operating scenarios, this trade-
when indexing with original documents). Expand-
                                                                off in quality for speed might be worthwhile.
ing with copied words gives an MRR@10 of 19.7.
We achieve a higher MRR@10 of 21.5 when doc-
                                                                6   Conclusion
uments are expanded with both types of words,
showing that they are complementary.                            We present the first successful use of document ex-
  Further analyses show that one source of im-                  pansion based on neural networks. Document ex-
provement comes from having more relevant doc-                  pansion holds substantial promise for neural mod-
uments for the re-ranker to consider. We find                   els because documents are much longer and thus
that the Recall@1000 of the MS MARCO devel-                     contain richer input signals. Furthermore, the gen-
opment set increased from 85.3 (BM25) to 89.3                   eral approach allows developers to shift the com-
(BM25 + Doc2query). Results show that BERT is                   putational costs of neural network inference from
indeed able to identify these correct answers from              retrieval to indexing.
the improved candidate pool and bring them to the                  Our implementation is based on integrating



                                                            4
three open-source toolkits: OpenNMT (Klein                    Miles Efron, Peter Organisciak, and Katrina Fenlon.
et al., 2017), Anserini, and TensorFlow BERT. The               2012. Improving Retrieval of Short Texts Through
                                                                Document Expansion. In Proceedings of the 35th in-
relative simplicity of our approach aids in the re-
                                                                ternational ACM SIGIR conference on Research and
producibility of our results and paves the way for              development in information retrieval (SIGIR 2012).
further improvements in document expansion.                     911–920.

Acknowledgments                                               Angela Fan, Mike Lewis, and Yann Dauphin.
                                                                2018.    Hierarchical Neural Story Generation.
KC thanks support by NVIDIA and CIFAR and                       arXiv:1805.04833 (2018).
was partly supported by Samsung Advanced Insti-               Diederik P. Kingma and Jimmy Ba. 2014.
tute of Technology (Next Generation Deep Learn-                 Adam: A Method for Stochastic Optimization.
ing: from pattern recognition to AI) and Samsung                arXiv:1412.6980 (2014).
Electronics (Improving Deep Learning using La-                Guillaume Klein, Yoon Kim, Yuntian Deng, Jean
tent Structure). JL thanks support by the Nat-                  Senellart, and Alexander M. Rush. 2017. Open-
ural Sciences and Engineering Research Council                  NMT: Open-Source Toolkit for Neural Machine
(NSERC) of Canada.                                              Translation. In Proc. ACL. https://doi.org/
                                                                10.18653/v1/P17-4012
                                                              Sean MacAvaney, Andrew Yates, and Kai Hui. 2017.
References                                                      Contextualized PACRR for complex answer re-
                                                                trieval. In Proceedings of TREC.
Nasreen Abdul-Jaleel, James Allan, W. Bruce Croft,
  Fernando Diaz, Leah Larkey, Xiaoyan Li, Don-                Bhaskar Mitra and Nick Craswell. 2019a. An Introduc-
  ald Metzler, Mark D. Smucker, Trevor Strohman,                tion to Neural Information Retrieval. Foundations
  Howard Turtle, and Courtney Wade. 2004. UMass                 and Trends in Information Retrieval 13, 1 (2019),
  at TREC 2004: Novelty and HARD. In Proceedings                1–126.
  of the Thirteenth Text REtrieval Conference (TREC
  2004). Gaithersburg, Maryland.                              Bhaskar Mitra and Nick Craswell. 2019b.  An
                                                                Updated Duet Model for Passage Re-ranking.
Payal Bajaj, Daniel Campos, Nick Craswell, Li Deng,             arXiv:1903.07666 (2019).
  Jianfeng Gao, Xiaodong Liu, Rangan Majumder,
  Andrew McNamara, Bhaskar Mitra, Tri Nguyen,                 Rodrigo Nogueira and Kyunghyun Cho. 2019. Passage
  Mir Rosenberg, Xia Song, Alina Stoica, Saurabh Ti-            Re-ranking with BERT. arXiv:1901.04085 (2019).
  wary, and Tong Wang. 2016. MS MARCO: A Hu-
  man Generated MAchine Reading COmprehension                 Kezban Dilek Onal, Ye Zhang, Ismail Sengor Al-
  Dataset. arXiv:1611.09268 (2016).                             tingovde, Md Mustafizur Rahman, Pinar Karagoz,
                                                                Alex Braylan, Brandon Dang, Heng-Lu Chang,
Adam Berger and John Lafferty. 1999. Information Re-            Henna Kim, Quinten Mcnamara, Aaron Angert,
  trieval as Statistical Translation. In Proceedings of         Edward Banner, Vivek Khetan, Tyler Mcdonnell,
  the 22nd Annual International ACM SIGIR Confer-               An Thanh Nguyen, Dan Xu, Byron C. Wallace,
  ence on Research and Development in Information               Maarten Rijke, and Matthew Lease. 2018. Neu-
  Retrieval (SIGIR 1999). 222–229.                              ral Information Retrieval: At the End of the Early
                                                                Years. Information Retrieval 21, 2-3 (June 2018),
Bodo Billerbeck and Justin Zobel. 2005. Document                111–182.
  Expansion versus Query Expansion for Ad-hoc Re-
  trieval. In Proceedings of the 10th Australasian Doc-       Jeremy Pickens, Matthew Cooper, and Gene
  ument Computing Symposium. 34–41.                              Golovchinsky. 2010.    Reverted Indexing for
                                                                 Feedback and Expansion. In Proceedings of the
Scott Deerwester, Susan T. Dumais, George W. Fur-                19th ACM International Conference on Informa-
  nas, Thomas K. Landauer, and Richard Harshman.                 tion and Knowledge Management (CIKM 2010).
  1990. Indexing by Latent Semantic Analysis. Jour-              1049–1058.
  nal of the Association for Information Science 41, 6
  (1990), 391–407.                                            Stephen E. Robertson, Steve Walker, Susan Jones,
                                                                 Micheline Hancock-Beaulieu, and Mike Gatford.
Jacob Devlin, Ming-Wei Chang, Kenton Lee, and                    1994. Okapi at TREC-3. In Proceedings of the 3rd
   Kristina Toutanova. 2018. BERT: Pre-training of               Text REtrieval Conference (TREC-3). Gaithersburg,
   Deep Bidirectional Transformers for Language Un-              Maryland, 109–126.
   derstanding. arXiv:1810.04805 (2018).
                                                              Joseph John Rocchio. 1971. Relevance Feedback in
Laura Dietz, Manisha Verma, Filip Radlinski, and Nick            Information Retrieval. In The SMART Retrieval
  Craswell. 2017. TREC Complex Answer Retrieval                  System—Experiments in Automatic Document Pro-
  Overview. In Proceedings of the Twenty-Sixth Text              cessing, Gerard Salton (Ed.). Prentice-Hall, Engle-
  REtrieval Conference (TREC 2017).                              wood Cliffs, New Jersey, 313–323.



                                                          5
Rico Sennrich, Barry Haddow, and Alexandra Birch.
  2015. Neural Machine Translation of Rare Words
  with Subword Units. arXiv:1508.07909 (2015).
Amit Singhal and Fernando Pereira. 1999. Document
 Expansion for Speech Retrieval. In Proceedings of
 the 22nd Annual International ACM SIGIR Confer-
 ence on Research and Development in Information
 Retrieval (SIGIR 1999). 34–41.
Tao Tao, Xuanhui Wang, Qiaozhu Mei, and ChengX-
  iang Zhai. 2006. Language Model Information Re-
  trieval with Document Expansion. In Proceedings of
  the main conference on Human Language Technol-
  ogy Conference of the North American Chapter of
  the Association of Computational Linguistics. 407–
  414.
Ashish Vaswani, Noam Shazeer, Niki Parmar, Jakob
  Uszkoreit, Llion Jones, Aidan N. Gomez, Łukasz
  Kaiser, and Illia Polosukhin. 2017. Attention Is All
  You Need. In Advances in Neural Information Pro-
  cessing Systems. 5998–6008.
Ellen M. Voorhees. 1994. Query Expansion Using
   Lexical-Semantic Relations. In Proceedings of the
   17th Annual International ACM SIGIR Conference
   on Research and Development in Information Re-
   trieval (SIGIR 1994). 61–69.

Jinxi Xu and W. Bruce Croft. 2000. Improving the
   Effectiveness of Information Retrieval with Local
   Context Analysis. ACM Transactions on Informa-
   tion Systems 18, 1 (2000), 79–112.

Peilin Yang, Hui Fang, and Jimmy Lin. 2017. Anserini:
  Enabling the Use of Lucene for Information Re-
  trieval Research. In Proceedings of the 40th Interna-
  tional ACM SIGIR Conference on Research and De-
  velopment in Information Retrieval (SIGIR 2017).
  1253–1256.

Peilin Yang, Hui Fang, and Jimmy Lin. 2018. Anserini:
  Reproducible Ranking Baselines Using Lucene.
  Journal of Data and Information Quality 10, 4
  (2018), Article 16.




                                                          6
           22                                                             matches) while too many queries introduce noise
                                                                          and reduce the contributions of the original text to
          21.5                                                            the document representation.

 MRR@10
           21
                                         Beam Search
                                         Top-k Random Sampling
          20.5
                 1       5          10                           20
                     # of queries produced (beam size)

Figure 2: Retrieval effectiveness on the development
set of MS MARCO when using different decoding
methods to produce queries. On the x-axis, we vary
the number of predicted queries that are appended to
the original documents.


Appendix A              Architecture and Training
                        Details
The architecture of our transformer model is iden-
tical to the base model described in Vaswani et al.
(2017), which has 6 layers for both encoder and
decoder, 512 hidden units in each layer, 8 at-
tention heads and 2048 hidden units in the feed-
forward layers. We train with a batch size of
4096 tokens for a maximum of 30 epochs. We
use Adam (Kingma and Ba, 2014) with a learn-
ing rate of 10−3 , β1 = 0.9, β2 = 0.998, L2 weight
decay of 0.01, learning rate warmup over the first
8,000 steps, and linear decay of the learning rate.
We use a dropout probability of 0.1 in all layers.
Our implementation uses the OpenNMT frame-
work (Klein et al., 2017); training takes place on
four V100 GPUs. To avoid overfitting, we moni-
tor the BLEU scores of the training and develop-
ment sets and stop training when their difference
is larger than four points.

Appendix B              Evaluating Various
                        Decoding Schemes
Here we investigate how different decoding
schemes used to produce queries affect the re-
trieval effectiveness. We experiment with two de-
coding methods: beam search and top-k random
sampling with different beam sizes (number of
generated hypotheses). Results are shown in Fig-
ure 2. Top-k random sampling is slightly better
than beam search across all beam sizes, and we
observed a peak in the retrieval effectiveness when
10 queries are appended to the document. We
conjecture that this peak occurs because too few
queries yield insufficient diversity (fewer semantic



                                                                      7

