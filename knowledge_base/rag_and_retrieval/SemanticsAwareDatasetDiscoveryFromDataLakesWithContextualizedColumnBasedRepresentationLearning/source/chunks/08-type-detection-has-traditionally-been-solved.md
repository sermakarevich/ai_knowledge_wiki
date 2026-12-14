# type detection has traditionally been solved

type detection has traditionally been solved as a supervised multiclass classification problem which requires significant annotated
training data [45]. Starmie provides an _unsupervised_ solution. From
the contextualized column embeddings, we can construct a similarity graph over all data lake columns as nodes. We can then add
undirected edges between all pairs of columns having cosine similarities above a threshold _𝜃_ (e.g., 0.6). Next the column clusters can
be generated via any graph clustering algorithm. We choose the
connected component algorithm for efficiency and simplicity.

With Starmie, the clustering algorithm generates 2,297 clusters
with an average cluster size of 51.96. We measure the quality of the
clusters by the _purity_ score, which is the percentage of columns
assigned with the same semantic type as the majority ground truth
type of each cluster. The discovered clusters are generally of high
quality as they achieve a purity score of 51.19 while using baselines such as Sherlock and SATO only achieves 30.5 or 37.36 purity
scores when generating a similar number of clusters. A more detailed example of discovered clusters is shown in Appendix E.

**6** **RELATED WORK**

**6.1** **Dataset Discovery**

Dataset Discovery has been a hot topic in the data management
community. Earlier studies [1, 5, 47] relied on keyword search over
web tables to identify essential information. Octopus [4] and InfoGather [52] focused on the problem of schema complement, an
important topic in exploring web tables. Aurum [16], S3D [18]
and Tableminer+ [36, 56] utilized knowledge bases to identify relationship between datasets. SemProp [17] followed this route by
leveraging ontologies and word embeddings, and Leva [57] solved
a similar problem with graph neural networks. _𝐷_ [4] [41] addressed
the problem of column clustering in data lake tables. Valentine [24]
provided resources for evaluating column matching tasks. DomainNet [27] studied the problem of disambiguation in data lakes.

Finding related tables from data lakes is an essential task in
dataset discovery. There are two sub-tasks in this application, namely

finding joinable tables and table union search [44]. To support finding joinable tables, earlier studies utilized syntactic similarity metrics that are widely used in the applications of string similarity
search and join [20, 28, 51]. LSH Ensemble used containment (overlap) [59] as the similarity metric and provided a high-dimensional
similarity search based solution. Josie [58] employed overlap over tokens and developed an exact data-optimized solution. PEXESO [13]
relied on cosine similarity over word embeddings and proposed indexing techniques to improve performance. The table union search
problem has been well explored recently. Ling et al. [32] and Lehmberg et al. [25] illustrated the importance of finding unionable Web
tables. Nargesian et al. [40] proposed the first definition and comprehensive solution for the table union search problem in data lakes.
Bogatu et al. [2] proposed the _𝐷_ [3] L system by dividing columns into
different categories. The SANTOS [23] system uses a knowledge
base along with binary relationships in the data lake to identify
tables that share unionable columns and relationships, and it is the
state-of-the-art approach in this field. To the best of our knowledge, our work is the first solution to utilize contrastive learning
techniques in table union search.

**6.2** **Representation Learning for Tables**

Recently many efforts use representation learning techniques to address problems related to tabular data. Sherlock [21] and Sato [54]
used a supervised feature based approach to learn vector representations for tables and columns. TURL [11] proposed to use a
pre-trained language model for web table related tasks and to come
up with benchmark datasets for several tasks. And pre-trained language models have been widely applied to different table-related
applications, including entity matching [6, 29, 30], column type detection [45, 48], and question answering [22, 53]. Our work follows
this line of study and proposes the first solution that employs a
pre-trained language model in a fully unsupervised way for the
problem of table union search.

**7** **CONCLUSION AND FUTURE WORK**

In this paper, we mainly focused on the problem of table union
search, an essential application in dataset discovery from data
lakes. We argued that it is crucial to utilize contextual information
to determine whether two columns are unionable and proposed
Starmie, an end-to-end framework based on contrastive representation learning as the solution. We also developed a multi-column
table Transformer encoder that can capture the contextual information from a table so as to learn contextualized column embeddings.
Experimental results on popular benchmark datasets demonstrated
that Starmie significantly outperformed existing solutions for table
union search.

