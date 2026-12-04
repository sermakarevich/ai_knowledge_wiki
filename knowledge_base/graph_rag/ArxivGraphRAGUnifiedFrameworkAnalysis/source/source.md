# In-depth Analysis of Graph-based RAG in a Unified Framework
PDF: https://arxiv.org/abs/2503.04338 (source.pdf 2557780 bytes > 2 MB, not copied; original: /Users/sergii/.local/share/agentic_factory/distill/distill-graphrag-unified-graphrag-analysis-2026-10-17/source.pdf)
Source: https://arxiv.org/abs/2503.04338
Kind: pdf
Fetched: 2026-10-17T15:50:59.776524+00:00
Tool: pdftotext
Topic: graph_rag

                                          In-depth Analysis of Graph-based RAG in a Unified Framework
                                                              Yingli Zhou                                              Yaodong Su                                        Youran Sun
                                                The Chinese University of Hong                            The Chinese University of Hong                       The Chinese University of Hong
                                                    Kong, Shenzhen, China                                     Kong, Shenzhen, China                                Kong, Shenzhen, China
                                                 yinglizhou@link.cuhk.edu.cn                               224045002@link.cuhk.edu.cn                           youransun@link.cuhk.edu.cn

                                                               Shu Wang                                              Taotao Wang                                         Runyuan He
                                                The Chinese University of Hong                            The Chinese University of Hong                       The Chinese University of Hong
                                                    Kong, Shenzhen, China                                      Kong, Shenzhen, China                               Kong, Shenzhen, China
                                                 shuwang3@link.cuhk.edu.cn                                 taotaowang@link.cuhk.edu.cn                          123090163@link.cuhk.edu.cn




arXiv:2503.04338v2 [cs.IR] 27 Apr 2026
                                                          Yongwei Zhang                                               Sicong Liang                                        Xilin Liu
                                                   Huawei Cloud Computing                                     Huawei Cloud Computing                             Huawei Cloud Computing
                                                     Technologies Co., Ltd.                                      Technologies Co., Ltd.                            Technologies Co., Ltd.
                                                 zhangyongwei11@huawei.com                                    liangsicong2@huawei.com                             liuxilin3@huawei.com

                                                                                            Yuchi Ma                                        Yixiang Fang∗
                                                                                  Huawei Cloud Computing                         The Chinese University of Hong
                                                                                    Technologies Co., Ltd.                           Kong, Shenzhen, China
                                                                                   mayuchi1@huawei.com                             fangyixiang@cuhk.edu.cn

                                         ABSTRACT                                                                                                                        Prompt
                                                                                                                                                        Query
                                         Graph-based Retrieval-Augmented Generation (RAG) has proven
                                         effective in integrating external knowledge into large language                            Vanilla              🔍
                                                                                                                                     RAG                                 …             LLM       Wrong!
                                         models (LLMs), improving their factual accuracy, adaptability, in-
                                         terpretability, and trustworthiness. A number of graph-based RAG                                              Corpus      Retrieved Chunks
                                         methods have been proposed in the literature. However, these meth-
                                                                                                                                                                             Prompt
                                         ods have not been systematically and comprehensively compared                                                  Query
                                         under the same experimental settings. In this paper, we first sum-
                                                                                                                                Graph-based               Build 🔍
                                         marize a unified framework to incorporate all graph-based RAG
                                                                                                                                    RAG                                                  LLM     Correct!
                                         methods from a high-level perspective. We then extensively com-                                                  Graph
                                         pare representative graph-based RAG methods over a range of                                               Corpus        Graph    Relevant Information
                                         questing-answering (QA) datasets – from specific questions to ab-                       Figure 1: Overview of vanilla RAG and graph-based RAG.
                                         stract questions – and examine the effectiveness of all methods,                       PVLDB Artifact Availability:
                                         providing a thorough analysis of graph-based RAG approaches.                           The source code, data, and/or other artifacts have been made available at
                                         As a byproduct of our experimental analysis, we are also able to                       https://github.com/JayLZhou/GraphRAG.
                                         identify new variants of the graph-based RAG methods over spe-
                                         cific QA and abstract QA tasks respectively, by combining existing                     1    INTRODUCTION
                                         techniques, which outperform the state-of-the-art methods. Finally,                    The development of Large Language Models (LLMs) like GPT-4 [1],
                                         based on these findings, we offer promising research opportunities.                    Qwen2.5 [93], and Llama 3.1 [15] has sparked a revolution in the
                                         We believe that a deeper understanding of the behavior of existing                     field of artificial intelligence [23, 32, 48, 57, 66, 86, 87, 101]. De-
                                         methods can provide new valuable insights for future research.                         spite their remarkable comprehension and generation capabilities,
                                                                                                                                LLMs may still generate incorrect outputs due to a lack of domain-
                                         PVLDB Reference Format:                                                                specific knowledge, real-time updated information, and proprietary
                                         Yingli Zhou, Yaodong Su, Youran Sun, Shu Wang, Taotao Wang, Runyuan                    knowledge, which are outside LLMs’ pre-training corpus, known
                                         He, Yongwei Zhang, Sicong Liang, Xilin Liu, Yuchi Ma, and Yixiang Fang.
                                                                                                                                as “hallucination” [70].
                                         In-depth Analysis of Graph-based RAG in a Unified Framework. PVLDB,
                                                                                                                                   To bridge this gap, the Retrieval Augmented Generation (RAG)
                                         18(13): 5623 - 5637, 2025.
                                                                                                                                technique [19, 22, 31, 33, 90, 95, 99] has been proposed, which
                                         doi:10.14778/3773731.3773738
                                                                                                                                supplements LLM with external knowledge to enhance its factual
                                         ∗ Yixiang Fang is the corresponding author.
                                                                                                                                accuracy and trustworthiness. Given a user query 𝑄, the key idea
                                         This work is licensed under the Creative Commons BY-NC-ND 4.0 International
                                         License. Visit https://creativecommons.org/licenses/by-nc-nd/4.0/ to view a copy of
                                                                                                                                of naive-based RAG [43] (i.e., vanilla RAG) is to retrieve relevant
                                         this license. For any use beyond those covered by this license, obtain permission by   chunks from the external corpus, and then feed them along with 𝑄
                                         emailing info@vldb.org. Copyright is held by the owner/author(s). Publication rights
                                         licensed to the VLDB Endowment.                                                        doi:10.14778/3773731.3773738
                                         Proceedings of the VLDB Endowment, Vol. 18, No. 13 ISSN 2150-8097.
Table 1: Classification of existing representative graph-based RAG methods. Index Component indicates which graph elements
(e.g., nodes, relationships, communities) are stored in the index.

 Method              Graph Type                Index Component        Retrieval Primitive                 Retrieval Granularity                    Specific QA   Abstract QA

 RAPTOR [75]         Tree                      Tree node              Question vector                     Tree node                                    ✓             ✓
 KGP [88]            Passage Graph             Entity                 Question                            Chunk                                        ✓             ✗
 HippoRAG [26]       Knowledge Graph           Entity                 Entities in question                Chunk                                        ✓             ✗
 G-retriever [30]    Knowledge Graph           Entity, Relationship   Question vector                     Subgraph                                     ✓             ✗
 ToG [80]            Knowledge Graph           Entity, Relationship   Question                            Subgraph                                     ✓             ✗
 DALK [45]           Knowledge Graph           Entity                 Entities in question                Subgraph                                     ✓             ✗
 LGraphRAG [16]      Textual Knowledge Graph   Entity, Community      Question vector                     Entity, Relationship, Chunk, Community       ✓             ✗
 GGraphRAG [16]      Textual Knowledge Graph   Community              Question vector                     Community                                    ✗             ✓
 FastGraphRAG [20]   Textual Knowledge Graph   Entity                 Entities in question                Entity, Relationship, Chunk                  ✓             ✓
 LLightRAG [25]      Rich Knowledge Graph      Entity, Relationship   Low-level keywords in question      Entity, Relationship, Chunk                  ✓             ✓
 GLightRAG [25]      Rich Knowledge Graph      Entity, Relationship   High-level keywords in question     Entity, Relationship, Chunk                  ✓             ✓
 HLightRAG [25]      Rich Knowledge Graph      Entity, Relationship   Both high- and low-level keywords   Entity, Relationship, Chunk                  ✓             ✓



as a prompt into LLM to generate answers. Consequently, RAG tech-                               Our work. To address the above issues, in this paper, we conduct
niques have been widely applied in various fields, especially in do-                         an in-depth study on graph-based RAG methods. We first summa-
mains where LLMs need to generate reliable outputs, such as health-                          rize a novel unified framework with four stages, namely ❶ Graph
care [57, 86, 101], finance [48, 66], and education [23, 87]. Moreover,                      building, ❷ Index construction, ❸ Operator configuration, and ❹
RAG has proven highly useful in many data management tasks,                                  Retrieval & generation, which captures the core ideas of all exist-
including NL2SQL [17, 44], data cleaning [18, 46, 62, 73], knob tun-                         ing methods. Under this framework, we systematically compare
ing [24, 42], DBMS diagnosis [77, 102, 103], and SQL rewrite [50, 81].                       12 existing representative graph-based RAG methods. We conduct
In turn, the database community has recently begun to actively                               comprehensive experiments on the widely used question-answering
explore how to build efficient and reliable RAG systems [2, 37].                             (QA) datasets, including the specific and abstract questions, which
Due to the important role of the RAG technique in LLM-based                                  evaluate the effectiveness of these methods in handling diverse
applications, numerous RAG methods have been proposed in the                                 query types and provide an in-depth analysis.
past year [31, 47]. Among these methods, the state-of-the-art RAG                               In summary, our principal contributions are as follows.
approaches typically use the graph data as the external data (also
                                                                                                   • Summarize a novel unified framework with four stages for
called graph-based RAG), since they capture the rich semantic infor-
                                                                                                     graph-based RAG solutions from a high-level perspective
mation and link relationships between entities. Unlike vanilla RAG,
                                                                                                     (Sections 3 ∼ 6).
graph-based RAG methods retrieve relevant information related
                                                                                                   • Conduct extensive experiments from different angles us-
to the query 𝑄—such as nodes, relationships, or subgraphs—from
                                                                                                     ing various benchmarks, providing a thorough analysis
the graph, and then incorporate this information into the prompt
                                                                                                     of graph-based RAG methods. Based on our analysis, we
along with 𝑄 for the LLM to generate an answer. The overview of
                                                                                                     identify new variants of graph-based RAG methods, by
naive-based RAG and graph-based RAG is shown in Figure 1.
                                                                                                     combining existing techniques, which outperform the state-
   Recently, several mainstream database systems have started sup-
                                                                                                     of-the-art methods (Section 7).
porting graph-based RAG, including PostgreSQL [71], Neo4j [65],
                                                                                                   • Summarize lessons learned and propose practical research
and Databricks [12]. At the same time, graph-based RAG has be-
                                                                                                     opportunities that can facilitate future studies (Section 8).
come a core component in modern graph-native agentic systems,
such as LangGraph [41] and Chat2Graph [6]. Following the suc-                                   The rest of the paper is organized as follows. In Section 2, we
cess of graph-based RAG, researchers from fields such as data-                               present the preliminaries and introduce a novel unified framework
base, data mining, machine learning, and natural language pro-                               for graph-based RAG solutions in Section 3. In Sections 4 through
cessing have designed efficient and effective graph-based RAG                                6, we compare the graph-based RAG methods under our unified
methods [10, 16, 25, 26, 34, 45, 49, 70, 75, 88, 89, 91, 96, 105]. In                        framework. The comprehensive experimental results and analysis
Table 1, we summarize the key characteristics of 12 representative                           are reported in Section 7. Section 9 reviews related work while
graph-based RAG methods based on the graph types they rely on,                               Section 10 summarizes the paper.
their index components, retrieval primitives and granularity, and
the types of tasks they support. After a careful literature review, we                       2     PRELIMINARIES
make the following observations. First, no prior work has proposed
                                                                                             In this section, we review some key concepts of LLM and the general
a unified framework to abstract the graph-based RAG solutions and
                                                                                             workflow of graph-based RAG methods.
identify key performance factors. Second, existing works focus on
evaluating the overall performance, but not individual components.
Third, there is no existing comprehensive comparison between all                             2.1    Large Language Models (LLMs)
these methods in terms of accuracy and efficiency.                                           We introduce some fundamental concepts of LLMs, including LLM
                                                                                             prompting and retrieval augmented generation (RAG).
                           Figure 2: Workflow of graph-based RAG methods under our unified framework.

   LLM Prompting. After instruction tuning on large corpus of                Algorithm 1: A unified framework for graph-based RAG
human interaction scenarios, LLM is capable of following human                input : Corpus D, user question 𝑄, and parameters P
instructions to complete different tasks [14, 67]. Specifically, given        output : The answers for user question 𝑄
the task input, we construct a prompt that encapsulates a com-              1 C ← split D into multiple chunks;
prehensive task description. The LLM processes this prompt to                 // (1) Graph building.
fulfill the task and generate the corresponding output. Note that           2 G ←GraphBuilding(C);
pre-training on trillions of bytes of data enables LLM to generalize          // (2) Index construction.
to diverse tasks by simply adjusting the prompt [67].                       3 I ← IndexConstruction(G, C);
   Retrieval Augmented Generation. During completing tasks                    // (3) Operator configuration.
with prompting, LLMs often generate erroneous or meaningless                4 O ← OperatorConfiguration( P);
responses, i.e., the hallucination problem [32]. To mitigate the prob-        // (4) Retrieve relevant information and generate
lem, retrieval augmented generation (RAG) is utilized as an ad-                  response.
vanced LLM prompting technique by using the knowledge within                5 R ← Retrieval&generation(G, I, O, 𝑄, C);
the external corpus, typically including two major steps [22]: (1) re-      6 return R;
trieval: given a user question 𝑄, using the index to retrieve the most
relevant (i.e., top-𝑘) chunks to 𝑄, where the large corpus is first split
                                                                            the following four stages (lines 2-5): (1) Build the graph G for input
into smaller chunks, and (2) generation: guiding LLM to generate
                                                                            chunks C (Section 4); (2) Construct the index based on the graph G
answers with the retrieved chunks along with 𝑄 as a prompt.
                                                                            from the previous stage (Section 5); (3) Configure the retriever op-
                                                                            erators for subsequent retrieving stages (Section 6), and (4) For the
2.2    Graph-based RAG                                                      input user question 𝑄, retrieve relevant information from G using
Unlike vanilla RAG, graph-based RAG methods employ graph                    the selected operators and feed them along with the question 𝑄 into
structures built from external corpus to enhance contextual un-             the LLM to generate the answer. The workflow of graph-based RAG
derstanding in LLMs and generate more informed and accurate                 methods under our framework is shown in Figure 2. We note that
responses [70]. Typically, graph-based RAG methods are composed             graph-based RAG methods differ across the four stages. Specifically,
of three major stages: (1) graph building: given a large corpus D           as shown in Table 1, different methods construct distinct types of
with 𝑑 chunks, for each chunk, an LLM extracts nodes and edges,             graphs in Stage ❶, build different indices in Stage ❷, and retrieve
which are then combined to construct a graph G; (2) retrieval: given        information at varying levels of granularity. Consequently, they
a user question 𝑄, using the index to retrieve the most relevant            employ different operators for retrieval, leading to variations in
information (e.g., nodes or subgraphs) from G, and (3) generation:          both Stage ❸ and Stage ❹. Note that the query is first converted
guiding LLM to generate answers by incorporating the retrieved              into a retrieval primitive, which serves as the basis for retrieval in
information into the prompt along with 𝑄.                                   each method (see Section 6.3).

3     A UNIFIED FRAMEWORK                                                   4   GRAPH BUILDING
In this section, we develop a novel unified framework, consisting           The graph building stage aims to transfer the input corpus into a
of four stages: ❶ Graph building, ❷ Index construction, ❸ Operator          graph, serving as a fundamental component in graph-based RAG
configuration, and ❹ Retrieval & generation, which can cover all            methods. Before building a graph, the corpus is first split into
existing graph-based RAG methods, as shown in Algorithm 1.                  smaller chunks. Then, an LLM or other tools are used to construct
   Specifically, given the large corpus D, we first split it into multi-    nodes and edges based on these chunks, as shown in Figure 2❶. We
ple chunks C (line 1). We then sequentially execute operations in           note that this preprocessing step is essential for all RAG methods.
Further details are provided in our technical report [74]. There        is generated by encoding a description that combines its associated
are five types of graphs, each with a corresponding construction        context (e.g., description) and the names of its linked entities.
method; we present a brief description of each graph type and its       ❸ Community index stores the community reports for each commu-
construction method below:                                              nity, where communities are generated by the clustering algorithm
❶ Passage Graph. In the passage graph (PG), each chunk repre-           and the LLM produces the reports. Specifically, Leiden [83] algo-
sents a node, and edges are built by the entity linking tools [88].     rithm is utilized by LGraphRAG and GGraphRAG.
If two chunks contain a number of the same entities larger than a          Remark. Relationship index tends to have a larger size, whereas
threshold, we link an edge for these two nodes.                         the Community index is more compact incurs the highest construc-
❷ Tree. The tree is constructed in a progressive manner, where          tion cost in terms of tokens and time, and provides the detailed
each chunk represents the leaf node in the tree. Then, it uses an       comparisons of these indices in our technical report [74].
LLM to generate higher-level nodes. Specifically, at the 𝑖-th layer,
the nodes of (𝑖 + 1)-th layer are created by clustering nodes from      6     RETRIEVAL AND GENERATION
the 𝑖-th layer that does not yet have parent nodes. For each cluster
                                                                        In this section, we explore the key steps in graph-based RAG meth-
with more than two nodes, the LLM generates a virtual parent node
                                                                        ods, i.e., selecting operators, and using them to retrieve relevant
with a high-level summary of its child node descriptions.
                                                                        information to question 𝑄.
❸ Knowledge Graph. The knowledge graph (KG) is constructed
by extracting entities and relationships from each chunk, where
each entity represents an object and the relationship denotes the       6.1    Retrieval operators
semantic relation between two entities.                                 In this subsection, we demonstrate that the retrieval stage of vari-
❹ Textual Knowledge Graph. A textual knowledge graph (TKG) is a         ous graph-based RAG methods can be abstracted into a modular
specialized KG (following the same construction step as KG), with       sequence of operators. Different methods select and compose these
the key difference being that in a TKG, each entity and relationship    operators in distinct ways, enabling flexible and extensible retrieval
is assigned a brief textual description.                                pipelines. By systematically analyzing existing graph-based RAG
❺ Rich Knowledge Graph. The rich knowledge graph (RKG) is an            implementations, we identify a comprehensive set of 19 retrieval
extended version of TKG, containing more information, including         operators, and based on the granularity of retrieval, we classify
textual descriptions for entities and relationships, as well as key-    the operators into five categories. We note that most operators are
words for relationships. We summarize the key characteristics of        derived from designs described in the original papers—though often
each graph type in Table 2, considering their contained attributes      unnamed—so we assign them meaningful and consistent names.
(e.g., inclusion of entity names and descriptions), the time and num-   For the remaining operators, which are not explicitly defined in
ber of tokens required for construction, the resulting graph size,      the literature, we extract and summarize them based on source
and the richness of information contained within each graph. In         code analysis. Importantly, by selecting and arranging these op-
addition, we provide a case study of how the five types of graphs       erators in different sequences, all existing (and potentially future)
are constructed from the external corpus in Figure 3. The detailed      graph-based RAG methods can be implemented.
descriptions are shown in our technical report [74].                       • Node type. This type of operator focuses on retrieving “impor-
                                                                        tant” nodes for a given question, and based on the selection policy,
                                                                        there are seven different operators to retrieve nodes. ❶ VDB lever-
5   INDEX CONSTRUCTION                                                  ages the vector database to retrieve nodes by computing the vector
To support efficient online querying, existing graph-based RAG          similarity with the query vector. ❷ RelNode extracts nodes from
methods typically include an index-construction stage, which in-        the provided relationships. ❸ PPR uses the Personalized PageR-
volves storing graph elements — such as entities and relationships      ank (PPR) algorithm [29] to identify the top-𝑘 similar nodes to the
— in a vector database and computing community reports to enable        question, where the restart probability of each node is based on its
efficient online retrieval, as shown in Figure 2❷. Generally, there     similarity to the entities in the given question. ❹ Agent utilizes
are three types of indices, ❶ Node index, ❷ Relationship index, and     the capabilities of LLMs to select nodes from a list of candidate
❸ Community index, where for the first two types, we use the well-      nodes. ❺ Onehop selects the one-hop neighbor entities of the given
known text-encoder models, such as BERT [13] or ColBert [40] to         entities. ❻ Link selects the top-1 most similar entity for each entity
generate embeddings for nodes or relationships in the graph.            in the given set from the vector database. ❼ TF-IDF retrieves the
❶ Node index stores the graph nodes in the vector database. For         top-𝑘 relevant entities by ranking them based on term frequency
RAPTOR, G-retriever, DALK, FastGraphRAG, LGraphRAG, LLightRAG,          and inverse document frequency from the TF-IDF matrix.
and HLightRAG, all nodes in the graph are directly stored in the vec-      • Relationship type. These operators are designed to retrieve rela-
tor database. For each node in KG, its embedding vector is generated    tionships from the graph that are most relevant to the user question.
by encoding its entity name, while for nodes in Tree, TKG, and RKG,     There are four operators:❶ VDB, ❷ Onehop, ❸ Aggregator, and
the embedding vectors are generated by encoding their associated        ❹ Agent. Specifically, the VDB operator also uses the vector data-
textual descriptions. In KGP, it stores the TF-IDF matrix [28], which   base to retrieve relevant relationships. The Onehop operator selects
represents the term-weight distribution across different nodes (i.e.,   relationships linked by one-hop neighbors of the given selected
chunks) in the index.                                                   entities. The Aggregator operator builds upon the PPR operator in
❷ Relationship index stores the relationships of the graph in a         the node operator. Given the PPR scores of entities, the most rele-
vector database, where for each relationship, its embedding vector      vant relationships are determined by leveraging entity-relationship
                                                      Table 2: Comparison of different types of graph.

           Entity     Entity       Entity          Relationship     Relationship        Relationship        Edge           Token             Graph       Information       Construction
 Graph
           Name       Type       Description          Name           Keyword            Description        Weight        Consuming            Size         Richness           Time
 Tree        ✗           ✗             ✗                 ✗                 ✗                  ✗                ✗              ★               ★              ★★                  ★
 PG          ✗           ✗             ✗                 ✗                 ✗                  ✗                ✗             N/A            ★★★★             ★                 ★★★★
 KG          ✓           ✗             ✗                 ✓                 ✗                  ✗                ✓              ★★             ★★             ★★★                 ★★
 TKG         ✓           ✓             ✓                 ✗                 ✗                  ✓                ✓             ★★★            ★★★            ★★★★                ★★★
 RKG         ✓           ✓             ✓                 ✗                 ✓                  ✓                ✓             ★★★            ★★★           ★★★★★                ★★★


          Elon Musk, the multifaceted         ❶ Tree            Layer 3:       New Chunk             Visionary founders              ❷ Passage graph
          entrepreneur behind Tesla and                                                              revolutionized technology …
          PayPal, is the founder of Space                                       summary                                                       Chunk 1           Chunk 5
          Exploration Technologies Corp.         Layer 2:     New Chunk                           New Chunk
          (SpaceX) in 2002. Driven by a                                                                                                     Chunk 2                     Chunk 6
          vision to reduce …
                                             Layer 1:         summary                                summary                                                connected by same entities
                                               Chunk 1        Chunk 2      Chunk 3       Chunk 4       Chunk 5         Chunk 6               Chunk 3                    Chunk 4
                      Chunk 1
                                              ❸ Knowledge graph                             ❹ Textual knowledge graph                          ❺ Rich knowledge graph
                     Chunk 2                                                                  entities                                        entities      relations
                                                   entities        relations                                       relations
           split     Chunk 3                                      Name: Elon Musk                                                                          Name: Elon Musk
                                                                                                        Name: Elon Musk
                     Chunk 4                                                                            Description: Elon Musk is a CEO…                   Description: Elon Musk is a CEO…


                     Chunk 5
