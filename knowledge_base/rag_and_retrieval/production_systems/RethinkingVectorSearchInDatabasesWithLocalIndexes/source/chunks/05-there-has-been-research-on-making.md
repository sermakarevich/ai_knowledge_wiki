# There has been research on making

There has been research on making global indexes updatable
without degrading search quality and being adaptive to drift (e.g.,
SPFresh [39], Quake [26]). We fully sidestep the maintenance challenge thanks to local indexes. On the other hand, filtered-search
research largely relies on building specialized hybrid indexes [10,28]
or picks strategies by cost model [37]. In contrast, we exploit the
host database vectorized engine to be predicate-agnostic, aligning
with [5,22].

**9** **Conclusion**

We argue that vector search does not have to be a foreign body
inside a database. We introduce DuckIR, a DuckDB extension that
creates one local vector index per row group and integrates PDX
vector search into the system. Local indexes makes vector indexing
as cheap as ingestion (thanks to SuperKMeans), resilient to distribution drift and parallelizable. Furthermore, the deeply integrated
PDX index perfectly fits filtered vector search as it can intertwine arbitrary pushed-down SQL predicates inside its pruning mechanism,
down to skipping whole row groups via zone maps. Remarkably,
local indexes keep search performance competitive with heavier
graph-based indexes thanks to the raw speed of PDX. We think the
local-index pattern generalizes to file formats, data lakes, and other
search modalities.

**References**

[1] Azim Afroozeh and Peter Boncz. 2023. The fastlanes compression layout: De
coding> 100 billion integers per second with scalar code. _PVLDB_ 16, 9 (2023),
2132–2144.

[2] Ilias Azizi, Karima Echihabi, and Themis Palpanas. 2025. Graph-based vector

search: An experimental evaluation of the state-of-the-art. _Proc. SIGMOD_ 3, 1.

[3] Peter Boncz, Marcin Zukowski, and Niels Nes. 2005. MonetDB/X100: Hyper
Pipelining Query Execution. In _Proc. CIDR_ .

[4] Cheng Chen, Chenzhe Jin, Yunan Zhang, Sasha Podolsky, Chun Wu, Szu-Po Wang,

Eric Hanson, Zhou Sun, Robert Walzer, and Jianguo Wang. 2024. Singlestore-v:
An integrated vector database system in singlestore. _PVLDB_ 17, 12 (2024).

[5] Yannis Chronis, Helena Caminal, Yannis Papakonstantinou, Fatma Özcan, and

Anastasia Ailamaki. 2025. Filtered vector search: State-of-the-art and research
opportunities. _PVLDB_ 18, 12 (2025), 5488–5492.

[6] Cohere Labs. 2024. TREC-RAG 2024 Corpus (MSMARCO 2.1) - Encoded with

