# Graph-R1: Towards Agentic GraphRAG Framework via End-to-end Reinforcement Learning
> PDF (5.5 MB, over 2 MB local-copy limit) pinned at https://arxiv.org/abs/2507.21892 — see also run dir /Users/sergii/.local/share/agentic_factory/distill/distill-graphrag-graph-r1-2026-10-17/source.pdf
Source: https://arxiv.org/abs/2507.21892
Kind: pdf
Fetched: 2026-10-17T15:49:38.008496+00:00
Tool: pdftotext
Topic: graph_rag

                                                 Graph-R1: Towards Agentic GraphRAG Framework via End-to-end
                                                                    Reinforcement Learning


                                               Haoran Luo 1 2 Haihong E 1 Guanting Chen 1 Qika Lin 3 Yikai Guo 4 Fangzhi Xu 5 Zemin Kuang 6
                                                                  Meina Song 1 Xiaobao Wu 7 Yifan Zhu 1 Luu Anh Tuan 2 8


                                                                  Abstract                                                      Ask me anything — I’ll reason
                                                                                                                             through the Knowledge HyperGraph
                                                                                                                                                                     Who is the spouse of the director of film
                                                                                                                                                                       In Memory Of Sergo Ordzhonikidze?
                                                                                                                                     to find the answer!                                                                                                        User
                                                                                                                                                                                    To answer this question, I need to find out
                                             Retrieval-Augmented Generation (RAG) miti-                                                                                     Think   who directed the film "In Memory Of Sergo Ordzhonikidze"




arXiv:2507.21892v2 [cs.CL] 2 Jun 2026
                                                                                                                                    Graph-R1                                        and then find out who that director's spouse is.


                                             gates hallucination in LLMs by incorporating ex-                                        Agent                                                                                          Dziga Vertov       Nika Agiashvili
                                                                                                                                                                           Director of film         Knowledge
                                                                                                                                                                Query      In Memory Of
                                             ternal knowledge, but relies on chunk-based re-                               Multi-Turn                                    Sergo Ordzhonikidze                          1937
                                                                                                                                                                                                                                              Hyper
                                                                                                                                                                                                                                             edge_2




                                                                                                                           Interaction
                                                                                                                                                                                                                                        <coherence>: 1.0          2009
                                                                                                                                                                                                       In Memory of            Hyper
                                                                                                                                                                                                                              edge_1


                                             trieval that lacks structural semantics. GraphRAG                                                                  Knowledge HyperGraph                Sergo Ordzhonikidze
                                                                                                                                                                                                                          <coherence>: 1.5
                                                                                                                                                                                                                                                   The Harsh Lige
                                                                                                                                                                                                                                                     of Veronica



                                                                                                                                                                                    From the knowledge base, I found that
                                             methods improve RAG by modeling knowledge                                                                                     Think
                                                                                                                                                                                    "In Memory Of Sergo Ordzhonikidze" is a
                                                                                                                                                                                    1937 Soviet documentary film directed by Dziga Vertov.
                                                                                                                                                                                    Now, I need to find out who Dziga Vertov's spouse was.
                                             as entity-relation graphs, but still face chal-                                                                                                                                                            Cinema Theorist

                                                                                                                                                                             Spouse of
                                                                                                                                                                                                    Knowledge
                                             lenges in high construction cost, fixed one-time
                                                                                                                                                                                                                                               Hyper
                                                                                                                                                                                                                                              edge_2

                                                                                                                                                                Query
                                                                                                                                                                            Dziga Vertov             1937            Dziga Vertov        <coherence>: 1.2

                                                                                                                                                                                                                                                             Yelizaveta


                                             retrieval, and reliance on long-context reason-                                                                    Knowledge HyperGraph
                                                                                                                                                                                                             Hyper
                                                                                                                                                                                                            edge_1
                                                                                                                                                                                                                                              Hyper
                                                                                                                                                                                                                                             edge_3

                                                                                                                                                                                                       <coherence>: 1.8 In Memory of <coherence>: 0.5
                                                                                                                                                                                                                     Sergo Ordzhonikidze
                                                                                                                                                                                                                                                              Svilova


                                                                                                                                                                                                                                                   Boris Kaufman



                                             ing and prompt design. To address these chal-                                                                                 Think
                                                                                                                                                                                    Dziga Vertov's spouse was Yelizaveta Svilova.
                                                                                                                                                                                    So, the answer to the question is Yelizaveta Svilova.
                                                                                                                                 Knowledge
                                             lenges, we propose Graph-R1, the first agen-                                        HyperGraph
                                                                                                                                                                Answer                     Yelizaveta Svilova
                                             tic GraphRAG framework via end-to-end rein-
                                             forcement learning (RL). It introduces lightweight                   Figure 1. An illustration of Graph-R1. Graph-R1 formulates
                                             knowledge hypergraph construction, models re-                        GraphRAG as a multi-turn agentic retrieval process over a knowl-
                                             trieval as a multi-turn agent-environment interac-                   edge hypergraph, optimized via end-to-end reinforcement learning.
                                             tion, and optimizes the agent process via an end-
                                             to-end reward mechanism. Experiments on stan-
                                                                                                                  introduces external knowledge sources as references, allevi-
                                             dard RAG datasets show that Graph-R1 outper-
                                                                                                                  ating the knowledge bottleneck of pure language modeling.
                                             forms traditional GraphRAG and RL-enhanced
                                                                                                                  Nevertheless, existing RAG methods mostly rely on chunk-
                                             RAG methods in reasoning accuracy, retrieval ef-
                                                                                                                  based text blocks (Gao et al., 2024), which makes it difficult
                                             ficiency, and generation quality. Our software
                                                                                                                  to capture complex knowledge structures among entities. To
                                             and data are publicly available at https://
                                                                                                                  address this, GraphRAG methods (Edge et al., 2025; Guo
                                             github.com/LHRLAB/Graph-R1.
                                                                                                                  et al., 2025b; Luo et al., 2025a) represent knowledge as
                                                                                                                  entity-relation graphs, enhancing retrieval efficiency.
                                        1. Introduction                                                           Generally, GraphRAG methods consist of three processes:
                                        Large Language Models (LLMs) (Zhao et al., 2025a) have                    knowledge graph construction, graph retrieval, and an-
                                        achieved widespread success in NLP tasks. However, when                   swer generation. First, knowledge graphs are typically con-
                                        applied to knowledge-intensive or proprietary knowledge-                  structed by LLMs to extract entities and relations from text,
                                        dependent applications, they still suffer from the halluci-               forming a graph structure (Xu et al., 2024). Second, the
                                        nation problem (Zhang et al., 2025), generating inaccurate                retrieval process queries relevant subgraphs or paths through
                                        content. To improve credibility and factual consistency,                  subgraph retrieval or path pruning strategies (Chen et al.,
                                        Retrieval-Augmented Generation (RAG) (Lewis et al., 2020)                 2026; Gutiérrez et al., 2025). Finally, the generation process
                                                                                                                  prompts LLMs to generate answers based on the retrieved
                                             1
                                               Beijing University of Posts and Telecommunications                 graph-based knowledge (Xiao et al., 2025).
                                        2
                                          Nanyang Technological University 3 National University of Singa-
                                        pore 4 Beijing Institute of Computer Technology and Application           However, current GraphRAG methods still face three key
                                        5
                                          Xi’an Jiaotong University 6 Beijing Anzhen Hospital, Capital Med-       challenges: (i) High cost and semantic loss in knowl-
                                        ical University 7 Shanghai Jiao Tong University 8 VinUniversity.          edge construction process. Compared to standard RAG,
                                        Correspondence to: Haihong E <ehaihong@bupt.edu.cn>.                      GraphRAG methods convert natural language knowledge
                                        Proceedings of the 43 rd International Conference on Machine              into graph structures using LLMs, which results in high cost
                                        Learning, Seoul, South Korea. PMLR 306, 2026. Copyright 2026              and often causes semantic loss relative to the original con-
                                        by the author(s).                                                         tent (Luo et al., 2024; 2025a). (ii) Fixed retrieval process

                                                                                                              1
                                                Graph-R1: Towards Agentic GraphRAG Framework via End-to-end Reinforcement Learning

                                       NaiveGeneration                  StandardRAG                GraphRAG                HyperGraphRAG                Search-R1            R1-Searcher              Graph-R1 (Ours)
                               80
                                                                                                                                                                                            71.9
                               70                      65.0                                                                                                                           66.064.8
                                                                                  62.7
                                                                                                                                                                                                                     57.8




  Performance - F1 Score (%)
                               60
                                                                            50.9                                                        49.9               50.8 51.2
                               50                                46.7           46.4                           46.2               45.944.9                     47.1    47.748.5                                46.2
                                                                                                                                                                               45.145.0
                                                41.3                                                                                                                                                               42.3
                               40                                        37.5
                                                    34.0                                                                                                                                               32.0
                                                              31.8   31.7                                                                          30.6 29.5
                               30                                                                                                                                                                           29.4
                                                                                                                          26.9                 25.9                                                25.9 24.9
                                        22.3 21.1                                                    20.422.4         21.6 20.322.9                   20.9
                               20   17.0 16.0                                                17.3
                                                                                                 15.1        16.6
                                                                                         11.4
                               10
                               0
                                    2WikiMultiHopQA                  HotpotQA                   Musique                          NQ                   PopQA                   TriviaQA                     Avg.
Figure 2. Comparison of F1 scores across RAG benchmarks. Using a graph as the knowledge environment enables RL to achieve a higher
performance ceiling compared to chunk-based knowledge. Graph-structured knowledge boosts accuracy by richer representation.


with only one-time interaction in graph retrieval process.                                                                        for building the next generation of knowledge-driven and
Although existing GraphRAG methods design various re-                                                                             strategy-optimized agent-based generation systems.
trieval strategies to improve efficiency, most of them aim to
gather sufficient knowledge in a single fixed retrieval (Chen                                                                     2. Related Work
et al., 2026), which limits performance in complex queries.
(iii) Dependence on large LLMs for long-context analysis                                                                          RAG and GraphRAG. Retrieval-Augmented Generation
and prompt quality in answer generation process. Gener-                                                                           (RAG) (Lewis et al., 2020) improves LLM factuality by
ation based on retrieved graph-structured knowledge often                                                                         retrieving external knowledge, but struggles with data si-
requires strong long-context reasoning ability, making the                                                                        los and limited structural reasoning. GraphRAG (Edge
output quality highly dependent on the LLM’s parameter                                                                            et al., 2025) mitigates these issues by incorporating graph-
size and prompt design (Guo et al., 2025b).                                                                                       structured knowledge, inspiring enterprise systems (Wu
                                                                                                                                  et al., 2025; Liang et al., 2025; Wang et al., 2025a) and
To address these challenges, we propose Graph-R1, as
                                                                                                                                  efficient variants like LightRAG (Guo et al., 2025b). Re-
illustrated in Figure 1, the first agentic GraphRAG frame-
                                                                                                                                  cent works further enhance representation power by diverse
work enhanced by end-to-end reinforcement learning (RL),
                                                                                                                                  graph structures (Luo et al., 2025a; Feng et al., 2026a; Lin
inspired by DeepSeek-R1 (Guo et al., 2025a). First, we
                                                                                                                                  et al., 2025; Wang et al., 2025b; Xu et al., 2025; Zhuang
propose a lightweight knowledge hypergraph construction
                                                                                                                                  et al., 2025), while retrieval optimization explores path-
method to establish a standard agent environment for the
                                                                                                                                  based exploration and pruning techniques (Chen et al., 2026;
query action space. Moreover, we model the retrieval pro-
                                                                                                                                  Gutiérrez et al., 2025; Liu et al., 2025; Wang & Han, 2025;
cess as a multi-turn agentic interaction process, enabling
                                                                                                                                  Zhao et al., 2025b; Luo et al., 2025c; 2026; Lee et al., 2025;
LLMs to repeatedly perform the reasoning loop of “think-
                                                                                                                                  Dong et al., 2025; Yang et al., 2025b). In this work, we
retrieve-rethink-generate” within the knowledge hypergraph
                                                                                                                                  propose Graph-R1, the first agentic GraphRAG framework
environment. Furthermore, we design an end-to-end re-
                                                                                                                                  that learns a multi-turn retrieval policy via end-to-end RL.
ward mechanism that integrates generation quality, retrieval
relevance, and structural reliability of graph paths into a                                                                       Reinforcement Learning for LLMs. Reinforcement learn-
unified optimization objective. Using RL, the agent learns a                                                                      ing (RL) is increasingly adopted to enhance LLM reason-
generalizable graph reasoning strategy and achieves tighter                                                                       ing (Wu, 2025; Luo et al., 2025b), as demonstrated by
alignment between structured knowledge and language.                                                                              OpenAI’s o1/o3/o4 (OpenAI et al., 2024b). DeepSeek-
                                                                                                                                  R1 (Guo et al., 2025a) achieves comparable capabilities
We perform experiments on various standard RAG
                                                                                                                                  and introduces the Group Relative Policy Optimization
datasets (Jin et al., 2025b). Experimental results demon-
                                                                                                                                  (GRPO) (Shao et al., 2024) for scalable end-to-end train-
strate that Graph-R1 outperforms traditional GraphRAG
                                                                                                                                  ing, which has been extended to various downstream tasks
methods and RAG combined with RL methods (Jin et al.,
                                                                                                                                  (Ma et al., 2025; Feng et al., 2026b; Jiang et al., 2026).
2025a; Song et al., 2025) in reasoning accuracy, retrieval
                                                                                                                                  RL-enhanced agents have also shown strong performance
efficiency, and generation quality. As shown in Figure 2, the
                                                                                                                                  in multi-turn interaction with different environments (Luo
end-to-end RL strategy guides the agent through multiple
                                                                                                                                  et al., 2025b; Feng et al., 2025; Jin et al., 2025a; Song et al.,
turns of interaction and goal-driven exploration in the graph,
                                                                                                                                  2025; Liu et al., 2026), highlighting RL’s potential in ad-
effectively bridging the gap between knowledge representa-
                                                                                                                                  vancing agentic GraphRAG framework (Gao et al., 2025).
tion and language generation. This work lays a foundation

                                                                                                                             2
                  Graph-R1: Towards Agentic GraphRAG Framework via End-to-end Reinforcement Learning

                         Domain Knowledge                                           Knowledge HyperGraph

                                                                                                      Low-sodium
                                                               Hyperedge_1                               Diet
                                                                                    Diastolic BP
                                                                                     ≥90 mmHg




                                               Extractor                                 Hyperedge_2
                                                                         Hypertension
                                                           Systolic BP
                                                           ≥140 mmHg

                                                                Cardiovascular                     Regular
                                                                   Disease                         Exercise
                          Retrieval from Graph

                                 Graph-R1                  Choose to Answer
                                  Agent                                                   N-ary Facts
          User                                  Knowledge                                                                      F1+Format
         Question
                           < Think >                                 < Retrieved Knowledge >                  < Answer >
                                                  Query                                                                         Reward

                                                    Choose to Rethink

                                                                End-to-end Reinforcement Learning

Figure 3. Overview of the Graph-R1 framework: an RL-enhanced reasoning trajectory over knowledge hypergraph, where the agent
iteratively decides to think, query from graph environment, retrieve n-ary facts as candidate knowledge, and answer the user question.


3. Preliminaries                                                                   4. Methodology: Graph-R1
We formalize the GraphRAG pipeline into three stages:                              In this section, as illustrated in Figure 3, we introduce Graph-
                                                                                   R1, including agent initialization, multi-turn graph interac-
(a) Knowledge Graph Construction. Given a knowledge
                                                                                   tion, and outcome-directed end-to-end RL optimization.
collection K = {d1 , d2 , . . . , dN }, the goal is to extract facts
fd from each semantic unit d ∈ K into a unified graph GK :
                             X                                                     4.1. Agent Initialization
                     GK ∼          πext (fd | d),                        (1)
                             d∈K                                                   Graph-R1 adopts an LLM-driven agent, initialized with a
                                                                                   knowledge hypergraph environment GH , the action space
where πext denotes an LLM-based extractor that parses each
                                                                                   A, the state space S, and the answer target yq , given q.
d into a set of relation-entity pairs fd = {(ri , Vri )}, with ri
as the relation and Vri = {v1 , . . . , vn } the entities.                         Graph Environment GH . We propose a lightweight
                                                                                   method for constructing a knowledge hypergraph GH from
(b) Graph Retrieval. Graph retrieval is formulated as a two-
                                                                                   given domain knowledge K = {d1 , d2 , . . . , dN }. For
step process over GK : (1) retrieving candidate reasoning
                                                                                   each chunk unit d ∈ K, an LLM-based extractor πext
paths and (2) pruning irrelevant ones. Conditioned on a
                                                                                   identifies m n-ary relational facts, where each comprises