Corpus                                                              Source: Elon Musk
                                                                    Target: SpaceX
                                                                                                                                                 Source: Elon Musk Target: SpaceX
                                                                                                                                                 Name : Founder of Weight: 2
                                                                                           Source: Elon Musk Target: SpaceX
                     Chunk 6                                        Name : Founder of      Name : Founder of Weight: 2                           Description: Individual founded organization
                                                                    Weight: 2              Description: Individual founded organization          Keywords: startup, industry
                      Chunks


                                                             Figure 3: Examples of five types of graphs.

          Table 3: Operators utilized in graph-based RAG methods; “N/A” means that this type of operator is not used.

         Method                             Node                  Relationship                     Chunk                                  Subgraph                Community
         RAPTOR                         VDB                          N/A                         N/A                                   N/A                              N/A
         KGP                          TF-IDF                         N/A                         N/A                                   N/A                              N/A
         HippoRAG                   Link + PPR                    Aggregator                  Aggregator                               N/A                              N/A
         G-retriever                    VDB                           VDB                        N/A                                 Steiner                            N/A
         ToG                   Link + Onehop + Agent            Onehop + Agent                   N/A                                   N/A                              N/A
         DALK                  Link + Onehop + Agent                 N/A                         N/A                           KhopPath + AgentPath                     N/A
         FastGraphRAG            Link + VDB + PPR                 Aggregator                  Aggregator                               N/A                              N/A
         LGraphRAG                      VDB                         Onehop                    Occurrence                               N/A                            Entity
         RGraphRAG                      N/A                          N/A                         N/A                                   N/A                             Layer
         LLightRAG                      VDB                         Onehop                    Occurrence                               N/A                              N/A
         GLightRAG                    FromRel                         VDB                      FromRel                                 N/A                              N/A
         HLightRAG                 VDB + FromRel                 Onehop + VDB            Occurrence + FromRel                          N/A                              N/A


interactions. Specifically, the score of each relationship is obtained                         for each relationship, we identify its two associated entities. If both
by summing the scores of the two entities it connects. Thus, the                               entities appear in the same chunk, the chunk’s score is incremented
top-𝑘 relevant relationships can be selected. The key difference for                           by 1. After processing all relationships, the top-𝑘 chunks with the
the Agent operator is that, instead of using a candidate entity list,                          highest scores are selected.
it uses a candidate relationship list, allowing the LLM to select the                              • Subgraph type. There are three operators to retrieve the rele-
most relevant relationships based on the question.                                             vant subgraphs from the graph G: The ❶ KhopPath operator aims
    • Chunk type. The operators in this type aim to retrieve the                               to identify 𝑘-hop paths in G by iteratively finding such paths where
most relevant chunks to the given question. There are three opera-                             the start and end points belong to the given entity set. After iden-
tors: ❶ Aggregator, ❷ FromRel, and ❸ Occurrence. Specifically,                                 tifying a path, the entities within it are removed from the entity
Aggregator uses the relationship score vector from the Link opera-                             set, and this process repeats until the entity set is empty. Note that
tor and a relationship–chunk interaction matrix to aggregate chunk                             if two paths can be merged, they are combined into one path. For
scores via matrix multiplication, selecting the top-𝑘 chunks with the                          example, if we have two paths 𝐴 → 𝐵 → 𝐶 and 𝐴 → 𝐵 → 𝐶 → 𝐷,
highest scores. For FromRel: Given a set of relationships, all chunks                          we can merge them into a single path 𝐴 → 𝐵 → 𝐶 → 𝐷. The ❷
containing at least one of them are retrieved. The Occurrence se-                              Steiner operator first identifies the relevant entities and relation-
lects the top-𝑘 chunks based on the given relationships. Specifically,                         ships, then uses these entities as seed nodes to construct a Steiner
tree [28]. The ❸ AgentPath operator aims to identify the most             Table 4: Datasets used in our experiments; The underlined
relevant 𝑘-hop paths to a given question, by using LLM to filter out      number of chunks denotes that the dataset is pre-split into
the irrelevant paths.                                                     chunks by the expert annotator.
   • Community type. Only the LGraphRAG and GGraphRAG using
the community operators, which includes two detailed operators,                 Dataset      # of Tokens   # of Questions   # of Chunks    QA Type
❶ Entity, and ❷ Layer. This operator first identifies communities             MultihopQA       1,434,889            2,556           609   Specific QA
that contain the specified entities, with each community maintain-              Quality        1,522,566            4,609           265   Specific QA
                                                                                PopQA          2,630,554            1,172        33,595   Specific QA
ing an associated entity list. It then ranks the selected communities         MusiqueQA        3,280,174            3,000        29,898   Specific QA
based on relevance scores assigned by the LLM, returning the top-𝑘             HotpotQA        8,495,056            3,702        66,581   Specific QA
highest-scoring ones. Each community is associated with a layer                 ALCE          13,490,670              948        89,562   Specific QA
attribute, and the Layer operator retrieves all communities at or                 Mix            611,602             125            61    Abstract QA
below the specified layer.                                                    MultihopSum      1,434,889             125           609    Abstract QA
                                                                               Agriculture     1,949,584             125            12    Abstract QA
                                                                                   CS          2,047,923             125            10    Abstract QA
6.2    Operator configuration                                                    Legal         4,774,255             125            94    Abstract QA

Under our unified framework, any existing graph-based RAG method
                                                                          𝑄 to form the final prompt for LLM response generation. Generally,
can be implemented by leveraging the operator pool along with
                                                                          there are two types of answer generation paradigms: ❶ Directly
specific method parameter P, as shown in Figure 2❸. Instead, P
                                                                          and ❷ Map-Reduce. The former directly utilizes the LLM to generate
acts as a control module that configures the retrieval pipeline for a
                                                                          the answer. The Map-Reduce strategy in GGraphRAG prompts the
given graph-based RAG method by determining: (1) which atomic
                                                                          LLM to generate partial answers and confidence scores from each
operators should be used in the method; and (2) the execution order
                                                                          retrieved community. These (answer, score) pairs are ranked, and
of these operators within the retrieval process.
                                                                          the top ones are appended to form the final prompt for answer
   In Table 3, we present how the existing graph-based RAG meth-
                                                                          generation. An example is shown in [74].
ods utilize our provided operators to assemble their retrieval stages.
For example, LLightRAG first applies the VDB operator to retrieve
relevant nodes, then uses the Onehop operator to retrieve relevant
                                                                          7     EXPERIMENTS
relationships, and finally employs the Occurrence operator to ob-         We now present the experimental results. Section 7.1 discusses the
tain the relevant chunks. In the above example, we can set P = ⟨          setup. We discuss the results for specific QA and abstract QA tasks
VDB, Onehop, Occurrence⟩. Essentially, the parameter P represents         in Sections 7.2 and 7.3, respectively.
the retrieval configuration to distinguish the retrieval stage for each
specific graph-based RAG method. Due to this independent and              7.1      Setup
modular decomposition of all graph-based RAG methods, we not                Workflow of our evaluation. We present the first open-source
only gain a deeper understanding of how these approaches work             testbed for graph-based RAG methods, which (1) collects and re-
but also gain the flexibility to combine these operators to create        implements 12 representative methods within a unified framework
new methods. Besides, new operators can be easily created, for            (as depicted in Section 3). (2) supports a fine-grained comparison
example, we can create a new operator VDB within the community            over the building blocks of the retrieval stage with up to 100+ vari-
type, which allows us to retrieve the most relevant communities           ants, and (3) provides a comprehensive evaluation over 11 datasets
by using vector search to compare the semantic similarity between         with various metrics in different scenarios. We summarize the work-
the question and the communities. In our later experimental results       flow of our empirical study in [74].
(see Exp.5 in Section 7.3), thanks to our modular design, we can             Benchmark Dataset. We employ 11 widely used real-world
design a new state-of-the-art RAG method by first creating two            datasets [16, 25, 26, 33] to evaluate the performance of each graph-
new operators and combining them with the existing operators.             based RAG method. These datasets span various corpus domains
                                                                          and cover diverse task types.
6.3    Retrieval & generation                                                    • Specific. This group focuses on detail-oriented questions
In the Retrieval & generation stage, the graph-based RAG methods                   referencing specific entities (e.g., “Who won the 2024 U.S.
first go through a Question conversion stage (see the second subfig-               presidential election?”). We divide them into two types
ure on the right side of Figure 2), which aims to transfer the user                based on complexity: Simple (answerable from one or two
input question 𝑄 into the retrieval primitive D, where D denotes                   chunks without reasoning): Quality [68], PopQA [60], Hot-
the atomic retrieval unit, such as entities or keywords in 𝑄, and the              potQA [94]) and Complex (requiring multi-hop reasoning
embedding vector of 𝑄.                                                             and synthesis): MultihopQA [82], MusiqueQA [84], ALCE [21]).
   In the Question conversion stage, DALK, HippoRAG, and ToG extract             • Abstract. Unlike the previous groups, the questions in this
entities from the question; KGP directly uses the original question                category are not centered on specific factual queries. In-
as the retrieval primitive. The three versions of LightRAG extract                 stead, they involve abstract, conceptual inquiries that en-
keywords from the question as the retrieval primitive, and the                     compass broader topics, summaries, or overarching themes.
remaining methods use the embedding vector of 𝑄.                                   An example of an abstract question is: “How does arti-
   Based on the retrieval primitive D and the selected operators,                  ficial intelligence influence modern education?”. The ab-
the most relevant information to 𝑄 is retrieved and combined with                  stract question requires a high-level understanding of the
Table 5: Comparison of methods on different datasets, where Purple denotes the best result, and Orange denotes the best result
excluding the best one; For the three largest datasets, we replace the clustering method in RAPTOR from Gaussian Mixture to
K-means, as the former fails to finish within two days; The results of this version (i.e., K-means) are marked with † .

                     MultihopQA           Quality         PopQA               MusiqueQA               HotpotQA                      ALCE
 Method
                  Accuracy   Recall      Accuracy    Accuracy   Recall     Accuracy   Recall      Accuracy   Recall      STRREC     STREM      STRHIT
 ZeroShot            49.022    34.256      37.058       28.592    8.263       1.833      5.072       35.467    42.407      15.454     3.692     30.696
 VanillaRAG          50.626    36.918      39.141      60.829    27.058      17.233     27.874      50.783     57.745     34.283     11.181    63.608
 G-retriever          42.019    43.116      31.807      17.084     6.075       2.733     11.662         —           —       9.754      2.215    19.726
 ToG                  41.941    38.435      34.888      47.677    23.727       9.367     20.536         —           —     13.975       3.059    29.114
 KGP                  48.161    36.272      33.955      57.255    24.635     17.333      27.572         —           —     27.692       8.755    51.899
 DALK                 53.952    47.232      34.251      45.604    19.159      11.367     22.484     33.252      47.232    21.408       4.114    44.937
 LLightRAG            44.053    35.528      34.780      38.885    16.764       9.667     19.810     34.144      41.811    21.937       5.591    43.776
 GLightRAG            48.474    38.365      33.413      20.944     8.146       7.267     17.204     25.581      33.297    17.859       3.587    37.131
 HLightRAG            50.313    41.613      34.368      41.244    18.071      11.000     21.143     35.647      43.334    25.578       6.540    50.422
 FastGraphRAG         52.895    44.278      37.275      53.324    22.433      13.633     24.470     43.193      51.007    30.190       8.544    56.962
 HippoRAG             53.760   47.671      48.297       59.900    24.946      17.000    28.117      50.324     58.860     23.357       6.962    43.671
 LGraphRAG           55.360    50.429       37.036      45.461    18.657      12.467     23.996     33.063      42.691    28.448       8.544    54.747
 RAPTOR              56.064     44.832     56.997      62.545    27.304     24.133†    35.595†     55.321†    62.424†    35.255†    11.076†    65.401†


        dataset contents, including five datasets: Mix [72], Multi-           350 Ascend 910B-3 NPUs [35]. Besides, Zeroshot [5], and vanilla
        hopSum [82], Agriculture [72], CS [72], and Legal [72].               RAG (denoted by VanillaRAG) [43] are also included in our study,
                                                                              which typically represent the model’s inherent capability and the
Their statistics, including the numbers of tokens, and questions,
                                                                              performance improvement brought by basic RAG, respectively. If a
and the question-answering (QA) types are reported in Table 4.
                                                                              method cannot finish in two days, we mark its result as N/A in the
For specific (both complex and simple) QA datasets, we use the
                                                                              figures and “—” in the tables.
questions provided by each dataset. While for abstract QA datasets,
                                                                                 Hyperparameter Settings. In our experiments, we use Llama-
We follow the question generation method introduced in [16], us-
ing GPT-4o to generate 125 questions per dataset with controlled              3-8B [15] as the default LLM, not only because it is the most widely
difficulty, which is also aligned with existing works [16, 20, 25, 70].       adopted model in recent RAG studies [98], but also due to its strong
The details and prompt template used for question generation are              capabilities in language understanding and reasoning [15], as well
provided in our technical report [74]. Note that MultihopQA and               as its practical efficiency for deployment. For LLM, we set the
MultihopSum originate from the same source, but differ in the types           maximum token length to 8,096, and use greedy decoding to gen-
of questions they include—the former focuses on complex QA tasks,             erate one sample for the deterministic output. For each method
while the latter on abstract QA tasks.                                        requiring top-𝑘 selection (e.g., chunks or entities), we set 𝑘 = 4 to
  Evaluation Metric. For the specific QA tasks, we use Accuracy               accommodate the token length limitation. We use one of the most
and Recall to evaluate performance on the first five datasets based           advanced text-encoding models, BGE-M3 [61], as the embedding
on whether gold answers are included in the generations instead of            model across all methods to generate embeddings for vector search.
strictly requiring exact matching, following [60, 76]. For the ALCE           If an expert annotator pre-splits the dataset into chunks, we use
dataset, answers are typically full sentences rather than specific            those as they preserve human insight. Otherwise, following exist-
options or words. Following existing works [21, 75], we use string            ing works [16, 25], we divide the corpus into 1,200-token chunks.
recall (STRREC), string exact matching (STREM), and string hit                For other hyperparameters of each method, we adopt the original
(STRHIT) as evaluation metrics. For abstract QA tasks, we adopt               code settings when available; otherwise, we reproduce them based
four evaluation metrics following prior works [16, 25]: Comprehen-            on the configurations described in the corresponding papers.
siveness, Diversity, Empowerment, and Overall, which assess an-
swer quality from different perspectives. We employ a head-to-head            7.2      Evaluation for specific QA
comparison strategy using GPT-4o as the evaluator. Specifically,              In this section, we evaluate the performance of different methods
for each pair of answers, the LLM is prompted to judge which one              on specific QA tasks.
is better with respect to a given metric, rather than assigning ex-                Exp.1. Overall performance. We report the metric values
plicit scores. This comparative approach is motivated by the strong           of all algorithms on specific QA tasks in Table 5. We can make the
performance of LLMs as evaluators of natural language generation,             following observations and analyses: (1) Generally, the RAG tech-
often matching or exceeding human judgments [85, 100]. We pro-                nique significantly enhances LLM performance across all datasets,
vide detailed descriptions of the evaluation protocol and example             and the graph-based RAG methods (e.g., HippoRAG and RAPTOR)
case studies for all four metrics in our technical report [74].               typically exhibit higher accuracy than VanillaRAG. However, if the
  Implementation. We implement all the algorithms in Python                   retrieved elements are not relevant to the given question, RAG may
with our proposed unified framework and try our best to ensure a              degrade the LLM’s accuracy. For example, on the Quality dataset,
native and effective implementation. All experiments are run on               compared to Zeroshot, RAPTOR improves accuracy by 53.80%, while
G-retriever decreases it by 14.17%. This is mainly because, for            Table 6: Time and token costs of all methods on specific QA.
simple QA tasks, providing only entities and relationships from a
subgraph is insufficient to answer such questions effectively.                                MultihopQA             PopQA                 ALCE
                                                                            Method           time     token       time    token         time    token
   (2) For specific QA tasks, retaining the original text chunks is cru-
                                                                            ZeroShot        3.23 s      270.3    1.17 s      82.2      2.41 s     177.2
cial for accurate question answering, as the questions and answers          VanillaRAG      2.35 s    3,623.4    1.41 s     644.1      1.04 s     849.1
in these datasets are derived from the text corpus. This may explain        G-retriever     6.87 s    1,250.0   37.51 s    3,684.5   101.16 s    5,096.1
why G-retriever, ToG, and DALK, which rely solely on graph struc-           ToG            69.74 s   16,859.6   42.02 s   11,224.2    34.94 s   11,383.2
                                                                            KGP            38.86 s   13,872.2   37.49 s    6,738.9   105.09 s    9,326.6
ture information, perform poorly on most datasets. However, on              DALK           28.03 s    4,691.5   16.33 s    2,496.5    17.04 s    4,071.9
MultihopQA, which requires multi-hop reasoning, DALK effectively            LLightRAG      19.28 s    5,774.1   10.71 s    2,447.5    10.34 s    4,427.9
                                                                            GLightRAG      18.37 s    5,951.5   12.10 s    3,255.6    13.02 s    4,028.1
retrieves relevant reasoning paths, achieving accuracy and recall           HLightRAG      19.31 s    7,163.2   17.71 s    5,075.8    16.55 s    6,232.3
                                                                            FastGraphRAG    7.17 s    5,874.8   13.25 s    6,157.0    25.82 s    6,010.9
improvements of 6.57% and 27.94% over VanillaRAG, respectively.             HippoRAG        3.46 s    3,261.1    2.32 s      721.3     2.94 s      858.2
   (3) If the dataset is pre-split into chunks by the expert annotator,     LGraphRAG       2.98 s    6,154.9    1.72 s    4,325.2     2.11 s    5,441.1
                                                                            RAPTOR          3.18 s    3,210.0    1.36 s    1,188.3     1.54 s      793.6
VanillaRAG often performs better compared to datasets where
chunks are split based on the token size, and we further investigate
this phenomenon later in our technical report [74].
   (4) RAPTOR often achieves the best performance among most               that the token cost for an LLM call consists of two parts: the prompt
datasets, especially for simple questions. For complex questions,          token, which accounts for the tokens used in providing the input,
RAPTOR also performs exceptionally well. This is mainly because,           and the completion part, which includes the tokens generated by
for such questions, high-level summarized information is crucial           the model as a response. We can see that regardless of the graph
for understanding the underlying relationships across multiple             type, the prompt part always incurs higher token costs than the
chunks. Hence, as we shall see, LGraphRAG is expected to achieve           completion part; the detailed results are shown in [74].
similar results, as it also incorporates high-level information (i.e.,         We then examine the token costs of index building across all
a summarized report of the most relevant community for a given             datasets. Since only LGraphRAG and GGraphRAG require an LLM for
question). However, we only observe this effect on the MultihopQA          index construction, we report only the token costs for generating
dataset. For the other two complex QA datasets, LGraphRAG even             community reports in Figure 5. We can see that the token cost for
underperforms compared to VanillaRAG. Meanwhile, RAPTOR still              index construction is nearly the same as that for building TKG. This
achieves the best performance on these two datasets. We hypothe-           is mainly because it requires generating a report for each commu-
size that this discrepancy arises from differences in how high-level       nity, and the number of communities is typically large, especially in
information is retrieved (See Table 3).                                    large datasets. For example, the HotpotQA dataset contains 57,384
   (5) For the three largest datasets, the K-means [28]-based RAPTOR       communities, significantly increasing the overall token consump-
(denoted as RAPTOR-K) also demonstrates remarkable performance.            tion. That is to say, on large datasets, the two versions of GraphRAG
This suggests that the clustering method used in RAPTOR merely             often take more tokens than other methods in the offline stage.
impacts overall performance. This may be because different clus-                 Exp.3. Evaluation of the generation costs. In this exper-
tering methods share the same key idea: grouping similar items             iment, we evaluate the time and token costs for each method in
into the same cluster. Therefore, they may generate similar chunk          specific QA tasks. Specifically, we report the average time and to-
clusters. We note that RAPTOR-K achieves comparable or even better         ken costs for each query across all datasets in Table 6. We only
performance than RAPTOR, and the detailed results are shown in             report the results on three datasets here, and leave the remaining
technical report [74]. If RAPTOR does not finish constructing the          results in [74]. It is not surprising that ZeroShot and VanillaRAG
graph within two days, we use RAPTOR-K instead.                            are the most cost-efficient methods in terms of both time and token
   Remark. We note that not all graph-based RAG methods consis-            consumption. In terms of token cost, RAPTOR and HippoRAG are
tently outperform the baseline VanillaRAG on every question. By            generally more efficient than other graph-based RAG methods, as
carefully analyzing the failure case of the top-performing methods,        they share a similar retrieval stage with VanillaRAG. The main
we examine why HippoRAG, RAPTOR, and LGraphRAG sometimes fall              difference lies in the chunk retrieval operators they use. Besides,
short in specific QA tasks. Please see the failure cases in [74].          KGP and ToG are the most expensive methods, as they rely on the
      Exp.2. Token costs of graph and index building. In this              agents (i.e., different roles of the LLM) for information retrieval
experiment, we first report the token costs of building four types         during prompt construction. The former utilizes the LLM to rea-
of graphs across all datasets. Notably, building PG incurs no token        son the next required information based on the original question
cost, as it does not rely on the LLM for graph construction. We only       and retrieved chunks, while the latter employs LLM to select rele-
report the results on four datasets here, and leave the remaining          vant entities and relationships for answering the question. On the
results in our technical report [74]. As shown in Figure 4(a) to (d), we   other hand, the costs of LLightRAG, GLightRAG, and HLightRAG
observe the following: (1) Building trees consistently requires the        gradually increase, aligning with the fact that more information
least token cost, while TKG and RKG incur the highest token costs,         is incorporated into the prompt construction. All three methods
with RKG slightly exceeding TKG. In some cases, RKG requires up            are more expensive than LGraphRAG in specific QA tasks, as they
to 40× more tokens than trees. (2) KG falls between these extremes,        use LLM to extract keywords in advance. Moreover, the time cost
requiring more tokens than trees but fewer than TKG and RKG. This          of all methods is proportional to the completion token cost. We
trend aligns with the results in Table 2, where graphs with more           present the results in our technical report [74], which explains why
attributes require higher token costs for construction. (3) Recall         in some datasets, VanillaRAG is even faster than ZeroShot.
        107                                      107                                108                              108

                                                                                    107                              107

        106                                      106                                106                              106
              Tree    KG        TKG   RKG              Tree    KG      TKG    RKG         Tree     KG    TKG   RKG         Tree      KG    TKG    RKG
                  (a) MultihopQA                              (b) Quality                         (c) PopQA                       (d) MusiqueQA

                                            Figure 4: Token cost of graph building on specific QA datasets.
                        Prompt token        Completion token                          the final prompt of our method to effectively guide the LLM in
  108
                                                                                      generating accurate answers. The results are also shown in Table
  107
                                                                                      8, we can see that VGraphRAG performs best on all complex QA
  106
                                                                                      datasets. For example, compared to RAPTOR, our new algorithm
  105
         MultihopQA   Quality      PopQA    MusiqueQA    HotpotQA      ALCE           VGraphRAG improves Accuracy by 6.42% on the MultihopQA dataset
                                       dataset                                        and 11.6% on the MusiqueQA dataset, respectively.
 Figure 5: Token cost of index construction on specific QA.                                 Exp.7. Effect of LLM backbone. We evaluate the impact
       Exp.4. Detailed analysis for RAPTOR and LGraphRAG. Due to                      of different LLM backbones—Llama-3-8B [15], Qwen-2.5-32B [92],