Cohere Embed English v3). [huggingface.co.](https://huggingface.co/datasets/CohereLabs/msmarco-v2.1-embed-english-v3)

[7] Matthijs Douze, Alexandr Guzhva, Chengqi Deng, Jeff Johnson, Gergely Szilvasy,

Pierre-Emmanuel Mazaré, Maria Lomeli, Lucas Hosseini, and Hervé Jégou. 2025.
The faiss library. _IEEE Transactions on Big Data_ (2025).

[8] [Max Gabrielsson. 2025. DuckDB VSS Extension. github.com/duckdb/duckdb-vss.](https://github.com/duckdb/duckdb-vss)

[9] Jianyang Gao and Cheng Long. 2024. RaBitQ: Quantizing High-Dimensional

Vectors with a Theoretical Error Bound for Approximate Nearest Neighbor Search.
_Proc. SIGMOD_ 2, 3 (2024), 1–27.

[10] Siddharth Gollapudi, Neel Karia, Varun Sivashankar, Ravishankar Krishnaswamy,

Nikit Begwani, Swapnil Raz, Yiyong Lin, Yin Zhang, Neelam Mahapatro, Premkumar Srinivasan, et al. 2023. Filtered-diskann: Graph algorithms for approximate
nearest neighbor search with filters. In _Proc. ACM Web Conference_ . 3406–3416.

[11] Yutong Gou, Silu Huang, Yue Wang, Jianjun Chen, and Cheng Long. 2026. Re
moteANN: A Native Vector Search Engine for Cloud Object Storage. _arXiv_
_preprint arXiv:2610.25172_ (2026).

[12] Patrick Iff, Paul Brügger, Marcin Chrapek, David Kochergin, Maciej Besta, and

Torsten Hoefler. 2025. Benchmarking Filtered Approximate Nearest Neighbor
Search Algorithms on Transformer-based Embedding Vectors. _arXiv preprint_
_arXiv:2507.21989_ (2025).

[13] Elias Jääsaari, Ville Hyvönen, Matteo Ceccarello, Teemu Roos, and Martin

Aumüller. 2025. VIBE: Vector Index Benchmark for Embeddings. _arXiv preprint_
_arXiv:2505.17810_ (2025).

[14] Liuchang Jing, Mingyu Yang, Wentao Li, Lei Li, and Wei Wang. [n. d.]. A Survey

of Vector Quantization for Approximate Nearest Neighbor Search. ([n. d.]).

[15] Andrew Kane. 2026. pgvector: Open-Source VSS for PostgreSQL. [github.com.](https://github.com/pgvector/pgvector)

[16] Leonardo Kuffo and Peter Boncz. 2026. Stop Indexing at Full Precision: Revisiting

Clustering for Vector Embeddings. _arXiv preprint arXiv:2608.14648_ (2026).

[17] Leonardo Kuffo, Sven Hepkema, and Peter Boncz. 2026. A Super Fast K-means

for Indexing Vector Embeddings. _arXiv preprint arXiv:2603.20009_ (2026).

[18] Leonardo Kuffo, Elena Krippner, and Peter Boncz. 2025. PDX: A data layout for

vector similarity search. _Proc. SIGMOD_ 3, 3 (2025), 1–26.

[19] LanceDB. 2025. Lance: Modern Columnar Data Format for ML. [github.com.](https://github.com/lancedb/lance)

[20] Viktor Leis, Peter Boncz, Alfons Kemper, and Thomas Neumann. 2014. Morsel
driven parallelism: a NUMA-aware query evaluation framework for the manycore age. In _Proc. SIGMOD_ . 743–754.

[21] Hui Li, Shiyuan Deng, Xiao Yan, Xiangyu Zhi, and James Cheng. 2025. SAQ:

Pushing the limits of vector quantization through code adjustment and dimension
segmentation. _Proceedings of the ACM on Management of Data_ 3, 6 (2025), 1–25.

[22] Jiayi Liu, Yunan Zhang, Chenzhe Jin, Aditya Gupta, Shige Liu, and Jianguo Wang.

2026. Fast Vector Search in PostgreSQL: A Decoupled Approach.. In _CIDR_ .

[23] Duo Lu, Helena Caminal, Manos Chatzakis, Yannis Papakonstantinou, Yannis

Chronis, Vaibhav Jain, and Fatma Özcan. 2026. An in-depth study of filteragnostic vector search on a postgresql database system:[experiments & analysis].
_Proc. SIGMOD_ 4, 3 (2026), 1–26.

[24] Yu A Malkov and Dmitry A Yashunin. 2018. Efficient and robust approximate

nearest neighbor search using hierarchical navigable small world graphs. _IEEE_
_transactions on pattern analysis and machine intelligence_ 42, 4 (2018), 824–836.

[25] Mixedbread AI. 2024. wikipedia-embed-en-2023-11. [huggingface.co.](https://huggingface.co/datasets/mixedbread-ai/wikipedia-embed-en-2023-11)

[26] Jason Mohoney, Devesh Sarda, Mengze Tang, Shihabur Rahman Chowdhury,

Anil Pacaci, Ihab F Ilyas, Theodoros Rekatsinas, and Shivaram Venkataraman.
2025. Quake: adaptive indexing for vector search. In _19th USENIX Symposium on_
_Operating Systems Design and Implementation (OSDI 25)_ . 153–169.

[27] James Jie Pan, Jianguo Wang, and Guoliang Li. 2024. Survey of vector database

management systems: J. Jie et al. _PVLDB_ 33, 5 (2024), 1591–1615.

[28] Liana Patel, Peter Kraft, Carlos Guestrin, and Matei Zaharia. 2024. Acorn: Perfor
mant and predicate-agnostic search over vector embeddings and structured data.
_Proc. SIGMOD_ 2, 3 (2024), 1–27.

[29] Paweł Pery, Felipe Cardeneti Mendes, and Jakub Lazinski. 2025. Building a Low
Latency Vector Search Engine for ScyllaDB. [scylladb.com.](https://www.scylladb.com/2025/10/08/building-a-low-latency-vector-search-engine/) Accessed: 2026-08-04.

[30] Qdrant. 2024. DBpedia with OpenAI text-embedding-3-large. [huggingface.co.](https://huggingface.co/datasets/Qdrant/dbpedia-entities-openai3-text-embedding-3-large-1536-1M)

[31] Mark Raasveldt and Hannes Mühleisen. 2019. DuckDB: An Embeddable Analyti
cal Database. In _Proc. SIGMOD_ . 1981–1984.

[32] Mark Raasveldt and Hannes Mühleisen. 2025. DuckLake: A Simple Integrated

Lakehouse Format. [https://ducklake.select.](https://ducklake.select)

[33] Aditi Singh, Suhas Jayaram Subramanya, Ravishankar Krishnaswamy, and Har
sha Vardhan Simhadri. 2021. Freshdiskann: A fast and accurate graph-based ann
index for streaming similarity search. _arXiv preprint arXiv:2105.09613_ (2021).

[34] Nathan VanBenschoten. 2026. ANN v3: 200ms p99 Query Latency over 100 Billion

Vectors. Accessed: 2026-12-07. [https://turbopuffer.com/blog/ann-v3](https://turbopuffer.com/blog/ann-v3)

[35] Ash Vardanian. 2023. USearch: Smaller & Faster Single-File Similarity Search

Engine. [https://github.com/unum-cloud/usearch.](https://github.com/unum-cloud/usearch)

[36] Jianguo Wang, Xiaomeng Yi, Rentong Guo, Hai Jin, Peng Xu, Shengjun Li, Xi
angyu Wang, Xiangzhou Guo, Chengming Li, Xiaohai Xu, et al. 2021. Milvus: A
purpose-built vector data management system. In _Proc. SIGMOD_ . 2614–2627.

[37] Chuangxian Wei, Bin Wu, Sheng Wang, Renjie Lou, Chaoqun Zhan, Feifei Li, and

Yuanzhe Cai. 2020. AnalyticDB-V: A Hybrid Analytical Engine Towards Query
Fusion for Structured and Unstructured Data. _PVLDB_ 13, 12 (2020), 3152–3165.

[38] Jiadong Xie, Yingfan Liu, and Jeffrey Xu Yu. 2026. Advances of Query Processing

in Vector Databases. _Proceedings of the VLDB Endowment_ 19, 12 (2026), 4893–4899.

[39] Yuming Xu, Hengyu Liang, Jin Li, Shuotao Xu, Qi Chen, Qianxi Zhang, Cheng

Li, Ziyue Yang, Fan Yang, Yuqing Yang, et al. 2023. Spfresh: Incremental in-place
update for billion-scale vector search. In _Proc. SOSP_ . 545–561.

[40] Dun Zhang, Jiacheng Li, Ziyang Zeng, and Fulong Wang. 2024. Jasper and stella:

distillation of sota embedding models. _arXiv preprint arXiv:2412.19048_ (2024).

[41] Andreas Zimmerer, Damien Dam, Jan Kossmann, Juliane Waack, Ismail Oukid,

and Andreas Kipf. 2025. Pruning in Snowflake: Working smarter, not harder. In
_Proc. SIGMOD_ . 757–770.