query q, the model first retrieves a candidate set Xq =
                                                                                   a semantic segment hi and a set of participating entities
{x1 , . . . , xm } and then selects a relevant subset Zq ⊆ Xq .
                                                                                   Vhi = {v1 , . . . , vn }. A shared encoder ϕ(·) is then used to
The overall objective is to maximize the joint likelihood:
                                                                                   generate semantic embeddings for both entities & relations:
      max EZq ∼P (Zq |q,GK )
       θ                                                                                GH = (V, EH , ϕ), where πext (d) → {(hi , Vhi )}m
                                                                                                                                        i=1 ,
      "T
         x                          T z
                                                              #
                                                                         (2)                                                                    (4)
       Y                            Y                                                   and ϕ(v) = Enc(v), ϕ(hi ) = Enc(hi ),
           Pθ (xt | x<t , q, GK ) ·     Pθ (zt | z<t , Xq , q) ,
        t=1                          t=1                                           where each hi defines a hyperedge hi ∈ EH connecting its
where Tx & Tz are numbers of retrieved & selected paths.                           associated entities Vhi as v ∈ V . The resulting hypergraph
                                                                                   GH encodes n-ary relations with rich semantic grounding.
(c) Answer Generation. Given a query q and selected paths
Zq , answer generation produces a natural language answer                          The Agent Action Space A. In Graph-R1, each agent
y grounded in graph-based evidence, formulated as:                                 action at ∈ A comprises four sub-actions: Thinking athink   t  ,
                         X                                                         which decides whether to continue or terminate reasoning;
     P (y | q, GK ) =            P (y | q, Zq ) · P (Zq | q, GK ),       (3)       Query Generation aquery    , which formulates a retrieval query;
                                                                                                         t
                        Zq ⊆Xq
                                                                                   Graph Retrieval aret t  , which  extracts relevant knowledge
where P (y | q, Zq ) is generation likelihood and P (Zq |                          from the hypergraph; and Answering aans    t , which produces
q, GK ) is retrieval-pruning distribution.                                         a final response if reasoning ends.

                                                                               3
                       Graph-R1: Towards Agentic GraphRAG Framework via End-to-end Reinforcement Learning

Table 1. Template for Graph-R1. question will be replaced with the specific user query. Note that the knowledge retrieved is placed
within <knowledge>...</knowledge> after <query>...</query>.

 You are a helpful assistant. Answer the given question. You can query from knowledge base provided to you to answer the question.
 You can query knowledge as many times as you want. You must first conduct reasoning inside <think>...</think>. If you
 need to query knowledge, you can set a query statement between <query>...</query> to query from knowledge base after
 <think>...</think>. When you have the final answer, you can output the answer inside <answer>...</answer>. Question:
 question. Assistant:


The agent action at has two compositional forms, and the                                athink
                                                                                         t     that assess knowledge sufficiency, selecting αt to bal-
joint action log-likelihood log π(at | st ) is defined as:                              ance exploration and termination, and producing aout  t that

            ret      think   query            query                                     advances retrieval aquery
                                                                                                              t   or yields a direct answer aans
                                                                                                                                             t .
log GH (at | st , at , at ) + log π(at
                                                   | st , athink
                                                            t     )+
         think
  log π(at | st ),                               if athink
                                                      t     → continue,                 Knowledge Interaction via Hypergraph Retrieval. Given
log π(aans | s , athink ) + log π(athink | s ), if athink → terminate,                 a query aquery  generated by the reasoning LLM, we retrieve

            t      t    t                  t       t        t                                     t
                                                                              (5)       relevant knowledge arett from the hypergraph GH = (V, EH )
where, at each step, the agent first performs Thinking, and                             through a dual-path interaction process: entity-based re-
then chooses between continuing reasoning (Query Genera-                                trieval and direct hyperedge retrieval. The resulting n-ary
tion and Graph Retrieval) or terminating via Answering.                                 relational facts are then aggregated via rank-based fusion to
                                                                                        support downstream reasoning.
The Agent State Space S and Target yq . At each step t,
the state st ∈ S is defined as st = (s1 , a1 , . . . , at−1 ), with                     (i) Entity-based Hyperedge Retrieval. We first identify a
s1 initialized from the input query q. Once a termination                               set of top-ranked entities based on their similarity to the
action aT is issued, the agent reaches final state sT , where                           extracted entities Vaquery
                                                                                                             t
                                                                                                                   , and collect hyperedges that connect
T is the total number of reasoning steps, and an answer                                 to any retrieved entity:
yq ∼ aans
        T is produced to address q.                                                                         kV
                                                                                                                                      
                                                                                           RV (aquery
                                                                                                t     ) = argmax sim(ϕ(Vaquery ), ϕ(v)) ,
                                                                                                                                    t
Proposition 1. Graph-structured knowledge boosts agent                                                          v∈V
                                                                                                                                                           (7)
accuracy by richer representation.
                                                                                                            [
                                                                                           and   FV∗   =            {(eH , VeH ) | vi ∈ VeH , eH ∈ EH },
                                                                                                           vi ∈RV
Proof. We provide quantitative experimental results in Sec-
tion 5.2 and qualitative proofs in Appendix B.1.                                        where ϕ(Vaquery ) is the aggregated embedding of entities
                                                                                                    t
                                                                                        extracted from aquery
                                                                                                          t   , ϕ(v) is the entity embedding, kV is
4.2. Reasoning via Multi-turn Graph Interaction                                         the number of retrieved entities, and VeH denotes the entity
                                                                                        set of hyperedge eH .
We model reasoning as a multi-turn interaction between an
agent πθ and a hypergraph GH . We first define the step-wise                            (ii) Direct Hyperedge Retrieval. In parallel, we directly
policy πθ (· | st ) prompted by Table 1, then describe how to                           retrieve hyperedges based on query-hyperedge similarity,
retrieve knowledge GH (aret         query
                                          ) based on aquery                             and collect their associated relational facts:
                            t | ·, at                 t     , and
finally present the objective to optimize P (yq | ·).                                            RH (aquery
                                                                                                                        kH
                                                                                                            ) = argmax (sim(ϕ(aquery ), ϕ(eH ))) ,
                                                                                                      t                        t
                                                                                                                     eH ∈EH
Modeling the Step-wise Reasoning Policy. At each rea-                                                               [                                      (8)
                                                                                                      ∗
soning step t, the LLM governs the agent’s behavior by                                           and FH =               {(ei , Vei ) | Vei ⊆ V },
                                                                                                               ei ∈RH
generating a structured output consisting of: (i) a thinking
reflection athink
             t    that summarizes the current state and high-                           where ϕ(aquery ) is the query embedding, ϕ(eH ) is the hyper-
                                                                                                  t
lights potential knowledge gaps; (ii) a composition indica-                             edge embedding, kH is the number of retrieved hyperedges,
tor αt ∈ Atype = {(query, retrieve), (answer)}                                          and Vei denotes the entity set of hyperedge ei .
that determines the sub-action structure; and (iii) a content
output aout
          t ∈ Acontent , representing either a retrieval query
                                                                                        (iii) Fusion via Reciprocal Rank Aggregation. To produce
or a final answer. We model this decision-making process as                             the final knowledge set, we merge results from both retrieval
a hierarchical policy conditioned on the agent state st ∈ S.                            paths using reciprocal rank aggregation over hyperedges:
The policy is factorized as:                                                                                     
                                                                                                                                           1    1
                                                                                                                                                  
                                                                                         aret
                                                                                          t   = F ∗
                                                                                                   query
                                                                                                  at     = Top-k  F ∗
                                                                                                                    V ∪ F ∗
                                                                                                                          H , Score(f ) =    +      ,
  πθ (athink
       t     , αt , aout
                     t | st ) =                                                                                                           rV   rH
                                                                              (6)                                                                  (9)
  πθ (aout       think
       t | αt , at     , st ) · πθ (αt | athink
                                          t     , st ) · πθ (athink
                                                              t     | st ),
                                                                                        where rV and rH are the ranks of n-ary relational fact f in
where πθ denotes the LLM-parameterized policy, which                                    FV∗ and FH
                                                                                                 ∗
                                                                                                    respectively (set to ∞ if absent), and k is the
encourages three aligned behaviors: generating reflections                              number of retrieved facts aret
                                                                                                                   t returned to the agent.


                                                                                    4
                               Graph-R1: Towards Agentic GraphRAG Framework via End-to-end Reinforcement Learning
                 0.9     R1 (1.5B)                     NaiveGeneration (GPT-4o-mini)
                                                                                                          0.9      R1 (3B)                         NaiveGeneration (GPT-4o-mini)
                                                                                                                                                                                                   0.9    R1 (7B)                 NaiveGeneration (GPT-4o-mini)
                 0.8     R1-Searcher (1.5B)            StandardRAG (GPT-4o-mini)                          0.8      R1-Searcher (3B)                StandardRAG (GPT-4o-mini)                       0.8    R1-Searcher (7B)        StandardRAG (GPT-4o-mini)
                         Search-R1 (1.5B)              HyperGraphRAG (GPT-4o-mini)                                 Search-R1 (3B)                  HyperGraphRAG (GPT-4o-mini)                            Search-R1 (7B)          HyperGraphRAG (GPT-4o-mini)
                 0.7     Graph-R1 (1.5B) (Ours)                                                           0.7      Graph-R1 (3B) (Ours)                                                            0.7    Graph-R1 (7B) (Ours)

                 0.6                                                                                      0.6                                                                                      0.6

      F1 Score                                                                                 F1 Score                                                                                 F1 Score
                 0.5                                                                                      0.5                                                                                      0.5
                 0.4                                                                                      0.4                                                                                      0.4
                 0.3                                                                                      0.3                                                                                      0.3
                 0.2                                                                                      0.2                                                                                      0.2
                 0.1                                                                                      0.1                                                                                      0.1
                 0.00     5       10       15     20       25      30       35         40                 0.00     5       10      15         20        25      30       35        40              0.00   5       10      15     20    25      30       35        40
                                    Step                                                                                      Step                                                                                   Step
                        (a) Qwen2.5-1.5B-Instruct                                                                  (b) Qwen2.5-3B-Instruct                                                                (c) Qwen2.5-7B-Instruct
  Figure 4. Step-wise F1 score based on Qwen2.5 (1.5B, 3B, 7B), where Graph-R1 outperforms baselines and GPT-4o-mini variants.


Optimization Objective for Agent Trajectories. The agent                                                                                       Here, πθ is the current policy, and πθold is the behavior policy
aims to learn a reasoning trajectory τ ∈ Tq that yields a                                                                                                                                          (i)
                                                                                                                                               used for sampling. The importance ratio ρθ (at ) adjusts
faithful and contextually grounded answer yq . Each tra-                                                                                       for distribution shift, while the advantage Â(τi ) normalizes
jectory τ = ((s1 , a1 ), (s2 , a2 ), . . . , (sT , aT )) comprises a                                                                           the reward using a scaling function Fnorm (·) (e.g., stan-
sequence of actions executed over GH , defined as:                                                                                             dard deviation). The clip(·) operator stabilizes updates by
                                                                                                                                               constraining policy shifts. A KL term DKL (πθ ∥ πref ) reg-
                        max Eτ ∼πθ (Tq |q;GH ) [log P (yq | τ )] ,                                                           (10)
                         θ                                                                                                                     ularizes toward a reference policy πref , with β controlling
                                                                                                                                               its strength. This objective encourages high-reward, stable
where P (yq | τ ) denotes the likelihood of the correct answer
                                                                                                                                               reasoning over GH .
yq ∼ aans
        t under trajectory τ , guiding πθ toward answer-
consistent reasoning.                                                                                                                          Outcome-directed Reward Function R(τ ). To meet
                                                                                                                                               outcome requirements, we define a reward function R(τ )
Proposition 2. Multi-turn interaction with the graph envi-
                                                                                                                                               composed of two parts: a format reward Rformat (τ ) and
ronment improves retrieval efficiency.
                                                                                                                                               an answer reward Ranswer (aans
                                                                                                                                                                           T ), promoting both thoughtful
Proof. We provide quantitative experimental results in Sec-                                                                                    retrieval and accurate answer generation.
tion 5.5 and qualitative proofs in Appendix B.2.
                                                                                                                                               (i) Format Reward. The format reward Rformat (τ ) encour-
                                                                                                                                               ages the agent to follow the intended reasoning structure. At
4.3. Outcome-directed End-to-end RL Optimization
                                                                                                                                               each step (st , at ), we check whether the output includes a
To optimize the reasoning policy πθ toward generating faith-                                                                                   well-formed block (athink
                                                                                                                                                                      t   , αt , aout
                                                                                                                                                                                  t ). Each valid step receives
ful and well-structured answers, we adopt an end-to-end                                                                                        0.5 reward, capped at 1.0 overall:
reinforcement learning objective based on Group Relative                                                                                                                              T  n                o
                                                                                                                                                                                                            !
                                                                                                                                                                                            think     out
                                                                                                                                                                                      X
Policy Optimization (GRPO) (Shao et al., 2024) JGRPO (θ)                                                                                                Rformat (τ ) = min 1.0, 0.5 ·   I (at , αt , at )     ,
and design an outcome-directed reward function R(τ ).                                                                                                                                                                  t=1
                                                                                                                                                                                                                                                                       (12)
End-to-end RL Objective JGRPO (θ). Given a dataset                                                                                             where I{·} is an indicator function that returns 1 if the step
question q ∈ DQ , the agent interacts with the knowl-                                                                                          output matches the expected format.
edge hypergraph GH to generate a group of multi-turn
                                                                                                                                               (ii) Answer Reward. The answer reward Ranswer (aansT ) mea-
reasoning trajectories {τi }N   i=1 ⊆ Tq , where each τi =
   (i)  (i)            (i)  (i)                                                                                                                sures the semantic correctness of the generated answer aans
                                                                                                                                                                                                       T
((s1 , a1 ), . . . , (sT , aT )) denotes a sequence of state-                                                                                  by comparing it with the ground-truth answer yq∗ using a
action pairs sampled from the environment. We optimize                                                                                         token-level F1 score Ranswer (aans
                                                                                                                                                                              T ).
the policy πθ using the GRPO-based objective:
                                                                                                                                               (iii) Overall Outcome Reward. The total reward for a rea-
JGRPO (θ) = E[s1 ∼{P(q)|q∈DQ }, {τi }N ∼πθ (Tq |s1 ;GH )]                                                                                      soning trajectory τ is defined as:
                                        i=1    old

                                                                                                                                               R(τ ) = −1.0+Rformat (τ )+I{Rformat (τ ) = 1.0}·Ranswer (aans

    N        |τi |                                                                                                                                                                                       T ),
1
   X 1 X              
                            (i)
                                            
                                                   (i)
                                                                
                   min ρθ (at )Â(τi ), clip ρθ (at ),1±ϵ Â(τi )                                                                                                                                         (13)
 N i=1 |τi | t=1
                                                                                                                                               where aans
                                                                                                                                                      T ∈ τ , ensuring that answer correctness is only
                                                                                               (i)
                                                                               πθ (at | st−1 ; GH ))
                                                                                                             (i)                               rewarded when the format is structurally valid.
                                                                 (i)
 −β DKL (πθ ∥πref )] , where ρθ (at ) =                                              (i)  (i)
                                                                                                                                  ,
                                                                             πθold (at | st−1 ; GH ))                                          Proposition 3. End-to-end RL bridges the gap between
                R(τi ) − mean {R(τj )}N
                                                                                                                                              graph-based knowledge and language.
                                      j=1
and   Â(τi ) =                                                                            .
                                                                                                                                               Proof. We provide quantitative experimental results in Sec-
                                     
                   Fnorm {R(τj )}N
                                 j=1
                                                                                                                             (11)              tion 5.6 and qualitative proofs in Appendix B.3.

                                                                                                                                          5
                  Graph-R1: Towards Agentic GraphRAG Framework via End-to-end Reinforcement Learning