space limitations, we highlight only the key insights derived from                    Llama-3-70B [15], and GPT-4o-mini—on the MultihopQA and AL-
our analysis of RAPTOR and LGraphRAG. First, RAPTOR reveals that a                    CEAll datasets. The main results are shown in Table 9, while the
significantly higher proportion of retrieved high-level information                   remaining parts are presented in [74]. We make the following ob-
(i.e., content from non-leaf nodes) appears in complex QA tasks                       servations: (1) Stronger models generally yield better performance,
compared to simple ones, suggesting that high-level information                       especially in the Zeroshot setting, which most directly reflects the
is crucial for multi-hop reasoning. Second, we find that commu-                       inherent capabilities of the underlying LLM. (2) The three variants
nity reports serve as more effective high-level information than                      of LightRAG, LLightRAG, GLightRAG, and HLightRAG as well as
the chunk summaries used in RAPTOR, and the similarity-driven                         LGraphRAG, achieve significant performance improvements when
community retrieval strategy proves more robust than the Entity                       using more powerful LLMs. This can be attributed to their reliance
operator employed in LGraphRAG. Finally, for multi-hop reasoning                      on Rich Knowledge Graphs and Textual Knowledge Graphs, where
tasks like MultihopQA, entity and relationship information pro-                       stronger LLMs contribute to the construction of higher-quality
vide valuable auxiliary signals that help the LLM connect relevant                    graphs. (3) HippoRAG shows notably superior performance when
facts and guide the reasoning process. The detailed analysis and                      using GPT-4o-mini compared to other LLM backbones. We attribute
respective experiment results are shown in [74].                                      this to GPT-4o-mini’s ability to extract more accurate entities from
      Exp.5. Effect of chunk size. We evaluate the impact of chunk                    the question and to construct higher-quality knowledge graphs,
size on all RAG methods for specific QA by splitting the corpus into                  thereby improving the retrieval of relevant chunks and the final
chunks of 600, 1200, and 2400 tokens. To this end, we construct three                 answer accuracy. (4) Regardless of the LLM backbone, our proposed
new datasets—PopAll, HotpotAll, and ALCEAll—by re-chunking                            method VGraphRAG consistently achieves the best performance,
the full corpora of PopQA, HotpotQA, and ALCE based on token                          demonstrating the advantages of our proposed unified framework.
length. This re-chunking is necessary because these datasets are
pre-split by expert annotators, which may not accurately reflect the                  7.3        Evaluation for abstract QA
effects of chunk sizes. We only report the results of five methods in                    Exp.1. Overall Performance. We evaluate the performance
Table 7, and present the remaining results in [74]. We can see that:                  of methods that support abstract QA (see Table 1) by presenting
(1) For simple QA datasets (e.g., PopAll and HotpotAll), smaller                      head-to-head win rate percentages, comparing the performance of
chunk sizes generally yield better performance. This is because                       each row method against each column method. Here, we denote VR,
such questions often require information that is directly available                   RA, GS, LR, and FG as VanillaRAG, RAPTOR, GGraphRAG with high-
in a single chunk or two. Smaller chunks provide more focused                         layer communities (i.e., two-layer for this original implementation),
and precise context, improving answer accuracy. (2) We note that                      HLightRAG and FastGraphRAG, respectively. The results are shown
performance on simple QA tasks is highly sensitive to chunk size,                     in Figure 6 to Figure 10, and we can see that: (1) Graph-based RAG
while for complex QA tasks, performance remains relatively stable                     methods often outperform VanillaRAG, primarily because they ef-
across different chunk sizes. This is because complex questions                       fectively capture inter-connections among chunks. (2) Across all
typically require reasoning across multiple chunks, making them                       four metrics, GGraphRAG stands out across all metrics. It achieves
less dependent on individual chunk granularity.                                       the highest Comprehensiveness by leveraging community-level re-
       Exp.6. New SOTA algorithm. Based on the above analysis,                        trieval to reduce fragmented evidence and capture broader context.
we aim to develop a new state-of-the-art method for complex QA                        For Diversity, both RAPTOR and GGraphRAG perform well by aggre-
datasets, denoted as VGraphRAG. Specifically, our algorithm first                     gating content across clusters or communities, covering a wide
retrieves the top-𝑘 entities and their corresponding relationships,                   range of subtopics. On Empowerment, GGraphRAG and LightRAG
this step is the same as LGraphRAG. Next, we adopt the vector search-                 lead by integrating structured elements such as entities and rela-
based retrieval strategy to select the most relevant communities and                  tions, helping the LLM generate more grounded and actionable
chunks. Then, by combining the four elements above, we construct                      answers. Overall, GGraphRAG consistently ranks first, with RAPTOR
                              Table 7: Comparison of methods on different datasets under different chunk sizes.

                                             MultihopQA                          PopAll                    HotpotAll                                    ALCEAll
  Method              Chunk Size         Accuracy     Recall               Accuracy     Recall        Accuracy      Recall          STRREC               STREM       STRHIT
                      600                   54.421         42.740            57.255     24.171            49.190         56.935         30.174            8.333       57.911
  VanillaRAG          1,200                 50.626         36.918            57.041     25.877            44.254         52.511         29.334            8.228       56.329
                      2,400                 50.665         37.172            47.677     19.122            27.553         34.293         26.350            7.490       51.371
                      600                   55.986         48.202            41.243     16.131            32.766         41.737         21.734            4.536       44.304
  DALK                1,200                 53.952          47.232           42.602     17.024            30.416         39.544         21.327            4.430       43.987
                      2,400                 53.208          46.829           45.318     18.651            28.633         37.826         20.350            4.430       41.456
                      600                   47.144         41.210            62.401     26.892             50.783         58.454        27.025            8.122       51.477
  HippoRAG            1,200                 53.760         47.671             60.472     25.041           55.267         62.862         21.633            5.696       41.561
                      2,400                 52.152         46.601             50.751     19.986            45.624         53.597        26.477            6.118       52.848
                      600                   55.282          46.267           53.181     26.292            41.194         49.801         33.692           10.971       62.447
  LGraphRAG           1,200                 55.360         50.429            39.814     17.998            30.686         38.824         27.785            8.017        52.954
                      2,400                 54.930          44.588           43.317     20.185            37.061         45.366         28.398            7.806        54.008
                      600                  56.729          46.358            61.830     28.176            56.132         63.584         35.111           12.236       63.186
  RAPTOR              1,200                 56.064         44.832             47.963     21.399            31.983         39.864        34.044           10.971        62.342
                      2,400                56.299          44.610             48.177     21.289            31.983         39.122         33.432           10.654       61.181


           VR    RA     GS     LR   FG                VR    RA       GS    LR   FG            VR     RA     GS      LR    FG              VR      RA     GS     LR   FG
   VR      50    58     30     36   93        VR      50     66      58    35   90      VR    50     60     29      28    92       VR     50       60    19     32   93
   RA      42    50     39     26   82        RA      34     50      54    20   76      RA    40     50     45      22    82       RA     40       50    44     24   82
   GS      70    61     50     15   89        GS      42     46      50    26   86      GS    71     54     50      12    88       GS     81       56    50     14   88
   LR      64    74     85     50   98        LR      65     80      74    50   96      LR    72     78     88      50    98       LR     68       76    86     50   98
   FG       7    18     11     2    50        FG      10     24      14    4    50      FG    8      18     12      2     50       FG     7        18    12      2   50
           (a) Comprehensiveness                           (b) Diversity                          (c) Empowerment                                 (d) Overall
                                                     Figure 6: The abstract QA results on Mix dataset.
           VR    RA     GS     LR   FG                VR    RA       GS    LR   FG            VR     RA     GS      LR    FG              VR      RA     GS     LR   FG
   VR      50    50 2 46 95                   VR      50     64      58    64   93      VR    50     52     36      39    95       VR     50       52    44     46   95
   RA      50    50 47 48 94                  RA      36     50      42    49   85      RA    48     50     45      45    93       RA     48       50    45     47   94
   GS      78    53 50 79 96                  GS      42     55      50    52   92      GS    64     54     50      41    97       GS     56       55    50     52   97
   LR      54    52 21 50 92                  LR      36     51      48    50   88      LR    61     55     59      50    95       LR     54       53    48     50   93
   FG       5    6 4 8 50                     FG      7      15       8    12   50      FG    5      7      3       5     50       FG     5         6    3       7   50
           (a) Comprehensiveness                           (b) Diversity                          (c) Empowerment                                 (d) Overall
                                            Figure 7: The abstract QA results on MultihopSum dataset.
           VR    RA     GS     LR   FG                VR    RA       GS    LR   FG            VR     RA     GS      LR    FG              VR      RA     GS     LR   FG
   VR      50    32     39     54   85        VR      50     32      45    59   77      VR    50     24     41      52    85       VR     50       30    38     53   85
   RA      68    50     19     73   94        RA      68     50      16    76   90      RA    76     50     22      76    96       RA     70       50    16     76   95
   GS      61    81     50     62   89        GS      55     84      50    63   82      GS    59     78     50      58    91       GS     62       84    50     62   90
   LR      46    27     38     50   78        LR      41     24      37    50   71      LR    48     24     42      50    81       LR     47       24    38     50   79
   FG      15    6      11     22   50        FG      23     10      18    29   50      FG    15     4      9       19    50       FG     15        5    10     21   50
           (a) Comprehensiveness                           (b) Diversity                          (c) Empowerment                                 (d) Overall
                                             Figure 8: The abstract QA results on Agriculture dataset.
Table 8: Comparison of our newly designed methods on spe-                               typically second, demonstrating the value of high-level summaries
cific datasets with complex questions.                                                  and the effectiveness of Map-Reduce.
                                                                                             Exp.2. Evaluation of the generation costs. In this exper-
     Dataset          Metric        LGraphRAG        RAPTOR       VGraphRAG             iment, we present the time and token costs for each method in
                      Accuracy            55.360     56.064           59.664            abstract QA tasks. As shown in Table 10, GGraphRAG is the most
   MultihopQA                            50.429                       50.893
                      Recall                          44.832                            expensive method, as expected, while other graph-based methods
                      Accuracy           12.467      24.133           26.933            exhibit comparable costs, although they are more expensive than
   MusiqueQA                                         35.595           40.026
                      Recall             23.996                                         VanillaRAG. For example, on the MutihopSum dataset, GGraphRAG
                      STRREC             28.448      35.255           41.023            requires 57 × more time and 210 × more tokens per query com-
     ALCE             STREM               8.544      11.076           15.401            pared to VanillaRAG. Specifically, each query in GGraphRAG takes
                      STRHIT             54.747      65.401           71.835            around 9 minutes and consumes 300K tokens, making it impractical
                                                                                        for real-world scenarios. This is because, to answer an abstract
             VR     RA   GS      LR      FG             VR    RA     GS       LR     FG          VR   RA   GS   LR   FG            VR   RA     GS     LR   FG
     VR      50     22   25      36      80      VR     50    18     25       37     75     VR   50   15   24   29 80        VR    50   15     22     30   79
     RA      78     50   55      69      99      RA     82    50     51       79     99     RA   85   50   59   72 100       RA    85   50     54     73   67
     GS      75     45   50      64      97      GS     75    49     50       63     91     GS   76   41   50   60 96        GS    78   46     50     62   97
     LR      64     31   36      50      95      LR     63    21     37       50     93     LR   71   28   40   50 98        LR    70   27     38     50   97
     FG      20     1    3       5       50      FG     25     1      9        7     50     FG   20   0    4    2 50         FG    21   33      3      3   50
             (a) Comprehensiveness                           (b) Diversity                        (c) Empowerment                       (d) Overall
                                                        Figure 9: The abstract QA results on CS dataset.
             VR     RA   GS      LR     FG              VR    RA     GS       LR     FG          VR   RA   GS   LR   FG            VR    RA    GS     LR   FG
    VR       50     26   31      41     93      VR      50    36     32       45     90     VR   50   24   29   34    95      VR   50    26    30     37   94
    RA       74     50   27      67     95      RA      64    50     68       68     93     RA   76   50   31   67    96      RA   74    50    31     67   96
    GS       69     73   50      62     97      GS      68    33     50       66     94     GS   71   69   50   60    96      GS   70    69    50     62   96
    LR       59     33   38      50     97      LR      55    32     34       50     93     LR   66   33   40   50    97      LR   63    33    38     50   97
    FG        7     5     3      3      50      FG      10    7       6       7      50     FG   5    4    4    3     50      FG   6      4    4       3   50
            (a) Comprehensiveness                            (b) Diversity                        (c) Empowerment                       (d) Overall
                                                    Figure 10: The abstract QA results on Legal dataset.
   Table 9: Effect of LLM backbones for specific QA task.                                   communities and chunks, CheapRAG adopts a Map-Reduce strategy:
                                                                                            the LLM generates partial answers for each selected community
                                       MultihopQA                  ALCEAll                  and chunk independently, and then summarizes them into a final
 Method           LLM backbone
                                  Accuracy     Recall    STRREC     STREM      STRHIT       response. As shown in Figure 11 and Table 10, CheapRAG not only
                  Llama-3-8B          49.022   34.256    15.454       3.692        30.696   achieves better performance than GGraphRAG but also significantly
                  Qwen-2.5-32B        45.070   33.332    30.512      10.127        56.118
 ZeroShot         Llama-3-70B         55.908   52.987    31.234       7.170        61.920   reduces token costs (in most cases). For example, on the Multihop-
                  GPT-4o-mini         59.546   48.322    34.965      10.232        66.245   Sum dataset, CheapRAG reduces token costs by 100× compared to
                  Llama-3-8B          50.626   36.918    29.334       8.228        56.329   GGraphRAG, while achieving better answer quality. We leave im-
                  Qwen-2.5-32B        56.299   47.660    39.490      14.873        69.937
 VanillaRAG       Llama-3-70B         56.768   49.127    34.961       9.810        68.038   proving the answer diversity of CheapRAG to future work.
                  GPT-4o-mini         59.311   47.941    35.735      10.127        68.249         Exp.4. Effect of chunk size and LLM backbone. We also
                  Llama-3-8B          50.313   41.613    22.475      6.329         43.776   study the impact of chunk size and LLM backbone on abstract QA
                  Qwen-2.5-32B        53.678   51.403    34.168     10.971         63.819
 HLightRAG        Llama-3-70B         57.081   54.510    29.548      8.228         57.911   tasks, following the same experimental setup as in Section 7.2. Due
                  GPT-4o-mini         55.829   46.424    41.334     15.506         71.730
                                                                                            to space limitations, we report the results based on the “Overall”
                  Llama-3-8B          53.760   47.671    21.633       5.696        41.561
                  Qwen-2.5-32B        48.083   40.488    37.419      13.397        66.245   metric in Figure 12, with additional details provided in [74]. Our
 HippoRAG         Llama-3-70B         57.277   57.736    32.904       9.916        32.534   key observations are as follows: (1) The performance of GGraphRAG
                  GPT-4o-mini         67.723   55.482    39.274      12.447        72.046
                                                                                            remains stable across different chunk sizes, likely due to its use
                  Llama-3-8B          56.064   44.832    34.044      10.971        62.342
                  Qwen-2.5-32B        60.485   56.359    39.267      13.924        70.359   of the Map-Reduce strategy for final answer synthesis, which miti-
 RAPTOR           Llama-3-70B         63.028   61.042    37.286      12.236        68.671
                  GPT-4o-mini         60.603   51.521    29.770       8.017        58.861
                                                                                            gates the influence of chunk granularity. (2) In contrast, methods
                                                                                            like FastGraphRAG and VanillaRAG show greater variance across
                  Llama-3-8B          59.664   50.893    35.213     11.603         64.030
 VGraphRAG
                  Qwen-2.5-32B        57.277   55.151    39.234     14.557         69.831   chunk sizes, as their performance relies heavily on the granularity
                  Llama-3-70B         67.567   68.445    37.576     12.447         69.198
                  GPT-4o-mini         68.193   56.564    43.963     18.038         74.473   of individual chunks—smaller chunks tend to provide more precise
                                                                                            information, directly impacting retrieval and generation quality.
                                                                                            (3) Regardless of chunk size, RAPTOR and GGraphRAG consistently
question, GGraphRAG needs to analyze all retrieved communities,
                                                                                            achieve the best performance, reaffirming our earlier conclusion
which is highly time- and token-consuming, especially when the
                                                                                            that high-level structural information is essential for abstract QA
number of communities is large (e.g., in the thousands).
                                                                                            tasks. (4) All methods still lag behind GGraphRAG, further high-
     Exp.3. New SOTA algorithm. While the GGraphRAG shows
                                                                                            lighting that community-level information is particularly benefi-
remarkable performance in abstract QA, its time and token costs
                                                                                            cial for abstract QA tasks. In addition, we evaluate our newly pro-
are not acceptable in practice, since given a question 𝑄, GGraphRAG
                                                                                            posed method CheapRAG against the baselines under varying chunk
needs to use LLM to analyze all communities via Map-Reduce. (See
                                                                                            sizes and LLM backbones. As shown in [74], CheapRAG consistently
Section 6.3) To alleviate this issue, we propose a cost-efficient vari-
                                                                                            achieves the best performance across all settings.
ant of GGraphRAG, named CheapRAG. Instead of applying the LLM to
analyze all communities, CheapRAG first computes the vector simi-
larity between each community and the query to filter out irrelevant
ones. It then applies the LLM only to the most relevant commu-                              8    LESSONS AND OPPORTUNITIES
nities, significantly reducing token costs compared to GGraphRAG.                           We summarize the lessons (L) for practitioners and propose practical
Moreover, we observe that many top-performing methods, such                                 research opportunities (O) based on our observations.
as RAPTOR, HLightRAG, and GGraphRAG, all leverage the original                                L1. In Figure 13, we depict a roadmap of the recommended RAG
chunks. This suggests that original chunks remain useful for cer-                           methods, highlighting which methods are best suited for different
tain questions. Hence, CheapRAG also incorporates original chunks                           scenarios. It is derived from all conducted experiments, which is
into its retrieval process. After retrieving the top-𝑘 most relevant                        an overall conclusion for both graph-based RAG methods.
                                                        Table 10: The average time and token costs on abstract QA datasets.

                                       VanillaRAG                         RAPTOR                         GGraphRAG                            HLightRAG            FastGraphRAG               CheapRAG
    Dataset                            time token                      time token                       time    token                        time token             time token              time token
    Mix                               18.7 s 4,114                    35.5 s 4,921                     72.2 s  10,922                       22.6 s 5,687           20.9 s  4,779           27.3 s 11,720
    MultihopSum                        9.1 s 1,680                    32.7 s 4,921                    521.0 s 353,889                       33.7 s 5,329           34.4 s  5,839           54.1 s   3,784
    Agriculture                       17.4 s 5,091                    20.7 s 3,753                    712.3 s 448,762                       25.3 s 4,364           28.8 s  5,640           47.1 s 10,544
    CS                                17.8 s 4,884                    32.7 s 4,921                    442.0 s 322,327                       51.4 s 4,908           28.2 s  5,692           48.8 s 17,699
    Legal                             26.2 s 2,943                    59.8 s 3,573                    231.2 s 129,969                       31.1 s 4,441           34.0 s  5,411           34.8 s 14,586


           Com.   Div.     Emp.       Overall               Com.     Div.    Emp.    Overall                Com.   Div.   Emp.    Overall           Com.   Div.   Emp.    Overall        Com.    Div.   Emp.    Overall
   VR      68      56    55              62         VR       74   47    64               68          VR      84    54    66           75       VR   86      47   71           78    VR   82       45   62           68
   RA      77      56    64              70         RA       68   48    64               67          RA      68    42    43           54       RA   66      19   39           49    RA   63       27   40           46
   GS      73      65    66              69         GS       72   43    65               68          GS      81    38    62           71       GS   66      21   48           51    GS   64       26   38           46
   LR      68      22    34              44         LR       66   45    56               64          LR      84    54    62           74       LR   80      34   54           66    LR   76       42   44           59
   FG      97      81    92              93         FG      100 86      98               99          FG      99    79    94           94       FG   98      79   95           96    FG   97       90   94           97
                  (a) Mix                                    (b) MultihopSum                                  (c) Agriculture                              (d) CS                               (e) Legal
                                                 Figure 11: Comparison of our newly designed method on abstract QA datasets.
           VR     RA      GS        LR      FG               VR     RA      GS      LR     FG                VR    RA     GS     LR    FG           VR     RA     GS     LR    FG        VR     RA      GS     LR    FG
   VR      50     27       30       78      67       VR      50      23     37      62     68        VR      50    19     10     18    68      VR   50     12 6 18 78               VR   50     72 4 13 60
   RA      73     50       54       90      92       RA      77      50     66      83     90        RA      81    50     24     61    88      RA   88     50 30 76 97              RA   28     50 4 10 37
   GS      70     46       50       86      71       GS      63      34     50      70     72        GS      90    76     50     80    93      GS   94     70 50 83 99              GS   96     96 50 90 95
   LR      22     10       14       50      29       LR      38      17     30      50     54        LR      82    39     20     50    91      LR   82     24 17 50 95              LR   87     90 10 50 87
   FG      33     8        19       71      50       FG      32      10     28      46     50        FG      32    12      7     9     50      FG   22     3 1 5 50                 FG   40     63 5 13 50
           (a) chunk size=600                               (b) chunksize=2400                               (c) Qwen-2.5-32B                        (d) Llama-3-70B                      (e) GPT-4o-mini
                       Figure 12: Performance with different chunk sizes and LLM backbones on the MultihopSum dataset.

                         Specific                                                        Abstract                            O2. The quality of a graph plays a key role in determining the
                                                                                                                           effectiveness of graph-based RAG methods. However, evaluating
        Simple                                Complex
                                                                                          Token                            graph quality before actually handling a question remains a critical
                                                                                           Cost
        Chunk                       Token               Reasoning                                                          challenge that needs to be addressed. Existing graph construction
        Split                        Cost                 Step
                                                                                                                           methods consume a substantial number of tokens and often produce
            Token                                                            Low          Medium          High
 Human                     High             Low     Less      More                                                         graphs with redundant entities or miss potential relationships, so
             size
                                                                                                                           designing a cost-efficient yet effective construction method is a
 Vanilla
            RAPTOR     LGraphRAG         RAPTOR             LGraphRAG       RAPTOR       HLightRAG   GGraphRAG             meaningful research direction.
  RAG

                    (a) Specific QA                                              (b) Abstract QA                             O3. In many domains, the corpus is private (e.g., finance, legal,
           Figure 13: The taxonomy tree of RAG methods.                                                                    and medical), and retrieving the relevant information from such
                                                                                                                           corpus can reveal information about the knowledge source. Design-
                                                                                                                           ing a graph-based RAG method that incorporates local differential
   L2. Chunk quality is critical to the overall performance of RAG
                                                                                                                           privacy is an interesting research problem.
methods, and human experts typically produce more effective chunk-
                                                                                                                             O4. How to use LLMs and graph-based RAG methods to facilitate
ing than approaches based solely on token length.(See results in
                                                                                                                           query optimization, such as generating efficient query plans and
Table 7 and Figure 12.)
                                                                                                                           execution strategies, for database systems. More details are in our
   L3. For complex questions in specific QA, high-level information
                                                                                                                           technical report [74].
is typically needed, as they capture the complex relationship among
chunks, and the vector search-based retrieval strategy is better than
the rule-based (e.g., Entity operator) one. This lesson is supported                                                       9          RELATED WORKS
by the results in Tables 5 and 8.                                                                                          In this section, we mainly review the related works of existing RAG
   L4. Community reports provide a more effective high-level struc-                                                        methods. We also present the applications of RAG in various areas,
ture than summarized chunk clusters for abstract QA tasks, as they                                                         particularly in data management area.
better capture diversified topics and overarching themes within                                                               • RAG methods. RAG has been proven to be very effective in
local modules of the corpus. (See is results in Figures 6 ∼ 12).                                                           migrating the “hallucination” of LLMs [5, 7–9, 36, 78]. Recently,
   O1. All existing graph-based RAG methods (both specific QA                                                              most RAG approaches [16, 25, 26, 45, 70, 75, 88, 89] have adopted
and abstract QA) assume the setting of the external corpus is static.                                                      graph as the external knowledge to organize the information and re-
What if the external knowledge source evolves over time? For                                                               lationships within documents, achieving improved overall retrieval
example, Wikipedia articles are constantly evolving, with frequent                                                         performance, which is extensively reviewed in this paper. Neverthe-
updates to reflect new information. Can we design graph-based                                                              less, there is a lack of a comprehensive work comparison between
RAG methods that efficiently and effectively adapt to such dynamic                                                         all graph-based RAG methods in terms of accuracy and efficiency.
changes in external knowledge sources?                                                                                     We note that there exists an empirical study [27] that compares
Microsoft’s methods (LGraphRAG and GGraphRAG) with the stan-
dard VanillaRAG, and a few survey papers on graph-based RAG
systems [38, 97]. However, our work differs significantly from these
in both scope and depth. First, our work focus on systematically
comparing the different graph-based RAG methods, and conduct
a stage-wise comparison across a unified framework. This allows
us to identify core design principles and enables the construction
of a new state-of-the-art method through component recombina-
tion. Second, unlike survey papers that offer high-level overviews,
our work provides deep empirical analysis and practical insights
grounded in extensive experiments.
   • RAG applications. Due to the wealth of developer experi-