Our results show the promise of self-supervised contrastive learning in improving the accuracy of table union search, as well as
joinable table search, and column clustering – the latter areas we
are exploring further. We believe the improved accuracy justifies
the use of learning over previous heuristic approaches and the
self-supervision will be important to data lakes where labeled training data is expensive to collect and generalize. Our results using
the relatively new HNSW index are exciting and important in the
development of real-time data lake search solutions.

**REFERENCES**

[1] Marco D. Adelfio and Hanan Samet. 2013. Schema Extraction for Tabular Data

on the Web. _Proc. VLDB Endow._ 6, 6 (2013), 421–432.

[2] Alex Bogatu, Alvaro A. A. Fernandes, Norman W. Paton, and Nikolaos Konstanti
nou. 2020. Dataset Discovery in Data Lakes. In _ICDE_ . 709–720.

[3] Dan Brickley, Matthew Burgess, and Natasha F. Noy. 2019. Google Dataset

Search: Building a search engine for datasets in an open Web ecosystem. In
_WWW_ . 1365–1375.

[4] Michael J. Cafarella, Alon Y. Halevy, and Nodira Khoussainova. 2009. Data

Integration for the Relational Web. _Proc. VLDB Endow._ 2, 1 (2009), 1090–1101.

[5] Michael J. Cafarella, Alon Y. Halevy, Daisy Zhe Wang, Eugene Wu, and Yang

Zhang. 2008. WebTables: exploring the power of tables on the web. _PVLDB_ 1, 1
(2008), 538–549.

[6] Riccardo Cappuzzo, Paolo Papotti, and Saravanan Thirumuruganathan. 2020.

Creating Embeddings of Heterogeneous Relational Datasets for Data Integration
Tasks. In _SIGMOD_, David Maier, Rachel Pottinger, AnHai Doan, Wang-Chiew
Tan, Abdussalam Alawini, and Hung Q. Ngo (Eds.). 1335–1349.

[7] Sonia Castelo, Rémi Rampin, Aécio S. R. Santos, Aline Bessa, Fernando Chirigati,

and Juliana Freire. 2021. Auctus: A Dataset Search Engine for Data Discovery
and Augmentation. _Proc. VLDB Endow._ 14, 12 (2021), 2791–2794.

[8] Moses Charikar. 2002. Similarity estimation techniques from rounding algorithms.

In _STOC_ . 380–388.

[9] Tianqi Chen and Carlos Guestrin. 2016. XGBoost: A Scalable Tree Boosting

System. In _KDD_ . ACM, 785–794.

[10] Ting Chen, Simon Kornblith, Mohammad Norouzi, and Geoffrey E. Hinton. 2020.

A Simple Framework for Contrastive Learning of Visual Representations. In
_ICML_, Vol. 119. 1597–1607.

[11] Xiang Deng, Huan Sun, Alyssa Lees, You Wu, and Cong Yu. 2020. TURL: Table

Understanding through Representation Learning. _PVLDB_ 14, 3 (2020), 307–319.

[12] Jacob Devlin, Ming-Wei Chang, Kenton Lee, and Kristina Toutanova. 2019. BERT:

Pre-training of Deep Bidirectional Transformers for Language Understanding. In
_NAACL-HLT_ . 4171–4186.

[13] Yuyang Dong, Kunihiro Takeoka, Chuan Xiao, and Masafumi Oyamada. 2021.

Efficient Joinable Table Discovery in Data Lakes: A High-Dimensional SimilarityBased Approach. In _ICDE_ . 456–467.