Table 2. Main results with best in bold.   means prompt engineering,               means training,       means no knowledge interaction,             means
chunk-based knowledge, and        means graph-based knowledge.

                            2Wiki.        HotpotQA         Musique            NQ            PopQA           TriviaQA                    Avg.
 Method
                          F1     G-E      F1     G-E      F1     G-E     F1      G-E      F1     G-E       F1     G-E     EM       F1          R-S   G-E
                                                                     GPT-4o-mini
       NaiveGeneration   17.03   74.86   31.79   78.48   11.45   76.61 21.59 84.64       25.95   72.75    47.73   83.33   11.36   25.92      -       78.45
       StandardRAG       22.31   73.02   46.70   81.88   17.31   74.93 26.85 84.55       30.58   69.42    48.55   84.63   18.10   32.05    52.68     78.07
       GraphRAG          16.02   72.81   31.67   77.37   15.14   74.43 20.31 82.36       20.92   65.88    45.13   82.76   12.50   24.87    32.48     75.94
       LightRAG          16.59   71.94   30.70   73.42   14.39   73.75 19.09 80.20       20.47   67.76    40.18   81.60   9.77    23.57    47.42     74.78
       PathRAG           12.42   67.19   23.12   71.81   11.49   69.94 20.01 81.99       15.65   60.58    37.44   80.94   7.03    20.02    46.71     72.08
       HippoRAG2         16.27   68.78   31.78   76.43   12.37   73.05 24.56 84.65       21.10   63.31    46.86   83.55   13.80   25.49    36.41     74.96
       HyperGraphRAG     21.14   76.76   37.46   80.50   20.40   79.29 22.95 81.22       29.48   70.55    44.95   85.20   13.15   29.40    61.82     78.92
                                                                 Qwen2.5-1.5B-Instruct
       NaiveGeneration    7.78   49.13    4.27   45.77   2.35    46.63   6.03    46.74   10.06   42.67     8.10   52.92   1.17     6.43      -       47.31
       StandardRAG       11.46   55.38    9.93   52.91   3.18    39.46 11.39 59.73       13.08   50.29    17.43   60.52   5.73    11.08    52.84     53.05
       SFT               13.26   34.72   13.61   38.93   5.14    28.50 11.56 46.61       15.61   31.35    26.18   46.66   9.83    14.23      -       37.80
       R1                26.28   47.48   20.07   44.43   4.84    39.12 16.75 45.95       21.36   44.50    34.78   48.59   14.19   20.68      -       45.01
       Search-R1         28.43   60.61   39.99   64.16   4.69    39.32 20.26 59.93       39.63   58.19    44.16   63.01   23.18   29.53    50.45     57.54
       R1-Searcher       28.01   58.81   41.50   61.54   6.26    38.31 36.86 60.79       38.37   56.02    42.57   61.24   23.70   32.26    50.68     56.12
       Graph-R1 (ours)   35.13   65.73   40.62   65.30   28.28   58.82 35.62 59.13       43.55   66.46    57.36   70.83   31.90   40.09    59.35     64.38
                                                                 Qwen2.5-3B-Instruct
       NaiveGeneration    7.59   55.00   11.16   53.75   3.67    54.00  8.90    57.18    10.89   49.08    10.89   48.16   3.26     8.85      -       52.86
       StandardRAG       12.52   60.01   15.41   62.51   2.92    50.40 10.69 65.13       14.70   57.25    21.92   68.43   3.39    13.03    52.69     60.62
       SFT               12.40   52.31   16.48   51.35   5.04    51.31 11.23 58.20       16.95   46.42    33.02   59.98   9.64    15.85      -       53.26
       R1                28.45   56.92   25.33   55.38   8.07    47.53 21.51 55.11       27.11   48.65    47.91   60.74   19.66   26.40      -       54.06
       Search-R1         38.04   54.39   43.84   69.32   7.65    46.43 37.96 52.90       38.67   63.74    47.99   60.37   28.65   35.69    49.99     57.86
       R1-Searcher       23.50   55.86   42.44   64.60   12.81   50.07 36.53 63.33       40.18   66.23    54.00   60.52   27.08   34.91    49.98     60.10
       Graph-R1 (ours)   57.56   76.45   56.75   77.46   40.51   67.84 44.75 69.92       45.65   71.27    62.31   75.01   42.45   51.26    60.19     72.99
                                                                 Qwen2.5-7B-Instruct
       NaiveGeneration   12.25   66.75   16.58   65.31    4.06   65.47 13.00 69.56       12.82   60.50    24.51   72.65   3.12    13.87      -       66.71
       StandardRAG       12.75   60.06   21.10   66.13    4.53   59.84 15.97 70.49       16.10   60.86    24.90   73.71   5.34    15.89    52.67     65.18
       SFT               20.28   63.85   27.59   65.65   10.02   63.50 19.02 68.19       27.93   56.31    39.21   70.25   15.57   24.01      -       64.63
       R1                30.99   59.19   37.05   60.12   14.53   49.39 28.45 57.63       30.35   53.38    57.33   66.73   25.91   33.12      -       57.74
       Search-R1         41.29   70.26   50.85   73.85   22.35   57.68 45.88 67.58       50.76   66.08    65.98   76.15   38.54   46.19    51.60     68.60
       R1-Searcher       33.96   69.61   46.36   74.56   16.63   59.05 44.93 68.54       47.12   66.74    64.76   75.95   34.51   42.29    51.26     69.08
       Graph-R1 (ours)   65.04   82.42   62.69   80.03   46.17   71.42 49.87 70.97       51.22   73.43    71.93   79.11   48.57   57.82    60.40     76.23



5. Experiments                                                                three Qwen2.5 (Qwen et al., 2025) scales: 1.5 B, 3
                                                                              B, and 7 B. We also compare GraphRAG (Edge et al.,
This section presents the experimental setup, main results,                   2025), LightRAG (Guo et al., 2025b), PathRAG (Chen
and analysis. We answer the following research questions                      et al., 2026), HippoRAG2 (Gutiérrez et al., 2025),
(RQs): RQ1: Does Graph-R1 outperform other methods?                           and HyperGraphRAG (Luo et al., 2025a) based on
RQ2: Does the main component of Graph-R1 work, and                            GPT-4o-mini (OpenAI et al., 2024a) as a reference.
how is its comparative analysis? RQ3-5: How are construc-                     More details are in Appendix E.
tion cost, retrieval efficiency, and generation quality?
                                                                              Evaluation Metrics. We evaluate Graph-R1 and baselines
5.1. Experimental Setup                                                       with four metrics: Exact Match (EM), F1, Retrieval Similar-
                                                                              ity (R-S), and Generation Evaluation (G-E), which together
Datasets. To evaluate the performance of Graph-R1, we                         assess answer correctness, retrieval relevance, and overall
conduct experiments across six standard RAG datasets (Jin                     generation quality. These metrics provide a comprehensive
et al., 2025b): 2WikiMultiHopQA (2Wiki.) (Ho et al.,                          evaluation of both retrieval and generation components of
2020), HotpotQA (Yang et al., 2018), Musique (Trivedi                         the framework. More details are in Appendix F.
et al., 2022), Natural Questions (NQ) (Kwiatkowski et al.,
2019), PopQA (Mallen et al., 2023), and TriviaQA (Joshi                       Implementation Details. We use GPT-4o-mini for
et al., 2017). More details are in Appendix D.                                knowledge construction in Graph-R1 and GraphRAG base-
                                                                              lines. For retrieval, we use bge-large-en-v1.5 (Chen
Baselines. We mainly compare Graph-R1 with NaiveGen-                          et al., 2023) in all variants. All experiments are done on 4
eration, StandardRAG (Lewis et al., 2020), SFT (Zheng                         NVIDIA A100 GPUs (80GB) with identical training and
et al., 2024), R1 (Shao et al., 2024), Search-R1 (Jin                         inference settings. More details are in Appendix G.
et al., 2025a), and R1-Searcher (Song et al., 2025) at

                                                                          6
                                      Graph-R1: Towards Agentic GraphRAG Framework via End-to-end Reinforcement Learning
                                                                                                                                                                                                     0.9     R1 (3B)                               NaiveGeneration (GPT-4o-mini)
                                                         2Wiki.                               HotpotQA                                                  Avg.                                                 R1-Searcher (3B)                      StandardRAG (GPT-4o-mini)
                    Method                                                                                                                                                                           0.8     Search-R1 (3B)                        LightRAG (GPT-4o-mini)
                                         EM         F1          R-S    G-E              EM    F1        R-S       G-E          EM              F1            R-S        G-E                          0.7     R1+LightRAG (3B)                      HyperGraphRAG (GPT-4o-mini)
                                                                                                                                                                                                             Graph-R1 (3B) (Ours)
                                                   Qwen2.5-3B-Instruct                                                                                                                               0.6
                    Graph-R1 50.00 57.56 55.78 76.45 50.78 56.75 54.74                                           77.46 50.39 57.16 55.26 76.96

                                                                                                                                                                                          F1 Score
                    w/o K.C. 36.33 44.94 53.46 65.83 40.63 47.27 53.23                                           72.69 38.48 46.11 53.35 69.26                                                       0.5
                    w/o M.I. 21.88 34.34 54.70 66.59 30.86 37.64 53.34                                           64.75 26.37 35.99 54.02 65.67                                                       0.4
                    w/o R.L.  0.78 8.91 10.16 47.14 5.47 12.56 14.44                                             58.60 3.13 10.74 12.30 52.87
                                                                                                                                                                                                     0.3
                                                   Qwen2.5-7B-Instruct
                    Graph-R1 55.47 65.04 55.24 82.42 57.03 62.69 56.27                                           80.03 56.25 63.87 55.76 81.23                                                       0.2
                    w/o K.C. 44.14 51.81 54.10 75.90 49.22 55.93 54.14                                           76.78 46.68 53.87 54.12 76.34                                                       0.1
                    w/o M.I. 37.50 44.78 54.54 69.98 40.63 47.04 54.58                                           69.63 39.07 45.91 54.56 69.81
                    w/o R.L.  0.00 18.25 54.63 75.81 3.12 17.33 53.80                                            78.92 1.56 17.79 54.22 77.37                                                        0.00    5       10              15       20        25      30       35        40
                                                                                                                                                                                                                           Step
                                                                           (a) Ablation Study                                                                                                                     (b) Representations
             0.7    2WikiMultiHopQA (Graph-R1 3B)
                                                                                  0.7                                                                  0.7                                                                     0.7
                                                                                                                                                               Graph-R1 (Qwen2.5-3B-Instruct)                                             GRPO (Graph-R1 3B)
                    HotpotQA (Graph-R1 3B)                                                                                                                     Graph-R1 (Qwen3-4B)                                                        REINFORCE++ (Graph-R1 3B)
             0.6    Musique (Graph-R1 3B)                                         0.6                                                                  0.6     HyperGraphRAG (GPT-4o-mini)                                     0.6        PPO (Graph-R1 3B)
                    2WikiMultiHopQA (GPT-4o-mini)                                                                                                                                                                                         HyperGraphRAG (GPT-4o-mini)
                    HotpotQA (GPT-4o-mini)
             0.5    Musique (GPT-4o-mini)                                         0.5                                                                  0.5                                                                     0.5
             0.4                                                                  0.4                                                                  0.4                                                                     0.4
  F1 Score   0.3                                                       F1 Score   0.3                                                       F1 Score   0.3                                                          F1 Score   0.3
             0.2                                                                  0.2                                                                  0.2                                                                     0.2
                                                                                                              Graph-R1 (1.5B)
             0.1                                                                  0.1                         Graph-R1 (3B)                            0.1                                                                     0.1
                                                                                                              Graph-R1 (7B)
                                                                                                              HyperGraphRAG (GPT-4o-mini)
             0.00                                                      40 0.00                                                                                                                                                 0.00
                     5      10      15      20      25     30     35                     5    10   15    20      25      30      35         40 0.00            5       10      15       20      25      30   35    40                     5        10     15    20      25    30        35   40
                                          Step                                                          Step                                                                          Step                                                                     Step
                            (c) Datasets                                                     (d) Parameters                                                              (e) Qwen3                                                             (f) Algorithms
Figure 5. (a) Ablation study of Graph-R1. (b–f) Performance comparison across different kinds of knowledge representations, RAG
datasets, model parameters, Qwen versions, and RL algorithms.


5.2. Main Results (RQ1)                                                                                                                                 knowledge (green) perform the worst. Chunk-based knowl-
                                                                                                                                                        edge with RL (blue) performs better, but is still inferior to
As shown in Table 2, we compare Graph-R1 with baselines
                                                                                                                                                        graph-based methods using binary relations (pink), while
across different base models, and observe that Graph-R1
                                                                                                                                                        hypergraph-based knowledge with RL (red) achieves the
consistently outperforms all baselines. In addition, we have
                                                                                                                                                        highest ceiling. This demonstrates that, when combined
two key observations.
                                                                                                                                                        with RL, stronger knowledge representations yield higher
RL Unlocks the Power of Graph Representations.                                                                                                          performance potential.
Prompt-only GraphRAG methods often underperform Stan-
                                                                                                                                                        Comparison across Datasets and Base Models. As
dardRAG, showing that graph structures alone are not
                                                                                                                                                        shown in Figures 5c and 5d, Graph-R1 consistently out-
sufficient. Graph-R1, with multi-turn RL optimization,
                                                                                                                                                        performs baselines across different datasets and parameter
fully exploits structural signals, achieving 57.28 F1 un-
                                                                                                                                                        sizes, showcasing strong scalability. Interestingly, Figure 5e
der Qwen2.5-7B-Instruct, surpassing StandardRAG (32.05),
                                                                                                                                                        shows that when Graph-R1 is trained on Qwen3 (4B) (Yang
HyperGraphRAG (29.40) and Search-R1 (46.19).
                                                                                                                                                        et al., 2025a), which is already well trained by RL, the model
Larger Base Model Further Enhances Performance. As                                                                                                      tends to over-rely on its own internal reasoning. Despite
base model size increases from 1.5B to 3B and 7B, Graph-                                                                                                a stronger starting point, its overall performance ceiling
R1 achieves steadily higher F1 scores: 40.09, 51.26, and                                                                                                appears slightly lower.
57.82. Moreover, its gap over other RL-enhanced baselines
                                                                                                                                                        Comparison with Different RL Algorithms. Figure 5f
such as Search-R1 and R1-Searcher becomes increasingly
                                                                                                                                                        compares different RL strategies. GRPO significantly out-
evident. This shows that larger models better exploit the
                                                                                                                                                        performs REINFORCE++ (Hu et al., 2025) and PPO (Schul-
synergy between graph structures and RL.
                                                                                                                                                        man et al., 2017), achieving the highest F1. This confirms
                                                                                                                                                        that GRPO facilitates more stable training and stronger
5.3. Ablation Study and Comparative Analysis (RQ2)                                                                                                      multi-turn graph reasoning, making it a favorable choice for
Figures 6 shows an ablation study and comparative analysis.                                                                                             training agentic GraphRAG models.

Ablation Study. We remove three core components of                                                                                                      5.4. Analysis of Graph-R1’s Construction Cost (RQ3)
Graph-R1: knowledge construction (K.C.), multi-turn inter-
action (M.I.), and reinforcement learning (R.L.), to assess                                                                                             As shown in Table 6a, we utilize metrics: time per 1K tokens
their individual contributions. As shown in Figure 5a, re-                                                                                              (TP1KT), cost per 1M tokens (CP1MT), number of nodes &
moving any module leads to performance degradation.                                                                                                     edges, time per query (TPQ), cost per 1K queries (CP1KQ),
                                                                                                                                                        and final F1 score.