ence captured in a vast array of database forum discussions, recent
studies [7, 17, 24, 42, 51, 77, 81, 103, 104] have begun leveraging
RAGs to enhance database performance. For instance, GPTuner
[42] proposes to enhance database knob tuning using RAG by lever-
aging domain knowledge to identify important knobs and coarsely
initialize their values for subsequent refinement. Besides, D-Bot
[103] proposes an LLM-based database diagnosis system, which
can retrieve relevant knowledge chunks and tools, and use them to
identify typical root causes accurately. In addition, RAG-based SQL
rewriting systems [51, 79, 81] have recently attracted significant
attention. The RAG-based data analysis systems have also been
studied [3, 11, 52–56, 69]. For applications in other areas, we refer
readers to recent RAG surveys [32, 98].

10    CONCLUSIONS
In this paper, we provide an in-depth experimental evaluation and
comparison of existing graph-based Retrieval-Augmented Genera-
tion (RAG) methods. We first provide a novel unified framework,
which can cover all the existing graph-based RAG methods, us-
ing an abstraction of a few key operations. We then thoroughly
analyze and compare different graph-based RAG methods under
our framework. We further systematically evaluate these methods
from different angles using various datasets for both specific and
abstract question-answering (QA) tasks, and also develop variations
by combining existing techniques, which often outperform state-of-
the-art methods. From extensive experimental results and analysis,
we have identified several important findings and analyzed the crit-
ical components that affect the performance. In addition, we have
summarized the lessons learned and proposed practical research
opportunities that can facilitate future studies.

11    ACKNOWLEDGMENTS
This work was supported in part by the 1+1+1 CUHK-CUHK(SZ)-
GDSTC Joint Collaboration Fund under Grant 2025A0505000045,
Guangdong Provincial Key Laboratory of Mathematical Founda-
tions for Artificial Intelligence (2023B1212010 001), Shenzhen Re-
search Institute of Big Data under Grant SIF20240002, and Huawei
Collaboration Fund under Grant TC20240920019.
REFERENCES                                                                                    Factors. arXiv preprint arXiv:2403.15586 (2024).
 [1] Josh Achiam, Steven Adler, Sandhini Agarwal, Lama Ahmad, Ilge Akkaya, Flo-          [24] Victor Giannankouris and Immanuel Trummer. 2024. {\lambda } -Tune: Har-
     rencia Leoni Aleman, Diogo Almeida, Janko Altenschmidt, Sam Altman, Shya-                nessing Large Language Models for Automated Database System Tuning. arXiv
     mal Anadkat, et al. 2023. Gpt-4 technical report. arXiv preprint arXiv:2303.08774        preprint arXiv:2411.03500 (2024).
     (2023).                                                                             [25] Zirui Guo, Lianghao Xia, Yanhua Yu, Tu Ao, and Chao Huang. 2024. LightRAG:
 [2] Shubham Agarwal, Sai Sundaresan, Subrata Mitra, Debabrata Mahapatra, Ar-                 Simple and Fast Retrieval-Augmented Generation. arXiv e-prints (2024), arXiv–
     chit Gupta, Rounak Sharma, Nirmal Joshua Kapu, Tong Yu, and Shiv Saini.                  2410.
     2025. Cache-Craft: Managing Chunk-Caches for Efficient Retrieval-Augmented          [26] Bernal Jiménez Gutiérrez, Yiheng Shu, Yu Gu, Michihiro Yasunaga, and Yu Su.
     Generation. arXiv preprint arXiv:2502.15734 (2025).                                      2024. HippoRAG: Neurobiologically Inspired Long-Term Memory for Large
 [3] Eric Anderson, Jonathan Fritz, Austin Lee, Bohou Li, Mark Lindblad, Henry                Language Models. arXiv preprint arXiv:2405.14831 (2024).
     Lindeman, Alex Meyer, Parth Parmar, Tanvi Ranade, Mehul A Shah, et al. 2024.        [27] Haoyu Han, Harry Shomer, Yu Wang, Yongjia Lei, Kai Guo, Zhigang Hua, Bo
     The Design of an LLM-powered Unstructured Analytics System. arXiv preprint               Long, Hui Liu, and Jiliang Tang. 2025. Rag vs. graphrag: A systematic evaluation
     arXiv:2409.00847 (2024).                                                                 and key insights. arXiv preprint arXiv:2502.11371 (2025).
 [4] Akari Asai, Zeqiu Wu, Yizhong Wang, Avirup Sil, and Hannaneh Hajishirzi. 2023.      [28] Jiawei Han, Jian Pei, and Hanghang Tong. 2022. Data mining: concepts and
     Self-rag: Learning to retrieve, generate, and critique through self-reflection.          techniques. Morgan kaufmann.
     arXiv preprint arXiv:2310.11511 (2023).                                             [29] Taher H Haveliwala. 2002. Topic-sensitive pagerank. In Proceedings of the 11th
 [5] Tom Brown, Benjamin Mann, Nick Ryder, Melanie Subbiah, Jared D Kaplan,                   international conference on World Wide Web. 517–526.
     Prafulla Dhariwal, Arvind Neelakantan, Pranav Shyam, Girish Sastry, Amanda          [30] Xiaoxin He, Yijun Tian, Yifei Sun, Nitesh V Chawla, Thomas Laurent, Yann
     Askell, et al. 2020. Language models are few-shot learners. Advances in neural           LeCun, Xavier Bresson, and Bryan Hooi. 2024. G-retriever: Retrieval-augmented
     information processing systems 33 (2020), 1877–1901.                                     generation for textual graph understanding and question answering. arXiv
 [6] Chat2Graph. 2025. About Chat2Graph: Graph Native Agentic System. https:                  preprint arXiv:2402.07630 (2024).
     //chat2graph.vercel.app/chat2graph/en-us/introduction.                              [31] Yucheng Hu and Yuxing Lu. 2024. Rag and rau: A survey on retrieval-augmented
 [7] Sibei Chen, Ju Fan, Bin Wu, Nan Tang, Chao Deng, Pengyi Wang, Ye Li,                     language model in natural language processing. arXiv preprint arXiv:2404.19543
     Jian Tan, Feifei Li, Jingren Zhou, et al. 2024. Automatic Database Configu-              (2024).
     ration Debugging using Retrieval-Augmented Language Models. arXiv preprint          [32] Lei Huang, Weijiang Yu, Weitao Ma, Weihong Zhong, Zhangyin Feng, Haotian
     arXiv:2412.07548 (2024).                                                                 Wang, Qianglong Chen, Weihua Peng, Xiaocheng Feng, Bing Qin, et al. 2023.
 [8] Sibei Chen, Yeye He, Weiwei Cui, Ju Fan, Song Ge, Haidong Zhang, Dongmei                 A survey on hallucination in large language models: Principles, taxonomy,
     Zhang, and Surajit Chaudhuri. 2024. Auto-Formula: Recommend Formulas in                  challenges, and open questions. arXiv preprint arXiv:2311.05232 (2023).
     Spreadsheets using Contrastive Learning for Table Representations. Proceedings      [33] Yizheng Huang and Jimmy Huang. 2024. A Survey on Retrieval-Augmented
     of the ACM on Management of Data 2, 3 (2024), 1–27.                                      Text Generation for Large Language Models. arXiv preprint arXiv:2404.10981
 [9] Sibei Chen, Nan Tang, Ju Fan, Xuemi Yan, Chengliang Chai, Guoliang Li,                   (2024).
     and Xiaoyong Du. 2023. Haipipe: Combining human-generated and machine-              [34] Yiqian Huang, Shiqi Zhang, and Xiaokui Xiao. 2025. KET-RAG: A Cost-
     generated pipelines for data preparation. Proceedings of the ACM on Management           Efficient Multi-Granular Indexing Framework for Graph-RAG. arXiv preprint
     of Data 1, 1 (2023), 1–26.                                                               arXiv:2502.09304 (2025).
[10] Shengyuan Chen, Chuang Zhou, Zheng Yuan, Qinggang Zhang, Zeyang Cui,                [35] huawei. 2019. Ascend GPU. https://e.huawei.com/ph/products/computing/
     Hao Chen, Yilin Xiao, Jiannong Cao, and Xiao Huang. 2025. You Don’t Need                 ascend.
     Pre-built Graphs for RAG: Retrieval Augmented Generation with Adaptive              [36] Soyeong Jeong, Jinheon Baek, Sukmin Cho, Sung Ju Hwang, and Jong C Park.
     Reasoning Structures. arXiv preprint arXiv:2508.06105 (2025).                            2024. Adaptive-rag: Learning to adapt retrieval-augmented large language
[11] Zui Chen, Lei Cao, Sam Madden, Tim Kraska, Zeyuan Shang, Ju Fan, Nan Tang,               models through question complexity. arXiv preprint arXiv:2403.14403 (2024).
     Zihui Gu, Chunwei Liu, and Michael Cafarella. 2023. SEED: Domain-Specific           [37] Wenqi Jiang, Marco Zeller, Roger Waleffe, Torsten Hoefler, and Gustavo Alonso.
     Data Curation With Large Language Models. arXiv e-prints (2023), arXiv–2310.             2024. Chameleon: A Heterogeneous and Disaggregated Accelerator System for
[12] Databricks. 2024. Building, Improving, and Deploying Knowledge Graph                     Retrieval-Augmented Language Models. Proceedings of the VLDB Endowment
     RAG Systems on Databricks. https://neo4j.com/docs/neo4j-graphrag-python/                 18, 1 (2024), 42–52.
     current/.                                                                           [38] Vikas Kamra, Lakshya Gupta, Dhruv Arora, and Ashwin Kumar Yadav. 2024.
[13] Jacob Devlin. 2018. Bert: Pre-training of deep bidirectional transformers for            Enhancing Document Retrieval Using AI and Graph-Based RAG Techniques. In
     language understanding. arXiv preprint arXiv:1810.04805 (2018).                          2024 5th International Conference on Communication, Computing & Industry 6.0
[14] Qingxiu Dong, Lei Li, Damai Dai, Ce Zheng, Jingyuan Ma, Rui Li, Heming                   (C2I6). IEEE, 1–7.
     Xia, Jingjing Xu, Zhiyong Wu, Tianyu Liu, et al. 2022. A survey on in-context       [39] Omar Khattab, Arnav Singhvi, Paridhi Maheshwari, Zhiyuan Zhang, Keshav
     learning. arXiv preprint arXiv:2301.00234 (2022).                                        Santhanam, Sri Vardhamanan, Saiful Haq, Ashutosh Sharma, Thomas T Joshi,
[15] Abhimanyu Dubey, Abhinav Jauhri, Abhinav Pandey, Abhishek Kadian, Ahmad                  Hanna Moazam, et al. 2023. Dspy: Compiling declarative language model calls
     Al-Dahle, Aiesha Letman, Akhil Mathur, Alan Schelten, Amy Yang, Angela Fan,              into self-improving pipelines. arXiv preprint arXiv:2310.03714 (2023).
     et al. 2024. The llama 3 herd of models. arXiv preprint arXiv:2407.21783 (2024).    [40] Omar Khattab and Matei Zaharia. 2020. Colbert: Efficient and effective passage
[16] Darren Edge, Ha Trinh, Newman Cheng, Joshua Bradley, Alex Chao, Apurva                   search via contextualized late interaction over bert. In Proceedings of the 43rd
     Mody, Steven Truitt, and Jonathan Larson. 2024. From local to global: A graph            International ACM SIGIR conference on research and development in Information
     rag approach to query-focused summarization. arXiv preprint arXiv:2404.16130             Retrieval. 39–48.
     (2024).                                                                             [41] LangGraph. 2024. LangGraph. https://www.langchain.com/langgraph.
[17] Ju Fan, Zihui Gu, Songyue Zhang, Yuxin Zhang, Zui Chen, Lei Cao, Guoliang Li,       [42] Jiale Lao, Yibo Wang, Yufei Li, Jianping Wang, Yunjia Zhang, Zhiyuan Cheng,
     Samuel Madden, Xiaoyong Du, and Nan Tang. 2024. Combining small language                 Wanghu Chen, Mingjie Tang, and Jianguo Wang. 2024. Gptuner: A manual-
     models and large language models for zero-shot nl2sql. Proceedings of the VLDB           reading database tuning system via gpt-guided bayesian optimization. Proceed-
     Endowment 17, 11 (2024), 2750–2763.                                                      ings of the VLDB Endowment 17, 8 (2024), 1939–1952.
[18] Meihao Fan, Xiaoyue Han, Ju Fan, Chengliang Chai, Nan Tang, Guoliang Li,            [43] Patrick Lewis, Ethan Perez, Aleksandra Piktus, Fabio Petroni, Vladimir
     and Xiaoyong Du. 2024. Cost-effective in-context learning for entity resolution:         Karpukhin, Naman Goyal, Heinrich Küttler, Mike Lewis, Wen-tau Yih, Tim Rock-
     A design space exploration. In 2024 IEEE 40th International Conference on Data           täschel, et al. 2020. Retrieval-augmented generation for knowledge-intensive
     Engineering (ICDE). IEEE, 3696–3709.                                                     nlp tasks. Advances in neural information processing systems 33 (2020), 9459–
[19] Wenqi Fan, Yujuan Ding, Liangbo Ning, Shijie Wang, Hengyun Li, Dawei Yin,                9474.
     Tat-Seng Chua, and Qing Li. 2024. A survey on rag meeting llms: Towards             [44] Boyan Li, Yuyu Luo, Chengliang Chai, Guoliang Li, and Nan Tang. 2024. The
     retrieval-augmented large language models. In Proceedings of the 30th ACM                Dawn of Natural Language to SQL: Are We Fully Ready? arXiv preprint
     SIGKDD Conference on Knowledge Discovery and Data Mining. 6491–6501.                     arXiv:2406.01265 (2024).
[20] FastGraphRAG. 2024. FastGraphRAG. https://github.com/circlemind-ai/fast-            [45] Dawei Li, Shu Yang, Zhen Tan, Jae Young Baik, Sukwon Yun, Joseph Lee, Aaron
     graphrag.                                                                                Chacko, Bojian Hou, Duy Duong-Tran, Ying Ding, et al. 2024. DALK: Dynamic
[21] Tianyu Gao, Howard Yen, Jiatong Yu, and Danqi Chen. 2023. Enabling large                 Co-Augmentation of LLMs and KG to answer Alzheimer’s Disease Questions
     language models to generate text with citations. arXiv preprint arXiv:2305.14627         with Scientific Literature. arXiv preprint arXiv:2405.04819 (2024).
     (2023).                                                                             [46] Lan Li, Liri Fang, and Vetle I Torvik. 2024. AutoDCWorkflow: LLM-based
[22] Yunfan Gao, Yun Xiong, Xinyu Gao, Kangxiang Jia, Jinliu Pan, Yuxi Bi, Yi Dai,            Data Cleaning Workflow Auto-Generation and Benchmark. arXiv preprint
     Jiawei Sun, and Haofen Wang. 2023. Retrieval-augmented generation for large              arXiv:2412.06724 (2024).
     language models: A survey. arXiv preprint arXiv:2312.10997 (2023).                  [47] Yuhan Li, Zhixun Li, Peisong Wang, Jia Li, Xiangguo Sun, Hong Cheng, and
[23] Aashish Ghimire, James Prather, and John Edwards. 2024. Generative AI in                 Jeffrey Xu Yu. 2023. A survey of graph meets large language model: Progress
     Education: A Study of Educators’ Awareness, Sentiments, and Influencing                  and future directions. arXiv preprint arXiv:2311.12399 (2023).
[48] Yinheng Li, Shaofei Wang, Han Ding, and Hang Chen. 2023. Large language                  discovery. arXiv preprint arXiv:2409.05591 (2024).
     models in finance: A survey. In Proceedings of the fourth ACM international         [73] Yichen Qian, Yongyi He, Rong Zhu, Jintao Huang, Zhijian Ma, Haibin Wang,
     conference on AI in finance. 374–382.                                                    Yaohua Wang, Xiuyu Sun, Defu Lian, Bolin Ding, et al. 2024. UniDM: A Unified
[49] Zhixun Li, Liang Wang, Xin Sun, Yifan Luo, Yanqiao Zhu, Dingshuo Chen,                   Framework for Data Manipulation with Large Language Models. Proceedings of
     Yingtao Luo, Xiangxin Zhou, Qiang Liu, Shu Wu, et al. 2023. GSLB: the graph              Machine Learning and Systems 6 (2024), 465–482.
     structure learning benchmark. Advances in Neural Information Processing Sys-        [74] The Technique Report. 2025. In-depth Analysis of Graph-based RAG in a Unified
     tems 36 (2023), 30306–30318.                                                             Framework (technical report). https://github.com/JayLZhou/GraphRAG/blob/
[50] Zhaodonghui Li, Haitao Yuan, Huiming Wang, Gao Cong, and Lidong Bing.                    master/VLDB2025_GraphRAG.pdf.
     2024. LLM-R2: A Large Language Model Enhanced Rule-based Rewrite System             [75] Parth Sarthi, Salman Abdullah, Aditi Tuli, Shubh Khanna, Anna Goldie, and
     for Boosting Query Efficiency. arXiv preprint arXiv:2404.12872 (2024).                   Christopher D Manning. 2024. Raptor: Recursive abstractive processing for
[51] Zhaodonghui Li, Haitao Yuan, Huiming Wang, Gao Cong, and Lidong Bing.                    tree-organized retrieval. arXiv preprint arXiv:2401.18059 (2024).
     2025. LLM-R2: A Large Language Model Enhanced Rule-based Rewrite System             [76] Timo Schick, Jane Dwivedi-Yu, Roberto Dessì, Roberta Raileanu, Maria Lomeli,
     for Boosting Query Efficiency. Proceedings of the VLDB Endowment 1, 18 (2025),           Eric Hambro, Luke Zettlemoyer, Nicola Cancedda, and Thomas Scialom. 2024.
     53–65.                                                                                   Toolformer: Language models can teach themselves to use tools. Advances in
[52] Chen Liang, Donghua Yang, Zheng Liang, Zhiyu Liang, Tianle Zhang, Boyu                   Neural Information Processing Systems 36 (2024).
     Xiao, Yuqing Yang, Wenqi Wang, and Hongzhi Wang. 2025. Revisiting Data              [77] Vikramank Singh, Kapil Eknath Vaidya, Vinayshekhar Bannihatti Kumar, Sopan
     Analysis with Pre-trained Foundation Models. arXiv preprint arXiv:2501.01631             Khosla, Murali Narayanaswamy, Rashmi Gangadharaiah, and Tim Kraska. 2024.
     (2025).                                                                                  Panda: Performance debugging for databases using LLM agents. (2024).
[53] Yiming Lin, Mawil Hasan, Rohan Kosalge, Alvin Cheung, and Aditya G                  [78] Shamane Siriwardhana, Rivindu Weerasekera, Elliott Wen, Tharindu Kalu-
     Parameswaran. 2025. TWIX: Automatically Reconstructing Structured Data                   arachchi, Rajib Rana, and Suranga Nanayakkara. 2023. Improving the domain
     from Templatized Documents. arXiv preprint arXiv:2501.06659 (2025).                      adaptation of retrieval augmented generation (RAG) models for open domain
[54] Yiming Lin, Madelon Hulsebos, Ruiying Ma, Shreya Shankar, Sepanta Zeigham,               question answering. Transactions of the Association for Computational Linguis-
     Aditya G Parameswaran, and Eugene Wu. 2024. Towards Accurate and Ef-                     tics 11 (2023), 1–17.
     ficient Document Analytics with Large Language Models. arXiv preprint               [79] Yuyang Song, Hanxu Yan, Jiale Lao, Yibo Wang, Yufei Li, Yuanchun Zhou,
     arXiv:2405.04674 (2024).                                                                 Jianguo Wang, and Mingjie Tang. 2025. QUITE: A Query Rewrite System
[55] Chunwei Liu, Matthew Russo, Michael Cafarella, Lei Cao, Peter Baille Chen, Zui           Beyond Rules with LLM Agents. arXiv preprint arXiv:2506.07675 (2025).
     Chen, Michael Franklin, Tim Kraska, Samuel Madden, and Gerardo Vitagliano.          [80] Jiashuo Sun, Chengjin Xu, Lumingyuan Tang, Saizhuo Wang, Chen Lin, Yeyun
     2024. A Declarative System for Optimizing AI Workloads. arXiv preprint                   Gong, Lionel Ni, Heung-Yeung Shum, and Jian Guo. 2024. Think-on-Graph:
     arXiv:2405.14696 (2024).                                                                 Deep and Responsible Reasoning of Large Language Model on Knowledge
[56] Chunwei Liu, Gerardo Vitagliano, Brandon Rose, Matt Prinz, David Andrew                  Graph. In The Twelfth International Conference on Learning Representations.
     Samson, and Michael Cafarella. 2025. PalimpChat: Declarative and Interactive        [81] Zhaoyan Sun, Xuanhe Zhou, and Guoliang Li. 2024. R-Bot: An LLM-based
     AI analytics. arXiv preprint arXiv:2502.03368 (2025).                                    Query Rewrite System. arXiv preprint arXiv:2412.01661 (2024).
[57] Lei Liu, Xiaoyan Yang, Junchi Lei, Xiaoyang Liu, Yue Shen, Zhiqiang Zhang,          [82] Yixuan Tang and Yi Yang. 2024. Multihop-rag: Benchmarking retrieval-
     Peng Wei, Jinjie Gu, Zhixuan Chu, Zhan Qin, et al. 2024. A Survey on Medical             augmented generation for multi-hop queries. arXiv preprint arXiv:2401.15391
     Large Language Models: Technology, Application, Trustworthiness, and Future              (2024).
     Directions. arXiv preprint arXiv:2406.03712 (2024).                                 [83] Vincent A Traag, Ludo Waltman, and Nees Jan Van Eck. 2019. From Louvain to
[58] llamaindex. 2023. llamaindex. https://www.llamaindex.ai/.                                Leiden: guaranteeing well-connected communities. Scientific reports 9, 1 (2019),
[59] Yu A Malkov and Dmitry A Yashunin. 2018. Efficient and robust approximate                1–12.
     nearest neighbor search using hierarchical navigable small world graphs. IEEE       [84] Harsh Trivedi, Niranjan Balasubramanian, Tushar Khot, and Ashish Sabharwal.
     transactions on pattern analysis and machine intelligence 42, 4 (2018), 824–836.         2022. MuSiQue: Multihop Questions via Single-hop Question Composition.
[60] Alex Mallen, Akari Asai, Victor Zhong, Rajarshi Das, Daniel Khashabi, and                Transactions of the Association for Computational Linguistics 10 (2022), 539–554.
     Hannaneh Hajishirzi. 2022. When not to trust language models: Investigat-           [85] Jiaan Wang, Yunlong Liang, Fandong Meng, Zengkui Sun, Haoxiang Shi, Zhixu
     ing effectiveness of parametric and non-parametric memories. arXiv preprint              Li, Jinan Xu, Jianfeng Qu, and Jie Zhou. 2023. Is chatgpt a good nlg evaluator?
     arXiv:2212.10511 (2022).                                                                 a preliminary study. arXiv preprint arXiv:2303.04048 (2023).
[61] Multi-Linguality Multi-Functionality Multi-Granularity. 2024. M3-Embedding:         [86] Jinqiang Wang, Huansheng Ning, Yi Peng, Qikai Wei, Daniel Tesfai, Wenwei
     Multi-Linguality, Multi-Functionality, Multi-Granularity Text Embeddings                 Mao, Tao Zhu, and Runhe Huang. 2024. A survey on large language models
     Through Self-Knowledge Distillation. (2024).                                             from general purpose to medical applications: Datasets, methodologies, and