[14] Grace Fan, Jin Wang, Yuliang Li, Dan Zhang, and Renée J. Miller. 2022. Semantics
aware Dataset Discovery from Data Lakes with Contextualized Column-based
Representation Learning. _CoRR_ abs/2210.01922 (2022). https://doi _._ [org/10](https://doi.org/10.48550/arXiv.2210.01922) _._ 48550/
arXiv _._ [2210](https://doi.org/10.48550/arXiv.2210.01922) _._ 01922

[15] Mina H. Farid, Alexandra Roatis, Ihab F. Ilyas, Hella-Franziska Hoffmann, and

Xu Chu. 2016. CLAMS: Bringing Quality to Data Lakes. In _SIGMOD_ . 2089–2092.

[16] Raul Castro Fernandez, Ziawasch Abedjan, Famien Koko, Gina Yuan, Samuel

Madden, and Michael Stonebraker. 2018. Aurum: A Data Discovery System. In
_ICDE_ . 1001–1012.

[17] Raul Castro Fernandez, Essam Mansour, Abdulhakim Ali Qahtan, Ahmed K. Elma
garmid, Ihab F. Ilyas, Samuel Madden, Mourad Ouzzani, Michael Stonebraker, and
Nan Tang. 2018. Seeping Semantics: Linking Datasets Using Word Embeddings
for Data Discovery. In _ICDE_ . 989–1000.

[18] Sainyam Galhotra and Udayan Khurana. 2020. Semantic Search over Structured

Data. In _CIKM_ .

[19] Aristides Gionis, Piotr Indyk, and Rajeev Motwani. 1999. Similarity Search in

High Dimensions via Hashing. In _VLDB_ . Morgan Kaufmann, 518–529.

[20] Hazar Harmouch, Thorsten Papenbrock, and Felix Naumann. 2021. Relational

Header Discovery using Similarity Search in a Table Corpus. In _ICDE_ . 444–455.

[21] Madelon Hulsebos, Kevin Zeng Hu, Michiel A. Bakker, Emanuel Zgraggen, Arvind

Satyanarayan, Tim Kraska, Çagatay Demiralp, and César A. Hidalgo. 2019. Sherlock: A Deep Learning Approach to Semantic Data Type Detection. In _KDD_ .
1500–1508.

[22] Hiroshi Iida, Dung Thai, Varun Manjunatha, and Mohit Iyyer. 2021. TABBIE:

Pretrained Representations of Tabular Data. In _NAACL-HLT_ . 3446–3456.

[23] Aamod Khatiwada, Grace Fan, Roee Shraga, Zixuan Chen, Wolfgang Gatter
bauer, Renée J. Miller, and Mirek Riedewald. 2023. SANTOS: Relationship-based
Semantic Table Union Search. In _SIGMOD_ .

[24] Christos Koutras, George Siachamis, Andra Ionescu, Kyriakos Psarakis, Jerry

Brons, Marios Fragkoulis, Christoph Lofi, Angela Bonifati, and Asterios Katsifodimos. 2021. Valentine: Evaluating Matching Techniques for Dataset Discovery.
In _ICDE_ . 468–479.

[25] Oliver Lehmberg and Christian Bizer. 2017. Stitching Web Tables for Improving

Matching Quality. _Proc. VLDB Endow._ 10, 11 (2017), 1502–1513.

[26] Oliver Lehmberg, Dominique Ritze, Robert Meusel, and Christian Bizer. 2016. A

Large Public Corpus of Web Tables containing Time and Context Metadata. In
_WWW (Companion Volume)_ . ACM, 75–76.

[27] Aristotelis Leventidis, Laura Di Rocco, Wolfgang Gatterbauer, Renée J. Miller,

and Mirek Riedewald. 2021. DomainNet: Homograph Detection for Data Lake
Disambiguation. In _EDBT_ . 13–24.

[28] Chen Li, Jiaheng Lu, and Yiming Lu. 2008. Efficient Merging and Filtering

Algorithms for Approximate String Searches. In _ICDE_ . 257–266.

[29] Yuliang Li, Jinfeng Li, Yoshihiko Suhara, AnHai Doan, and Wang-Chiew Tan.

2020. Deep Entity Matching with Pre-Trained Language Models. _PVLDB_ 14, 1
(2020), 50–60.

[30] Yuliang Li, Jinfeng Li, Yoshihiko Suhara, Jin Wang, Wataru Hirota, and Wang
Chiew Tan. 2021. Deep Entity Matching: Challenges and Opportunities. _ACM J._
_Data Inf. Qual._ 13, 1 (2021), 1:1–1:17.

[31] Girija Limaye, Sunita Sarawagi, and Soumen Chakrabarti. 2010. Annotating and

Searching Web Tables Using Entities, Types and Relationships. _Proc. VLDB Endow._
3, 1 (2010), 1338–1347.

[32] Xiao Ling, Alon Y. Halevy, Fei Wu, and Cong Yu. 2013. Synthesizing Union Tables

from the Web. In _IJCAI_ . 2677–2683.

[33] Yinhan Liu, Myle Ott, Naman Goyal, Jingfei Du, Mandar Joshi, Danqi Chen, Omer

Levy, Mike Lewis, Luke Zettlemoyer, and Veselin Stoyanov. 2019. RoBERTa: A
Robustly Optimized BERT Pretraining Approach. _CoRR_ abs/1907.11692 (2019).

[34] Yury A. Malkov and Dmitry A. Yashunin. 2020. Efficient and Robust Approximate

Nearest Neighbor Search Using Hierarchical Navigable Small World Graphs. _IEEE_
_Trans. Pattern Anal. Mach. Intell._ 42, 4 (2020), 824–836.

[35] Christopher D. Manning, Prabhakar Raghavan, and Hinrich Schütze. 2008. _Intro-_