Comparison with Different Knowledge Representations.
As shown in Figures 4 and 5b, models without external                                                                                                   Construction Cost. Graph-R1 requires only 5.69 seconds

                                                                                                                                            7
                                        Graph-R1: Towards Agentic GraphRAG Framework via End-to-end Reinforcement Learning
                                                                                                                                                                                                     Overall
                                                                                                                                                                                                            100
                                                                    Knowledge Construction                      Retrieval & Generation                                          Factuality                 90 Compre-
                                                                                                                                                                                                         82.4
                                                                                                                                                                                                         80
                                                                                                                                                                                                                hensiveness
                            Method                                                                                                                                              86.6                  70 83.2
                                                            TP1KT CP1MT #Node                          #Edge    TPQ CP1KQ                      F1                                             70.3
                                                                                                                                                                                     74.3            60
                                                                                                                                                                                              59.2 5061.470.1
                                                                                                                                                                                         59.4
                            NaiveGeneration                       0s            0$          -       -           3.7 s         0.16 $          17.0                                               40
                                                                                                                                                                   Logical                    41.1 60.972.0 84.8Knowledge-
                            StandardRAG                           0s            0$          -       -           4.1 s         1.35 $          22.3                Coherence88.5 78.8 65.3 45.7                           ability
                                                                                                                                                                                                  51.7          58.8
                            GraphRAG                            8.04 s        3.35 $      7,771   4,863         7.4 s         3.97 $          16.0                                                                 70.5
                                                                                                                                                                                                         67.5
                            LightRAG                            6.84 s        4.07 $     59,197 24,596          12.2 s        8.11 $          16.6
                                                                                                                                                                                                         80.3             86.9
                            PathRAG                             6.84 s        4.07 $     59,197 24,596          15.8 s        8.28 $          12.4                              Diversity                                 Correctness
                            HippoRAG2                           3.25 s        1.26 $     11,819 40,654          8.8 s         7.68 $          16.3                                                       95.2
                            HyperGraphRAG                       6.76 s        4.14 $     173,575 114,426        9.6 s         8.76 $          21.1                                                 Relevance
                                                                                                                                                                           NaiveGeneration         R1 (7B)                       Search-R1 (7B)
                            Graph-R1 (7B) (ours)                5.69 s        2.81 $     120,499 98,073         7.0 s          0$             65.0                         StandardRAG             R1-Searcher (7B)              Graph-R1 (7B) (ours)
                                                                                                                                                                           HyperGraphRAG

                                                                                       (a)                                                                                                               (b)
                                                           Figure 6. (a) Time & Cost Comparisons on 2Wiki. (b) Generation Evaluations.

                    3000                                                                        5.0                                                                        70
                               R1-Searcher (3B)                                                                                     R1-Searcher (3B)                                                            Graph-R1 (ours) (7B)
                               Search-R1 (3B)                                                   4.5                                 Search-R1 (3B)
                               Graph-R1 (3B) (Ours)                                                                                 Graph-R1 (3B) (Ours)                   60                                       Graph-R1 (ours) (3B)
                    2500
                                                                                                4.0                                                                        50
                                                                                                                                                                                                                                             Search-R1 (7B)




  Response Length
                                                                                                                                                                                                                      StandardRAG             R1-Searcher (7B)
                                                                                                                                                                                                                                           Search-R1 (3B)
                    2000                                                                        3.5                                                                                      Graph-R1 (ours) (1.5B) R1-Searcher (1.5B) R1-Searcher (3B)
                                                                                                                                                                           40
                                                                                                                                                                F1 Score
                                                                                                                                                                                            R1 (7B)                                 HyperGraphRAG
                                                                                        Turns
                                                                                                                                                                                                                 Search-R1 (1.5B)
                                                                                                3.0                                                                                    NaiveGeneration        GraphRAG            HippoRAG2
                    1500                                                                                                                                                   30      SFT (7B)                                             LightRAG
                                                                                                2.5                                                                                                   R1 (3B)
                                                                                                                                                                                                                   StandardRAG (7B)
                                                                                                                                                                                                                                    PathRAG
                                                                                                                                                                                 SFT (3B) R1 (1.5B)
                                                                                                2.0                                                                        20       NaiveGeneration (7B)             StandardRAG (3B)
                                                                                                                                                                                   SFT (1.5B)
                    1000                                                                                                                                                               NaiveGeneration (3B)      StandardRAG (1.5B)
                                                                                                1.5                                                                        10
                                                                                                                                                                                   NaiveGeneration (1.5B)
                     5000                                                                       1.00   5   10   15       20    25      30       35         40              00        250 500 750 1000 1250 1500 1750 2000
                               5      10       15     20   25     30     35     40
                                         Step                                                                      Step                                                                   Average Content Length
                               (a) Response Length                                                     (b) Turns of Interaction                                                     (c) Efficiency Comparison
                                        Figure 7. Step-wise response length & turns of interaction, and efficiency comparison on HotpotQA.


and $2.81 per 1K tokens for knowledge construction, lower                                                                 5.6. Analysis of Graph-R1’s Generation Quality (RQ5)
than GraphRAG (8.04s, $3.35) and HyperGraphRAG (6.76s,
                                                                                                                          As shown in Figure 6b, we evaluate the generation quality
$4.14). Generating over 120K nodes and 98K edges, Graph-
                                                                                                                          in seven dimensions and present a case study in Table 4.
R1 maintains a semantically rich structure.
                                                                                                                          High-Quality Generation Performance. Graph-R1 out-
Generation Cost. By leveraging end-to-end RL and lo-
                                                                                                                          performs all RL-based baselines and achieves generation
calized knowledge retrieval, Graph-R1 achieves not only
                                                                                                                          quality comparable to GPT-4o-mini-based methods like Hy-
the best F1 but also a response time of 7.0s per query and
                                                                                                                          perGraphRAG, with strong results in Correctness (86.9),
a generation cost of $0, outperforming baselines such as
                                                                                                                          Relevance (95.2), and Logical Coherence (88.5).
HyperGraphRAG (9.6s, $8.76), highlighting its superior
potential for real-world deployment.                                                                                      RL Bridges the Gap Between Graph & Language. Hy-
                                                                                                                          perGraphRAG performs similarly to StandardRAG, indicat-
5.5. Analysis of Graph-R1’s Retrieval Efficiency (RQ4)                                                                    ing limited gains from graph structure alone. In contrast,
                                                                                                                          Graph-R1 achieves a much higher Overall score (82.4 vs.
As shown in Figure 7, to evaluate Graph-R1’s retrieval effi-                                                              70.3) than Search-R1, showing that graph-based reasoning
ciency, we analyze it from (a) response length, (b) number of                                                             becomes truly effective when combined with RL.
interaction turns, and (c) performance with average retrieval
content lengths.
                                                                                                                          6. Conclusion
Tendency toward More Concise Thinking and Adequate
Interaction. As shown in Figures 7a and 7b, Graph-R1                                                                      In this work, we introduce Graph-R1, the agentic
generates shorter responses and conducts more interaction                                                                 GraphRAG framework powered by end-to-end RL. By in-
turns, averaging around 1200-1500 tokens and 2.3-2.5 turns,                                                               troducing lightweight knowledge hypergraph construction
leading to more stable and accurate retrieval.                                                                            and modeling retrieval as a multi-turn interaction process,
                                                                                                                          Graph-R1 bridges graph-structured knowledge with natural
Balancing Performance and Retrieved Content Length.                                                                       language generation. A unified reward mechanism enables
As shown in Figure 7c, Graph-R1 achieves the highest F1                                                                   outcome-directed reasoning. Experiments across six bench-
scores with a moderate amount of average retrieved content                                                                marks demonstrate Graph-R1’s superiority in accuracy, re-
compared to other methods, balancing input length and                                                                     trieval efficiency, and generation quality.
performance through its multi-turn interaction strategy.

                                                                                                                     8
                Graph-R1: Towards Agentic GraphRAG Framework via End-to-end Reinforcement Learning

Acknowledgments                                                        tion Processing Systems, volume 38, pp. 46375–46408.
                                                                       Curran Associates, Inc., 2025.
This work is supported by the National Natural Science
Foundation of China (Grant No. 62473271, Grant No.                   Feng, Y., Hu, H., Ying, S., Hou, X., Liu, S., Yang, M.,
62176026, and Grant No. 62406036) and the Fundamen-                    Li, J., Du, S., Zheng, N., Hu, H., and Gao, Y. Hyper-
tal Research Funds for the Beijing University of Posts and             rag: combating llm hallucinations using hypergraph-
Telecommunications (Grant No. 2025AI4S03). We also ac-                 driven retrieval-augmented generation. Nature Com-
knowledge the support from the Engineering Research Cen-               munications, 2026a. ISSN 2041-1723. doi: 10.1038/
ter of Information Networks, Ministry of Education, China.             s41467-026-71411-1. URL https://doi.org/10.
This work is also supported by the National Research Foun-             1038/s41467-026-71411-1.
dation, Singapore, under its Frontier Competitive Research
Programme (NRF-F-CRP-2024-0005). Any opinions, find-                 Feng, Y., Luo, H., Feng, L., Zhao, S., and Luu, A. T.
ings and conclusions or recommendations expressed in this              From stimuli to minds: Enhancing psychological rea-
material are those of the authors and do not reflect the views         soning in llms via bilateral reinforcement learning. Pro-
of National Research Foundation, Singapore.                            ceedings of the AAAI Conference on Artificial Intel-
                                                                       ligence, 40(1):274–282, Mar. 2026b. doi: 10.1609/
Impact Statement                                                       aaai.v40i1.36988. URL https://ojs.aaai.org/
                                                                       index.php/AAAI/article/view/36988.
This work poses no significant ethical concerns, as it relies
solely on publicly available datasets, and its broader soci-         Gao, Y., Xiong, Y., Gao, X., Jia, K., Pan, J., Bi, Y., Dai, Y.,
etal impact is expected to be positive by advancing reliable           Sun, J., Wang, M., and Wang, H. Retrieval-augmented
and structured knowledge-grounded reasoning for retrieval-             generation for large language models: A survey, 2024.
augmented generation systems.                                          URL https://arxiv.org/abs/2312.10997.

References                                                           Gao, Y., Xiong, Y., Zhong, Y., Bi, Y., Xue, M., and
                                                                      Wang, H. Synergizing rag and reasoning: A system-
Chen, B., Guo, Z., Yang, Z., Chen, Y., Chen, J., Liu, Z.,              atic review, 2025. URL https://arxiv.org/abs/
  Shi, C., and Yang, C. Pathrag: Pruning graph-based                   2504.15909.
  retrieval augmented generation with relational paths. Pro-
  ceedings of the AAAI Conference on Artificial Intelli-             Guo, D., Yang, D., Zhang, H., Song, J., Wang, P., Zhu,
  gence, 40(36):30183–30191, Mar. 2026. doi: 10.1609/                  Q., Xu, R., Zhang, R., Ma, S., Bi, X., et al. Deepseek-
  aaai.v40i36.40268. URL https://ojs.aaai.org/                         r1 incentivizes reasoning in llms through reinforcement
  index.php/AAAI/article/view/40268.                                   learning. Nature, 645(8081):633–638, 2025a.

Chen, J., Xiao, S., Zhang, P., Luo, K., Lian, D., and                Guo, Z., Xia, L., Yu, Y., Ao, T., and Huang, C. Ligh-
  Liu, Z. Bge m3-embedding: Multi-lingual, multi-                      tRAG: Simple and fast retrieval-augmented genera-
  functionality, multi-granularity text embeddings through             tion. In Christodoulopoulos, C., Chakraborty, T.,
  self-knowledge distillation, 2023.                                   Rose, C., and Peng, V. (eds.), Findings of the Asso-
                                                                       ciation for Computational Linguistics: EMNLP 2025,
Dong, J., An, S., Yu, Y., Zhang, Q.-W., Luo, L., Huang, X.,            pp. 10746–10761, Suzhou, China, November 2025b. As-
 Wu, Y., Yin, D., and Sun, X. Youtu-graphrag: Vertically               sociation for Computational Linguistics. ISBN 979-8-
  unified agents for graph retrieval-augmented complex                 89176-335-7. doi: 10.18653/v1/2025.findings-emnlp.
  reasoning, 2025. URL https://arxiv.org/abs/                          568. URL https://aclanthology.org/2025.
  2508.19855.                                                          findings-emnlp.568/.

Edge, D., Trinh, H., Cheng, N., Bradley, J., Chao, A.,               Gutiérrez, B. J., Shu, Y., Qi, W., Zhou, S., and Su,
  Mody, A., Truitt, S., Metropolitansky, D., Ness, R. O.,             Y. From RAG to memory: Non-parametric contin-
  and Larson, J. From local to global: A graph rag ap-                 ual learning for large language models. In Singh, A.,
  proach to query-focused summarization, 2025. URL                     Fazel, M., Hsu, D., Lacoste-Julien, S., Berkenkamp,
  https://arxiv.org/abs/2404.16130.                                    F., Maharaj, T., Wagstaff, K., and Zhu, J. (eds.), Pro-
                                                                       ceedings of the 42nd International Conference on Ma-
Feng, L., Xue, Z., Liu, T., and An, B. Group-in-group pol-             chine Learning, volume 267 of Proceedings of Machine
  icy optimization for llm agent training. In Belgrave, D.,           Learning Research, pp. 21497–21515. PMLR, 13–19 Jul
  Zhang, C., Lin, H., Pascanu, R., Koniusz, P., Ghassemi,              2025. URL https://proceedings.mlr.press/
  M., and Chen, N. (eds.), Advances in Neural Informa-                v267/gutierrez25a.html.

                                                                 9
                 Graph-R1: Towards Agentic GraphRAG Framework via End-to-end Reinforcement Learning

Ho, X., Duong Nguyen, A.-K., Sugawara, S., and Aizawa,                    2019. doi: 10.1162/tacl_a_00276. URL https://
 A. Constructing a multi-hop QA dataset for compre-                       aclanthology.org/Q19-1026/.
  hensive evaluation of reasoning steps. In Scott, D.,
  Bel, N., and Zong, C. (eds.), Proceedings of the 28th                 Lee, M.-C., Zhu, Q., Mavromatis, C., Han, Z., Adeshina,
 International Conference on Computational Linguis-                       S., Ioannidis, V. N., Rangwala, H., and Faloutsos, C.
  tics, pp. 6609–6625, Barcelona, Spain (Online), De-                     HybGRAG: Hybrid retrieval-augmented generation on
  cember 2020. International Committee on Computa-                        textual and relational knowledge bases. In Che, W.,
  tional Linguistics. doi: 10.18653/v1/2020.coling-main.                  Nabende, J., Shutova, E., and Pilehvar, M. T. (eds.), Pro-
  580. URL https://aclanthology.org/2020.                                 ceedings of the 63rd Annual Meeting of the Association
  coling-main.580/.                                                       for Computational Linguistics (Volume 1: Long Papers),
                                                                          pp. 879–893, Vienna, Austria, July 2025. Association
Hu, J., Liu, J. K., Xu, H., and Shen, W. Reinforce++:                     for Computational Linguistics. ISBN 979-8-89176-251-
  Stabilizing critic-free policy optimization with global ad-             0. doi: 10.18653/v1/2025.acl-long.43. URL https:
 vantage normalization, 2025. URL https://arxiv.                          //aclanthology.org/2025.acl-long.43/.
  org/abs/2501.03262.
                                                                        Lewis, P., Perez, E., Piktus, A., Petroni, F., Karpukhin, V.,
Jiang, Y., Wang, J., Shen, Z., Lin, Z., Wang, J., Yang, Y., Dai,          Goyal, N., Küttler, H., Lewis, M., Yih, W.-t., Rocktäschel,
   K., and Luo, H. Rethinking scientific modeling: Toward                 T., Riedel, S., and Kiela, D. Retrieval-augmented gener-
   physically consistent and simulation-executable program-               ation for knowledge-intensive nlp tasks. In Larochelle,
   matic generation, 2026. URL https://arxiv.org/                         H., Ranzato, M., Hadsell, R., Balcan, M., and Lin, H.
   abs/2602.07083.                                                        (eds.), Advances in Neural Information Processing Sys-
Jin, B., Zeng, H., Yue, Z., Yoon, J., Arik, S. O., Wang, D.,              tems, volume 33, pp. 9459–9474. Curran Associates, Inc.,
   Zamani, H., and Han, J. Search-r1: Training LLMs to                    2020.
   reason and leverage search engines with reinforcement
                                                                        Liang, L., Bo, Z., Gui, Z., Zhu, Z., Zhong, L., Zhao, P.,
   learning. In Second Conference on Language Modeling,
                                                                          Sun, M., Zhang, Z., Zhou, J., Chen, W., Zhang, W., and
   2025a. URL https://openreview.net/forum?
                                                                          Chen, H. Kag: Boosting llms in professional domains via
   id=Rwhi91ideu.
                                                                          knowledge augmented generation. In Companion Pro-
Jin, J., Zhu, Y., Dou, Z., Dong, G., Yang, X., Zhang,                     ceedings of the ACM on Web Conference 2025, WWW
   C., Zhao, T., Yang, Z., and Wen, J.-R. Flashrag: A                     ’25, pp. 334–343, New York, NY, USA, 2025. Associa-
   modular toolkit for efficient retrieval-augmented gener-               tion for Computing Machinery. ISBN 9798400713316.
   ation research. In Companion Proceedings of the ACM                    doi: 10.1145/3701716.3715240. URL https://doi.
   on Web Conference 2025, WWW ’25, pp. 737–740,                          org/10.1145/3701716.3715240.
   New York, NY, USA, 2025b. Association for Com-
   puting Machinery. ISBN 9798400713316. doi: 10.                       Lin, Z., Tan, Y., Chen, J., Zhang, H., Chen, C., Wang, S.,
  1145/3701716.3715313. URL https://doi.org/                              and Yang, C. Unified heterogeneous hypergraph construc-
   10.1145/3701716.3715313.                                               tion for incomplete multimedia recommendation. ACM
                                                                          Transactions on Information Systems, 43(5):1–31, 2025.
Joshi, M., Choi, E., Weld, D., and Zettlemoyer, L. Trivi-
  aQA: A large scale distantly supervised challenge dataset             Liu, H., Wang, Z., Chen, X., Li, Z., Xiong, F., Yu, Q.,
  for reading comprehension. In Barzilay, R. and Kan,                     and Zhang, W. HopRAG: Multi-hop reasoning for
  M.-Y. (eds.), Proceedings of the 55th Annual Meet-                      logic-aware retrieval-augmented generation. In Che, W.,
  ing of the Association for Computational Linguistics                    Nabende, J., Shutova, E., and Pilehvar, M. T. (eds.),
  (Volume 1: Long Papers), pp. 1601–1611, Vancouver,                      Findings of the Association for Computational Linguis-
  Canada, July 2017. Association for Computational Lin-                   tics: ACL 2025, pp. 1897–1913, Vienna, Austria, July
  guistics. doi: 10.18653/v1/P17-1147. URL https:                         2025. Association for Computational Linguistics. ISBN
  //aclanthology.org/P17-1147/.                                           979-8-89176-256-5. doi: 10.18653/v1/2025.findings-acl.
                                                                          97. URL https://aclanthology.org/2025.