[62] Zan Ahmad Naeem, Mohammad Shahmeer Ahmad, Mohamed Eltabakh,                              evaluations. arXiv preprint arXiv:2406.10303 (2024).
     Mourad Ouzzani, and Nan Tang. 2024. RetClean: Retrieval-Based Data Cleaning         [87] Shen Wang, Tianlong Xu, Hang Li, Chaoli Zhang, Joleen Liang, Jiliang Tang,
     Using LLMs and Data Lakes. Proceedings of the VLDB Endowment 17, 12 (2024),              Philip S Yu, and Qingsong Wen. 2024. Large language models for education: A
     4421–4424.                                                                               survey and outlook. arXiv preprint arXiv:2403.18105 (2024).
[63] nebula. 2024. nebula. https://www.databricks.com/blog/building-improving-           [88] Yu Wang, Nedim Lipka, Ryan A Rossi, Alexa Siu, Ruiyi Zhang, and Tyler Derr.
     and-deploying-knowledge-graph-rag-systems-databricks.                                    2024. Knowledge graph prompting for multi-document question answering.
[64] neo4j. 2006. neo4j. https://neo4j.com/.                                                  In Proceedings of the AAAI Conference on Artificial Intelligence, Vol. 38. 19206–
[65] neo4j rag. 2024. Neo4j GraphRAG. https://neo4j.com/docs/neo4j-graphrag-                  19214.
     python/current/.                                                                    [89] Junde Wu, Jiayuan Zhu, Yunli Qi, Jingkun Chen, Min Xu, Filippo Menolascina,
[66] Yuqi Nie, Yaxuan Kong, Xiaowen Dong, John M Mulvey, H Vincent Poor,                      and Vicente Grau. 2024. Medical graph rag: Towards safe medical large
     Qingsong Wen, and Stefan Zohren. 2024. A survey of large language models                 language model via graph retrieval-augmented generation. arXiv preprint
     for financial applications: Progress, prospects and challenges. arXiv preprint           arXiv:2408.04187 (2024).
     arXiv:2406.11903 (2024).                                                            [90] Shangyu Wu, Ying Xiong, Yufei Cui, Haolun Wu, Can Chen, Ye Yuan, Lianming
[67] Long Ouyang, Jeffrey Wu, Xu Jiang, Diogo Almeida, Carroll Wainwright, Pamela             Huang, Xue Liu, Tei-Wei Kuo, Nan Guan, et al. 2024. Retrieval-augmented gener-
     Mishkin, Chong Zhang, Sandhini Agarwal, Katarina Slama, Alex Ray, et al.                 ation for natural language processing: A survey. arXiv preprint arXiv:2407.13193
     2022. Training language models to follow instructions with human feedback.               (2024).
     Advances in neural information processing systems 35 (2022), 27730–27744.           [91] Zhishang Xiang, Chuanjie Wu, Qinggang Zhang, Shengyuan Chen, Zijin Hong,
[68] Richard Yuanzhe Pang, Alicia Parrish, Nitish Joshi, Nikita Nangia, Jason Phang,          Xiao Huang, and Jinsong Su. 2025. When to use graphs in rag: A compre-
     Angelica Chen, Vishakh Padmakumar, Johnny Ma, Jana Thompson, He He, et al.               hensive analysis for graph retrieval-augmented generation. arXiv preprint
     2021. QuALITY: Question answering with long input texts, yes! arXiv preprint             arXiv:2506.05690 (2025).
     arXiv:2112.08608 (2021).                                                            [92] An Yang, Anfeng Li, Baosong Yang, Beichen Zhang, Binyuan Hui, Bo Zheng,
[69] Liana Patel, Siddharth Jha, Carlos Guestrin, and Matei Zaharia. 2024. Lotus:             Bowen Yu, Chang Gao, Chengen Huang, Chenxu Lv, et al. 2025. Qwen3 technical
     Enabling semantic queries with llms over tables of unstructured and structured           report. arXiv preprint arXiv:2505.09388 (2025).
     data. arXiv preprint arXiv:2407.11418 (2024).                                       [93] An Yang, Baosong Yang, Beichen Zhang, Binyuan Hui, Bo Zheng, Bowen Yu,
[70] Boci Peng, Yun Zhu, Yongchao Liu, Xiaohe Bo, Haizhou Shi, Chuntao Hong,                  Chengyuan Li, Dayiheng Liu, Fei Huang, Haoran Wei, et al. 2024. Qwen2. 5
     Yan Zhang, and Siliang Tang. 2024. Graph retrieval-augmented generation: A               Technical Report. arXiv preprint arXiv:2412.15115 (2024).
     survey. arXiv preprint arXiv:2408.08921 (2024).                                     [94] Zhilin Yang, Peng Qi, Saizheng Zhang, Yoshua Bengio, William W Cohen,
[71] PostgreSQL. 2024.        Azure Database for PostgreSQL Blog.               https:        Ruslan Salakhutdinov, and Christopher D Manning. 2018. HotpotQA: A
     //techcommunity.microsoft.com/blog/adforpostgresql/introducing-the-                      dataset for diverse, explainable multi-hop question answering. arXiv preprint
     graphrag-solution-for-azure-database-for-postgresql/4299871.                             arXiv:1809.09600 (2018).
[72] Hongjin Qian, Peitian Zhang, Zheng Liu, Kelong Mao, and Zhicheng Dou.
     2024. Memorag: Moving towards next-gen rag via memory-inspired knowledge
 [95] Hao Yu, Aoran Gan, Kai Zhang, Shiwei Tong, Qi Liu, and Zhaofeng Liu. 2024.              llm-as-a-judge with mt-bench and chatbot arena. Advances in Neural Informa-
      Evaluation of Retrieval-Augmented Generation: A Survey. arXiv preprint                  tion Processing Systems 36 (2023), 46595–46623.
      arXiv:2405.07437 (2024).                                                          [101] Yanxin Zheng, Wensheng Gan, Zefeng Chen, Zhenlian Qi, Qian Liang, and
 [96] Fangyuan Zhang, Zhengjun Huang, Yingli Zhou, Qintian Guo, Zhixun Li, Wen-               Philip S Yu. 2024. Large language models for medicine: a survey. International
      sheng Luo, Di Jiang, Yixiang Fang, and Xiaofang Zhou. 2025. EraRAG: Efficient           Journal of Machine Learning and Cybernetics (2024), 1–26.
      and Incremental Retrieval Augmented Generation for Growing Corpora. arXiv         [102] Yihang Zheng, Bo Li, Zhenghao Lin, Yi Luo, Xuanhe Zhou, Chen Lin, Jinsong
      preprint arXiv:2506.20963 (2025).                                                       Su, Guoliang Li, and Shifu Li. 2024. Revolutionizing Database Q&A with Large
 [97] Qinggang Zhang, Shengyuan Chen, Yuanchen Bei, Zheng Yuan, Huachi Zhou,                  Language Models: Comprehensive Benchmark and Evaluation. arXiv preprint
      Zijin Hong, Junnan Dong, Hao Chen, Yi Chang, and Xiao Huang. 2025. A Survey             arXiv:2409.04475 (2024).
      of Graph Retrieval-Augmented Generation for Customized Large Language             [103] Xuanhe Zhou, Guoliang Li, Zhaoyan Sun, Zhiyuan Liu, Weize Chen, Jianming
      Models. arXiv preprint arXiv:2501.13958 (2025).                                         Wu, Jiesi Liu, Ruohang Feng, and Guoyang Zeng. 2024. D-bot: Database diag-
 [98] Xuanwang Zhang, Yunze Song, Yidong Wang, Shuyun Tang, Xinfeng Li, Zhen-                 nosis system using large language models. Proceedings of the VLDB Endowment
      gran Zeng, Zhen Wu, Wei Ye, Wenyuan Xu, Yue Zhang, et al. 2024. Raglab:                 17, 10 (2024), 2514–2527.
      A modular and research-oriented unified framework for retrieval-augmented         [104] Xuanhe Zhou, Zhaoyan Sun, and Guoliang Li. 2024. Db-gpt: Large language
      generation. arXiv preprint arXiv:2408.11381 (2024).                                     model meets database. Data Science and Engineering 9, 1 (2024), 102–111.
 [99] Penghao Zhao, Hailin Zhang, Qinhan Yu, Zhengren Wang, Yunteng Geng,               [105] Luyao Zhuang, Shengyuan Chen, Yilin Xiao, Huachi Zhou, Yujing Zhang, Hao
      Fangcheng Fu, Ling Yang, Wentao Zhang, and Bin Cui. 2024. Retrieval-                    Chen, Qinggang Zhang, and Xiao Huang. 2025. LinearRAG: Linear Graph
      augmented generation for ai-generated content: A survey. arXiv preprint                 Retrieval Augmented Generation on Large-scale Corpora. arXiv preprint
      arXiv:2402.19473 (2024).                                                                arXiv:2510.10114 (2025).
[100] Lianmin Zheng, Wei-Lin Chiang, Ying Sheng, Siyuan Zhuang, Zhanghao Wu,
      Yonghao Zhuang, Zi Lin, Zhuohan Li, Dacheng Li, Eric Xing, et al. 2023. Judging
         Table 11: Comparison RAPTOR and RAPTOR-K.                             Exp.5. Effect of the chunk size. Recall that our study in-
                                                                          cludes some datasets that are pre-split by the export annotator. To
                  MultihopQA          Quality         PopQA               investigate this impact, we re-split the corpus into multiple chunks
  Method
               Accuracy   Recall     Accuracy    Accuracy   Recall        based on token size for these datasets instead of using their original
  RAPTOR          56.064   44.832      56.997       62.545    27.304      chunks. Here, we create three new datasets from HotpotQA, PopQA,
  RAPTOR-K       56.768     44.208      54.567     64.761    28.469       and ALCE, named HotpotAll, PopAll, and ALCEAll, respectively.
                                                                             For each dataset, we use Original to denote its original ver-
A ADDITIONAL EXPERIMENTS                                                  sion and New chunk to denote the version after re-splitting. We
A.1 Results on specific QA tasks                                          report the results of graph-based RAG methods on both the original
                                                                          and new version datasets in Figure 17, we can see that: (1) The
In this Section, we present the additional results on the specific QA     performance of all methods declines, mainly because rule-based
tasks.                                                                    chunk splitting (i.e., by token size) fails to provide concise infor-
      Exp.1. Comparison RAPTOR-K and RAPTOR. We compare                   mation as effectively as expert-annotated chunks. (2) Graph-based
RAPTOR-K with RAPTOR on the first three datasets, and present re-         methods, especially those relying on TKG and RKG, are more sen-
sults in Table 11. We observe that RAPTOR-K achieves comparable           sitive to chunk quality. This is because the graphs they construct
or even better performance than RAPTOR.                                   encapsulate richer information, and coarse-grained chunk splitting
      Exp.2. Token costs of graph and index building. We report           introduces potential noise within each chunk. Such noise can lead
the token costs of building four types of graphs across HotpotQA          to inaccurate extraction of entities or relationships and their cor-
and ALCE datasets in Figure 14. Recall that the token cost for an         responding descriptions, significantly degrading the performance
LLM call consists of two parts: the prompt token, which accounts          of these methods. (3) As for token costs, all methods that retrieve
for the tokens used in providing the input, and the completion part,      chunks incur a significant increase due to the larger chunk size in
which includes the tokens generated by the model as a response.           New chunk compared to Original, while other methods remain
Here, we report the token costs for prompt and completion on              stable. These findings highlight that chunk segmentation quality is
HotpotQA and ALCE in Figure 14(c) to (d), and show the results            crucial for the overall performance of all RAG methods.
on other datasets in Figure 15. We conclude that, regardless of the          We evaluate all 12 RAG methods under chunk sizes of 600, 1200,
graph type, the prompt part always incurs higher token costs than         and 2400 tokens, as shown in Table 16, and further select the top-
the completion part.                                                      performing eight methods to analyze how their performance varies
      Exp.3. Evaluation of the generation costs. In this exper-           with chunk size, as shown in Figure 18. We observe that the results
iment, we evaluate the time and token costs for each method in            across different settings remain largely consistent with the conclu-
specific QA tasks. Specifically, we report the average time and token     sions drawn using the default chunk size of 1200 in our submitted
costs for each query across all datasets in Table 12, the conclusions     manuscript. Specifically, we make the following observations and
are consistent with those reported in our manuscript. As shown in         analysis: (1) For simple QA datasets (e.g., PopAll and HotpotAll),
Figure 16, we present the average token costs for prompt tokens and       smaller chunk sizes generally yield better performance. This is
completion tokens across all questions in all specific QA datasets.       because such questions often require information that is directly
We can observe that the running time of each method is highly             available in a single chunk or two. Smaller chunks provide more
proportional to the completion token costs, which aligns with the         focused and precise context, improving answer accuracy. (2) Across
computational paradigm of the Transformer architecture.                   all chunk sizes, HippoRAG and RAPTOR perform best on simple QA
      Exp.4. Detailed analysis for RAPTOR and LGraphRAG. Our              tasks, while RAPTOR and LGraphRAG outperform others on com-
first analysis about RAPTOR aims to explain why RAPTOR outper-            plex QA datasets (e.g., MultihopQA, ALCEAll). These observations
forms VanillaRAG. Recall that in RAPTOR, for each question 𝑄, it          align with the results reported in our manuscript. (3) The effect of
retrieves the top-𝑘 items across the entire tree, meaning the re-         chunk size varies by task type: performance on simple QA tasks is
trieved items may originate from different layers. That is, we report     highly sensitive to chunk size, while for complex QA tasks, perfor-
the proportion of retrieved items across different tree layers in Table   mance remains relatively stable across different chunk sizes. This
13. As we shall see, for the MultihopQA and MusiqueQA datasets,           is because complex questions typically require reasoning across
the proportion of retrieved high-level information (i.e., items not       multiple chunks, making them less dependent on individual chunk
from leaf nodes) is significantly higher than in other datasets. For      granularity.
datasets requiring multi-hop reasoning to answer questions, high-              Exp.6. Effect of the LLM backbones. For each system, we
level information plays an essential role. This may explain why           evaluate multiple LLM backbones, including Llama-3-8B, Qwen-2.5-
RAPTOR outperforms VanillaRAG on these two datasets.                      32B, Llama-3-70B, and GPT-4o-mini. These cover three open-source
   We then conduct a detailed analysis of LGraphRAG on complex            models ranging from small to large scales, as well as one propri-
questions in specific QA datasets by modifying its retrieval meth-        etary yet strong GPT-family model. In this experiment, we fix the
ods or element types. By doing this, we create three variants of          chunk size at 1200 tokens. As shown in Table 17, we evaluate each
LGraphRAG, and we present the detailed descriptions for each vari-        RAG method and the ZeroShot baseline on the MultihopQA and
ant in Table 14. Here, VGraphRAG-CC introduces a new retrieval            ALCEAll datasets using different LLM backbones. Based on the
strategy. Unlike LGraphRAG, it uses vector search to retrieve the top-    results, we can see that: (1) Stronger models generally yield bet-
𝑘 elements (i.e., chunks or communities) from the vector database.        ter performance, especially in the ZeroShot setting, which most
Eventually, we evaluate their performance on the three complex
QA datasets and present the results in Table 15.
                                                                                                             RKG                                                                  RKG

                                                                                                             TKG                                                                  TKG
    108                                                  108
                                                                                                              KG                                                                   KG
         7                                                 7
    10                                                   10                                                  Tree                                                                 Tree
                                                                                                                    0         20         40        60        80        100               0         20         40         60        80        100
    106                                                  106                                                                     Token cost proportion (%)                                          Token cost proportion (%)
               Tree      KG          TKG      RKG                   Tree       KG      TKG          RKG                 Prompt token               Completion token                          Prompt token                Completion token

                      (a) HotpotQA                                            (b) ALCE                          (c) The token costs on HotpotQA                                              (d) The token costs on ALCE

                                                    Figure 14: Token cost of graph building on specific QA datasets.
  RKG                                                    RKG                                                   RKG                                                                  RKG


  TKG                                                    TKG                                                   TKG                                                                  TKG


   KG                                                     KG                                                    KG                                                                   KG


  Tree                                                   Tree                                                  Tree                                                                 Tree
         0      20      40      60    80      100               0       20      40    60       80     100               0          20         40        60        80     100                 0          20         40         60        80     100
                 Token usage proportion (%)                             Token usage proportion (%)                                 Token usage proportion (%)                                           Token usage proportion (%)
             Prompt token        Completion token                   Prompt token      Completion token                      Prompt token                Completion token                         Prompt token                 Completion token
                     (a) MultihopQA                                           (b) Quality                                                 (c) PopQA                                                          (d) MusiqueQA

  RKG                                                    RKG                                                   RKG                                                                  RKG



  TKG                                                    TKG                                                   TKG                                                                  TKG



  Tree                                                   Tree                                                  Tree                                                                 Tree
         0      20      40      60    80      100               0       20      40    60       80     100               0          20         40        60        80     100                 0          20         40         60        80     100
                 Token usage proportion (%)                             Token usage proportion (%)                                 Token usage proportion (%)                                           Token usage proportion (%)
             Prompt token        Completion token                   Prompt token      Completion token                      Prompt token                Completion token                         Prompt token                 Completion token
                        (e) Mix                                              (f) Agriculture                                                   (g) CS                                                          (h) Legal

              Figure 15: Proportion of the token costs for prompt and completion in graph building stage across all datasets.

                                      Table 12: The average time and token costs of all methods on specific QA datasets.

                                  MultihopQA                            Quality                         PopQA                              MusiqueQA                              HotpotQA                                       ALCE
 Method                           time    token                      time     token                  time    token                        time    token                          time   token                                 time    token
 ZeroShot                        3.23 s          270.3              1.47 s         169.1            1.17 s       82.2                    1.73 s               137.8             1.51 s             125.0                  2.41 s                   177.2
 VanillaRAG                      2.35 s        3,623.4              2.12 s       4,502.0            1.41 s      644.1                    1.31 s               745.4             1.10 s             652.0                  1.04 s                   849.1
 G-retriever                    6.87 s         1,250.0         5.18 s             985.5        37.51 s        3,684.5                   31.21 s           3,260.5                   —                 —                 101.16 s              5,096.1
 ToG                           69.74 s        16,859.6        37.03 s          10,496.4        42.02 s       11,224.2                   53.55 s          12,480.8                   —                 —                  34.94 s             11,383.2
 KGP                           38.86 s        13,872.2        35.76 s          14,092.7        37.49 s        6,738.9                   39.82 s           7,555.8                   —                 —                 105.09 s              9,326.6
 DALK                          28.03 s         4,691.5        13.23 s           2,863.6        16.33 s        2,496.5                   17.48 s           3,510.9              21.33 s           3,989.7                 17.04 s              4,071.9
 LLightRAG                     19.28 s         5,774.1        15.76 s           5,054.5        10.71 s        2,447.5                   13.95 s           3,267.6              13.94 s           3,074.2                 10.34 s              4,427.9
 GLightRAG                     18.37 s         5,951.5        15.97 s           5,747.3        12.10 s        3,255.6                   15.20 s           3,260.8              13.95 s           3,028.7                 13.02 s              4,028.1
 HLightRAG                     19.31 s         7,163.2        21.49 s           6,492.5        17.71 s        5,075.8                   20.93 s           5,695.3              19.58 s           4,921.7                 16.55 s              6,232.3
 FastGraphRAG                   7.17 s         5,874.8         3.48 s           6,138.9        13.25 s        6,157.0                   15.19 s           6,043.5              28.71 s           6,029.8                 25.82 s              6,010.9
 HippoRAG                       3.46 s         3,261.1         3.03 s           3,877.6         2.32 s          721.3                    2.69 s             828.4               3.12 s             726.4                  2.94 s                858.2
 LGraphRAG                      2.98 s         6,154.9         3.77 s           6,113.7         1.72 s        4,325.2                    2.66 s           4,675.7               2.05 s           4,806.2                  2.11 s              5,441.1
 RAPTOR                         3.18 s         3,210.0         2.46 s           4,140.7         1.36 s        1,188.3                    1.85 s           1,742.9               1.48 s             757.6                  1.54 s                793.6

Table 14: Descriptions of the different variants of LGraphRAG.                                                          Table 13: Proportion of retrieved nodes across tree layers.

                                                                                     New retrieval                      Layer            MultihopQA                Quality       PopQA             MusiqueQA                   HotpotQA              ALCE
 Name                        Retrieval elements
                                                                                       strategy
                                                                                                                            0                      59.3%               76.8%       76.1%                       69.3%                    89.7%        90.6%
 LGraphRAG                   Entity, Relationship, Community, Chunk                         ✗                               1                      27.5%               18.7%       16.5%                       28.1%                     9.5%         8.8%
 GraphRAG-ER                 Entity, Relationship                                           ✗                               >1                     13.2%                4.5%        7.4%                        2.6%                     0.8%         0.6%
 GraphRAG-CC                 Community, Chunk                                               ✗
 VGraphRAG-CC                Community, Chunk                                               ✓
 VGraphRAG                   Entity, Relationship, Community, Chunk                         ✓
                                 Prompt token            Completion token                                                                        Prompt token            Completion token

   104                                                                                                             104


   103                                                                                                             103


   102                                                                                                             102
           ro                    To                 KG P                                                               Ze                        To    KG        LL     DA LK
              Sh  ot               G       LL ig  DA
                                                 ht  LK                                                                   roSh                     G     P       GLig ht R AG
         ni                                GLig    R AG                                                              Va ni     ot                                HL ight R AG
     G-     ll a                           HLig ht R AG                                                                   ll                                  Fast ig ht R AG
    Ze  re       RA G
                                       Fa stGr  ht
                                               ap  RA G                                                             G-re     aR AG                                Gr ap hR AG
          tr ie                             Hi pp hR AG                                                                  trie
                                                                                                                                                                  Hi pp oR
         Va     ve                         LG raphoR AG                                                                       ve                                 LG ra ph AG
                                                                                                                                                                         RA
                   r                           RA  RA
                                                  PT  G
                                                     OR                                                                          r                                   RA PT  G
                                                                                                                                                                           OR
                                            (a) MultihopQA                                                                                                    (b) Quality

                                 Prompt token            Completion token                                                                        Prompt token            Completion token

   104                                                                                                             104

   103                                                                                                             103

   102                                                                                                             102

          ot       AG        r    G     P     LK         G        G        G      AG        AG        G      OR           ot       AG        r    G     P      LK        G        G        G     AG       AG        G     OR
         Sh      aR        ve    To    KG    DA        RA     RA       RA       hR       oR        RA     PT             Sh      aR        ve    To    KG     DA        RA    RA       RA       hR    oR        RA      PT
     ro       ll        ie                          ht       ht       ht     ap        pp        ph     RA           ro       ll        ie                          ht       ht       ht    ap       pp        ph    RA
    Ze      ni        tr                          ig     ig       ig       Gr       Hi        ra                    Ze      ni        tr                           ig    ig       ig       Gr    Hi        ra
         Va        re                          LL      GL       HL      st                  LG                           Va        re                          LL       GL    HL       st                 LG
                 G-                                                   Fa                                                         G-                                                   Fa

                                              (c) PopQA                                                                                                      (d) MusiqueQA

                                 Prompt token            Completion token                                                                        Prompt token            Completion token

   104                                                                                                             104
   103
                                                                                                                   103
   102
                        N/A
                        N/A
                        N/A
   101                  N/A
                        N/A
                        N/A                                                                                        102
   100
          ot       AG        r    G
                                 To
                                        P
                                       KG
                                               K         G      AG      AG          G       AG        G      OR           ni       ot             G
                                                                                                                                                 To
                                                                                                                                                        P
                                                                                                                                                       KG      LK        G        G        G     AG       AG        G     OR
         Sh      aR        ve                DA        RA    tR       ht
                                                                                  RA     oR        RA     PT             Sh  ll                               DA        RA    RA       RA       hR    oR        RA      PT
                        ie                      L   ht                   R     ph                ph                       et
                                                                                                                                aR AG                               ht       ht       ht                       ph
     ro       ll                                         ig                            pp     ra        RA           ro      ri                                    ig    ig                 ap       pp              RA
    Ze      ni        tr                       LL           h     ig         ra     Hi                              Ze          ev er                                             ig       Gr    Hi        ra
                   re                            ig    GL       HL      tG                  LG                                                                 LL       GL    HL                          LG
         Va      G-                                                                                                      Va      G-                                                    st
                                                                      Fa                                                            r                                                 Fa
                                                                         s

                                            (e) HotpotQA                                                                                                       (f) ALCE

               Figure 16: Token costs for prompt and completion tokens in the generation stage across all datasets.

                 Table 15: Comparison of our newly designed methods on specific datasets with complex questions.

  Dataset             Metric            ZeroShot              VanillaRAG                    LGraphRAG             RAPTOR         GraphRAG-ER             GraphRAG-CC                  VGraphRAG-CC                      VGraphRAG
                      Accuracy                49.022                       50.626                   55.360        56.064                     52.739                 52.113                            55.203                 59.664