Kwiatkowski, T., Palomaki, J., Redfield, O., Collins, M.,                 findings-acl.97/.
 Parikh, A., Alberti, C., Epstein, D., Polosukhin, I.,
 Devlin, J., Lee, K., Toutanova, K., Jones, L., Kel-                    Liu, W., Luo, H., Lin, X., Liu, H., Shen, T., Wang, J., Mao,
 cey, M., Chang, M.-W., Dai, A. M., Uszkoreit, J., Le,                    R., and Cambria, E. Prompt-r1: Collaborative automatic
 Q., and Petrov, S. Natural questions: A benchmark                        prompting framework via end-to-end reinforcement learn-
 for question answering research. Transactions of the                     ing, 2026. URL https://arxiv.org/abs/2511.
 Association for Computational Linguistics, 7:452–466,                    01016.

                                                                   10
                Graph-R1: Towards Agentic GraphRAG Framework via End-to-end Reinforcement Learning

Luo, H., E, H., Yang, Y., Yao, T., Guo, Y., Tang, Z., Zhang,           Okazaki, N. (eds.), Proceedings of the 61st Annual Meet-
  W., Peng, S., Wan, K., Song, M., Lin, W., Zhu, Y., and               ing of the Association for Computational Linguistics (Vol-
  Luu, A. T. Text2nkg: Fine-grained n-ary relation extrac-             ume 1: Long Papers), pp. 9802–9822, Toronto, Canada,
  tion for n-ary relational knowledge graph construction.              July 2023. Association for Computational Linguistics.
  In Globerson, A., Mackey, L., Belgrave, D., Fan, A., Pa-             doi: 10.18653/v1/2023.acl-long.546. URL https:
  quet, U., Tomczak, J., and Zhang, C. (eds.), Advances in             //aclanthology.org/2023.acl-long.546/.
  Neural Information Processing Systems, volume 37, pp.
  27417–27439. Curran Associates, Inc., 2024.                        OpenAI, :, Hurst, A., Lerer, A., Goucher, A. P., Perelman,
                                                                      A., Ramesh, A., Clark, A., Ostrow, A., Welihinda, A.,
Luo, H., E, H., Chen, G., Zheng, Y., Wu, X., Guo, Y., Lin,             Hayes, A., Radford, A., et al. Gpt-4o system card, 2024a.
  Q., Feng, Y., Kuang, Z., Song, M., Zhu, Y., and Luu,                 URL https://arxiv.org/abs/2410.21276.
  A. T. Hypergraphrag: Retrieval-augmented generation
  via hypergraph-structured knowledge representation. In             OpenAI, :, Jaech, A., Kalai, A., Lerer, A., Richardson, A.,
  Belgrave, D., Zhang, C., Lin, H., Pascanu, R., Koniusz, P.,          El-Kishky, A., Low, A., Helyar, A., Madry, A., Beutel,
  Ghassemi, M., and Chen, N. (eds.), Advances in Neural               A., Carney, A., et al. Openai o1 system card, 2024b. URL
  Information Processing Systems, volume 38, pp. 152206–               https://arxiv.org/abs/2412.16720.
  152234. Curran Associates, Inc., 2025a.
Luo, H., E, H., Guo, Y., Lin, Q., Wu, X., Mu, X., Liu, W.,           Qwen, :, Yang, A., Yang, B., Zhang, B., Hui, B., Zheng, B.,
  Song, M., Zhu, Y., and Luu, A. T. KBQA-o1: Agentic                  Yu, B., Li, C., Liu, D., Huang, F., Wei, H., et al. Qwen2.5
  knowledge base question answering with Monte Carlo                  technical report, 2025. URL https://arxiv.org/
  tree search. In Singh, A., Fazel, M., Hsu, D., Lacoste-             abs/2412.15115.
  Julien, S., Berkenkamp, F., Maharaj, T., Wagstaff, K., and
                                                                     Schulman, J., Wolski, F., Dhariwal, P., Radford, A.,
  Zhu, J. (eds.), Proceedings of the 42nd International Con-
                                                                       and Klimov, O. Proximal policy optimization algo-
  ference on Machine Learning, volume 267 of Proceedings
                                                                       rithms, 2017. URL https://arxiv.org/abs/
  of Machine Learning Research, pp. 41177–41199. PMLR,
                                                                       1707.06347.
  13–19 Jul 2025b. URL https://proceedings.
  mlr.press/v267/luo25d.html.
                                                                     Shao, Z., Wang, P., Zhu, Q., Xu, R., Song, J., Bi, X.,
Luo, L., Zhao, Z., Haffari, R., Phung, D., Gong, C., and               Zhang, H., Zhang, M., Li, Y. K., Wu, Y., and Guo,
  Pan, S. Gfm-rag: Graph foundation model for retrieval                D. Deepseekmath: Pushing the limits of mathemat-
  augmented generation. In Belgrave, D., Zhang, C., Lin,               ical reasoning in open language models, 2024. URL
  H., Pascanu, R., Koniusz, P., Ghassemi, M., and Chen, N.             https://arxiv.org/abs/2402.03300.
  (eds.), Advances in Neural Information Processing Sys-
  tems, volume 38, pp. 36371–36405. Curran Associates,               Song, H., Jiang, J., Min, Y., Chen, J., Chen, Z., Zhao, W. X.,
  Inc., 2025c.                                                         Fang, L., and Wen, J.-R. R1-searcher: Incentivizing the
                                                                       search capability in llms via reinforcement learning, 2025.
Luo, L., Zhao, Z., Liu, J., Qiu, Z., Dong, J., Panev, S.,              URL https://arxiv.org/abs/2503.05592.
  Gong, C., Vu, T.-T., Haffari, G., Phung, D., Liew, A.
  W.-C., and Pan, S. G-reasoner: Foundation models for               Trivedi, H., Balasubramanian, N., Khot, T., and Sabharwal,
  unified reasoning over graph-structured knowledge. In                A. MuSiQue: Multihop questions via single-hop ques-
  The Fourteenth International Conference on Learning                  tion composition. Transactions of the Association for
  Representations, 2026. URL https://openreview.                       Computational Linguistics, 10:539–554, 2022. doi: 10.
  net/forum?id=zJm9nmoahk.                                             1162/tacl_a_00475. URL https://aclanthology.
Ma, P., Zhuang, X., Xu, C., Jiang, X., Chen, R., and Guo, J.           org/2022.tacl-1.31/.
 Sql-r1: Training natural language to sql reasoning model
                                                                     Wang, J. and Han, J. PropRAG: Guiding retrieval with
 by reinforcement learning. In Belgrave, D., Zhang, C.,
                                                                      beam search over proposition paths. In Christodoulopou-
 Lin, H., Pascanu, R., Koniusz, P., Ghassemi, M., and
                                                                      los, C., Chakraborty, T., Rose, C., and Peng, V.
 Chen, N. (eds.), Advances in Neural Information Pro-
                                                                      (eds.), Proceedings of the 2025 Conference on Em-
 cessing Systems, volume 38, pp. 174505–174537. Curran
                                                                      pirical Methods in Natural Language Processing, pp.
 Associates, Inc., 2025.
                                                                      6212–6227, Suzhou, China, November 2025. Asso-
Mallen, A., Asai, A., Zhong, V., Das, R., Khashabi, D.,               ciation for Computational Linguistics. ISBN 979-
 and Hajishirzi, H. When not to trust language mod-                   8-89176-332-6. doi: 10.18653/v1/2025.emnlp-main.
 els: Investigating effectiveness of parametric and non-              317. URL https://aclanthology.org/2025.
 parametric memories. In Rogers, A., Boyd-Graber, J., and             emnlp-main.317/.

                                                                11
               Graph-R1: Towards Agentic GraphRAG Framework via End-to-end Reinforcement Learning

Wang, J., Fu, J., Wang, R., Song, L., and Bian, J. Pike-        Yang, A., Li, A., Yang, B., Zhang, B., Hui, B., Zheng,
 rag: specialized knowledge and rationale augmented gen-          B., Yu, B., Gao, C., Huang, C., Lv, C., et al. Qwen3
 eration, 2025a. URL https://arxiv.org/abs/                       technical report, 2025a. URL https://arxiv.org/
 2501.11551.                                                      abs/2505.09388.
Wang, N., Han, X., Singh, J., Ma, J., and Chaudhary,            Yang, C., Wu, X., Lin, X., Xu, C., Jiang, X., Sun, Y., Li, J.,
 V. CausalRAG: Integrating causal graphs into retrieval-          Xiong, H., and Guo, J. Graphsearch: An agentic deep
 augmented generation. In Che, W., Nabende, J., Shutova,          searching workflow for graph retrieval-augmented gen-
 E., and Pilehvar, M. T. (eds.), Findings of the As-              eration, 2025b. URL https://arxiv.org/abs/
 sociation for Computational Linguistics: ACL 2025,               2509.22009.
 pp. 22680–22693, Vienna, Austria, July 2025b. As-
 sociation for Computational Linguistics. ISBN 979-             Yang, Z., Qi, P., Zhang, S., Bengio, Y., Cohen, W.,
 8-89176-256-5. doi: 10.18653/v1/2025.findings-acl.               Salakhutdinov, R., and Manning, C. D. HotpotQA: A
 1165. URL https://aclanthology.org/2025.                         dataset for diverse, explainable multi-hop question an-
 findings-acl.1165/.                                              swering. In Riloff, E., Chiang, D., Hockenmaier, J.,
                                                                  and Tsujii, J. (eds.), Proceedings of the 2018 Confer-
Wu, J., Zhu, J., Qi, Y., Chen, J., Xu, M., Menolascina, F.,       ence on Empirical Methods in Natural Language Pro-
 Jin, Y., and Grau, V. Medical graph RAG: Evidence-               cessing, pp. 2369–2380, Brussels, Belgium, October-
 based medical large language model via graph retrieval-          November 2018. Association for Computational Lin-
 augmented generation. In Che, W., Nabende, J., Shutova,          guistics. doi: 10.18653/v1/D18-1259. URL https:
 E., and Pilehvar, M. T. (eds.), Proceedings of the 63rd          //aclanthology.org/D18-1259/.
 Annual Meeting of the Association for Computational Lin-
 guistics (Volume 1: Long Papers), pp. 28443–28467, Vi-         Zhang, Y., Li, Y., Cui, L., Cai, D., Liu, L., Fu, T., Huang, X.,
 enna, Austria, July 2025. Association for Computational          Zhao, E., Zhang, Y., Chen, Y., Wang, L., Luu, A. T.,
 Linguistics. ISBN 979-8-89176-251-0. doi: 10.18653/v1/           Bi, W., Shi, F., and Shi, S. Siren’s song in the ai
 2025.acl-long.1381. URL https://aclanthology.                    ocean: A survey on hallucination in large language mod-
 org/2025.acl-long.1381/.                                         els. Computational Linguistics, 51(4):1373–1418, 12
                                                                  2025. ISSN 0891-2017. doi: 10.1162/COLI.a.16. URL
Wu, X. A comprehensive survey on learning from rewards            https://doi.org/10.1162/COLI.a.16.
 for large language models: Reward models and learn-
 ing strategies. In Christodoulopoulos, C., Chakraborty,        Zhao, W. X., Zhou, K., Li, J., Tang, T., Wang, X., Hou, Y.,
 T., Rose, C., and Peng, V. (eds.), Findings of the Asso-         Min, Y., Zhang, B., Zhang, J., Dong, Z., Du, Y., Yang, C.,
 ciation for Computational Linguistics: EMNLP 2025,               Chen, Y., Chen, Z., Jiang, J., Ren, R., Li, Y., Tang, X.,
 pp. 17847–17875, Suzhou, China, November 2025. As-               Liu, Z., Liu, P., Nie, J.-Y., and Wen, J.-R. A survey of
 sociation for Computational Linguistics. ISBN 979-8-             large language models, 2025a. URL https://arxiv.
 89176-335-7. doi: 10.18653/v1/2025.findings-emnlp.               org/abs/2303.18223.
 970. URL https://aclanthology.org/2025.
                                                                Zhao, Y., Zhu, J., Guo, Y., He, K., and Li, X. E2graphrag:
 findings-emnlp.970/.
                                                                  Streamlining graph-based rag for high efficiency and
Xiao, Y., Dong, J., Zhou, C., Dong, S., Zhang, Q., Yin, D.,       effectiveness, 2025b. URL https://arxiv.org/
  Sun, X., and Huang, X. Graphrag-bench: Challenging              abs/2505.24226.
  domain-specific reasoning for evaluating graph retrieval-
                                                                Zheng, Y., Zhang, R., Zhang, J., Ye, Y., and Luo, Z. Lla-
  augmented generation, 2025. URL https://arxiv.
                                                                  maFactory: Unified efficient fine-tuning of 100+ language
  org/abs/2506.02404.
                                                                  models. In Cao, Y., Feng, Y., and Xiong, D. (eds.),
Xu, D., Chen, W., Peng, W., Zhang, C., Xu, T.,                    Proceedings of the 62nd Annual Meeting of the Asso-
  Zhao, X., Wu, X., Zheng, Y., Wang, Y., and Chen,                ciation for Computational Linguistics (Volume 3: Sys-
  E. Large language models for generative informa-                tem Demonstrations), pp. 400–410, Bangkok, Thailand,
  tion extraction: a survey. Front. Comput. Sci., 18(6),          August 2024. Association for Computational Linguis-
  November 2024. ISSN 2095-2228. doi: 10.1007/                    tics. doi: 10.18653/v1/2024.acl-demos.38. URL https:
  s11704-024-40555-y. URL https://doi.org/10.                     //aclanthology.org/2024.acl-demos.38/.
 1007/s11704-024-40555-y.
                                                                Zhuang, L., Chen, S., Xiao, Y., Zhou, H., Zhang, Y.,
Xu, T., Zheng, H., Li, C., Chen, H., Liu, Y., Chen, R.,           Chen, H., Zhang, Q., and Huang, X. Linearrag: Lin-
  and Sun, L. Noderag: Structuring graph-based rag with           ear graph retrieval augmented generation on large-scale
  heterogeneous nodes, 2025. URL https://arxiv.                   corpora, 2025. URL https://arxiv.org/abs/
  org/abs/2504.11544.                                             2510.10114.

                                                           12
                           Graph-R1: Towards Agentic GraphRAG Framework via End-to-end Reinforcement Learning

Appendix
A. Prompts Used in Graph-R1
A.1. Knowledge HyperGraph Construction Prompt
As shown in Figure 8, we use the same n-ary relation-extraction prompt as HyperGraphRAG (Luo et al., 2025a). Moreover,
we streamline knowledge-hypergraph construction by skipping confidence-score calculations and adopting a simpler
semantic-retrieval method, reducing construction costs while maintaining equivalent knowledge-representation.
       -Goal-
       Given a text document that is potentially relevant to this activity and a list of entity types, identify all entities of those types from the text and all relationships among the identified entities.
       Use {language} as output language.

       -Steps-
       1. Divide the text into several complete knowledge segments. For each knowledge segment, extract the following information:
       -- knowledge_segment: A sentence that describes the context of the knowledge segment.
       Format each knowledge segment as ("hyper-relation"{tuple_delimiter}<knowledge_segment>)

       2. Identify all entities in each knowledge segment. For each identified entity, extract the following information:
       - entity_name: Name of the entity, use same language as input text. If English, capitalized the name.
       - entity_type: Type of the entity.
       - entity_description: Comprehensive description of the entity's attributes and activities.
       Format each entity as ("entity"{tuple_delimiter}<entity_name>{tuple_delimiter}<entity_type>{tuple_delimiter}<entity_description>)

       3. Return output in {language} as a single list of all the entities and relationships identified in steps 1 and 2. Use **{record_delimiter}** as the list delimiter.

       4. When finished, output {completion_delimiter}

       ######################
       -Examples-
       ######################
       {examples}

       #############################
       -Real Data-
       ######################
       Text: {input_text}
       ######################



                                                                  Figure 8. Prompt for n-ary relation extraction πext in Equation 4.