MultihopQA            Recall                  34.526                       36.918                  50.429          44.832                    45.113                 43.770                            46.750                 50.893
                      Accuracy                 1.833                       17.233                  12.467         24.133                     11.200                 13.767                            22.400                 26.933
MusiqueQA             Recall                   5.072                       27.874                  23.996         35.595                     22.374                 25.707                            35.444                 40.026
                      STRREC                  15.454                       34.283                  28.448         35.255                     26.774                 35.366                           37.820                  41.023
  ALCE                STREM                    3.692                       11.181                   8.544         11.076                     7.5949                 11.920                           13.608                  15.401
                      STRHIT                  30.696                       63.608                  54.747         65.401                     52.743                 64.662                           68.460                  71.835
                    Original     New chunk                       Original     New chunk                             Original    New chunk
       60                                            80                                                80
       50                                                                                              60
                                                     60
       40                                                                                              40
                                                     40
       30                                                                                              20
       20                                            20                                                    0
              G  G        R   G   G   G   G G               G  G        R   G   G   G   G G                 AG AG OR AG AG AG AG AG
            RA RA TO RA RA RA RA RA                       RA RA TO RA RA RA RA RA                         aR oR PT hR hR tR tR tR
          la po RAP aph aph ght ght ght                 la po RAP aph aph ght ght ght                   ll ipp RA rap rap igh igh igh
      n il Hip         G r Gr Li Li Li                il Hip         G r Gr Li Li Li                   i   H          G LG LL GL HL
   Va               st      L   L   G   H         Va
                                                     n
                                                                  st      L   L   G   H            Van             st
                 Fa                                            Fa                                               Fa
                (a) HotpotQA (Accuracy)                       (b) HotpotQA (Recall)                              (c) PopQA (Accuracy)

                    Original     New chunk                       Original     New chunk                             Original    New chunk
       30                                            40

       20                                            30                                                10

       10                                            20
                                                                                                           5
           0                                         10
              AG AG OR AG AG AG AG AG                       AG AG OR AG AG AG AG AG                           AG AG OR AG AG AG AG AG
            aR oR PT hR hR tR tR tR                       aR oR PT hR hR tR tR tR                           aR oR PT hR hR tR tR tR
        i ll ipp RA rap rap igh igh igh                ill ipp RA rap rap igh igh igh                   i ll ipp RA rap rap igh igh igh
      n      H          G LG LL GL HL                n     H          G LG LL GL HL                   n      H          G LG LL GL HL
   Va                st                           Va               st                              Va                st
                  Fa                                            Fa                                                Fa
                  (d) PopQA (Recall)                           (e) ALCE (STRREC)                                  (f) ALCE (STREM)

                    Original     New chunk                       Original     New chunk                             Original    New chunk
       70                                           104                                                104
       60
       50
       40                                           103                                                103
       30
               AG AG OR AG AG AG AG AG                    AG AG OR AG AG AG AG AG                              AG AG OR AG AG AG AG AG
             aR oR PT hR hR tR tR tR                    aR oR PT hR hR tR tR tR                              aR oR PT hR hR tR tR tR
           ll ipp RA rap rap igh igh igh              ll ipp RA rap rap igh igh igh                        ll ipp RA rap rap igh igh igh
    an
       i      H          G LG LL GL HL              ni   H          G LG LL GL HL                   an
                                                                                                       i      H          G LG LL GL HL
   V                  st                          Va             st                                V                  st
                   Fa                                         Fa                                                   Fa
                  (g) ALCE (STRHIT)                          (h) HotpotQA (Token)                                 (i) PopQA (Token)

                               Figure 17: Effect of chunk quality on the performance of specific QA tasks.


directly reflects the inherent capabilities of the underlying LLM.          shared entity relationships, where each node represents a chunk
(2) We observe that the three variants of LightRAG, LLightRAG,              in PG. In fact, the probability of two chunks sharing at least a few
GLightRAG, and HLightRAG as well as LGraphRAG, achieve signifi-             entities is quite high, leading to a high graph density (i.e., the ratio
cant performance improvements when using more powerful LLMs.                of edges to nodes), sometimes approaching a clique (fully connected
This can be attributed to their reliance on Rich Knowledge Graphs           graph). In contrast, KG, TKG, and RKG are much sparser since they
and Textual Knowledge Graphs, where stronger LLMs contribute                rely entirely on LLMs to extract nodes and edges. This sparsity
to the construction of higher-quality graphs. (3) HippoRAG shows            is primarily due to the relatively short and incomplete outputs
notably superior performance when using GPT-4o-mini compared                typically generated by LLMs, which miss considerable potential
to other LLM backbones. We attribute this to GPT-4o-mini’s ability          node-edge pairs. Interestingly, the size or density of the constructed
to extract more accurate entities from the question and to construct        graph has not shown a strong correlation with the final performance
higher-quality knowledge graphs, thereby improving the retrieval            of graph-based RAG methods. This observation motivates us to
of relevant chunks and the final answer accuracy. (4) Regardless of         explore a method for evaluating the quality of the constructed graph
the LLM backbone, our proposed method VGraphRAG consistently                before using it for LLM-based question answering.
achieves the best performance, demonstrating the advantages of                   Exp.8. Failure cases of graph-based RAG methods. We
our proposed unified framework.                                             would like to clarify that the results presented in our paper rep-
      Exp.7. The size of graph. For each dataset, we report the size        resent the average performance across all questions within each
of five types of graphs in Table 18. We observe that PG is typically        dataset. Thus, not all graph-based RAG methods consistently out-
denser than other types of graphs, as they connect nodes based on           perform the baseline VanillaRAG on every question. We conduct a
Table 16: Comparison of methods on different datasets under different chunk sizes, where Purple denotes the best result, and
Orange denotes the best result excluding the best one.

                                          MultihopQA               PopAll               HotpotAll                    ALCEAll
          Method          Chunk Size
                                       Accuracy   Recall      Accuracy    Recall    Accuracy   Recall     STRREC      STREM     STRHIT

                          600             54.421    42.740      57.255    24.171      49.190    56.935     30.174      8.333     57.911
          VanillaRAG      1200            50.626    36.918      57.041    25.877      44.254    52.511     29.334      8.228     56.329
                          2400            50.665    37.172      47.677    19.122      27.553    34.293     26.350      7.490     51.371

                          600             44.953    47.322      19.014     6.895      18.882    27.041     10.506      2.532     21.414
          G-retriever     1200            42.019    43.116      20.157     6.567      19.098    27.262     13.061      2.848     26.160
                          2400            41.667    36.611      20.229     6.763      27.958    36.940     14.822      2.954     30.591

                          600             42.214    37.823      49.035    22.642           —         —     16.240      3.376     33.439
          ToG             1200            41.941    38.435      49.750    22.767           —         —     15.909      3.059     33.755
                          2400            41.667    36.611      44.961    20.374           —         —     14.822      2.954     30.591

                          600             46.831    34.714      41.101    18.064           —         —     26.799      7.806     51.793
          KGP             1200            48.161    36.272      41.887    18.498           —         —     27.551      7.806     52.637
                          2400            48.083    36.486      40.815    18.060           —         —     26.370      6.540     51.477

                          600             55.986    48.202      41.243    16.131      32.766    41.737     21.734      4.536     44.304
          DALK            1200            53.952     47.232     42.602    17.024      30.416    39.544     21.327      4.430     43.987
                          2400            53.208    46.829      45.318    18.651      28.633    37.826     20.350      4.430     41.456

                          600             46.675    39.190      38.671    16.040      32.334    39.753     20.084      4.641     40.717
          LLightRAG       1200            44.053    35.528      36.312    14.947      29.876    37.258     20.594      5.169     40.506
                          2400            43.858    36.878      35.811    14.230      29.336    36.621     19.576      5.485     38.397

                          600             47.222    36.885      20.801     6.860      24.419    31.852     18.319      5.063     36.814
          GLightRAG       1200            48.474    38.365      18.227     6.643      23.285    30.888     17.686      4.852     34.599
                          2400            48.592    41.213      14.653     5.890      19.665    27.566     13.493      3.376     26.688

                          600             50.196    40.626      34.668    15.326      30.632    38.194     23.833      5.907     47.363
          HLightRAG       1200            50.313    41.613      31.594    12.812      27.796    36.010     22.475      6.329     43.776
                          2400            49.648    41.775      30.093    11.683      26.958    34.387     20.816      5.485     40.823

                          600             50.000    44.736      49.392    22.326      35.467    43.534     30.116      9.705     55.907
          FastGraphRAG    1200            52.895    44.278      46.748    19.996      32.118    40.966     27.258      7.490     53.376
                          2400            47.261    46.251      32.809    12.879      26.445    34.800     22.020      6.435     42.300

                          600             47.144    41.210      62.401    26.892      50.783    58.454     27.025      8.122     51.477
          HippoRAG        1200            53.760    47.671      60.472    25.041      55.267    62.862     21.633      5.696     41.561
                          2400            52.152    46.601      50.751    19.986       45.624    53.597    26.477      6.118     52.848

                          600             55.282     46.267     53.181    26.292      41.194    49.801     33.692     10.971    62.447
          LGraphRAG       1200            55.360    50.429      39.814    17.998      30.686    38.824     27.785      8.017     52.954
                          2400            54.930     44.588     43.317    20.185      37.061    45.366     28.398      7.806     54.008

                          600             56.729    46.358      61.830    28.176      56.132    63.584     35.111     12.236    63.186
          RAPTOR          1200             56.064   44.832       47.963    21.399      31.983    39.864    34.044     10.971     62.342
                          2400            56.299    44.610       48.177    21.289      31.983    39.122     33.432     10.654    61.181


detailed failure case analysis focusing on the top-performing meth-             (1) Incorrect or incomplete entity extraction from the question.
ods. Specifically, we examine why RAPTOR, HippoRAG, RAPTOR and                      Consider the example in Figure 19(a), where HippoRAG ex-
LGraphRAG sometimes fall short in specific QA tasks. Please refer                   tracts the entity “Lyric Street Records” from the question
to the detailed analysis provided below.                                            and then applies Personalized PageRank based on this entity
  The key failure reasons of HippoRAG:                                              to retrieve relevant chunks. However, to answer this ques-
                                                                                    tion correctly, two key entities are required: “Lyric Street
Table 17: The specific QA performance comparison of graph-based RAG methods with different LLM backbones.

                                              MultihopQA                       ALCEAll
      Method            LLM backbone
                                         Accuracy      Recall     STRREC       STREM       STRHIT
                        Llama-3-8B        49.022       34.256      15.454        3.692      30.696
                        Qwen-2.5-32B      45.070       33.332      30.512       10.127      56.118
      ZeroShot
                        Llama-3-70B       55.908       52.987      31.234        7.170      61.920
                        GPT-4o-mini       59.546       48.322      34.965       10.232      66.245
                        Llama-3-8B        50.626       36.918      29.334        8.228      56.329
                        Qwen-2.5-32B      56.299       47.660      39.490       14.873      69.937
      VanillaRAG
                        Llama-3-70B       56.768       49.127      34.961        9.810      68.038
                        GPT-4o-mini       59.311       47.941      35.735       10.127      68.249
                        Llama-3-8B        42.019       43.116      13.061        2.848      26.160
                        Qwen-2.5-32B      43.075       33.864      34.678       13.608      60.338
      G-retriever
                        Llama-3-70B       50.430       50.144      24.575        5.907      49.051
                        GPT-4o-mini       56.534       46.427      31.681        7.068      62.764
                        Llama-3-8B        41.941       38.435      15.909       3.059       33.755
                        Qwen-2.5-32B      34.390       35.566      19.167       4.430       39.662
      ToG
                        Llama-3-70B       42.762       38.495      18.449       3.270       38.819
                        GPT-4o-mini       41.862       30.247      28.405       7.068       56.962
                        Llama-3-8B        48.161       36.272      27.551        7.806      52.637
                        Qwen-2.5-32B      61.463       57.340      40.608       14.873      71.097
      KGP
                        Llama-3-70B       55.008       47.878      35.420       10.549      68.379
                        GPT-4o-mini       63.146       55.789      38.015       12.764      69.620
                        Llama-3-8B        53.952       47.232      21.327       4.430       43.987
                        Qwen-2.5-32B      32.003       20.158      16.653       4.430       33.333
      DALK
                        Llama-3-70B       60.524       55.086      28.980       5.696       60.338
                        GPT-4o-mini       66.980       57.687      31.813       8.333       62.236
                        Llama-3-8B        44.053       35.528      20.594        5.169      40.506
                        Qwen-2.5-32B      48.552       45.387      31.549        9.916      59.177
      LLightRAG
                        Llama-3-70B       57.081       54.510      28.636        8.228      56.013
                        GPT-4o-mini       52.113       38.923      38.446       15.084      33.456
                        Llama-3-8B        48.474       38.365      17.686       4.852       34.599
                        Qwen-2.5-32B      52.582       48.236      27.961       9.599       53.165
      GLightRAG
                        Llama-3-70B       55.986       51.713      23.553       5.807       45.992
                        GPT-4o-mini       55.125       47.899      39.095      15.506       67.933
                        Llama-3-8B        50.313       41.613      22.475       6.329       43.776
                        Qwen-2.5-32B      53.678       51.403      34.168      10.971       63.819
      HLightRAG
                        Llama-3-70B       57.081       54.510      29.548       8.228       57.911
                        GPT-4o-mini       55.829       46.424      41.334      15.506       71.730
                        Llama-3-8B        52.895       44.278      27.258        7.490      53.376
                        Qwen-2.5-32B      46.088       50.370      31.387       10.021      59.388
      FastGraphRAG
                        Llama-3-70B       54.069       55.787      35.658       12.236      65.612
                        GPT-4o-mini       66.080       57.007      23.521        8.228      42.827
                        Llama-3-8B        53.760       47.671      21.633        5.696      41.561
                        Qwen-2.5-32B      48.083       40.488      37.419       13.397      66.245
      HippoRAG
                        Llama-3-70B       57.277       57.736      32.904        9.916      32.534
                        GPT-4o-mini       67.723       55.482      39.274       12.447      72.046
                        Llama-3-8B        55.360       50.429      27.785        8.017      52.954
                        Qwen-2.5-32B      49.531       52.113      35.406       12.553      63.924
      LGraphRAG
                        Llama-3-70B       58.060       55.390      34.256       10.232      66.561
                        GPT-4o-mini       65.415       50.216      36.890       11.287      69.304
                        Llama-3-8B        56.064       44.832      34.044       10.971      62.342
                        Qwen-2.5-32B      60.485       56.359      39.267       13.924      70.359
      RAPTOR
                        Llama-3-70B       63.028       61.042      37.286       12.236      68.671
                        GPT-4o-mini       60.603       51.521      29.770        8.017      58.861
                        Llama-3-8B        59.664       50.893      35.213      11.603       64.030
                        Qwen-2.5-32B      57.277       55.151      39.234      14.557       69.831
      VGraphRAG
                        Llama-3-70B       67.567       68.445      37.576      12.447       69.198
                        GPT-4o-mini       68.193       56.564      43.963      18.038       74.473
                                                                         VanillaRAG                          HippoRAG               RAPTOR               FastGraphRAG
                                                                         LGraphRAG                          LLightRAG              HLightRAG                 DALK
                                                                                                                                         30
                                                                                                                                                                            60
                                                                   50                                        60
                          55
                                                                                                                                         25
                                                                                                                                                                            50
                                                                   45                                        50
                          50                                                                                                             20
                                                                                                                                                                            40
                                                                   40                                        40
                                                                                                                                         15
                          45                                                                                                                                                30
                                                                   35                                        30
                                                                                                                                         10
                                  600       1200       2400               600        1200       2400               600    1200    2400          600     1200    2400                   600   1200    2400

                        (a) MultihopQA (Accuracy) (b) MultihopQA (Recall)                                     (c) PopAll (Accuracy)           (d) PopAll (Recall)           (e) HotpotAll (Accuracy)


                                                                          35                                                12
                   60                                                                                                                                                  60
                                                                                                                            10
                                                                          30
                   50                                                                                                        8                                         50
                                                                          25
                   40                                                                                                        6
                                                                                                                                                                       40
                                                                          20                                                 4
                   30
                            600            1200            2400                    600            1200            2400             600        1200       2400                    600         1200       2400

                            (f) HotpotAll (Recall)                                (g) ALCEAll (STRREC)                            (h) ALCEAll (STREM)                        (i) ALCEAll (STRHIT)
                                                                                              Figure 18: Effect of chunk size.

                                                                    Table 18: The size of each graph type across all datasets.

                                       Tree                                            PG                                            KG                              TKG                                       RKG
    Dataset                 # of vertices # of edges                       # of vertices # of edges                      # of vertices # of edges         # of vertices # of edges                  # of vertices # of edges
MultihopQA                               2,053              2,052                     1,658            564,446                35,953           37,173            12,737                  10,063              18,227    12,441
  Quality                                1,862              1,861                     1,518            717,468                28,882           30,580            10,884                   8,992              13,836     9,044
  PopQA                                 38,325             38,324                    32,157          3,085,232               260,202          336,676           179,680                 205,199             188,946   215,623
MusiqueQA                               33,216             33,215                    29,898          3,704,201               228,914          295,629           153,392                 183,703             149,125   188,149
 HotpotQA                               73,891             73,890                    66,559         13,886,807               511,705          725,521           291,873                 401,693             324,284   436,362
   ALCE                                 99,303             99,302                    89,376         22,109,289               610,925          918,499           306,821                 475,018             353,989   526,486
    Mix                                    719                718                     1,778          1,225,815                28,793           34,693             7,464                   2,819               7,701     3,336
MultihopSum                              2,053              2,052                      N/A                N/A                   N/A              N/A             12,737                  10,063              18,227    12,441
 Agriculture                             2,156              2,155                      N/A                N/A                   N/A              N/A             15,772                   7,333              17,793    12,600
     CS                                  2,244              2,243                      N/A                N/A                   N/A              N/A             10,175                   6,560              12,340     8,692
   Legal                                 5,380              5,379                      N/A                N/A                   N/A              N/A             15,034                  10,920              16,565    17,633


     HotpotQA                                                                                                                          Records” and “If You Ever Get Lonely”. Since HippoRAG fails
If You Ever Get Lonely was covered by what Lyric Street Records-affiliated band?
                                                                                                                                       to extract the latter, it retrieves chunks that are insufficient
Extracted Entities: [Lyric Street Records]                    Miss Entity: [If You Ever Get Lonely ]
     ☠ HippoRAG’s Output
                                                                                                                                       to provide a correct answer.
The answer is not provided in the text. The text only talks about Kevin Denney, his                                                (2) Retrieval of irrelevant chunks by Personalized PageRank.
music, and paleontology in Kentucky, but does not mention a specific Lyric Street                                                      In another example shown in Figure 19(b), HippoRAG cor-
Records-affiliated band that covered the song.
                                                                                                                                       rectly extracts the relevant entities [“Grown-ups”, “Allo
                              (a) Miss key entities
   HotpotQA                                                                                                                            ’Allo!”, “actor”] from the question. However, its chunk re-
Grown-Ups starred the actor who was best known for which role on "'Allo 'Allo!"?                                                       triever strategy—Personalized PageRank—tends to favor
Extracted Entities: [Grown-Ups, 'Allo 'Allo!, actor]                                                                                   chunks where these entities appear frequently, regardless
  📖 Retrieved chunks                                                                                                                   of whether the content is semantically relevant to the ques-
1. Grown-Ups is a 1980 British BBC television film devised and directed by Mike Leigh.
                                                                                                                                       tion. As a result, the retrieved chunks may not align with
2. It stars Lesley Manville, Philip Davis, Brenda Blethyn, Janine Duvitski, Lindsay Duncan and Sam Kelly.
                                                                                                                                       the actual intent of the question, leading to an incorrect
3.The following is a list of episodes for the British sitcom "'Allo 'Allo!" that aired from 1982 to 1992.
                                                                                                                                       final answer.
       ☠ HippoRAG’s Output
According to the text, Nicholas Frankau, who played the role of Flt. Lt. Carstairs in
                                                                                                                                 The key failure reason of Raptor:
"'Allo 'Allo!", is best known for that role.                                                                                         • Low-quality cluster summaries. As illustrated in Figure 20,
Answer: [Captain Hans Geering]                                                                                                         Raptor retrieves cluster summaries generated from groups
                                          (b) Irrelevant chunks                                                                        of similar chunks. However, chunks within the same cluster
                                                                                                                                       may mention various loosely related facts that are topically
                 Figure 19: The failure cases of HippoRAG.
     MultihopQA                                                                                                   related facts about scorers in 2023, which are too general to
What entity, discussed in articles from both The Verge and Fortune, was involved
in implementing a system to prevent liquidation due to software issues, took on                                   provide a precise answer. When summarizing such content,
losses to maintain another company's balance sheet, and claimed to have acted legally                             the LLM tends to produce generic or fragmented summaries
in its business practices as a customer, payment processor, and market maker?
                                                                                                                  that fail to capture the key information required to answer
Retrieved Entities: [the verge, Google, mastercard, …]                                                            the question.
      📖 Retrieved communities
                                                                                                             The key failure reasons of LGraphRAG:
                Google Community: Influence, Innovation, and Ethical Concerns
Ø Google's Influence in the Technology Industry
                                                                                                                • Irrelevant community reports retrieved by Entity operator.
                                                                                                                  Consider the example in Figure 21, where LGraphRAG first
Ø Google's AI Capabilities
                                                                                                                  extracts entities such as [“The Verge”, “Google”, “Master-
Ø Google's Partnerships and Collaborations
                                                                                                                  card”, · · · ] from the question. It then applies the Entity
Ø Google's Impact on the Technology Industry                                                                      operator to retrieve communities whose reports contain
Ø Google's Potential for Bias and Misuse                                                                          these entities. Among them, communities with frequent
      ☠ LGraphRAG’s Output                                                                                        mentions of “Google” are prioritized. However, these re-
 Output: [Google]
                                                                                                                  trieved communities turn out to be irrelevant to the actual
Answer: [Alameda Research]                                                                                        question, as the method relies solely on surface-level entity
                                                                                                                  frequency while ignoring semantic relevance.
             Figure 21: The failure case of LGraphRAG (I).                                                      • Irrelevant chunks retrieved by Occurrence operator. Con-
                                                                                                                  sider the example in Figure 22, where LGraphRAG extracts
    MultihopQA                                                                                                    relationships such as [(“OpenAI”, “pricing schema”), (“Eater”,
Which company, featured in articles from both Wired and Cnbc | World Business                                     “wine”), (‘greenmonday”, “newegg”)] from the question. It
News Leader, introduced an invite-only deal system during a summer event for its                                  then applies the Occurrence operator to retrieve chunks
members and is also considered to provide a life-changing opportunity for its sellers?
                                                                                                                  that contain the relationship (“OpenAI”, “pricing schema”)
Retrieved Relationships: [(OpenAI, pricing schema), (eater, wine), (green monday, newegg)]                        with high frequency. Based on these chunks, LGraphRAG
      📖 Retrieved chunks                                                                                          generates the incorrect answer “OpenAI”. The key reason is
                         The chunks contain the (OpenAI, pricing schema)                                          that the retrieved chunks, despite their frequent mentions
 Will that fact lead startups building modern AI tools to pursue more traditional SaaS                            of certain relationships, are not semantically relevant to the
 pricing? (The OpenAI pricing schema based on tokens and usage led us to this
 question.) The trajectory of usage-based pricing has organically aligned with the                                question. The method relies on co-occurrence frequency
 needs of large language models, given that there is significant variation in                                     rather than actual contextual relevance.
 prompt/output sizes and resource utilization per user. OpenAI itself racks upward of
 $700,000 per day on compute, so to achieve profitability, these operation costs …

      ☠ LGraphRAG’s Output
                                                                                                            A.2     Results on abstract QA tasks
 Output: [OpenAI]                                                                                           In this subsection, we present the addition results on abstract QA
Answer: [Amazon]                                                                                            tasks.
                                                                                                                  Exp.1. Token costs of graph and index building. The token
                                                                                                            costs of the graph and index building across all abstract QA datasets
            Figure 22: The failure case of LGraphRAG (II).                                                  are shown in Figures 23 and 24, respectively. The conclusions are
     MultihopQA                                                                                             highly similar to those Exp.2 in Section 7.2.
Which rugby team, featured in articles from 'The Independent - Sports' and 'The Roar
| Sports Writers Blog', faced home defeats to Ireland, South Africa, and Argentina,
                                                                                                                  Exp.2. Effect of chunk size. We report the performance of
aimed to utilize a numerical advantage by kicking for the corner, and has players                           various RAG methods on abstract QA tasks under different chunk
striving to conclude their careers on a high note, while also having lost to Argentina
both in Christchurch and previously in Sydney?                                                              sizes in Figures 25 to 27. Our key observations are as follows: (1) The
      📖 Retrieved summaries                                                                                 performance of GGraphRAG remains stable across different chunk
1. Top Scorers of 2023.                                                                                     sizes, likely due to its use of the Map-Reduce strategy for final an-
2. Australian Davis Cup Team Advances to Final.                                                             swer synthesis, which mitigates the influence of chunk granularity.
3. West Indies vs England T20 International Cricket Match.                                                  (2) In contrast, methods like FastGraphRAG and VanillaRAG show
4. CONCACAF Nations League Quarterfinal Second Leg.
5. France vs Italy Rugby World Cup Match.
                                                                                                            greater variance across chunk sizes, as their performance relies
 • France defeated Italy 40-0 in a Rugby World Cup match, securing their spot in the quarterfinals.         heavily on the granularity of individual chunks—smaller chunks
 • France‘s top spot in Pool A is secured, and they will face either Ireland, South Africa, or Scotland …   tend to provide more precise information, directly impacting re-
6. England Cricket Team Struggles.                                                                          trieval and generation quality. (3) Regardless of chunk size, RAPTOR
7. Australian Women's Cricket Team.                                                                         and GGraphRAG consistently achieve the best performance, reaffirm-
      ☠ Raptor’s Output                                                                                     ing our earlier conclusion that high-level structural information is
Overall, based on the articles, it is clear that France is the team that …                                  essential for abstract QA tasks.
Answer: [All Blacks]                                                                                           Additionally, we evaluate our newly proposed method CheapRAG
                                                                                                            across different chunk sizes. As shown in Figure 28, CheapRAG gen-
                   Figure 20: The failure case of Raptor.                                                   erally outperforms the five baselines. Notably, under the 600-token
                                                                                                            setting, CheapRAG surpasses GGraphRAG in more cases. We attribute
          similar but not logically unified. For example, the summary                                       this to the higher precision of smaller chunks, which enhances the
          “Top Scorers of 2023” in Figure 20 contains some loosely                                          effectiveness of semantic similarity-based retrieval in CheapRAG,
                                      107                          107                               107
        106                                                                                                                      107


        105                           106                          106                               106                         106
              Tree     TKG    RKG            Tree   TKG    RKG           Tree    TKG        RKG            Tree     TKG    RKG         Tree   KG      TKG
                    (a) Mix                  (b) MultihopSum              (c) Agriculture                         (d) CS                  (e) Legal

                                      Figure 23: Token cost of the graph building on abstract QA datasets.
                          Prompt token      Completion token                                      generally proving more effective. Additionally, the results
                                                                                                  support the effectiveness of the Map-Reduce mechanism in
  106
                                                                                                  filtering out irrelevant information during retrieval.
  105
  104
              Mix       MultihopSum Agriculture       CS         Legal
                                                                                     A.3          Evaluation metrics
                                     dataset                                         This section outlines the metrics used for evaluation.
                                                                                        • Metrics for specific QA Tasks. We use accuracy as the eval-
Figure 24: Token cost of index construction in abstract QA.                          uation metric, based on whether the gold answers appear in the
compared to the entity frequency-based retrieval strategy used in                    model’s generated outputs, rather than requiring an exact match,
GGraphRAG.                                                                           following the approach in [4, 60, 76]. This choice is motivated by
     Exp.3. Effect of LLM backbone. We evaluate all methods                          the uncontrollable nature of LLM outputs, which often makes it
that support abstract QA on the MultihopSum dataset, using differ-                   difficult to achieve exact matches with standard answers. Similarly,
ent LLM backbones. Results for Llama-3-8B are shown in Figure 26,                    we prefer recall over precision as it better reflects the accuracy of
while Figures 29 to 31 present results for the other models. We                      the generated responses.
observe that, across different backbones, the performance of each                       • Metrics for abstract QA Tasks. Building on existing work,
method on abstract QA tasks remains relatively stable—especially                     we use an LLM to generate abstract questions, as shown in Fig-
when compared to the fluctuations seen in specific QA tasks. We                      ure 34. We adopt 125 questions following the prior works, such
note that all methods still lag behind GGraphRAG, further highlight-                 as GraphRAG [16], LightRAG [25], and FastGraphRAG [20]. In their
ing that community-level information is particularly beneficial for                  setup, the number 125 comes from generating 𝑁 =5 user roles, each
abstract QA tasks. Moreover, we compare our newly proposed                           with 𝑁 associated tasks, and for each (user, task) pair, 𝑁 abstract
method, CheapRAG, with five strong baselines under different LLM                     questions—yielding 5 × 5 × 5 = 125 questions per dataset. We
backbones. As shown in Figure 32, CheapRAG exhibits remarkable                       follow this standard for consistency and comparability across stud-
performance improvements as the model capacity increases. No-                        ies. The reasons of selecting GPT-4o are twofold: (1) at the time
tably, under the GPT-4o-mini backbone, CheapRAG achieves near-                       when conducted our experiments, GPT-4o was one of the most
universal wins across all evaluated cases, clearly demonstrating its                 advanced LLM, demonstrating strong zero-shot capabilities and
strong generalization ability and effectiveness.                                     superior performance in long-context understanding compared to
     Exp.4. More analysis. We have further analyzed the per-                         other models, and (2) it provides the highest fluency, coherence, and
metric results across different methods, and summarize the key                       factual consistency, ensuring that the generated questions are both
insights as follows:                                                                 challenging and realistic. This effectively supports our exploration
                                                                                     of real-world data sensemaking scenarios.
      • Comprehensiveness: GGraphRAG consistently achieves the
                                                                                        Defining ground truth for abstract questions, especially those
        highest scores, highlighting the strength of community-
                                                                                     involving complex high-level semantics, presents significant chal-
        level retrieval in capturing global context. By grouping
                                                                                     lenges. To address this, we adopt an LLM-based multi-dimensional
        semantically related content, communities help reduce frag-
                                                                                     comparison method, inspired by [16, 25], which evaluates compre-
        mented evidence and support more holistic answers.
                                                                                     hensiveness, diversity, empowerment, and overall quality. We use a
      • Diversity: Both RAPTOR and GGraphRAG perform strongly by
                                                                                     robust LLM, specifically GPT-4o, to rank each baseline in compari-
        aggregating information across multiple clusters or commu-
                                                                                     son to our method. The evaluation prompt used is shown in Figure
        nities. This enables the generation of responses that span
                                                                                     35. These four metrics are defined [16, 20, 25] as follows:
        diverse subtopics while maintaining relevance.
      • Empowerment: GGraphRAG and LightRAG jointly lead on                                • Comprehensiveness. How much detail does the answer pro-
        this metric. Their retrieval strategies incorporate struc-                            vide to cover all aspects and details of the question?
        tured elements—entities, relations, and keywords—that pro-                         • Diversity. How varied and rich is the answer in providing
        vide concrete grounding for the model to generate action-                             different perspectives and insights on the question?
        able, role-relevant responses. This better supports practical                      • Empowerment. How well does the answer help the reader
        decision-making in activity-centered QA.                                              understand and make informed judgments about the topic?
      • Overall: GGraphRAG consistently ranks first, with RAPTOR                           • Overall. Select an overall winner based on these categories.
        typically second. This highlights the advantage of lever-
        aging high-level summarized information—such as com-
        munity reports and cluster-level chunks—with the former
                 VR      RA   GS      LR    FG          VR     RA     GS       LR    FG            VR    RA   GS       LR     FG          VR    RA     GS     LR     FG
       VR        50      27   32      78    56    VR    50     42 17 82 69                  VR     50    34    24      82     74    VR    50     27    30     78     67
       RA        73      50   61      88    90    RA    58     50 18 87 82                  RA     66    50    38      92     91    RA    73     50    54     90     92
       GS        68      39   50      81    66    GS    83     82 50 97 92                  GS     76    62    50      93     89    GS    70     46    50     86     71
       LR        27      12   19      50    29    LR    18     13 3 50 31                   LR     18    8     7       50     27    LR    22     10    14     50     29
       FG        44      10   34      71    50    FG    31     18 8 69 50                   FG     26    9     11      73     50    FG    33      8    19     71     50
                 (a) Comprehensiveness                       (b) Diversity                          (c) Empowerment                             (d) Overall
                                     Figure 25: The abstract QA results on the MultihopSum dataset (chunk size = 600).
                 VR      RA   GS      LR    FG          VR     RA     GS       LR    FG            VR    RA   GS       LR     FG          VR    RA     GS     LR     FG
       VR        50      50 2 46 95               VR    50     64     58       64    93     VR     50    52    36      39     95    VR    50     52    44     46     95
       RA        50      50 47 48 94              RA    36     50     42       49    85     RA     48    50    45      45     93    RA    48     50    45     47     94
       GS        78      53 50 79 96              GS    42     55     50       52    92     GS     64    54    50      41     97    GS    56     55    50     52     97
       LR        54      52 21 50 92              LR    36     51     48       50    88     LR     61    55    59      50     95    LR    54     53    48     50     93
       FG         5      6 4 8 50                 FG    7      15      8       12    50     FG     5     7     3       5      50    FG    5       6    3       7     50
                 (a) Comprehensiveness                       (b) Diversity                          (c) Empowerment                             (d) Overall
                                   Figure 26: The abstract QA results on the MultihopSum dataset (chunk size = 1200).
                 VR      RA   GS      LR    FG          VR     RA     GS       LR    FG            VR    RA   GS       LR     FG          VR    RA     GS     LR     FG
       VR        50      22   44      60    67    VR    50     32     17       67    69     VR     50    26    28      66     75    VR    50     23    37     62     68
       RA        78      50   73      83    88    RA    68     50     28       82    82     RA     74    50    45      83     91    RA    77     50    66     83     90
       GS        56      27   50      61    63    GS    83     72     50       90    90     GS     72    55    50      86     89    GS    63     34    50     70     72
       LR        40      17   39      50    53    LR    33     18     10       50    53     LR     34    17    14      50     57    LR    38     17    30     50     54
       FG        33      12   37      47    50    FG    31     18     10       47    50     FG     25    9     11      43     50    FG    32     10    28     46     50
                 (a) Comprehensiveness                       (b) Diversity                          (c) Empowerment                             (d) Overall


                                   Figure 27: The abstract QA results on the MultihopSum dataset (chunk size = 2400).

                                                    VanillaRAG        RAPTOR          GGraphRAG    LightRAG          FastGraphRAG

       100                                        100                                       100                                     100

   Metric
                                                  80                                         80
            80                                    60                                                                                80
                                                                                             60
                                                  40
            60     600        1200         2400          600         1200           2400
                                                                                             40    600        1200          2400
                                                                                                                                    60    600         1200         2400
                 (a) Comprehensiveness                         (b) Diversity                        (c) Empowerment                             (d) Overall
             Figure 28: Comparison of CheapRAG and other methods under different chunk sizes on the MultihopSum dataset.
To better illustrate these dimensions, Figure 36 presents examples                           worse than GGraphRAG on this metric. Based on the overall com-
of both good and bad answers with respect to comprehensiveness,                              parison in the figure, the relative ranking of the five methods is: 1.
diversity, and empowerment.                                                                  HLightRAG (LR), 2. GGraphRAG (GS), 3. VanillaRAG (VR), 4. RAPTOR
    Head-to-head comparison. To evaluate abstract QA tasks by                                (RA), 5. FastGraphRAG (FG).
head-to-head comparison using an LLM evaluator, selecting four
target metrics capturing qualities that are desirable for abstract                           A.4        Implementation details
questions. The answer to an abstract question is not a collection of                         In this subsection, we present more details about our system imple-
details from specific texts, but rather a high-level understanding of                        mentation. Specifically, we use HNSW [59] from Llama-index [58]
the dataset’s contents relevant to the query. A good response to an                          (a well-known open-source project) as the default vector database
abstract question should perform well across the following four met-                         for efficient vector search. In addition, for each method, we optimize
rics, including “Comprehensiveness”, “Diversity”, “Empowerment”,                             efficiency by batching or parallelizing operations such as encoding
and “Overall”.                                                                               nodes or chunks, and computing personalized page rank, among
    Head-to-head win results illustrate the relative performance                             others, during the retrieval stage.
among different methods. Each value indicates the percentage of                                 Why Llama-3-8B? Beyond the widespread use of Llama-3-8B
test cases where the row method outperforms the column method -                              in existing works, our choice is further motivated by the following
higher values indicate better performance. For example, Figure 37                            considerations:
demonstrates an example head-to-head result under the “com-                                       (1) Strong Capability: Llama-3-8B exhibits solid language un-
prehensive” dimension on the Mix dataset. The value 30 in the                                          derstanding and reasoning abilities [15], which are crucial
first row and third column indicates that VanillaRAG outperforms                                       for RAG workflows. Its effectiveness in integrating retrieved
GGraphRAG in 30% of cases, suggesting that VanillaRAG performs
       VR     RA     GS   LR     FG             VR     RA       GS   LR    FG         VR    RA   GS   LR    FG         VR    RA     GS     LR   FG
 VR    50     17 9 14 62                  VR    50     22 9 22 73               VR    50    26   12   26    74    VR    50    19    10     18   68
 RA    83     50 24 55 86                 RA    78     50 26 60 86              RA    74    50   24   63    90    RA    81    50    24     61   88
 GS    91     76 50 77 93                 GS    91     74 50 83 95              GS    88    76   50   84    94    GS    90    76    50     80   93
 LR    86     45 23 50 91                 LR    78     40 17 50 90              LR    74    37   16   50    91    LR    82    39    20     50   91
 FG    38     14 7 9 50                   FG    27     14 5 10 50               FG    26    10   6    9     50    FG    32    12    7       9   50
       (a) Comprehensiveness                         (b) Diversity                     (c) Empowerment                       (d) Overall
               Figure 29: The abstract QA results on the MultihopSum dataset (LLM backbone = Qwen-2.5-32B).
       VR     RA     GS   LR     FG             VR     RA       GS   LR    FG         VR    RA   GS   LR    FG         VR    RA     GS     LR   FG
 VR    50     10     18   16     70       VR    50     15 1 19 67               VR    50    13 4 29 81            VR    50    12 6 18 78
 RA    90     50     49   68     96       RA    85     50 5 68 91               RA    87    50 20 74 97           RA    88    50 30 76 97
 GS    82     51     50   63     90       GS    99     95 50 99 99              GS    96    80 50 91 99           GS    94    70 50 83 99
 LR    84     32     37   50     94       LR    81     32 1 50 88               LR    71    26 9 50 93            LR    82    24 17 50 95
 FG    30     4      10   6      50       FG    33     9 1 12 50                FG    19    3 1 7 50              FG    22     3 1 5 50
       (a) Comprehensiveness                         (b) Diversity                     (c) Empowerment                       (d) Overall
                Figure 30: The abstract QA results on the MultihopSum dataset (LLM backbone = Llama-3-70B).
       VR     RA     GS   LR     FG             VR     RA       GS   LR    FG         VR    RA   GS   LR    FG         VR    RA     GS     LR   FG
 VR    50     66 4 12 44                  VR    50     61 6 15 54               VR    50    79 8 31 74            VR    50    72 4 13 60
 RA    34     50 5 9 31                   RA    39     50 6 14 39               RA    21    50 4 14 40            RA    28    50 4 10 37
 GS    96     95 50 81 94                 GS    94     94 50 85 95              GS    92    96 50 92 95           GS    96    96 50 90 95
 LR    88     91 19 50 82                 LR    85     86 15 50 87              LR    69    86 8 50 86            LR    87    90 10 50 87
 FG    56     69 6 18 50                  FG    46     61 5 13 50               FG    26    60 5 14 50            FG    40    63 5 13 50
       (a) Comprehensiveness                         (b) Diversity                     (c) Empowerment                       (d) Overall
                Figure 31: The abstract QA results on the MultihopSum dataset (LLM backbone = GPT-4o-mini).
     Com. Div. Emp. Overall                    Com. Div. Emp. Overall                 Com. Div. Emp. Overall            Com. Div. Emp. Overall
VR    74    47     64      68             VR    99    99     99      99         VR     98    97     91      96    VR     99    99     99     99
RA    68    48     64      67             RA    87    96     91      93         RA     93    77     61      73    RA     99    99     99     99
GS    72    43     65      68             GS    90    81     60      82         GS     95    40     76      88    GS     64    90     72     80
LR    66    45     56      64             LR    99    99     97      99         LR     98    94     76      88    LR     93    99     96     98
FG 100      86     98      99             FG    99    99     99      99         FG     99    99     98      99    FG     99    99     99     99
 (a) LLM backbone = Llama-3-8B            (b) LLM backbone = Qwen-2.5-32B        (c) LLM backbone = Llama-3-70B    (d) LLM backbone = GPT-4o-mini
                          Figure 32: Comparison of our newly designed method on MultihopSum dataset.
 1. Method Implementation                  2. Benchmark Collection                 Workflow of our evaluation. We present the first open-source
                                                                                testbed for graph-based RAG methods, which (1) collects and reim-
                                                                                plements 12 representative methods within a unified framework (as
          Reimplementation Systems        Dataset    Question    Metric
                                                                                depicted in Section 3). (2) supports a fine-grained comparison over
Methods
                                                                                the building blocks of the retrieval stage with up to 100+ variants,
                                                                                and (3) provides a comprehensive evaluation over 11 datasets with
                          3. Evaluation
                                                                                various metrics in different scenarios, we summarize the workflow
Accuracy Applicability                                          Insights        of our empirical study in Figure 33.
                               Graph Operator Parameter
                               Type Combination Analysis                        A.5        Criteria of selection dataset
Token cost   Efficiency
                                                            New SOTA            Our work aims to systematically analyze various graph-based RAG
      Figure 33: Workflow of our empirical study.                               methods and provide in-depth insights. To this end, we select
                                                                                datasets based on the following criteria:
    content with internal knowledge enables accurate and con-
    textually relevant response generation.                                         (1) Widely used in the existing works: All selected datasets are
(2) Practical Efficiency: The 8B variant offers a favorable trade-                      extensively used in the RAG and LLM research communities.
    off between performance and resource efficiency. It sup-                            For example, the HotpotQA dataset has been cited more
    ports FP16 inference within 20 GB of GPU memory, allow-                             than 2,800 times.
    ing deployment on widely available hardware (e.g., a single                     (2) Diverse corpus domains: Our selected datasets cover a broad
    24 GB GPU).                                                                         range of corpus domains. For instance, MultihopRAG con-
(3) Open source LLM: As an open-source LLM, it can be de-                               sists of long English news articles; HotpotQA includes short
    ployed locally, saving the costs of paying for API calls re-                        passages from Wikipedia; and Quality comprises a diverse
    quired by proprietary models such as GPT-4o.                                        mixture of sources such as fiction from Project Gutenberg
                                                                                        and articles from Slate magazine, with each document con-
                                                                                        taining at least 2,000 tokens. For abstract questions, we
        include datasets spanning various domains such as agricul-        O6. An interesting future research direction is to explore more
        ture, computer science, and legal texts.                        graph-based RAG applications. For example, applying graph-based
    (3) Diverse in task types: Question answering (QA) tasks are        RAG to scientific literature retrieval can help researchers efficiently
        typically categorized into abstract and specific questions      extract relevant studies and discover hidden relationships between
        [25], in which the specific questions can be further divided    concepts. Another potential application is legal document analy-
        by complexity into simple and complex types [4, 75]. Specif-    sis, where graph structures can capture case precedents and legal
        ically, simple questions typically require only one or two      interpretations to assist in legal reasoning.
        text chunks for an answer, without the need for multi-hop         O7. The users may request multiple questions simultaneously,
        reasoning. In contrast, complex questions necessitate rea-      but existing graph-based RAG methods process them sequentially.
        soning across multiple chunks, understanding implicit rela-     Hence, a promising future direction is to explore efficient scheduling
        tions, and synthesizing information.                            strategies that optimize multi-query handling. This could involve
                                                                        batching similar questions or parallelizing retrieval.
B MORE DISCUSSIONS.                                                       O8. Different types of questions require different levels of infor-
B.1 New operators                                                       mation, yet all existing graph-based RAG methods rely on fixed,
                                                                        predefined rules. How to design an adaptive mechanism that can
Here, we introduce the operators that are not used in existing          address these varying needs remains an open question.
graph-based RAG methods but are employed in our newly designed            O9. Existing methods do not fully leverage the graph structure;
state-of-the-art methods.                                               they typically rely on simple graph patterns (e.g., nodes, edges, or
    Chunk type. We include a new operator VDB of chunk type,            𝑘-hop paths). Although GraphRAG adopts a hierarchical community
which is used in our VGraphRAG method. This operator is the same        structure (detecting by the Leiden algorithm), this approach does
as the chunk retrieval strategy of VanillaRAG.                          not consider node attributes, potentially compromising the quality
    Community type. We also include a new operator VDB of com-          of the communities. That is, determining which graph structures
munity type, retrieving the top-𝑘 communities by vector searching,      are superior remains an open question.
where the embedding of each community is generated by encoding            O10. The well-known graph database systems, such as Neo4j [64]
its community report.                                                   and Nebula [63], support transferring the corpus into a knowledge
                                                                        graph via LLM. However, enabling these popular systems to sup-
B.2     More Lessons and Opportunities                                  port the diverse operators required by various graph-based RAG
In this subsection, we show the more lessons and opportunities          methods presents an exciting opportunity.
learned from our study.
Lessons                                                                 B.3    Benefit of our framework
   L6. For large datasets, both versions of the GraphRAG methods
                                                                        Our framework offers exceptional flexibility by enabling the combi-
incur unacceptable token costs, as they contain a large number
                                                                        nation of different methods at various stages. This modular design
of communities, leading to high costs for generating community
                                                                        allows different algorithms to be seamlessly integrated, ensuring
reports.
                                                                        that each stage—such as graph building, and retrieval&generation—can
   L7. Regardless of whether the questions are specific or abstract,
                                                                        be independently optimized and recombined. For example, methods
they all rely on an external corpus (i.e., documents). For such ques-
                                                                        like HippoRAG, which typically rely on KG, can easily be adapted
tions, merely using graph-structure information (nodes, edges, or
                                                                        to use RKG instead, based on specific domain needs.
subgraphs) is insufficient to achieve good performance.
                                                                           In addition, our operator design allows for simple modifica-
   L8. Methods designed for knowledge reasoning tasks, such as
                                                                        tions—often just a few lines of code—to create entirely new graph-