A.2. Agentic Knowledge Reasoning Prompt
The initial knowledge-reasoning prompt has been shown in Table 1. Through several rounds of interaction with the
environment, the Graph-R1 agent keeps adding information, readying the prompt for the next exchange. As shown in
Figure 9, we present a case of the final prompt produced by the full agentic knowledge-reasoning process.
       <|im_start|>system
       You are a helpful assistant.
        <|im_end|>
       <|im_start|>user
       Answer the given question. You can query from knowledge base provided to you to answer the question. You can query knowledge as many times as you want.
       You must first conduct reasoning inside <think>...</think>. If you need to query knowledge, you can set a query statement between <query>...</query> to query from knowledge base after <think>...</think>.
       When you have the final answer, you can output the answer inside <answer>...</answer>.

       Output format for query:
       <think>
       ...
       </think>
       <query>
       ...
       </query>

       Output format for answer:
       <think>
       ...
       </think>
       <answer>
       ...
       </answer>
       Question: Who is the spouse of the director of film In Memory Of Sergo Ordzhonikidze?<|im_end|>
       <|im_start|>assistant
       <think>
       To answer this question, I need to find out who directed the film \"In Memory Of Sergo Ordzhonikidze\" and then find out who that director's spouse is.
       </think>
       <query>
       {
        \"query\": \"Director of film In Memory Of Sergo Ordzhonikidze\"
       }
       </query><|im_end|><|im_start|>user
       <knowledge>
       {\"results\": [{\"<knowledge>\": \"\\\"In Memory of Sergo Ordzhonikidze is a 1937 Soviet documentary film directed by Dziga Vertov.\\\"\", \"<coherence>\": 1.5}, {\"<knowledge>\": \"\\\"The Harsh Life of Veronica Lambert (also released as
       Five Nights in Hollywood) is a 2009 independent drama film directed and written by Nika Agiashvili.\\\"\", \"<coherence>\": 1.0}, {\"<knowledge>\": \"\\\"Tengiz Abuladze (31 January 1924 \\u2013 6 March 1994) was a Georgian film director,
       screenwriter, theatre teacher and People's Artist of the USSR.\\\"\", \"<coherence>\": 0.5}, {\"<knowledge>\": \"\\\"The film was created in memory of Sergo Ordzhonikidze, who had died in 1937.\\\"\", \"<coherence>\": 0.393},
       {\"<knowledge>\": \"\\\"Leonid Kvinikhidze was a Russian screenwriter and film director who died in St. Petersburg on 13 March 2018.\\\"\", \"<coherence>\": 0.367}, {\"<knowledge>\": \"\\\"The Harsh Life of Veronica Lambert is a 2009
       independent drama film directed and written by Nika Agiashvili.\\\"\", \"<coherence>\": 0.333}, {\"<knowledge>\": \"\\\"Tengiz Abuladze was a Georgian film director, screenwriter, theatre teacher and People's Artist of the USSR.\\\"\",
       \"<coherence>\": 0.333}, {\"<knowledge>\": \"\\\"A Green Story is a 2012 film written and directed by Nika Agiashvili.\\\"\", \"<coherence>\": 0.25}, {\"<knowledge>\": \"\\\"'The Secret of Two Oceans' is a 1956 Soviet drama film directed by
       Konstantine Pipinashvili.\\\"\", \"<coherence>\": 0.2}]}
       </knowledge><|im_end|>
       <|im_start|>assistant
       <think>
       From the knowledge base, I found that \"In Memory Of Sergo Ordzhonikidze\" is a 1937 Soviet documentary film directed by Dziga Vertov. Now, I need to find out who Dziga Vertov's spouse was.
       </think>
       <query>
       {
        \"query\": \"Spouse of Dziga Vertov\"
       }
       </query><|im_end|><|im_start|>user
       <knowledge>
       {\"results\": [{\"<knowledge>\": \"\\\"In Memory of Sergo Ordzhonikidze is a 1937 Soviet documentary film directed by Dziga Vertov.\\\"\", \"<coherence>\": 1.833}, {\"<knowledge>\": \"\\\"Dziga Vertov was a Russian Soviet pioneer
       documentary film and newsreel director, as well as a cinema theorist.\\\"\", \"<coherence>\": 1.167}, {\"<knowledge>\": \"\\\"Yulia Meltzer was the wife of Yakov Dzhugashvili and the daughter-in-law of Joseph Stalin.\\\"\", \"<coherence>\":
       0.5}, {\"<knowledge>\": \"\\\"Vertov's younger brothers Boris Kaufman and Mikhail Kaufman were also noted filmmakers, as was his wife, Yelizaveta Svilova.\\\"\", \"<coherence>\": 0.45}, {\"<knowledge>\": \"\\\"Vadim Abdrashitov has been
       enjoying a happy family life with his wife, Natella Toidze, and their two children, son Oleg (born in 1973) and daughter Naina (born in 1980).\\\"\", \"<coherence>\": 0.333}, {\"<knowledge>\": \"\\\"Alexandra Andreyevna Voronin ('n\\u00e9e'
       Voronina, later Yourieff; 20 August 1905 \\u2014 1 October 1993) was the Soviet wife of Norwegian fascist Vidkun Quisling, the leader of Nasjonal Samling (NS).\\\"\", \"<coherence>\": 0.25}, {\"<knowledge>\": \"\\\"The film was directed by
       Yuli Raizman and Yelizaveta Svilova.\\\"\", \"<coherence>\": 0.2}]}
       </knowledge><|im_end|>
       <|im_start|>assistant
       <think>
       Dziga Vertov's spouse was Yelizaveta Svilova. So, the answer to the question is Yelizaveta Svilova.
       </think>
       <answer>
       Yelizaveta Svilova
       </answer><|im_end|>



                                                             Figure 9. Prompt for agentic knowledge reasoning πθ in Equation 6.


                                                                                                                                      13
                Graph-R1: Towards Agentic GraphRAG Framework via End-to-end Reinforcement Learning

B. Theoretical Proof
B.1. Proof of Proposition 1
Proposition 1. Graph-structured knowledge boosts agent accuracy by richer representation.
Proof. Let the knowledge base K be encoded into two forms: a graph RG and a linear chunk set RC , where RC = g(RG )
is a deterministic transformation that discards edge information. For a query Q and ground-truth answer A⋆ , the agent’s
internal belief at step t is ht . Each step performs retrieval Et (R) and Bayesian update, forming the recurrence:

                                                       ht+1 = f (ht , R).                                                   (14)

Define the Lyapunov function as VR (ht ) = − log P (A⋆ | ht ), measuring how far the agent is from certainty. Its update is:
                                                                    P (Et (R) | A⋆ )
                                       ∆VR (ht ) = − log P                                  .                               (15)
                                                                a P (a | ht )P (Et (R) | a)

Graphs can capture more relevant facts in shorter contexts due to explicit edges, leading to higher information density δR
and more negative ∆VR (ht ) in expectation. Thus, VR (ht ) decreases faster with graphs, indicating faster convergence. From
an information-theoretic view, the mutual information evolves as:

                                 I(A⋆ ; ht+1 | Q) = I(A⋆ ; ht | Q) + I(A⋆ ; Et (R) | ht , Q),                               (16)

and since graphs provide denser evidence, we have IRG (A⋆ ; hT | Q) ≥ IRC (A⋆ ; hT | Q). Then by Fano’s inequality,
                                                   H(A⋆ | Q) − IR (A⋆ ; hT | Q) + 1
                                        Pe (R) ≤                                    ,                                       (17)
                                                              log |A|
which implies Pe (RG ) ≤ Pe (RC ), i.e., Acc(RG ) ≥ Acc(RC ), with strict inequality when the graph contains structural
relations not recoverable from text.
In summary, the graph-structured representation offers higher information density per retrieval, accelerates belief convergence
via Lyapunov descent, and accumulates more mutual information, leading to provably higher answer accuracy.

B.2. Proof of Proposition 2
Proposition 2. Multi-turn interaction with the graph environment improves retrieval efficiency.
Proof. Let the graph-structured knowledge base be denoted by RG , and let A⋆ be the ground-truth answer. Suppose the
retrieval cost is measured by the number of tokens retrieved, and we fix a total budget of B tokens. A single-turn retrieval
strategy selects a fixed token set Estatic of size B, independent of any intermediate reasoning. This leads to a posterior belief
P (A⋆ | Q, Estatic ) and yields total information gain

                              Istatic = I(A⋆ ; Estatic | Q) = H(A⋆ | Q) − H(A⋆ | Q, Estatic ),                              (18)

where Q is the query and H(·) denotes entropy. In contrast, an adaptive multi-turn strategy π divides the budget across
                   PT
T rounds as B = t=1 Bt . At each round t, the agent uses prior evidence Ht−1 = {E1 , . . . , Et−1 } to update its internal
belief ht−1 and selects new evidence Et of size Bt by actively exploring the graph based on current uncertainty. The updated
belief ht is obtained via Bayesian inference, and the entire process forms a dynamic system:

                                                    ht = f (ht−1 , Et , RG ).                                               (19)

To evaluate retrieval progress, we define a Lyapunov-style potential function Vt = H(A⋆ | Q, Ht ), which quantifies the
remaining uncertainty after round t. Each retrieval step reduces entropy by:

                                              Vt−1 − Vt = I(A⋆ ; Et | Q, Ht−1 ),                                            (20)

which is precisely the mutual information from Et given past evidence. Let ρt denote information gain per token at round t:
                                                          I(A⋆ ; Et | Q, Ht−1 )
                                                   ρt =                         ,                                           (21)
                                                                   Bt

                                                                14
                 Graph-R1: Towards Agentic GraphRAG Framework via End-to-end Reinforcement Learning

and define the average information density of the static strategy as:
                                                                  Istatic
                                                           ρstatic =      .                                                (22)
                                                                    B
Since the adaptive agent tailors each Et to the current belief state and selects high-impact graph regions, it is expected that
ρt ≥ ρstatic each round. When the graph allows pruning irrelevant branches via early evidence, this inequality becomes
strict with non-zero probability. Summing over all rounds, the total information gain of the adaptive strategy satisfies:
                                  " T                        #
                                   X
                              Eπ       I(A ; Et | Q, Ht−1 ) = Eπ [I(A⋆ ; HT | Q)] ≥ Istatic ,
                                           ⋆
                                                                                                                           (23)
                                     t=1

with strict inequality under the above conditions. From a Bayesian viewpoint, retrieval efficiency can be seen as how much
uncertainty is reduced per token. Because the adaptive policy achieves a greater entropy reduction under the same budget, or
requires fewer tokens to reach the same posterior certainty, it is strictly more efficient. Moreover, by Fano’s inequality,
                                                     H(A⋆ | Q) − I(A⋆ ; HT | Q) + 1
                                              Pe ≤                                  ,                                             (24)
                                                                log |A|
we conclude that the lower the conditional entropy, the lower the expected error. Therefore, greater mutual information
directly translates into improved answer accuracy.
In conclusion, multi-turn interaction enables the agent to reason over what has already been retrieved, selectively expanding
into the most informative parts of the graph, leading to more efficient and accurate question answering.

B.3. Proof of Proposition 3
Proposition 3. End-to-end RL bridges the gap between graph-based knowledge and language.
Proof. Let GH denote the graph-structured knowledge base, and q a given query. The agent (parameterized by θ) interacts
over multiple steps, forming a trajectory τ = (s1 , a1 , . . . , sT , aT ) where each at is either a graph query or a natural-language
output. The policy induces an answer distribution:
                                                                      X
                                         Pθ (y | q, GH ) =                    πθ (τ | q, GH ).                                     (25)
                                                                 τ : answer(τ )=y

To align graph usage with answer generation, we define a trajectory-level reward:
                                      R(τ ) = rfmt (τ ) + I{rfmt (τ ) = 1} · rans (yT , yq⋆ ) − 1,                                (26)
where rfmt ensures proper structure (e.g., retrieve before answer), and rans measures answer quality. Only valid, grounded
answers receive positive reward. The expected reward is maximized via policy gradient:
                                                     " T                                     #
                                                       X
                                 ∇θ J(θ) ∝ Eτ ∼πθ          ∇θ log πθ (at | st ; GH ) · Â(τ ) ,                        (27)
                                                           t=1

where Â(τ ) derives from R(τ ). Trajectories that retrieve the right subgraph and generate correct answers are reinforced,
linking graph retrieval to accuracy. As training progresses, the expected log-likelihood of the gold answer increases:
                                                      X
                                          Lθ = − log      πθ (τ | q, GH )P (yq⋆ | τ ),                                 (28)
                                                             τ
                                       ⋆
which lower-bounds the ideal log P         (yq⋆ | q, GH ). In the limit, we approach:
                                                   Pθ (· | q, GH ) → P ⋆ (· | q, GH ).                                            (29)
This also manifests as a reduction in conditional entropy:
                                                    Hθ (Y | Q, GH ) < H(Y | Q),                                                   (30)
since ungrounded answers are discouraged and graph-consistent ones are promoted. By Fano’s inequality, lower entropy
implies lower error.
Thus, end-to-end RL not only learns to query the graph but also binds retrieved knowledge to answer generation, effectively
bridging the gap between structure and language.

                                                                     15
                 Graph-R1: Towards Agentic GraphRAG Framework via End-to-end Reinforcement Learning

C. Graph-R1 Algorithm Details
To illustrate the mechanism of Graph-R1, we present its full workflow in Algorithm 1, comprising three key phases: (1)
Hypergraph Construction. An LLM-based extractor πext extracts n-ary relational facts from the corpus K to build a
semantic hypergraph GH = (V, EH , ϕ), where all elements are encoded via Enc(·). (2) Multi-turn Agentic Reasoning.
Given query q, the agent performs reflection, intent selection, and action generation over T steps under policy πθ . Queries
trigger dual-path hypergraph retrieval; answers terminate reasoning. (3) End-to-end RL Optimization. The policy is
optimized using GRPO, guided by format and answer rewards. The objective JGRPO is computed from sampled trajectories
{τi } with clipped advantage-weighted updates.

Algorithm 1 Graph-R1: Agentic GraphRAG via End-to-end RL
Require: Query q, knowledge corpus K = {d1 , . . . , dN }, policy πθ , reward function R(τ )
Ensure: Final answer yq
 1: // 1: Knowledge Hypergraph Construction
 2: Initialize hypergraph GH = (V, EH , ϕ)
 3: for each document d ∈ K do
 4:      Extract relational facts: {(hi , Vhi )} ∼ πext (d)
 5:      for each (hi , Vhi ) do
 6:          EH ← EH ∪ {hi }, V ← V ∪ Vhi
 7:          ϕ(hi ) ← Enc(hi ), ϕ(v) ← Enc(v) for v ∈ Vhi
 8:      end for
 9: end for
10: // 2: Multi-turn Graph Reasoning
11: Initialize state s1 ← q, trajectory τ ← ∅
12: for t = 1 to T do
13:      Generate reasoning plan: athink t     ∼ πθ (· | st )
14:      Choose intent: αt ∼ πθ (· | athink  t   , st )
15:      if αt = (answer) then
16:          Output answer: aans t ∼ πθ (· | at
                                                    think
                                                          , st )
17:          τ ← τ ∪ {(st , aquery
                               t     , a ans
                                         t   )};    return     yq = aans
                                                                     t
18:      else if αt = (query, retrieve) then
                                  query                 think
19:          Generate query: at         ∼ πθ (· | at , st )
20:          Entity retrieval: RV = argmaxkv∈V         V
                                                             sim(ϕ(v), ϕ(Vaquery ))
                                                                t
21:        Hyperedge retrieval: RH = argmaxkh∈E
                                             H
                                                H
                                                  sim(ϕ(h), ϕ(aquery
                                                                t    ))
                                                                           
                         ret          ∗    ∗
22:        Rank fusion: at = Top-k FV ∪ FH , Score(f ) = rV 1(f ) + rH1(f )
23:         Update state st+1 ← st ∪ {(st , athink
                                                t   , aquery
                                                       t     , aret
                                                                t )}
                            think query   ret
24:         τ ← τ ∪ {(st , at , at , at )}
25:      end if
26: end for
27: // 3: End-to-end Policy Optimization (GRPO)
28: Sample N trajectories {τi } ∼ πθold
29: for each τi do
30:      Compute reward: R(τi ) = −1 + Rformat (τi ) + I{Rformat = 1} · Ranswer (yT , yq⋆ )
                                        R(τi )−mean({R(τj )})
31:      Compute advantage: Â(τi ) =         std({R(τj )})
32: end for                                                                                 
                                         PN P|τi |                   (i)               (i)
33: Update policy via GRPO: JGRPO ∼ i=1 t=1 min ρθ (at )Â(τi ), clip(ρθ (at ), 1 ± ϵ)Â(τi )
                            (i)   (i)
               (i)      πθ (at |st−1 )
34: where ρθ (at ) =         (i) (i)
                       πθ (at |st−1 )
                         old




Complexity Analysis. Graph-R1 involves three computational components corresponding to phases. First, hypergraph
construction scales with the total token count TK of the knowledge corpus and the number of extracted relational facts F ,
yielding complexity O(TK )+O(F ). Second, during multi-turn reasoning, the agent performs T steps of action sampling and
dual-path retrieval. At each step, similarity computations over |V | nodes and |EH | hyperedges with embedding dimension d
yield O((|V | + |EH |)d) per step. Third, for policy optimization, GRPO processes N sampled trajectories of max length T ,
with gradient updates costing O(N T d). Each component is computationally tractable and benefits from parallelization and
localized retrieval over compact hypergraph subsets.

                                                                    16
               Graph-R1: Towards Agentic GraphRAG Framework via End-to-end Reinforcement Learning

D. Dataset Details
We conduct experiments on six widely-used RAG benchmarks selected from the FlashRAG toolkit (Jin et al., 2025b),
covering both single-hop and multi-hop question answering tasks:

• 2WikiMultiHopQA (2Wiki.) (Ho et al., 2020): A multi-hop dataset requiring reasoning across two Wikipedia documents.
• HotpotQA (Yang et al., 2018): A challenging multi-hop QA dataset with sentence-level supporting facts and diverse
  question types.
• Musique (Trivedi et al., 2022): Multi-hop questions needing chains of inference, often involving three or more reasoning
  steps.
• Natural Questions (NQ) (Kwiatkowski et al., 2019): A large-scale single-hop QA dataset grounded in real Google search
  questions with Wikipedia passages.
• PopQA (Mallen et al., 2023): An open-domain QA dataset focused on popular culture questions sourced from Wikipedia.
• TriviaQA (Joshi et al., 2017): A large-scale dataset containing trivia-style questions with distantly supervised evidence
  documents.

To ensure consistency across datasets and maintain manageable training and evaluation workloads, we uniformly sample
5,120 instances per dataset for training and 128 instances for testing.

E. Baseline Details
Our experiments compare Graph-R1 with two groups of baselines using different backbone LLMs:

E.1. Baselines with GPT-4o-mini
• NaiveGeneration (GPT-4o-mini): Zero-shot generation using GPT-4o-mini without retrieval, evaluating base model
  capacity.
• StandardRAG (GPT-4o-mini) (Lewis et al., 2020): Chunk-based RAG using GPT-4o-mini as the generator with retrieval
  over text chunks.
• GraphRAG (Edge et al., 2025): Graph-structured retrieval baseline that constructs entity graphs and performs one-shot
  retrieval with GPT-4o-mini for answer generation.
• LightRAG (Guo et al., 2025b): A lightweight GraphRAG variant that builds compact graphs for more efficient retrieval
  and GPT-4o-mini generation.
• PathRAG (Chen et al., 2026): Retrieval via path-based pruning on entity graphs, followed by GPT-4o-mini answer
  synthesis.
• HippoRAG2 (Gutiérrez et al., 2025): Hierarchical path planner over knowledge graphs to improve retrieval efficiency,
  with GPT-4o-mini used for generation.
• HyperGraphRAG (Luo et al., 2025a): Constructs n-ary relational hypergraphs to support a single retrieval step, and uses
  GPT-4o-mini for answer writing.

E.2. Baselines with Qwen2.5 (1.5B, 3B, 7B)
• NaiveGeneration: Direct generation by Qwen2.5 given the question prompt, without any retrieval, serving as a lower
  bound baseline.
• StandardRAG (Lewis et al., 2020): Classic chunk-based retrieval-augmented generation pipeline with semantic retriever
  and Qwen2.5 decoder.
• SFT (Zheng et al., 2024): Supervised fine-tuning of Qwen2.5 on QA pairs, without multi-turn reasoning or reinforcement
  optimization.

                                                            17
                                Graph-R1: Towards Agentic GraphRAG Framework via End-to-end Reinforcement Learning

• R1 (Shao et al., 2024): A GRPO-trained policy that generates final answers directly from question prompts without
  retrieval, optimized only on answer quality.
• Search-R1 (Jin et al., 2025a): A multi-turn chunk-based retrieval method trained with GRPO, capable of iterative query
  refinement and retrieval under a unified policy.
• R1-Searcher (Song et al., 2025): A two-stage GRPO-based method with chunk-based retrieval: first using only format-
  level rewards to produce structured traces, then adding answer rewards.

F. Evaluation Details
Inspired by Luo et al. (2025a); Jin et al. (2025a), we evaluate model performance using four metrics:
(i) Exact Match (EM). EM measures whether the predicted                                                                               (iii) Retrieval Similarity (R-S). R-S assesses semantic
                                                                                                                                                                    (i)                      (i)
answer exactly matches the ground truth. Let norm(·) de-                                                                              similarity between retrieved kretr and gold knowledge kretr .
note the normalization function:                                                                                                      Let Enc(·) be the semantic embedding function:
                                          N
                                     1 X                                                                                                                                        N
                                           I {norm(yi ) = norm(yi⋆ )} .                                                                                                 1 X                              
                   EM =                                                                                              (31)                               R-S =
                                                                                                                                                                                       (i)          (i)
                                                                                                                                                                              cos Enc(kretr ), Enc(kgold ) .                                                   (33)
                                     N i=1                                                                                                                              N i=1
(ii) F1 Score. The F1 score measures the token-level                                                                                  (iv) Generation Evaluation (G-E). G-E reflects generation
overlap between the predicted answer yi and the ground-                                                                               quality. Let si,d be GPT-4o-mini scores across 7 criteria
truth answer y ⋆ using the harmonic mean of precision and                                                                             (Figure 10):
recall:                                                                                                                                                                                       N                 7
                                                                                                                                                                                                                                !
                                 N                                                                                                                                           1 X                         1X
                               1 X 2 · |tokens(yi ) ∩ tokens(yi⋆ )|                                                                                                    G-E =                                si,d                    .                          (34)
                  F1 =                                                                                 .             (32)                                                    N i=1                       7
                              N i=1 |tokens(yi )| + |tokens(yi⋆ )|                                                                                                                                           d=1



  "comprehensiveness": (              "knowledgeability": (                "correctness": (                        "relevance": (                      "diversity": (                       "logical_coherence": (                   "factuality": (
          "comprehensiveness",                  "knowledgeability",                  "correctness",                         "relevance",                        "diversity",                           "logical coherence",                    "factuality",
          "whether the thinking                 "whether the thinking is             "whether the reasoning                 "whether the reasoning              "whether the reasoning                 "whether the reasoning                  "whether the reasoning
 considers all important aspects      rich in insightful, domain-          and answer are logically and           and answer are highly relevant      is thought-provoking, offering        is internally consistent, clear,        and answer are based on
 and is thorough",                    relevant knowledge",                 factually correct",                    and helpful to the question",       varied or novel perspectives",        and well-structured",                   accurate and verifiable facts",
          """Scoring Guide                      """Scoring Guide                     """Scoring Guide                       """Scoring Guide                    """Scoring Guide                       """Scoring Guide                        """Scoring Guide
 (0–10):                              (0–10):                              (0–10):                                (0–10):                             (0–10):                               (0–10):                                 (0–10):
 - 10: Extremely thorough,            - 10: Demonstrates exceptional       - 10: Fully accurate and logically     - 10: Fully focused on the          - 10: Exceptionally rich and          - 10: Highly logical, clear, and        - 10: All facts are accurate and
 covering all relevant angles and     depth and insight with strong        sound; no flaws in reasoning or        question; highly relevant and       original; demonstrates multiple       easy to follow throughout.              verifiable.
 considerations with depth.           domain-specific knowledge.           facts.                                 helpful.                            fresh and thought-provoking           - 8–9: Well-structured with             - 8–9: Mostly accurate; only
 - 8–9: Covers most key aspects       - 8–9: Shows clear domain            - 8–9: Mostly correct with minor       - 8–9: Mostly on point; minor       ideas.                                minor lapses in flow or clarity.        minor factual issues.
 clearly and thoughtfully; only       knowledge with good insight;         inaccuracies or small logical gaps.    digressions but overall useful.     - 8–9: Contains a few novel           - 6–7: Some structure and logic,        - 6–7: Contains some factual
 minor omissions.                     mostly accurate and relevant.        - 6–7: Partially correct; some key     - 6–7: Generally relevant, but      angles or interesting perspectives.   but a few confusing or weakly           inaccuracies or unverified claims.
 - 6–7: Covers some important         - 6–7: Displays some                 flaws or inconsistencies present.      includes distractions or less       - 6–7: Some variety, but              connected parts.                        - 4–5: Several significant factual
 aspects, but lacks depth or          understanding, but lacks depth       - 4–5: Noticeable incorrect            helpful parts.                      generally safe or conventional.       - 4–5: Often disorganized or            errors.
 overlooks notable areas.             or has notable gaps.                 reasoning or factual errors            - 4–5: Limited relevance; much      - 4–5: Mostly standard thinking;      unclear; logic is hard to follow.       - 1–3: Mostly false or misleading.
 - 4–5: Touches on a few relevant     - 4–5: Limited knowledge             throughout.                            of the response is off-topic or     minimal diversity.                    - 1–3: Poorly structured and            - 0: Completely fabricated or
 points, but overall lacks            shown; understanding is basic or     - 1–3: Largely incorrect,              unhelpful.                          - 1–3: Very predictable or            incoherent.                             factually wrong throughout."""
 substance or completeness.           somewhat flawed.                     misleading, or illogical.              - 1–3: Barely related to the        monotonous.                           - 0: Entirely illogical or                     )
 - 1–3: Sparse or shallow             - 1–3: Poor grasp of relevant        - 0: Entirely wrong or                 question or largely unhelpful.      - 0: No diversity or originality at   unreadable."""
 treatment of the topic; misses       knowledge; superficial or mostly     nonsensical."""                        - 0: Entirely irrelevant."""        all."""                                       ),
 most key aspects.                    incorrect.                                  )                                      )                                    )
 - 0: No comprehensiveness at all;    - 0: No evidence of meaningful
 completely superficial or            knowledge."""
 irrelevant."""                              )
        )


                                                                           Figure 10. Seven Dimensions for Generation Evaluation.


G. Implementation Details
As shown in Table 3, we summarize the detailed hyperparameter configurations used throughout our experiments, including
model backbone, input limits, training configuration, and retrieval setup.

                                                                     Table 3. Hyperparameter settings for baselines and Graph-R1.

                             Method                                         Backbone                             Batch Size              Max Length                         Top-K                      Algo              Epochs
                             NaiveGeneration                     Qwen2.5 / GPT-4o-mini                                –                         ∞                          N/A                          –                       –
                             StandardRAG                         Qwen2.5 / GPT-4o-mini                                –                         ∞                       5 Chunks                        –                       –
                             GraphRAG                                GPT-4o-mini                                      –                         ∞                           60                          –                       –
                             LightRAG                                GPT-4o-mini                                      –                         ∞                           60                          –                       –
                             PathRAG                                 GPT-4o-mini                                      –                         ∞                           60                          –                       –
                             HippoRAG2                               GPT-4o-mini                                      –                         ∞                           60                          –                       –
                             HyperGraphRAG                           GPT-4o-mini                                      –                         ∞                           60                          –                       –
                             SFT                                 Qwen2.5 (1.5B, 3B, 7B)                              16                        4096                        N/A                        LoRA                      3
                             R1                                  Qwen2.5 (1.5B, 3B, 7B)                              128                       4096                        N/A                        GRPO                      1
                             Search-R1                           Qwen2.5 (1.5B, 3B, 7B)                              128                       4096                  5 Chunks / Turn                  GRPO                      1
                             R1-Searcher                         Qwen2.5 (1.5B, 3B, 7B)                              128                       4096                  5 Chunks / Turn                  GRPO                      1
                             Graph-R1 (ours)                     Qwen2.5 (1.5B, 3B, 7B)                              128                       4096                      5 / Turn                     GRPO                      1



                                                                                                                               18
                              Graph-R1: Towards Agentic GraphRAG Framework via End-to-end Reinforcement Learning

H. Case Study Analysis
Table 4. Case study on generation quality under a query, comparing NaiveGeneration, StandardRAG, HyperGraphRAG based on
GPT-4o-mini, with R1 (7B), Search-R1 (7B), and Graph-R1 (7B).
            Query                                                                                                                       When was the director of film Ingmar'S Inheritance born?
       Golden Answers                                                                                                                                    ['18 November 1888']
        GPT-4o-mini                                        NaiveGeneration                                                                 StandardRAG                                                                                          HyperGraphRAG


                                 <think> \nTo answer this question, I first need to identify
                                                                                             <think> \nThe question asks for the birth year of the director
                                  who the director of "Ingmar\'s Inheritance" is. The film                                                                    <think> \nTo answer the question, I need to identify the director of the film "Ingmar\'s
                                                                                              of the film "Ingmar\'s Inheritance." However, the provided
                                       "Ingmar\'s Inheritance" is directed by a notable                                                                      Inheritance." The information available mentions that "Ingmar\'s Inheritance" is a silent
                                                                                                knowledge does not include information about the film
                                  filmmaker. Researching the film, it turns out that it was                                                                  drama film directed by Gustaf Molander. The provided data does not specifically give a
                                                                                                               "Ingmar\'s Inheritance" or its
                                  directed by the Swedish director, "Ingmar Bergman." I                                                                       birthdate for Gustaf Molander. However, I find that the knowledge base also contains
                                                                                                 director..."\n </think> \n<answer> \nThe information
                                     need to check the birth date of Ingmar Bergman to                                                                       information about Ernst Ingmar Bergman, a prominent director, with dates of birth and
                                                                                              necessary to answer the question about the director of
         Generation               provide the correct answer. Ingmar Bergman was born                                                                         death, but he is not related to "Ingmar\'s Inheritance." Since only Gustaf Molander is
                                                                                              "Ingmar\'s Inheritance" is not available in the provided
                                     on July 14, 1918. Since the question is specifically                                                                   mentioned as the director of that specific film, and I don\'t have his birthdate recorded in
                                                                                              knowledge. Therefore, I cannot provide a specific birth
                                   asking about the birth of the director of the film rather                                                                                the provided knowledge, I cannot provide an answer to this
                                                                                               date for that director. However, Bille August, a noted
                                  than the film\'s release date or other details, I will now                                                                 question.\n </think> \n<answer> \nThe birthdate of Gustaf Molander, the director of
                                                                                             director with connections to Ingmar Bergman, was born
                                             formulate the answer based on this                                                                             "Ingmar\'s Inheritance," is not provided in the knowledge base, so I cannot answer
                                                                                                on November 9, 1948. It’s unclear if he is associated
                                 information.\n </think> \n<answer> \nIngmar Bergman                                                                                                        the question. \n</answer>
                                                                                                      with "Ingmar\'s Inheritance." \n</answer>
                                          was born on July 14, 1918. \n</answer>


                                         F1                      R-S                        G-E                       F1                          R-S                              G-E                           F1                                    R-S                                   G-E
       Evaluation Score
                                        0.00                       -                       55.71                     3.70                        39.52                            55.71                         0.00                                  38.93                                 60.00
    Qwen2.5 -7B-Instruct                                        R1 (7B)                                                                      Search -R1 (7B)                                                                                      Graph -R1 (7B)

                                                                                                                                                             <think> \nTo answer this question, I need to find out the director of the film "Ingmar\'s
                                                                                                                                                               Inheritance" and then determine the director\'s birth year. Let\'s start by finding the
                                                                                                                                                                            director of the film.\n </think> \n<query> director of Ingmar\'s
                                                                                                  <think> \nTo answer this question, I need to find the
                                                                                                                                                              Inheritance </query> \n<knowledge> \n{"results": [{"<knowledge>": "\\"Ernst Ingmar
                                      <think> \nTo answer when the director of the film            director of the film "Ingmar\'s Inheritance" and then
                                                                                                                                                                Bergman (14 July 1918 \\u2013 30 July 2007) was a Swedish director, writer, and
                                  "Ingmar\'s Inheritance" was born, I first need to find out determine their birth date.\n </think> \n<query> director of
                                                                                                                                                          producer who worked in film, television, theatre and radio.\\"", "<coherence>": 1.25}, {...},
                                     who the director of this film is.\nThe film "Ingmar\'s  Ingmar\'s Inheritance </query> \n<knowledge> \n{"results":
                                                                                                                                                            ...]}\n </knowledge> \n\n<think> \nFrom the knowledge query, it seems that "Ingmar\'s
                                 Inheritance" was directed by Garth Davis. Now I need to       ["Weizscker studied at the University of Tcbingen. While
                                                                                                                                                          Inheritance" was directed by Gustaf Molander. Now, I need to find out Gustaf Molander\'s
         Generation               find out when Garth Davis was born.\nGarth Davis was               serving in the administration of King William II of
                                                                                                                                                                   birth year to answer the question.\n </think> \n<query> Gustaf Molander birth
                                   born on December 26, 1970. Therefore, the director of         Wcrttemberg, he was raised to personal nobility on 24
                                                                                                                                                             year</query> \n<knowledge> \n{"results": [{"<knowledge>": "\\"Gustaf Molander was
                                  the film "Ingmar\'s Inheritance" was born on December       February 1897...",...]}\n </knowledge> \n\n<think> \nFrom
                                                                                                                                                           born in Helsingfors (now Helsinki) in the Grand Duchy of Finland (in the Russian Empire),
                                      26, 1970.\n </think> \n<answer> \nDecember 26,             the information provided, Baldvin Zophon íasson is the
                                                                                                                                                              where his father was working at the Swedish Theatre.\\"", "<coherence>": 1.5}, {...},
                                                      1970 \n</answer>                       director of "Ingmar\'s Inheritance" and he was born in 1978
                                                                                                                                                              ...]}\n</knowledge> \n\n<think> \nFrom the knowledge query, we found that Gustaf
                                                                                                in Akureyri.\n </think> \n<answer> \n1978\n</answer>
                                                                                                                                                              Molander was born on November 18, 1888. This is the director of the film "Ingmar\'s
                                                                                                                                                           Inheritance".\n </think> \n<answer> \nThe director of the film "Ingmar\'s Inheritance",
                                                                                                                                                                         Gustaf Molander, was born on November 18, 1888. \n</answer>


                                         F1                      R-S                        G-E                       F1                          R-S                              G-E                         F1                                        R-S                                 G-E
       Evaluation Score
                                        0.00                      -                        41.43                     0.00                        40.02                            64.29                       37.50                                     45.83                               88.57




As shown in Table 4, NaiveGeneration and R1 fail to provide the correct answer, and both StandardRAG and Hyper-
GraphRAG also fall short despite using structured prompts. Search-R1, though RL-enhanced, shows limited improvement
due to weak retrieval grounding. In contrast, Graph-R1 accurately identifies both the director and birthdate, achieves the
highest G-E score (88.57), and demonstrates that RL is more effective with graph-based knowledge interaction.

I. Analysis of Graph-R1’s Generalizability on O.O.D. Settings
As shown in Figure 11, to verify generalization, we conduct O.O.D. cross-validation for Search-R1 (3B) & Graph-R1 (3B)
across six datasets: (a-b) F1 comparison, and (c-d) O.O.D.-to-I.I.D. ratios.
                                                                   70                                                                             70                                                                       100                                                                         100
       2Wiki 38.04 25.96 5.57        17.99 15.91 38.25                 2Wiki 57.56 54.68 29.26 41.72 40.28 57.04                                                   2Wiki 100.0% 59.2% 72.8% 47.4% 41.1% 79.7%                               2Wiki 100.0% 96.4% 72.2% 93.2% 88.2% 91.5%
                                                                   60                                                                             60
                                                                                                                                                                                                                           90                                                                          90
    HotpotQA 29.32 43.84 5.03 35.13 36.74 44.73                     HotpotQA 49.53 56.75 33.10 37.19 45.43 61.47                                                                                                                HotpotQA 86.0% 100.0% 81.7% 83.1% 99.5% 98.7%
                                                                   50                                                                             50 HotpotQA 77.1% 100.0% 65.8% 92.5% 95.0% 93.2%
                                                                                                                                                                                                                           80                                                                          80
     Musique 16.79 19.79      7.65   15.36 16.56 32.76             40 Musique 46.41 49.82 40.51 37.37 44.40 61.75                                 40             Musique 44.1% 45.1% 100.0% 40.5% 42.8% 68.3%                      Musique 80.6% 87.8% 100.0% 83.5% 97.3% 99.1%
                                                                       F1 Score                                                                       F1 Score                                                             70
                                                                                                                                                                                                                                Ratio (%)
                                                                                                                                                                                                                                                                                                       70
                                                                                                                                                                                                                                                                                                            Ratio (%)
         NQ 24.41 38.80 7.14         37.96 37.12 40.84             30             NQ 41.22 53.10 36.28 44.75 42.22 57.83                          30                 NQ 64.2% 88.5% 93.3% 100.0% 96.0% 85.1%                                 NQ 71.6% 93.6% 89.6% 100.0% 92.5% 92.8%
                                                                                                                                                                                                                           60                                                                          60
      PopQA 27.50 37.26 6.03 36.60 38.67 44.89                     20 PopQA 38.60 48.17 28.88 36.08 45.65 56.16                                   20
                                                                                                                                                                  PopQA 72.3% 85.0% 78.8% 96.4% 100.0% 93.5%                           PopQA 67.1% 84.9% 71.3% 80.6% 100.0% 90.1%
                                                                   10                                                                             10                                                                       50                                                                          50
    TriviaQA 23.47 25.19      4.41   22.21 25.64 47.99                  TriviaQA 37.51 45.23 32.77 38.63 40.80 62.31                                             TriviaQA 61.7% 57.5% 57.6% 58.5% 66.3% 100.0%                    TriviaQA 65.2% 79.7% 80.9% 86.3% 89.4% 100.0%
                                                                   0                                                                              0                                                                        40                                                                          40
                iki          A      ue NQ      QA           A                            iki          A      ue NQ          QA       iaQ
                                                                                                                                         A                                  iki          A      ue NQ      QA          A                             iki          A      ue NQ      QA             A
              2W         potQ Musiq         Pop     Triv
                                                        iaQ                           2W          potQ Musiq          Pop        Triv                                     2W         potQ Musiq         Pop     Triv
                                                                                                                                                                                                                    iaQ                            2W         potQ Musiq         Pop     Triv
                                                                                                                                                                                                                                                                                                iaQ
                      Hot                                                                      Hot                                                                                Hot                                                                      Hot
                        (a) Datasets                                                           (b) Parameters                                                                           (c) Qwen3                                                          (d) Algorithms
                              Figure 11. F1 comparison and performance ratios across six datasets under O.O.D. cross-validation.

F1 Performance Across Datasets. Figures 11a and 11b show that Graph-R1 outperforms Search-R1 on six datasets in
O.O.D. validation, with notable gains on NQ and TriviaQA. Its multi-turn interaction with hypergraph retrieval ensures
more stable performance under distribution shifts.
Robust Generalization Ability. Figures 11c and 11d show that Graph-R1 achieves higher O.O.D.-to-I.I.D. ratios
than Search-R1, often above 85% and exceeding 90% in some cases, reflecting its strong robustness and cross-domain
generalizability via end-to-end RL over knowledge hypergraph.




                                                                                                                                                      19
                 Graph-R1: Towards Agentic GraphRAG Framework via End-to-end Reinforcement Learning

J. Details of Knowledge HyperGraph Construction

                                                                                                        Entity_2
                                                                                                                                                                                                                                                                   Entity_1
                                                                                                                                  Document_1
                                                                                                                                                                                                                                                       Hyper
                                                                           Entity_1                                                                                                                     Hyperedge                                     edge_1
                                                                                       Hyper            Entity_3
                                                                                      edge_1
                                                                                                                                                                                                        Vector Base                                                           Entity_4
                                                                                                                                     Chunk_1
                                                                               <coherence>: 1.8
                                                                                                                                                                                 Entity_4                                                      Entity_3
                                                                                 Entity_4                                                                                                                                           Entity                                Hyper
                                                                                                                                                                    Hyper                                                                             Entity_2
                                                                                                                                                                                                                                 Vector Base                             edge_2
                                                                                                                                                                   edge_2
                                                                           Entity_2             Hyper
                                                                                                                       Entity_1                                                                                                                Entity_5
                                                                                                                                               Entity_2       <coherence>: 1.2
                                                                                               edge_2                                                                                        Entity_1    Hyper        Entity_3
                                                                                                            Entity_5                                                                                    edge_1                                             Hyper
                                                                                       <coherence>: 1.2                                                                                                                                                   edge_3
                                                                                                                                   Hyper                           Hyper
                                                                                                                                                                                  Entity_5                                                                             Entity_6

                 Document2Chunks                                   Chunk2Hyperedges                                               edge_1                          edge_3
                                                                                                                                                                                                  Semantic Embedding                           Knowledge HyperGraph
                                                                                                                          <coherence>: 1.8                    <coherence>: 0.5
                                                                                                                                                  Entity_3                       Entity_6
                                                                                                                                                                            Document_2
                Fixed token window with                            N-ary Relation Extraction                           Knowledge                                                                           bge-large-en-v1.5                    Hyperedge
                                                                                                                                                                                                                                                Vector Base
                                                                                                                                                                                                                                                                        Entity
                                                                                                                                                                                                                                                                     Vector Base

    Documents   a small marginal overlap   Chunks with Documents                                                       HyperGraph                            Chunk_2




                                           Figure 12. Knowledge HyperGraph Construction in Graph-R1.


As shown in Figure 12, Graph-R1 constructs the Knowledge HyperGraph through a streamlined yet expressive three-stage
pipeline.
First, we segment raw documents into fixed-size textual units to maintain stable local semantics. Specifically, each
document is divided using a 1200-token window with a 50-token overlap, ensuring that adjacent chunks retain sufficient
contextual continuity. This windowing strategy preserves semantically meaningful boundaries while preventing the loss of
cross-sentence information.
Second, each chunk is processed using a GPT-4o-mini–based n-ary relation extraction module. We adopt the carefully
designed prompt shown in Appendix A.1, Figure 8, which guides the model to identify sets of entities and the higher-order
relations binding them. Each extracted relational fact is represented as a hyperedge, and we assign a coherence score that
reflects the internal semantic consistency and reliability of the extracted n-ary relation. This step transforms linear text into a
structured hypergraph where nodes represent entities and hyperedges capture rich n-ary facts.
Third, to enable semantic retrieval and reasoning over the constructed hypergraph, we generate dense embeddings for both
entities and hyperedges using the large-scale embedding model bge-large-en-v1.5. The resulting entity vector base and
hyperedge vector base form the foundation of Graph-R1’s retrieval module, allowing subsequent reasoning steps.
Compared with the original HyperGraphRAG implementation, we introduce several architectural and engineering opti-
mizations, particularly in parallelization, prompt efficiency, storage layout, and vectorization. These improvements reduce
token consumption and computational overhead, yielding a more efficient hypergraph construction pipeline, as evidenced in
Table 6a of Section 5.4.

K. More Experimental Results on O.O.D. Settings
To rigorously assess the out-of-domain (O.O.D.) robustness and cross-domain generalization of Graph-R1, we evaluate the
model under three distinct training regimes, each designed to isolate a different aspect of domain transferability. These
settings provide a comprehensive picture of how retrieval structures (chunks vs. hypergraphs) behave when training and
testing domains differ.
(i) In-Domain (I.I.D.) Training Setting. The first setting follows the same configuration as in Table 2. Here, each model is
trained exclusively on the training split of its own dataset, meaning the supervision is fully aligned with the target domain.
This represents the upper-bound scenario in which rich in-domain training data are available, allowing us to evaluate whether
Graph-R1 can surpass Search-R1 even without requiring cross-domain generalization.
(ii) Single O.O.D. Training Setting. The second setting corresponds to the cross-dataset training paradigm illustrated in
Figures 11. For each target dataset, the model is trained not on its own data, but on the training split of a different dataset.
We use the results and compute the average performance. This setting stresses the ability to extract transferable information
and tests whether hypergraph-based retrieval yields more robust inductive biases than chunk-based retrieval under dataset
shift.
(iii) Combined-Dataset Training Setting. The third regime evaluates the model in a mixed-domain learning scenario. We
first merge all six datasets into a single training pool and then uniformly downsample 1/6 of the combined data to ensure
that the total training data volume remains identical to the I.I.D. setting. The resulting training set contains balanced signals
drawn from diverse domains while strictly controlling for data quantity. This design allows us to examine whether Graph-R1
can exploit heterogeneous multi-domain relational structures to improve generalization, while ruling out gains attributable
merely to increased training size.

                                                                               20
                Graph-R1: Towards Agentic GraphRAG Framework via End-to-end Reinforcement Learning

K.1. Results and Analysis on Six Open-Domin Datasets

Table 5. Comparison between Search-R1 (3B) and Graph-R1 (3B) across six multi-hop and open-domain datasets under three training
regimes. Best results are in bold and second in underline.

                                    2Wiki.              HotpotQA         Musique              NQ                PopQA              TriviaQA                 Avg.
             Method
                               EM           F1          EM       F1     EM     F1        EM        F1         EM         F1        EM         F1     EM             F1
                                                Qwen2.5-3B-Instruct (Results When Trained on Its Own I.I.D. Dataset)
             Search-R1 (3B)    31.25       38.04 38.28 43.84 3.91           7.65 24.22 37.96 33.59 38.67 40.62                            47.99     28.65          35.69
             Graph-R1 (3B)     50.00       57.56 50.78 56.75 32.81 40.51 30.47 44.75 37.50 45.65 53.13                                    62.31     42.45          51.26
                                     Qwen2.5-3B-Instruct (Average Performance When Trained on a Single O.O.D. Dataset)
             Search-R1 (3B)     –      24.30    –     29.40      –      5.64    –     25.46      –     26.59     –     40.29                            –          25.28
             Graph-R1 (3B)      –      42.65    –     50.20      –      32.06   –     38.20      –     42.63     –     58.85                            –          44.10
                                                   Qwen2.5-3B-Instruct (Results When Trained on Combined Datasets)
             Search-R1 (3B)    25.00       29.68    36.72 41.59 10.16 15.48 21.09 34.78 35.16 39.07 42.97                                 50.92     28.52          35.25
             Graph-R1 (3B)     42.97       51.07    46.88 54.97 32.03 38.29 27.34 41.00 38.28 45.32 50.00                                 58.49     39.58          48.19


Table 5 reports the performance of Search-R1 and Graph-R1 under three training regimes (I.I.D., single O.O.D., and
combined), covering six multi-hop and open-domain datasets.
First, Graph-R1 achieves consistent and clear improvements over Search-R1 across all datasets and all training settings.
This confirms the advantage of hypergraph-structured retrieval, which provides more coherent and relationally grounded
evidence than chunk-based retrieval, leading to stronger reasoning and higher EM/F1 scores.
Second, comparing the three regimes, the results follow a stable pattern: I.I.D. training performs best, combined-dataset
training ranks second, and single O.O.D. training performs worst. This indicates that dataset-aligned supervision remains
the most effective, but exposure to balanced multi-dataset data is still substantially better than training on a completely
mismatched dataset.

K.2. Additional O.O.D. Results on Five Specialized Domains

Table 6. Domain-wise results on five specialized datasets. Results of GPT-4o-mini baselines are reported from the HyperGraphRAG
paper (Luo et al., 2025a). Best results are in bold and second in underline.

                                       Medicine              Agriculture            CS                      Legal                  Mix                      Avg.
             Method
                                    EM             F1        EM        F1     EM         F1         EM              F1        EM         F1        EM              F1
                                                                              GPT-4o-mini
             NaiveGeneration           –         12.89       –        12.74    –      18.65             –       21.64         –         16.93       –          16.57
             StandardRAG               –         27.90       –        27.43    –      28.93             –       37.34         –         43.20       –          32.96
             GraphRAG                  –         17.60       –        21.28    –      23.33             –       30.11         –         19.27       –          22.32
             LightRAG                  –         12.79       –        18.24    –      22.72             –       31.64         –         27.03       –          22.48
             PathRAG                   –         14.94       –        21.30    –      26.73             –       31.29         –         37.07       –          26.27
             HippoRAG2                 –         21.34       –        12.63    –      17.34             –       18.53         –         21.53       –          18.27
             HyperGraphRAG             –         35.35       –        33.89    –      31.30             –       43.81         –         48.71       –          38.61
                                                   Qwen2.5-3B-Instruct (Zero-Shot Results Without Domain Training)
             Search-R1 (3B)         12.70        21.84   11.33    17.65     17.97    25.39     14.65   24.84     23.83                  31.90      16.10       24.32
             Graph-R1 (3B)          24.22        37.18   25.98    37.39     27.54    37.45     21.48   33.66     38.48                  50.60      27.54       39.26


To further assess zero-shot generalization, Table 6 evaluates the model, trained only under the combined setting, on five
specialized domain datasets introduced in HyperGraphRAG. For GPT-4o-mini baselines, we report the original results from
the HyperGraphRAG paper.
Across Medicine, Agriculture, CS, Legal, and the Mixed domain, Graph-R1 (3B) consistently surpasses Search-R1 by
sizeable margins in both EM and F1. Notably, Graph-R1 delivers strong improvements even in knowledge-intensive fields
(e.g., Medicine and CS), where structured multi-entity relationships are crucial. These findings suggest that the relational
inductive biases encoded by the hypergraph representation transfer effectively across specialized verticals not seen during
training.
Collectively, these experiments demonstrate that Graph-R1 offers superior cross-domain robustness, strong transferability
to unseen fields, and stable zero-shot performance, significantly outperforming chunk-based RAG baselines across both
horizontal (general) and vertical (specialized) domains.



                                                                                    21