DALK, ToG, and G-retriever, do not perform well on document-
                                                                        based RAG methods. By adjusting the retrieval stage or swapping
based QA tasks. This is because these methods are better suited
                                                                        components, researchers can quickly test and implement new strate-
for extracting reasoning rules or paths from well-constructed KGs.
                                                                        gies, significantly accelerating the development cycle of graph-
However, when KGs are built from raw text corpora, they may not
                                                                        based RAG methods.
accurately capture the correct reasoning rules, leading to subopti-
                                                                           The modular nature of our framework is further reinforced by the
mal performance in document-based QA tasks.
                                                                        use of retrieval elements (such as node, relationship, or subgraph)
   L9. The effectiveness of RAG methods is highly impacted by the
                                                                        coupled with retrieval operators. This combination enables us to
relevance of the retrieved elements to the given question. That is,
                                                                        easily design new operators tailored to specific tasks. For example,
if the retrieved information is irrelevant or noisy, it may degrade
                                                                        by modifying the strategy for retrieving given elements, we can
the LLM’s performance. When designing new graph-based RAG
                                                                        create customized operators that suit different application scenarios.
methods, it is crucial to evaluate whether the retrieval strategy
                                                                           By systematically evaluating the effectiveness of various retrieval
effectively retrieves relevant information for the given question.
                                                                        components under our unified framework, we can identify the
Opportunities
                                                                        most efficient combinations of graph construction, indexing, and
   O5. In real applications, external knowledge sources are not
                                                                        retrieval strategies. This approach enables us to optimize retrieval
limited to text corpora; they may also include PDFs, HTML pages,
                                                                        performance across a range of use cases, allowing for both the
tables, and other structured or semi-structured data. A promising
                                                                        enhancement of existing methods and the creation of novel, state-
future research direction is to explore graph-based RAG methods
                                                                        of-the-art techniques.
for heterogeneous knowledge sources.
      Table 19: Comparison of different types of index.                      (1) Input length limit of LLMs. Every LLM has its own input
                                                                                 length limitation. For example, ChatGPT-3.5 supports up
                            Index     Token      Construction                    to 4,096 tokens, while Llama-3-8B allows up to 8,192 to-
       Index
                             Size   Consuming       Time                         kens. A token is a basic unit of text (roughly a word or
       Node Index            ★★       N/A            ★                           subword). However, real-world corpora often contain tens
       Relationship Index   ★★★       N/A           ★★
       Community Index       ★       ★★★★          ★★★★                          of thousands to millions of tokens—e.g., the ALCE dataset
                                                                                 exceeds 13 million tokens—far beyond the processing capa-
   Finally, our framework contributes to the broader research com-               bility of any existing LLM. Therefore, it is essential to split
munity by providing a standardized methodology to assess graph-                  the corpus into smaller chunks.
based RAG approaches. The introduction of a unified evaluation               (2) Relevance filtering and noise reduction. Even if the full corpus
testbed ensures reproducibility, promotes fair a benchmark, and                  could fit into the LLM, chunking is still necessary because
facilitates future innovations in RAG-based LLM applications.                    most queries only relate to a small part of the content. That
                                                                                 is, given a query 𝑄, inputting the entire corpus into the LLM
B.4    Limitations                                                               introduces unnecessary noise. To alleviate this, RAG sys-
In our empirical study, we put considerable effort into evaluating the           tems retrieve only the top-𝑘 relevant chunks, which helps
performance of existing graph-based RAG methods from various                     filter out irrelevant content and improves both accuracy
angles. However, our study still has some limitations, primarily due             and efficiency.
to resource constraints. (1) Token Length Limitation: The primary            (3) Graph construction in graph-based RAG. Chunking is equally
experiments are conducted using Llama-3-8B with a token window                   essential and plays a critical role in all graph-based RAG
size of 8k. This limitation on token length restricted the model’s               methods. Below, we outline how different types of graphs
ability to process longer input sequences, which could potentially               rely on chunking:
impact the overall performance of the methods, particularly in tasks                • Knowledge graph (KG), Textual Knowledge graph (TKG),
that require extensive context. Larger models with larger token                        and Rich Knowledge graph (RKG): These graphs use
windows could better capture long-range dependencies and deliver                       LLMs to extract entities and relationships from the in-
more robust results. This constraint is a significant factor that may                  put corpus. Due to the token limitation of the LLM, the
affect the generalizability of our findings. (2) Limited Knowledge                     corpus must first be split into chunks. The LLM is then
Datasets: Our study did not include domain-specific knowledge                          applied independently to each chunk, and the result-
datasets, which are crucial for certain applications. Incorporating                    ing outputs are aggregated to construct the complete
such datasets could provide more nuanced insights and allow for                        graph. This follows a divide-and-conquer paradigm.
a better evaluation of how these methods perform in specialized                     • Passage graph (PG): In the passage graph, each chunk
settings. (3) Resource Constraints: Due to resource limitations, the                   is treated as a node, and an edge is added between
largest model we utilized is Llama-3-70B, and the entire paper con-                    two nodes if their corresponding chunks share at least
sumes nearly 10 billion tokens. Running larger models, such as                         a certain number of common entities. The graph is
GPT-4o (175B parameters or beyond), would incur significantly                          constructed by comparing entity overlap across all
higher costs, potentially reaching several hundred thousand dollars                    pairs of chunks.
depending on usage. While we admit that introducing more power-            In summary, chunking is not only necessary due to token limits
ful models could further enhance performance, the 70B model is           but also integral to the design of RAG systems.
already a strong choice, balancing performance and resource feasi-
bility. That is to say, exploring the potential of even larger models       Indeed, it is difficult to define a single “best” graph, as each type
in future work could offer valuable insights and further refine the      of graph has its own advantages and disadvantages. To help clarify
findings. (4) Prompt Sensitivity: The performance of each method is      this, we summarize the key characteristics of each graph type in
highly affected by its prompt design. Due to resource limitations,       Table 2. For example, although tree can be constructed with minimal
we did not conduct prompt ablation studies and instead used the          cost, it carries limited information. Methods such as RAPOTR, which
available prompts from the respective papers. Actually, a fairer         are based on tree, demonstrate competitive performance under
comparison would mitigate this impact by using prompt tuning             lightweight settings. However, they may fall short in complex QA
tools, such as DSPy [39], to customize the prompts and optimize          and abstract QA tasks due to limited semantic coverage. In contrast,
the performance of each method.                                          methods such as VGraphRAG and GGraphRAG, which are built upon
   These limitations highlight areas for future exploration, and         TKG, benefit from richer entity and relationship representations.
overcoming these constraints would enable a more thorough and            This enhanced expressiveness enables more accurate reasoning in
reliable evaluation of graph-based RAG methods, strengthening the        information-intensive tasks. However, these advantages come at the
findings and advancing the research.                                     cost of increased token consumption and longer construction time.
                                                                         Additionally, while PG avoids token usage during construction, it
B.5    Necessity of chunk splitting in RAG systems                       incurs significant time overhead due to exhaustive pairwise chunk
Splitting the input corpus into smaller chunks is a necessary step       comparisons.
for all RAG methods, including both non-graph and graph-based               Similar to the comparison of graphs, it is also challenging to
variants. The reasons can be summarized in three aspects below:          identify a universally “best” index. Instead, we summarize the char-
                                                                         acteristics of different indices in Table 19. We can see that the
          Prompt for generating abstract questions

        Prompt:
        Given the following description of a dataset:
        {description}
        Please identify 5 potential users who would engage with this dataset. For each user, list 5 tasks they would perform with
        this dataset. Then, for each (user, task) combination, generate 5 questions that require a high-level understanding of the
        entire dataset.
        Output the results in the following structure:
        - User 1: [user description]
                - Task 1: [task description]
                       - Question 1:
                       - Question 2:
                       - Question 3:
                       - Question 4:
                       - Question 5:
                - Task 2: [task description]
                  ...
                - Task 5: [task description]
        - User 2: [user description]
          ...
        - User 5: [user description]
          ...
        Note that there are 5 users and 5 tasks for each user, resulting in 25 tasks in total. Each task should have 5 questions,
        resulting in 125 questions in total. The Output should present the whole tasks and questions for each user.
        Output:



                                       Figure 34: The prompt for generating abstract questions.


relationship index tends to have a larger size, whereas the commu-       to support graph-based RAG methods, further reinforcing the grow-
nity index is more compact but incurs the highest construction cost      ing intersection between AI and graph data management. In the
in terms of tokens and time. Indeed, in our experiments, we report       academia area, interest in RAG is also rising within the data man-
the token costs associated with constructing the community index         agement field, as demonstrated by recent work such as Chameleon
for each dataset. Notably, for some datasets, such as HotpotQA and       [37] (VLDB 2025) and Cache-Craft [2] (SIGMOD 2025).
ALCE, this cost is comparable to that of building the graph itself,         The core retrieval stage in graph-based RAG systems can be nat-
exceeding 108 tokens. Despite their differences, all indices share a     urally framed as a query optimization process over graph databases,
common goal of facilitating fast and effective retrieval within graph-   where the goal is to identify the most relevant subgraphs, paths,
based RAG systems. The selection of a specific index should align        nodes, or relationships from a large graph 𝐺 given a natural lan-
with the retrieval strategy and the demands of the downstream QA         guage query 𝑄. This introduces new challenges for graph query
task. For instance, to answer abstract questions that rely on some       processing and indexing, as many modern graph databases lack
high-level summaries, it is better to use the community-based in-        native support for the complex retrieval operators required by
dexes (e.g., the index of GraphRAG) to retrieve relevant information     graph-based RAG workflows. For instance, while retrieving 𝑘-hop
since they often provide the summary reports for the communities.        neighbors is commonly supported, operators such as efficiently
                                                                         identifying communities containing specific entities, computing
B.6    Relevance to the data management                                  Steiner trees, or finding 𝑘-hop semantically relevant paths to the
       community                                                         query 𝑄 remain largely unsupported. Moreover, retrieval operators
We agree that graph-based RAG is very relevant to the information        that rely on LLM-based reasoning or semantic similarity are fun-
retrieval and NLP communities, but we also believe that it is highly     damentally beyond the capabilities of existing graph data systems.
relevant to the graph data management community, since it has            Our work highlights these limitations and identifies opportuni-
received growing interest from both industry and academia. In the        ties for extending graph databases to such operators over large
industrial area, Ant-Group recently proposed Chat2Graph [6], a           graph data—an emerging direction highly relevant to the graph
graph-native agent system that incorporates graph-based RAG as a         data management community.
core component. Similarly, modern graph database systems such as            Lastly, our work has garnered significant attention from both aca-
Neo4j [65], NebulaGraph [63], and PostgreSQL [71] are beginning          demic and industrial areas. Our open-source project has attracted
           Prompt for LLM-based multi-dimensional comparison

          Prompt:
          You will evaluate two answers to the same question based on three criteria: Comprehensiveness, Diversity, Empower-
          ment, and Directness.
               • Comprehensiveness: How much detail does the answer provide to cover all aspects and details of the question?
               • Diversity: How varied and rich is the answer in providing different perspectives and insights on the question?
               • Empowerment: How well does the answer help the reader understand and make informed judgments about the
                  topic?
               • Directness: How specifically and clearly does the answer address the question?
          For each criterion, choose the better answer (either Answer 1 or Answer 2) and explain why. Then, select an overall winner
          based on these four categories.
          Here is the question:
               Question: {query}
          Here are the two answers:
               Answer 1: {answer1}
               Answer 2: {answer2}
          Evaluate both answers using the four criteria listed above and provide detailed explanations for each criterion. Output
          your evaluation in the following JSON format:
          {
               "Comprehensiveness": {
                    "Winner": "[Answer 1 or Answer 2]",
                    "Explanation": "[Provide one sentence explanation here]"
               },
               "Diversity": {
                    "Winner": "[Answer 1 or Answer 2]",
                    "Explanation": "[Provide one sentence explanation here]"
               },
               "Empowerment": {
                    "Winner": "[Answer 1 or Answer 2]",
                    "Explanation": "[Provide one sentence explanation here]"
               },
               "Overall Winner": {
                    "Winner": "[Answer 1 or Answer 2]",
                    "Explanation": "[Briefly summarize why this answer is the overall winner]"
               }
          }
          Output:



                                         Figure 35: The prompt for the evaluation of abstract QA.


significant attention (e.g., 1.4k+ GitHub stars 1 ) and has been suc-     six chunks. We then illustrate how to construct different types of
cessfully adopted by Huawei Cloud for domain-specific QA, thanks          graphs based on this corpus:
to its modular architecture and ability to handle complex retrieval             • Tree: We first apply the Gaussian Mixture clustering algo-
workflows efficiently. In summary, as noted in the meta-review,                   rithm to group the six chunks into two clusters: (chunk 1,
we believe that with the increasing importance of graphs and the                  chunk 2, chunk 3) and (chunk 4, chunk 5, chunk 6). Each
growing adoption of AI techniques such as RAG, it is both timely                  cluster forms a parent node in the second layer, where an
and relevant to the graph data management community.                              LLM is used to summarize the content of all associated
1 https://github.com/JayLZhou/GraphRAG                                            chunks. These two parent nodes are then clustered into a
                                                                                  single root node (third layer), whose content is also summa-
B.7     More examples                                                             rized via LLM. The resulting structure is a three-layer tree
• An example of building graph. As shown in Figure 38, we                         with 6 leaf nodes (original chunks), 2 intermediate cluster
consider a corpus from the IT domain, which is segmented into                     nodes, and 1 root node.
   An example abstract question

   Question: How do the syntactic and semantic differences between functional and object-oriented paradigms affect program design?

   Responses of different methods

   Comprehensiveness:
      Why it matters: A comprehensive answer should mention key differences and explain their design implications.
      Comprehensive Answer: Functional programming emphasizes pure functions, immutability, and recursion, reducing side effects
   and improving testability. Object-oriented programming (OOP) uses classes, encapsulation, and mutable state, supporting modularity
   and reuse. These paradigms shape program design in syntax (e.g., method chaining vs. composition) and semantics (e.g., stateful vs.
   stateless logic). For example, FP promotes declarative flows and better concurrency, while OOP mirrors real-world models. Understanding
   both helps in choosing suitable architecture patterns.
      Incomprehensive Answer: Functional programming focuses on using functions, and object-oriented programming uses objects
   and classes. These differences change how you write code, but both are just different ways to program. Most people use OOP because
   it’s more common. Functional programming is used sometimes, but not always necessary. It depends on what you’re doing, but
   overall, they just represent two styles.

         Explanation: The second response omits key distinctions like mutability and side effects, and lacks detail on how such
       differences influence program structure or architecture.


   Diversity:
     Why it matters: A diverse answer should present multiple angles, use cases, and comparisons.
     Diverse Answer: Functional and object-oriented paradigms differ across many dimensions. Syntactically, FP uses higher-order
   functions and expressions, while OOP relies on method calls and class hierarchies. Semantically, FP enforces immutability and stateless
   computation, whereas OOP supports encapsulated state and side effects. These lead to varied design strategies: FP suits parallel
   computation, mathematical modeling, and data transformation; OOP works well for user interfaces, simulations, and domain modeling.
   Hybrid designs are also common in modern software.
     Low Diversity Answer: Functional programming is good for parallelism because it doesn’t use shared state. Object-oriented
   programming helps organize code using classes. In general, most developers stick to OOP because it’s easier and more practical.
   Functional programming is more theoretical. While they work differently, the main thing to know is that functional is more mathematical,
   and object-oriented is more practical for apps.

         Explanation: The second answer focuses on only one or two differences and lacks variety in perspectives, missing concrete use
       cases and deeper design implications.


   Empowerment
     Why it matters: An empowering answer helps readers apply the concepts to make better design decisions.
     Empowerment Answer: Understanding the core trade-offs between functional and object-oriented paradigms equips developers
   to design more robust systems. For instance, choosing functional principles like immutability can minimize bugs in concurrent
   applications. OOP’s modeling of real-world entities simplifies maintenance in large systems. Awareness of these options enables
   informed architectural decisions, such as using a functional core within an object-oriented shell. This empowers developers to select the
   right paradigm or blend based on project needs.
     Low Empowerment Answer: Object-oriented programming is the standard approach, so you should usually stick to that.
   Functional programming is more academic and harder to understand. Unless you’re working on something very technical, like
   machine learning or math-heavy software, it’s not really useful. Most beginners don’t need to worry about it. Just learn OOP and
   you’ll be fine for most jobs or projects.

         Explanation: The second answer discourages understanding by dismissing functional programming as impractical, instead of
       helping the reader see when and why each paradigm is appropriate.


Figure 36: Representative good and bad answers across three evaluation dimensions. Cyan italics highlight informative content
in good answers; gray italics indicate vague or unhelpful points in bad answers.
      VanillaRAG outperforms GGraphRAG on 30% of cases                     • FromRel: For each relationship in the graph, we maintain
                                                                             a mapping to the set of chunks from which it is extracted.
         VanillaRAG
                                                                             This allows us to efficiently retrieve relevant chunks given
              RAPTOR                                                         a set of relationships by computing the union of all chunks
          GGraphRAG                                                          associated with these relationships.
          HLightRAG                                                        • Occurrence: For every relationship, we identify its two
                                                                             associated entities. For each entity, we maintain a mapping
       FastGraphRAG
                                                                             to the set of chunks from which it is extracted, since an
                                                                             entity can appear in multiple chunks. If a chunk contains
                                                                             both entities of a given relationship, its score (initially set to
  Figure 37: An example head-to-head comparison result.                      0) is incremented by 1. After processing all relationships, we
     • Passage Graph: We construct a passage graph where each                obtain a score for each chunk, and select the top-𝑘 chunks
       chunk is treated as a node, and an edge is added between              based on these scores.
       two nodes if their corresponding chunks share at least 𝜏         Besides, there are two operators under the Community type:
       common entities. For example, an edge is added between        ❶ Entity, and ❷ Layer:
       chunk 4 and chunk 6 since they both contain the same                • Entity: This operator retrieves communities that contain
       entities, e.g., “ChatGPT” and “OpenAI”.                               the specified entities. Each community maintains a list of
     • Knowledge Graph: We use an LLM to extract entity–relation             associated entities. Retrieved communities are then ranked
       triples from each chunk. Each entity includes a name, while           based on their relevance scores (generated by the LLM),
       each relationship is represented by a name and an associ-             and the top-𝑘 communities are returned.
       ated weight indicating how frequently it appears within             • Layer: In GGraphRAG, communities are detected using the
       the given chunk. For example, from chunk 1, we extract the            Leiden algorithm, resulting in a hierarchical structure where
       entity “Elon Musk” and its relationship “Founder of”.                 higher layers represent more abstract and coarse-grained
     • Textural & Rich Knowledge Graph: The two types of graphs              information. The Layer operator retrieves all communi-
       are constructed in a similar way: for each chunk, we use              ties at or below a specified layer, allowing access to more
       an LLM to extract entities and their relationships. Each              fine-grained community information.
       entity is represented with three attributes—name, type, and      • An example of Map-Reduce strategy. In the Map-Reduce
       description—while each relationship includes a name, de-      phase of GGraphRAG, each retrieved community is individually used
       scription, and weight. The key difference lies in that the    to answer the question. Specifically, for each community, the LLM
       Rich Knowledge Graph further annotates each relationship      is prompted to generate a partial answer along with a confidence
       with a set of keywords, providing more semantic cues for      score (ranging from 0 to 100), reflecting how well the community
       retrieval.                                                    summary addresses the query. After processing all communities, we
   • Details of operators. Specifically, we abstract three opera-    obtain a set of partial answers, each represented as a pair: (answer,
tors under the Chunk type: ❶ Aggregator, ❷ FromRel, and ❸            score). These partial answers are then ranked in descending order
Occurrence.                                                          by score and sequentially appended to the prompt for final answer
     • Aggregator: This operator relies on two matrices: a score     generation. We also provide an example to illustrate this.
       vector R ∈ R1×𝑚 and an interaction matrix M ∈ R𝑚×𝑐 ,             Example 1. Figure 39 illustrates how the partial answers are gen-
       where 𝑚 is the number of relationships and 𝑐 is the number    erated and used in GGraphRAG. Consider an abstract question: “What
       of chunks. Specifically, the 𝑖-th entry in R represents the   are the socio-economic impacts of artificial intelligence on the global
       score of the 𝑖-th relationship, while M𝑖,𝑗 = 1 if the 𝑖-th    labor market?” In this example, three communities are retrieved, and
       relationship is extracted from the 𝑗-th chunk, and 0 oth-     GGraphRAG generates partial answers from each one. For instance,
       erwise. Afterwards, the aggregated score of each chunk is     using the first community, it produces a partial answer discussing the
       computed via matrix multiplication:                           impact of AI on the job landscape, which receives a relevance score of
                          Ψ = R × M,                                 85. These partial answers are then aggregated, allowing GGraphRAG
       where each entry in Ψ ∈ R1×𝑐 represents the aggregated        to generate a final, comprehensive response.
       relationship score of a chunk. Based on Ψ, the top-𝑘 chunks
       with the highest scores are selected for retrieval.
          Elon Musk, the multifaceted       ❶ Tree            Layer 3:     New Chunk              Visionary founders              ❷ Passage graph
          entrepreneur behind Tesla and                                                           revolutionized technology …
          PayPal, is the founder of Space                                   summary                                                       Chunk 1           Chunk 5
          Exploration Technologies Corp.        Layer 2:    New Chunk                         New Chunk
          (SpaceX) in 2002. Driven by a                                                                                                 Chunk 2                     Chunk 6
          vision to reduce …
                                            Layer 1:         summary                              summary                                               connected by same entities
                                              Chunk 1       Chunk 2      Chunk 3       Chunk 4      Chunk 5         Chunk 6              Chunk 3                    Chunk 4
                      Chunk 1
                                            ❸ Knowledge graph                            ❹ Textual knowledge graph                         ❺ Rich knowledge graph
                     Chunk 2                                                               entities                                       entities      relations
                                                 entities         relations                                   relations
           split     Chunk 3                                     Name: Elon Musk                                                                       Name: Elon Musk
                                                                                                     Name: Elon Musk
                     Chunk 4                                                                         Description: Elon Musk is a CEO…                  Description: Elon Musk is a CEO…


                     Chunk 5
Corpus                                                             Source: Elon Musk
                                                                   Target: SpaceX
                                                                                                                                             Source: Elon Musk Target: SpaceX
                                                                                                                                             Name : Founder of Weight: 2
                                                                                        Source: Elon Musk Target: SpaceX
                     Chunk 6                                       Name : Founder of    Name : Founder of Weight: 2                          Description: Individual founded organization
                                                                   Weight: 2            Description: Individual founded organization         Keywords: startup, industry
                      Chunks


                                                           Figure 38: Examples of five types of graphs.

                   Community 1                                                Analysis 1
 Title: Technological Disruption in Employment                 Summary: AI is reshaping job landscapes
 Description: This community aggregates analyses               by automating routine tasks and creating
 from leading technology publications, including               demand for new skill sets.
 MIT Technology Review…                                        Relevance Score: 85
                                                                                                                                               Final Answer
                                                                                                                          Artificial intelligence is profoundly influencing the
                   Community 2                                                Analysis 2                                  global labor market by automating routine tasks…
 Title: Economic Research and Policy Perspectives              Summary: Economic analyses highlight                       Economic research underscores the dual nature of AI's
 Description:   This   community encompasses                   both the growth potential and inequality                   impact: while it offers avenues for productivity and
 reports from institutions like the World                      risks posed by AI.                                         growth…
 Economic Forum…                                               Relevance Score: 90                                        Public sentiment reflects a blend of concern and
                                                                                                                          adaptability, with individuals increasingly engaging in
                                                                                                                          upskilling efforts to remain competitive…
                   Community 3                                                Analysis 3
 Title: Public Sentiment and Workforce                         Summary: Public concerns center on job
 Adaptation                                                    displacement, with a proactive shift
 Description: This community compiles data from                towards continuous learning and adaptation.
 social media platforms, surveys…                              Relevance Score: 80



Figure 39: An illustrative example of GGraphRAG’s Map-Reduce generation process. The analysis presents partial answers derived
from each community, with the portions incorporated into the final answer highlighted in green.

