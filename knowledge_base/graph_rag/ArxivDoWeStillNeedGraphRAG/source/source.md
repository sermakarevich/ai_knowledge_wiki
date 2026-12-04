# Do We Still Need GraphRAG? Benchmarking RAG and GraphRAG for Agentic Search Systems
Source: https://arxiv.org/abs/2604.09666
Kind: pdf
Fetched: 2026-10-17T15:50:58.990283+00:00
Tool: pdftotext
Topic: graph_rag

                                                       Do We Still Need GraphRAG? Benchmarking RAG and
                                                              GraphRAG for Agentic Search Systems
                                                             Dongzhe Fan                                            Zheyi Xue, Siyuan Liu                                                               Qiaoyu Tan
                                                  New York University Shanghai                                   New York University Shanghai                                       New York University Shanghai
                                                        Shanghai, China                                                Shanghai, China                                                    Shanghai, China
                                                       df2362@nyu.edu                                             {zx1793,sl11766}@nyu.edu                                              qiaoyu.tan@nyu.edu

                                        Abstract                                                                                        Keywords
                                        Retrieval-augmented generation (RAG) and its graph-based ex-                                    RAG, GraphRAG, Agentic Search System, Reinforcement Learning
                                        tensions (GraphRAG) are effective paradigms for improving large                                 ACM Reference Format:
                                        language model (LLM) reasoning by grounding generation in ex-                                   Dongzhe Fan, Zheyi Xue, Siyuan Liu, and Qiaoyu Tan. 2018. Do We Still




arXiv:2604.09666v1 [cs.IR] 1 Apr 2026
                                        ternal knowledge. However, most existing RAG and GraphRAG                                       Need GraphRAG? Benchmarking RAG and GraphRAG for Agentic Search
                                        systems operate under static or one-shot retrieval, where a fixed                               Systems. In Proceedings of Make sure to enter the correct conference title from
                                        set of documents is provided to the LLM in a single pass. In con-                               your rights confirmation email (Conference acronym ’XX). ACM, New York,
                                        trast, recent agentic search systems enable dynamic, multi-round                                NY, USA, 19 pages. https://doi.org/XXXXXXX.XXXXXXX
                                        retrieval and sequential decision-making during inference, and have
                                        shown strong gains when combined with vanilla RAG by introduc-                                  1      Introduction
                                        ing implicit structure through interaction. This progress raises a                              Retrieval-augmented generation (RAG) is a widely adopted para-
                                        fundamental question: can agentic search compensate for the absence                             digm for grounding large language models (LLMs) with external
                                        of explicit graph structure, reducing the need for costly GraphRAG                              knowledge by retrieving relevant documents or text chunks at in-
                                        pipelines? To answer this question, we introduce RAGSearch, a                                   ference time [13, 20, 33]. Owing to its simplicity and efficiency,
                                        unified benchmark that evaluates dense RAG and representative                                   dense-retrieval-based RAG has become a standard component in
                                        GraphRAG methods as retrieval infrastructures under agentic search.                             knowledge-intensive applications. More recently, graph-based RAG
                                        RAGSearch covers both training-free and training-based agentic                                  (GraphRAG) methods [3, 8] have been proposed to further improve
                                        inference across multiple question answering benchmarks. To en-                                 reasoning performance by explicitly organizing retrieved content
                                        sure fair and reproducible comparison, we standardize the LLM                                   into structured representations—such as hierarchical trees [3, 29]„
                                        backbone, retrieval budgets, and inference protocols, and report                                entity graphs [5–7, 10], or hypergraphs [4, 24], enabling more ef-
                                        results on full test sets. Beyond answer accuracy, we report of-                                fective multi-hop reasoning and evidence aggregation.
                                        fline preprocessing cost, online inference efficiency, and stability.
                                        Our results show that agentic search substantially improves dense                                   Documents                            Entities & Relations
                                                                                                                                                                                                                              Explicit Structure
                                        RAG and narrows the performance gap to GraphRAG, particularly                                                        Large Language
                                                                                                                                                                 Model
                                                                                                                                                                                                                                       Wilhelm Conrad Röntgen
                                        in RL-based settings. Nevertheless, GraphRAG remains advanta-
                                                                                                                                                                                                        KB   Knowledge Graph
                                        geous for complex multi-hop reasoning, exhibiting more stable                                         first Nobel Prize
                                                                                                                                                                        Retrieve
                                        agentic search behavior when its offline cost is amortized. To-                                           in Physics                                                                                  Final Answer
                                                                                                                                                                    Scheme 2:Graph-based RAG
                                        gether, these findings clarify the complementary roles of explicit                                                                                                       Turn 1 chunks
                                                                                                                                         Documents                                      Vector
                                        graph structure and agentic search, and provide practical guid-                                                                                                                       Turn 2 chunks
                                                                                                                                                                                 Indexing
                                                                                                                                                                                                                                      Implicit Structure
                                                                                                                                                                    Embedder
                                        ance on retrieval design for modern agentic RAG systems. The
                                                                                                                                                   Text chunks
                                        benchmark code and evaluation scripts are publicly available at                                                                                                 KB                             Wilhelm Conrad Röntgen

                                                                                                                                              first Nobel Prize
                                        https://github.com/FanDongzhe123/RAGSearch.                                                               in Physics                   Retrieve                       Turn n chunks
                                                                                                                                                                               Scheme 1:Dense RAG                                             Final Answer

                                        CCS Concepts                                                                                                 who got the first                 To answer this
                                                                                                                                                                                       question, I need to
                                                                                                                                                     nobel prize in physics?
                                                                                                                                                                                       search....
                                        • Do Not Use This Code → Generate the Correct Terms for                                                                                                                                   Iterative
                                        Your Paper; Genesrate the Correct Terms for Your Paper; Generate                                                                                                     Search                Interact
                                                                                                                                                                                                                                                Knowledge
                                        the Correct Terms for Your Paper; Generate the Correct Terms for                                                   Agentic Search                                                                          Base
                                        Your Paper.
                                                                                                                                        Figure 1: Explicit vs. Implicit Structure in RAG Systems.
                                        Permission to make digital or hard copies of all or part of this work for personal or
                                        classroom use is granted without fee provided that copies are not made or distributed
                                                                                                                                        GraphRAG relies on explicit graph construction, whereas
                                        for profit or commercial advantage and that copies bear this notice and the full citation       agentic search over dense RAG can induce implicit evidence
                                        on the first page. Copyrights for components of this work owned by others than the              structure through multi-round retrieval and reasoning.
                                        author(s) must be honored. Abstracting with credit is permitted. To copy otherwise, or
                                        republish, to post on servers or to redistribute to lists, requires prior specific permission
                                        and/or a fee. Request permissions from permissions@acm.org.                                        Despite their effectiveness, existing RAG and GraphRAG systems
                                        Conference acronym ’XX, Woodstock, NY                                                           are predominantly designed for a static or one-shot retrieval set-
                                        © 2018 Copyright held by the owner/author(s). Publication rights licensed to ACM.
                                        ACM ISBN 978-1-4503-XXXX-X/2018/06                                                              ting [1, 19, 20], where a fixed set of retrieved documents is provided
                                        https://doi.org/XXXXXXX.XXXXXXX                                                                 to the LLM in a single pass. This assumption limits the ability of
Conference acronym ’XX, June 03–05, 2018, Woodstock, NY                                                                             Trovato et al.


retrieval to adapt to intermediate reasoning states during inference.        five representative GraphRAG methods. This allows us to study
In parallel, agentic search systems [14, 21, 22, 25, 27, 36] have re-        how different forms of retrieval structure interact with agen-
cently emerged as a powerful alternative, shifting retrieval from            tic control across inference paradigms, rather than evaluating
a static preprocessing step to a dynamic, multi-round process. By            retrieval or agents in isolation.
enabling sequential decision-making, agentic systems allow LLMs            • Multi-dimensional analysis. Beyond answer accuracy, RAGSearch
to iteratively refine queries and retrieval strategies based on partial      reports offline preprocessing cost, online inference efficiency, and
reasoning outcomes, and have demonstrated strong empirical gains             stability under agentic control, revealing when agentic search
when combined with vanilla RAG [20].                                         can compensate for structure-agnostic retrieval and when graph-
    These developments expose a fundamental tension in modern                based retrieval remains beneficial despite higher construction
retrieval-augmented systems. From a structural perspective (Fig-             cost. All code, configurations, and leaderboards are released to
ure 1), dense RAG retrieves and ranks text chunks independently              support reproducible evaluation and future extensions.
based on semantic similarity, without explicitly modeling relation-
ships among retrieved units. GraphRAG introduces explicit graph
structure, injecting relational inductive bias to guide multi-step
retrieval and reasoning. Agentic search, in contrast, introduces           2   Related Work
implicit structure through interaction, using sequential control to        Our work is closely related to the following three directions.
organize information access during inference. This raises a central        RAG-based LLM reasoning. Large language models (LLMs) have
question:                                                                  made remarkable progress, yet they still have notable limitations,
    Can agentic search compensate for the lack of explicit graph struc-    particularly in domain-specific or knowledge-intensive scenarios,
ture in dense RAG, or does GraphRAG remain necessary under agentic         which often generate hallucinated content when queries go be-
inference?                                                                 yond their training data or require up-to-date information. To mit-
    Answering this question is non-trivial. While prior work shows         igate these issues, Retrieval-Augmented Generation (RAG) [20]
that GraphRAG can outperform dense RAG on multi-hop and com-               augments LLMs by retrieving relevant document chunks from an
positional reasoning tasks, these gains come with substantial of-          external knowledge base. Building on this pipeline, recent work on
fline preprocessing cost, including entity extraction, summarization,      RAG-based LLM reasoning focuses on improving how models plan,
graph construction, and index maintenance. Whether such costs are          retrieve, and reason over external evidence. Broadly, existing ap-
justified becomes increasingly unclear in the presence of agentic          proaches can be categorized into train-free [9, 39] and train-based
search, which may reduce reliance on explicit structure by enabling        paradigms [12, 32, 38].
deeper exploration and iterative refinement at inference time.             GraphRAG-enhanced LLM reasoning. Although standard RAG
    However, despite the importance of this question, existing evalua-     effectively grounds LLMs with retrieved textual evidence, it may
tions do not provide a definitive answer. Prior studies [14, 19, 23, 37]   fall short for multi-hop or relational queries where supporting in-
often adopt inconsistent evaluation protocols, rely on partial test        formation is distributed across multiple documents. GraphRAG [3]
sets, or vary computational budgets across methods—particularly            addresses these limitations by leveraging graph-structured repre-
for agentic systems, where retrieval calls and token usage are rarely      sentations of knowledge. Motivated by this formulation, recent
controlled. Moreover, GraphRAG methods are typically evaluated             works have expanded the design space of GraphRAG and proposed
as monolithic end-to-end systems [2], rather than as retrieval infras-     more computationally efficient graph construction pipelines. RAP-
tructures that can be reused across different inference paradigms.         TOR [29] constructs a hierarchical tree index by recursively clus-
These limitations make it difficult to assess when explicit graph          tering and summarizing text chunks, enabling retrieval at multi-
structure is truly necessary and when agentic search can serve as          ple levels of abstraction for improved long-context and multi-hop
an effective substitute.                                                   reasoning. Inspired by the hippocampal memory indexing theory,
    To fill in this gap, we introduce RAGSearch, a unified benchmark       HippoRAG2 [7] constructs an entity-centric corpus graph from ex-
for studying retrieval-augmented generation under agentic search.          tracted facts and applies Personalized PageRank–style propagation
RAGSearch treats dense RAG and graph-based RAG as alternative              to retrieve multi-hop, relation-aware evidence across documents.
retrieval infrastructures within the RAG paradigm, and evaluates           Going beyond traditional graph-structured representations, Hyper-
their interaction with agentic inference under unified protocols,          GraphRAG [24] constructs the knowledge base as a hypergraph to
matched retrieval budgets, and full test-set evaluation. Our key           capture higher-order relations. While LinearRAG [40] constructs
contributions are as follows:                                              a relation-free hierarchical "Tri-Graph" using lightweight entity
• A unified benchmark. We introduce RAGSearch, the first and               extraction and semantic linking, enabling scalable graph-based
   timely benchmark that systematically evaluates dense RAG and            retrieval without costly relation extraction.
   multiple representative GraphRAG pipelines as retrieval infras-         Agentic Search. However, most existing GraphRAG systems still
   tructures under agentic search systems. RAGSearch unifies datasets,     adhere to a single-shot retrieval paradigm, recent methods [14, 21–
   LLM backbones, retrieval budgets, and evaluation protocols, en-         23] explore multi-step retrieval by iteratively refining queries un-
   abling controlled comparison across static retrieval and dynamic,       der LLM guidance. Search-o1 [21] interleaves step-by-step LLM
   agentic inference settings.                                             reasoning with on-demand external retrieval, and uses a Reason-in-
• A comprehensive evaluation. We implement and benchmark                   Documents module to refine retrieved documents before integrating
   both training-free agentic search methods and reinforcement-            them into the reasoning process. GraphSearch [22] enables iter-
   learning–optimized agentic systems on top of vanilla RAG and            ative multi-step retrieval by jointly querying textual chunks and
Do We Still Need GraphRAG? Benchmarking RAG and GraphRAG for Agentic Search Systems                       Conference acronym ’XX, June 03–05, 2018, Woodstock, NY


GraphRAG for complex multi-hop reasoning. Besides the training-                 We first formalize a general agentic search abstraction and its in-
free approaches, recent work also explores train-based methods.                 teraction with retrieval backends in Section 4.1. We then describe
Search-R1 [14] adopts an RL-based training paradigm to teach an                 two representative agentic pipelines instantiated in RAGSearch:
LLM to interleave step-by-step reasoning with multi-turn search,                training-free agentic search, which relies on structured prompting
typically instantiated with dense retrieval over an external corpus to          and heuristic control (Section 4.2), and reinforcement-learning–based
provide information for each reasoning step. While Graph-R1 [23]                agentic search, where the agent policy is optimized using domain-
extends multi-turn search to the GraphRAG settings.                             specific data (Section 4.3). Finally, Section 4.4 specifies the retrieval
                                                                                backends included in RAGSearch and how they are instantiated as
                                                                                environments within the benchmark.
3    Preliminary
We consider open-domain question answering with an input query                   4.1    General Agentic Search Formulation
𝑞 and a large language model (LLM) M. Under standard LLM rea-                   We formalize agentic search in RAGSearch using a high-level ab-
soning, the model generates an answer 𝑦 conditioned solely on the               straction inspired by the ReAct [36] framework, which models
query: 𝑦 ∼ M (𝑞). While powerful, this formulation relies entirely              inference as an interleaved loop of reasoning and interaction with a
on the knowledge encoded in model parameters and is limited in                  retrieval environment. Given an input query 𝑞, an agent equipped
its ability to handle knowledge-intensive or multi-hop reasoning                with an LLM M interacts with a retrieval backend B (e.g., dense
tasks that require access to external information.                              RAG or GraphRAG) over multiple steps.
Retrieval-Augmented Reasoning (RAG). RAG extends LLM rea-                          At each step 𝑡, the agent performs reasoning delimited by <think>
soning by grounding generation in an external knowledge corpus                  and </think>, conditioning on the available information and the
K = {𝑑 1, . . . , 𝑑 𝑁 }. A RAG system consists of a retriever R and an          interaction history, to decide whether to invoke retrieval or to ter-
LLM M. Given a query 𝑞, the retriever selects a set of relevant doc-            minate and produce a final answer. When retrieval is triggered,
uments or text chunks 𝐶𝑞 = R (𝑞 | K), which are appended to the                 the agent emits a search query 𝑞𝑡 demarcated by <search> and
model input for answer generation: 𝑦 ∼ M (𝑞, 𝐶𝑞 ). In most existing             </search>. The system then executes a retrieval operation over B:
RAG pipelines, retrieval is performed once prior to decoding, and
                                                                                                               𝑞
the retrieved context remains fixed throughout generation. This                                              I𝑡 = Retrieve(𝑞𝑡 , B).                               (1)
static or one-shot retrieval assumption underlies the majority of                        𝑞
dense-retrieval-based RAG systems.                                               Here, I𝑡 denotes the retrieved information, which can be a set of
Graph-Based Retrieval-Augmented Generation (GraphRAG)                            text chunks 𝐶𝑞𝑡 or a subgraph 𝑍𝑞𝑡 . The information is wrapped with
GraphRAG further extends retrieval-augmented reasoning by ex-                   <information> and </information> and appended to the ongoing
plicitly organizing the knowledge corpus into a structured graph or             reasoning sequence. This process continues iteratively until the
hypergraph prior to inference. We abstract a GraphRAG knowledge                 agent decides to produce the final answer within <answer> and
base as G = (V, E), where nodes V represent textual units (e.g.,                </answer>. The generated reasoning process can be expressed as:
documents, entities, or summaries) and edges E encode relation-                                       𝑇𝑅                                 𝑇𝑎
                                                                                                      Ö                             𝑞 
                                                                                                                                         Ö
ships among them. Retrieval in GraphRAG typically selects nodes,                  𝑃 (𝑅, 𝑎 | P, B) =          𝑃 𝑅𝑡 | 𝑅 <𝑡 , P, 𝑞𝑡 , I<𝑡 ·    𝑃 (𝑎 | 𝑅, I𝑞 , 𝑞)
paths, or subgraphs from G, which are then provided as structured                                     𝑡 =1                              𝑡 =1
evidence to the LLM: 𝑦 ∼ M (𝑞, 𝑍𝑞 ), 𝑍𝑞 ⊆ G. Compared to dense                                        |              {z             } |         {z            }
RAG, GraphRAG introduces explicit structural inductive bias that                                               Reasoning Process          Answer Generation

can improve multi-hop reasoning and evidence aggregation. How-                                                                                    (2)
ever, similar to standard RAG, GraphRAG retrieval is typically in a             Where P indicates the system template, 𝑅𝑡 is the generated reason-
single preprocessing step, and the selected evidence is appended to             ing sequence at step 𝑡.
the model input before decoding.                                                   This formulation intentionally abstracts away low-level details
   In this work, we focus on benchmarking RAG and GraphRAG                      of action spaces and memory representations and highlights two
under agentic search settings, where retrieval is integrated into               key properties shared by modern agentic systems: (i) retrieval is
inference and performed iteratively during decoding. This paradigm              performed dynamically during inference, rather than as a one-shot
enables multi-round retrieval and adaptive information access based             preprocessing step; and (ii) the same agentic control logic can oper-
on intermediate reasoning states, fundamentally changing how                    ate over different retrieval infrastructures. RAGSearch adopts this
retrieval interacts with LLM reasoning.                                         abstraction to decouple agentic reasoning from retrieval backends,
                                                                                enabling systematic benchmarking of dense RAG and GraphRAG
                                                                                under a unified agentic search framework.
4    RAGSearch Benchmark
In this section, we introduce RAGSearch, a benchmark designed                    4.2    Training-Free Agentic Search Pipelines
to systematically study how different retrieval infrastructures inter-           Based on the general agentic search formulation in Section 4.1, we
act with agentic search systems. RAGSearch treats dense RAG and                  instantiate a class of training-free agentic search pipelines that reflect
GraphRAG as interchangeable retrieval backends within a unified                  the design of state-of-the-art systems such as Search-o1 [21] and
agentic search framework, enabling controlled and fair comparison                GraphSearch [34]. These methods do not learn an explicit control
across agentic inference paradigms under standardized settings.                  policy; instead, they rely on structured prompting and heuristic con-
An overview of the RAGSearch framework is shown in Figure 2.                     trol to guide multi-round retrieval and reasoning during inference.
Conference acronym ’XX, June 03–05, 2018, Woodstock, NY                                                                                                                            Trovato et al.


                                      Tree-based                       KG-based                        HyperGraph                                 Tri-Graph
                                                   GraphRAG
           GraphRAG Types                              Edge et al.                HippoRAG2
                                                                                   Gutiérrez et al.
                                                                                                                      HyperGraphRAG                                LinearRAG
                                                       RAPTOR                                                            Luo et al.                                 Wang et al.
                                                       Sarthi et al.




             GraphRAG                  2024.04                         2025.02                          2025.03                                   2025.10

             User Query:                                               User Query:
                                                                            What stadium has a capacity of ….                                          Option: RL Training
              What stadium has a capacity of 71,795
              seats and is located on Kirby Drive at
              South Loop West Freeway?                                                                                                           Policy LLM
                                                                                           Large Language
                                                                                               Model
                                                                                                                                                         Rollout

                           One Time Retrieval                            Think
          Knowledge
                                                                          To find out the exact stadium, I first
                                                                          need to identify all the stadiums located                   Think 1     Think 2    …       Think n
             Base                                                         on Kirby Drive…

           In-context
           Reasoning
                                Large Language
                                    Model
                                                                                                                                 Action 1        Action 2    …      Action n

                                                                                          Search Action
                                                                                                                                 Answer 1        Answer 2    …     Answer n
             Reasoning
                According to the context, NRG Stadium                   Think
                has a seating capacity of 71,795 …                          Based on the context, I still need...
                                                                                                                                        Reward
                                                                                                                                        Manager                           Update

               Direct Final                                      Answer After
                                  NRG Stadium                   Multi-turn Search           NRG Stadium                                                     Outcome Rewar d
                 Answer                                                                                                           Format Reward
                                                                Training-free Paradigm
                      General Search                                                                      Agentic Search


Figure 2: Overview of the RAGSearch benchmark. RAGSearch models agentic search as an LLM agent interacting with inter-
changeable retrieval backends (dense RAG or GraphRAG) through a unified interface, and benchmarks both training-free
agentic search and RL-based agentic search under standardized protocols.


Concretely, contemporary training-free agentic search systems of-                                        of the original question:
ten fall into two representative paradigms: (i) reasoning-driven
                                                                                                                                       {𝑞 1, 𝑞 2, ..., 𝑞𝑖 } = 𝐷𝑒𝑐𝑜𝑝𝑜𝑠𝑖𝑡𝑖𝑜𝑛(𝑞)                (3)
on-demand search, where the model triggers retrieval adaptively
based on uncertainty or information needs (e.g., Search-o1), and (ii)                                    Where each sub-query 𝑞𝑖 focuses on resolving a single entity, rela-
orchestrated multi-agent workflows, where modular roles are                                              tion, or contextual dependency. Each sub-query 𝑞𝑖 and its associated
explicitly coordinated via prompting and routing to perform decom-                                       retrieved documents 𝐼𝑞𝑖 are processed by the Logic Drafting mod-
position, verification, and iterative retrieval (e.g., GraphSearch).                                     ule to construct a reasoning chain L that resolves the original
                                                                                                         problem.This mechanism, inspired by GraphSearch [34], enables re-
4.2.1 Reasoning-driven On-demand Search. This paradigm typi-                                             triever to access fine-grained evidence and reducing the reasoning
cally relies on the model’s own reasoning process to decide whether                                      complexity.
to invoke search. Compared to the basic ReAct-style loop, this
paradigm augments the reasoning–interaction with Reason-in-                                                 Evidence Verification. This module evaluates whether the ac-
Documents components:                                                                                    cumulated evidence in L is sufficient and logically consistent to
                                                                                                         support a final answer, by considering factual grounding, coher-
Query → Think → Search → Knowledge Refinement → Answer                                                   ence, and potential contradictions. When evidence is missing or
        |                {z                 }
                                                                                                         inconsistent, the module further expands the set of sub-queries and
                                      Iterative
                                                                                                         iteratively performs additional retrieval to gather relevant context.
   Knowledge Refinement. To support long-horizon reasoning                                               Remark. Under this formulation, Search-o1 and GraphSearch can
without exceeding context limits, training-free agents typically                                         be viewed as different instantiations of the same training-free
summarize retrieved observations before incorporating them into                                          agentic framework, differing primarily in the retrieval environ-
the agent state. Following the design of Search-o1 [21], each re-                                        ment they interact with. Dense RAG environments return unstruc-
trieval result is compressed into a concise summary that captures                                        tured text chunks, while GraphRAG environments return struc-
the most salient evidence relevant to the current reasoning goal.                                        tured graph-based evidence. Crucially, the agentic control remains
                                                                                                         unchanged. RAGSearch adopts this unified view to benchmark
4.2.2 Orchestrated Multi-agent Workflows. This paradigm fore-
                                                                                                         training-free agentic search pipelines over both dense RAG and
grounds coordinated multi-module interaction, decomposing the
                                                                                                         multiple GraphRAG infrastructures under identical inference pro-
original query into smaller, more tractable sub-queries that can be
                                                                                                         tocols.
solved sequentially to answer the original question. This paradigm
typically exhibits the following proceudre:
                                                                                                         4.3          RL-Based Agentic Search Training
Query → Docomposition → Search → Verification → Answer                                                   While training-free agentic pipelines provide a strong and flexible
        |                {z                 }                                                            baseline, their control logic is entirely prompt-driven and fixed
                                      Iterative
                                                                                                         at inference time. As a result, such agents rely heavily on the in-
   Query Decomposition. Instead of issuing a single retrieval query,                                     trinsic reasoning capability of the underlying LLM backbone and
the agent may decompose the original question into a sequence of                                         cannot adapt their retrieval strategies to specific task distributions
sub-queries, each representing a smaller and tractable component                                         or reasoning patterns. This limitation motivates learning the agent’s
Do We Still Need GraphRAG? Benchmarking RAG and GraphRAG for Agentic Search Systems                 Conference acronym ’XX, June 03–05, 2018, Woodstock, NY


control policy from domain-specific data, enabling retrieval and                 backends and interaction protocol remain unchanged; only the
reasoning behaviors to be adapted to the target task.                            agent’s policy is optimized using domain-specific supervision. This
                                                                                 allows RAGSearch to systematically compare training-free and
   RL-Based Agentic Search Formulation. Following Search-R1
                                                                                 learned agentic control over identical RAG and GraphRAG infras-
and Graph-R1, we formulate agentic search as a reinforcement
                                                                                 tructures, and to assess how policy learning interacts with explicit
learning problem, where the agent policy 𝜋𝜃 is parameterized by an
                                                                                 graph structure under agentic search.
LLM with trainable parameters 𝜃 . Given an input query 𝑞, the agent
interacts with a retrieval environment B (dense RAG or GraphRAG)
and generates a trajectory                                                       4.4    Retrieval Backends in RAGSearch
                                                                                 RAGSearch instantiates a fixed set of retrieval backends as inter-
                    𝜏 (𝑖 ) = (𝑠 1(𝑖 ) , 𝑎 1(𝑖 ) , . . . , 𝑠𝑇(𝑖 ) , 𝑎𝑇(𝑖 ) ),     changeable environments for agentic search. All backends expose
where each action 𝑎𝑡 corresponds to a retrieval-related decision or              a unified retrieval interface to the agent and differ only in how
a termination action producing a final answer 𝑦. A scalar reward                 external knowledge is organized and accessed, enabling controlled
𝑟 (𝑞, 𝑦, 𝜏) is assigned to the entire trajectory after termination. The          comparison across retrieval infrastructures.
learning objective is to maximize the expected reward over the                      We include one structure-agnostic dense RAG baseline, which in-
training distribution:                                                           dexes the corpus as unstructured text chunks and retrieves evidence
                                                       
                    max E𝑞∼D, 𝜏∼𝜋𝜃 (· |𝑞,B ) 𝑟 (𝑞, 𝑦, 𝜏) .           (4)         via semantic similarity search. In addition, we consider five repre-
                    𝜋𝜃                                                           sentative GraphRAG backends that span diverse graph construction
This formulation directly optimizes sequence-level agent behavior,               and retrieval strategies:
allowing the policy to learn task-specific retrieval and reasoning               • Tree Based: GraphRAG [3], based on hierarchical communi-
patterns.                                                                          ties for multi-hop evidence aggregation; RAPTOR [29], which
   To optimize the agent policy, RAGSearch adopts Group Relative                   retrieves evidence from a recursive summarization tree;
Policy Optimization (GRPO), as used in Search-R1 and Graph-R1. For               • Entity Graph Based: HippoRAG2 [7], which employs entity-
each training query 𝑞, the agent samples a group of 𝐾 trajectories                 centric graph representations;
{𝜏 (1) , . . . , 𝜏 (𝐾 ) } under the current policy. Each trajectory receives     • HyperGraph Based: HypergraphRAG [24], which captures
a reward 𝑟 (𝑘 ) , which is normalized within the group to compute a                higher-order relations via hyperedges;
relative advantage:                                                              • Tri-Graph Based: LinearRAG [40], which imposes a light-
                                                             
                                    𝑟 (𝑖 ) − mean 𝑟 ( 𝑗 ) 𝑗=1
                                                             𝐾                     weight linear structure over retrieved content.
                           𝐴(𝜏𝑖 ) =
                           ˆ                                  .                  All GraphRAG backends incur offline preprocessing to construct
                                                         𝐾
                                          𝐹 norm 𝑟 ( 𝑗 ) 𝑗=1                     their graph representations but are accessed through the same agen-
The policy is then updated by increasing the likelihood of trajecto-             tic interaction protocol described in Section 4.1, without backend-
ries with positive relative advantage, while constraining the update             specific agent modifications. This standardized setup enables direct
via KL regularization toward a fixed reference policy 𝜋ref :                     comparison between dense and graph-structured retrieval under
                                                                                 both training-free and RL-based agentic inference.
                              |𝜏𝑖 |
                "    𝐾
                  1 ∑︁ 1 ∑︁                                        
                                    min 𝜌𝜃 𝑎𝑡(𝑖 ) 𝐴(𝜏
                                                 
  LGRPO (𝜃 ) =                                     ˆ 𝑖 ), 𝑔 𝜖, 𝐴(𝜏
                                                               ˆ 𝑖)
                  𝐾 𝑖=1 |𝜏𝑖 | 𝑡 =1                                     (5)       5     Experiments
                                                                    
                                                  − 𝛽 DKL 𝜋𝜃 ∥ 𝜋ref             In this section, we conduct extensive experiments under our bench-
                           (𝑖 ) (𝑖 )
                                                                                mark setting, aiming to address the following research questions:
             (𝑖 )    𝜋𝜃 (𝑎𝑡 |𝑠𝑡 −1 ;B )                      (i)
                                   , 𝑔 𝜖, 𝐴(𝑡𝑖 ) = clip(𝜌𝜃 (at ), 1 ± 𝜖) A(𝜏i ),RQ1: Can agentic search compensate for the absence of explicit
                                                
where 𝜌𝜃 (𝑎𝑡 ) =              (𝑖 ) (𝑖 )
                                          ˆ                              ˆ
                    𝜋𝜃𝑜𝑙𝑑 (𝑎𝑡 |𝑠𝑡 −1 ;B )                                       graph structure in dense RAG? RQ2: Does explicit graph structure
and 𝛽 controls the strength of regularization. GRPO avoids explicit             continue to provide benefits under training-free agentic search?
value-function learning and has been shown to be effective for                  RQ3: How does policy learning via reinforcement learning interact
training long-horizon LLM-based agents.                                         with different retrieval infrastructures? RQ4: How do RAG and
   Reward Design. In RAGSearch, rewards are defined at the tra-                 GraphRAG differ in their robustness and stability under agentic
jectory level and focus on task correctness and output validity.                inference? RQ5: What impact do different modules have in agentic
Specifically, we combine (i) an outcome-based reward that measures              systems?
answer correctness (e.g., exact match or task-specific accuracy),
and (ii) a format-based reward that encourages the agent to follow              5.1 Experimental Setup
the expected interaction and answer format. Importantly, the same               5.1.1 Datasets. To comprehensively evaluate six standard Ques-
reward formulation is applied across dense RAG and GraphRAG                     tion Answering (QA) datasets [15]: (1) General QA: Natural Ques-
retrieval environments, ensuring that learned differences in agent              tions (NQ) [18], PopQA [26] and TriviaQA [16]; (2) Multi-hop QA:
behavior reflect the interaction between the policy and the retrieval           HotpotQA [35], Musique [31] and 2WikiMultiHopQA (2Wiki) [11].
infrastructure rather than differences in reward design.                        More details are in Appendix A.
Remark. From a unified perspective, RL-based agentic search can
be viewed as learning an adaptive control policy within the same                5.1.2 Search Agent and RAG Systems. To investigate whether
agentic framework introduced in Sections 4.1 and 4.2. The retrieval             GraphRAG remains necessary under agentic inference, we adopt
Conference acronym ’XX, June 03–05, 2018, Woodstock, NY                                                                                                  Trovato et al.


Table 1: Overall Contain Exact Match (EM) for single-shot inference, training-free agentic systems, and RL-based agentic
systems. ♠ denotes the best result among the five GraphRAG variants. ↑ and ↓ indicate, for the same method, the performance
difference between graph-based and dense-retrieval-based RAG;† denotes the in-domain dataset, and ★ denotes the cross-domain
dataset.

                                                                             General QA                                      Multi-Hop QA
        System               Methods
                                                                NQ†            PopQA★         TriviaQA★        HotpotQA†         2Wiki★         Musique★
                             Qwen-2.5-7B-Dense                  46.62            32.14            58.60            19.00           35.53           20.99
        Single-shot
                             Qwen-2.5-7B-GraphRAG♠          48.31 (↑ 1.69)   32.82 (↑ 0.68)   57.65 (↓ 0.95)   46.70 (↑ 27.70) 62.56 (↑ 27.03) 47.95 (↑ 26.96)
                             Search-o1-7B-Dense                 38.20            25.57            58.74            33.76           29.64           12.62
                             Search-o1-7B-GraphRAG♠         38.34 (↑ 0.14)   28.01 (↑ 2.44)   59.50 (↑ 0.76)   42.75 (↑ 8.99) 65.56 (↑ 35.92) 32.44 (↑ 19.82)
        Training-free
                             GraphSearch-7B-Dense               58.27            36.29            68.70            38.22           47.43           13.33
                             GraphSearch-7B-GraphRAG♠       61.22 (↑ 2.95)   44.77 (↑ 8.48)   72.47 (↑ 3.77)   58.64 (↑ 20.42) 79.88 (↑ 32.45) 55.26 (↑ 41.93)
                             Search-R1-7B                       48.72            33.10            63.96            35.76           33.56           14.42
        RL-based
                             Graph-R1-7B♠                   46.71 (↓ 2.01)   36.23 (↑ 3.13)   66.21 (↑ 2.25)   53.42 (↑ 17.66) 66.25 (↑ 32.69) 40.82 (↑ 26.40)


four representative agentic search systems: two training-free ap-                HotpotQA, 2Wiki, and Musique. This stark contrast indicates that
proaches, Search-o1 [21] and GraphSearch [34], and two RL-based                  explicit graph-structured representations are particularly beneficial
approaches, Search-R1 [14] and Graph-R1 [23]. We also employ                     for tasks requiring multi-hop evidence aggregation and composi-
static one-shot retrieval methods as baselines. For dense RAG, we                tional reasoning, while offering limited advantage for single-hop
utilize vanilla RAG as the retrieval backend and the 2018 Wikipedia              or factoid-style questions.
dump [17] as the knowledge source. For GraphRAG, we select
five representative methods: GraphRAG [3], RAPTOR [29], Hip-                     5.2.2 Training-free Search Agent. Observation 2 Agentic search
poRAG2 [7], HyperGraphRAG [24], LinearRAG [40]. For both training-               can strengthen dense RAG and partially narrow the gap to GraphRAG,
free and RL-based agentic systems, we implemented variants using                 though the effect depends on the agent design. Comparing Tables 1
each of the six retrieval backends described above.                              and 2, we find that the benefit of agentic search for dense RAG is
                                                                                 not uniform. Under Search-o1, dense RAG shows mixed behavior
5.1.3 Implementation Details. We use GPT-4o-mini for knowl-
                                                                                 and even performance drops on several benchmarks, indicating that
edge construction in different graph-based retrieval infrastructures.
                                                                                 generic multi-turn interaction alone does not reliably improve dense
All the training-free agent systems are implemented with Qwen2.5-
                                                                                 retrieval. In contrast, under GraphSearch, dense RAG improves sub-
7B-Instruct and Qwen2.5-32B-Instruct [28] as LLM backbone. For
                                                                                 stantially over single-shot inference across general and multi-hop
the RL-based agentic systems, we adpot GRPO [30] as the train-
                                                                                 QAs excluding Musique due to effective query decomposition and
ing procedure. We utilize Qwen2.5-3B-Instruct and Qwen2.5-7B-
                                                                                 iterative retrieval. Quantitatively, the averaged Dense–GraphRAG
Instruct as their LLM backbone. We jointly pre-train all the RL-
                                                                                 gap on multi-hop QAs decreases from +27.23 (single-shot) to +26.59,
based systems on HotpotQA and NQ. We randomly sample 5000
                                                                                 and is reduced by 32.3% relative to the second-best GraphRAG vari-
nodes from the train set of these datasets. For the test set, we utilize
                                                                                 ant, suggesting that structured agentic search can partially com-
the full set from test set or dev set. All experiments are done on 2
                                                                                 pensate for the lack of explicit graph structure.
NVIDIA A100 GPUs (80GB). More details are in Appendix B.

5.1.4 Evaluation Metrics. We evaluate all the agentic systems                    5.2.3 Trained Search Agent. Observation 3 RL-based training gen-
with two metrics: F-1 and Contain Exact Match (Contain EM). More                 erally improves agentic performance across dense RAG and GraphRAG
details are in Appendix C                                                        backends, but does not consistently outperform strong training-free
                                                                                 agentic pipelines. As shown in Table 1, RL-based agents (Search-
5.2     Overall Comparison (RQ1)                                                 R1 and Graph-R1) consistently improve over their corresponding
In this section, we comprehensively compare graph-based and                      training-free baselines on both general and multi-hop QA. How-
dense-retrieval-based RAG across different agentic systems.                      ever, these gains do not consistently surpass strong training-free
                                                                                 pipelines with more structured workflows. In particular, GraphSearch-
5.2.1 Single-shot Inference. Observation 1 Under single-shot infer-              based systems—despite being training-free—generally outperform
ence, dense RAG is already effective for general QA, while GraphRAG              both Search-R1 and Graph-R1 variants by leveraging explicit de-
provides decisive gains primarily on multi-hop QA. As shown in Ta-               sign choices such as query decomposition and structured retrieval.
ble 1, vanilla dense RAG achieves competitive performance on                     These results indicate that while RL-based optimization can refine
general QA benchmarks, and GraphRAG yields only marginal                         agentic behavior, well-designed training-free agentic workflows
improvements in this setting, with an average gain of +0.47. In                  remain highly competitive and can even exceed RL-based systems.
contrast, GraphRAG substantially outperforms dense retrieval on                     To summarize, across multi-hop QA tasks, agentic search in-
multi-hop QA, delivering an average improvement of +27.23 across                 troduces implicit structural cues through iterative retrieval and
Do We Still Need GraphRAG? Benchmarking RAG and GraphRAG for Agentic Search Systems                  Conference acronym ’XX, June 03–05, 2018, Woodstock, NY


Table 2: Overall Contain EM results of training-free agentic systems across different retriever backends.     and     indicate
the best and second-best results within each method, respectively.      means dense-RAG,        means tree-based GraphRAG,
means entity graph based GraphRAG, means hypergraph based GraphRAG and means tri-graph based GraphRAG. Avg.
Rank is computed within each method (lower is better).

                                                      General QA                                            Multi-Hop QA
   Method           Knowledge Base                                                    Avg Rank                                              Avg Rank
                                             NQ          PopQA        TriviaQA                   HotpotQA        2Wiki        Musique
                      Dense                 38.20         25.78         58.74           2.33       33.76         29.64          12.62           5.33
                      HypergraphRAG         33.02         25.57         56.72           5.33       33.90         50.58          28.05           3.67
                      HippoRAG2             38.34         28.01         59.50           1.00       42.75         65.56          32.44           1.00
   Search-o1
                      LinearRAG             34.32         25.69         57.03           4.00       35.76         58.94          29.46           2.33
                      RAPTOR                34.82         23.20         52.52           5.33       29.51         29.87          29.50           4.33
                      GraphRAG              35.10         26.10         56.89           3.00       32.73         54.25          26.48           4.33
                      Dense                 58.27         36.29         68.70           4.00       38.22         47.43          13.33           6.00
                      HypergraphRAG         51.04         44.72         69.97           3.33       46.83         73.62          54.80           2.33
                      HippoRAG2             61.22         43.65         72.47           1.67       58.64         79.88          55.10           1.33
   GraphSearch
                      LinearRAG             52.12         44.77         68.52           4.00       41.65         70.26          49.35           4.33
                      RAPTOR                53.80         42.38         68.56           4.33       40.14         71.24          55.26           3.33
                      GraphRAG              52.78         43.60         69.64           3.67       42.25         72.41          46.73           3.67


reasoning, partially mitigating the absence of explicit graph struc-             5.4     RL-based Search Agent (RQ3)
ture in dense RAG. However, consistent with Observations 1–3,                    We evaluate how policy learning via reinforcement learning inter-
GraphRAG methods continue to deliver the strongest and most                      acts with different retrieval infrastructures across general and multi-
stable performance on complex multi-hop reasoning, indicating                    hop QA settings. From Figure 3, we observe that: Observation 5
that explicit structural representations remain beneficial in this               RL-based agentic performance is highly backend-dependent: graph-
regime. In contrast, for general QA, the performance gains from                  based retrievers yield larger gains on multi-hop QA. On multi-hop
agentic search and GraphRAG are comparatively modest (e.g., av-                  QA, GraphRAG-style backends consistently outperform dense RAG,
erage improvements of +2.43 vs. +26.25 for multi-hop QA). Given                  though performance varies across graph-based methods. In partic-
the substantial offline construction and latency overhead associ-                ular, the entity-centric HippoRAG2 achieves the strongest results
ated with GraphRAG (Table 8), dense RAG—especially when paired                   on datasets such as HotpotQA, PopQA, and 2Wiki, indicating that
with well-designed agentic workflows—remains a practical and                     entity-level graph signals are especially effective for RL to exploit.
competitive alternative for general QA scenarios.                                In contrast, on general QA, dense RAG performs comparably to—or
                                                                                 better than—several graph-based variants, notably achieving the
                                                                                 best results on NQ. This suggests that even under RL-based agen-
                                                                                 tic systems, dense RAG remains a strong baseline for general QA,
5.3    Training-free Agentic Workflow (RQ2)
                                                                                 while graph structure is most beneficial for multi-hop reasoning.
To answer RQ2, we examine how different retrieval backends af-
fect performance under training-free agentic workflows. For each
agentic method, we vary only the retrieval backend while keeping
the agent design and inference protocol fixed. The results are re-
ported in Table 2. We observe that Observation 4 In training-free
agentic workflows, explicit graph structure continues to deliver con-
sistent and substantial benefits for multi-hop QA, while dense RAG
remains competitive for general QA. For multi-hop QA, GraphRAG-
based backends consistently achieve the best or second-best results
across both Search-o1 and GraphSearch, indicating that explicit
structural representations remain effective for multi-hop reasoning
even under agentic search. Among these methods, the entity-centric
HippoRAG2 yields the largest gains over dense RAG. In contrast,
for general QA, dense RAG remains highly competitive and in some
cases outperforms certain GraphRAG variants (e.g., LinearRAG and
RAPTOR on TriviaQA). This suggests that while graph structure
                                                                                 Figure 3: Performance of different retrieval infrastructures
is particularly beneficial for multi-hop reasoning, dense RAG con-
                                                                                 on RL-based agentic systems
tinues to be a strong and practical choice for general QA within
training-free agentic workflows.
Conference acronym ’XX, June 03–05, 2018, Woodstock, NY                                                                                           Trovato et al.


                                                  Table 3: Sensitivity Analysis on agentic systems

                                                               HotpotQA                                 PopQA
                              Method
                                                     Search Turn Recall    Variance       Search Turn    Recall          Variance
                       Search-o1-Dense                   2.20     79.38    33.65±1.03         1.53        76.33          25.62±0.61
                    Search-o1-HippoRAG2                  2.03     80.27    42.36±0.22         1.52        78.12          27.81±0.36
                          Search-R1                      1.82     81.67    34.82±0.95         1.36        77.15          33.15±0.54
                    Graph-R1-HippoRAG2                   1.71     83.50    53.71±0.18         1.38        78.61          36.13±0.32




      (a) Graph-R1-HypergraphRAG-3B                          (b) Graph-R1-LinearRAG-3B                        (c) Graph-R1-HippoRAG2-3B

                                                  Figure 4: The impact of different RL algorithms


5.5     Sensitivity Analysis                                                       Table 4: 3B vs 7B on RL-based agentic systems.
5.5.1 Robust analysis. To answer RQ4, we investigate the robust-
ness of dense RAG and GraphRAG under agentic search using re-                      Method          HotpotQA       Musique          NQ      PopQA
trieval recall and the mean and variance of Contain-EM (see Table 3).              Search-R1-3B       23.67             4.96      30.50     25.34
Observation 6 GraphRAG is more robust and stable than dense RAG                    Graph-R1-3B♠       42.75            31.73      37.72     31.08
in agentic search. Despite comparable search depths, GraphRAG                      Search-R1-7B       35.76            12.35      46.35     32.90
achieves higher document hit rates and lower variance in Contain-                  Graph-R1-7B♠       51.75            36.53      42.12     35.95
EM, indicating more reliable evidence retrieval and greater stability                  Table 5: 7B vs 32B on training-free systems.
in multi-turn agentic search scenarios.
                                                                              Method                      HotpotQA             Musique    NQ         PopQA
5.5.2 Impact of RL Training Paradigms. To answer RQ5, we study
how different RL training paradigms affect agentic search perfor-             Search-o1-Dense-7B               33.76            12.62     38.20       25.78
mance. We compare GRPO with alternative RL algorithms under                   Search-o1-GraphRAG-7B♠           42.75            32.44     38.34       28.01
                                                                              Search-o1-Dense-32B              40.85            18.95     51.80       36.20
identical agentic settings and retrieval backends. Observation 7
                                                                              Search-o1-GraphRAG-32B♠          47.01            42.37     50.50       36.69
GRPO is a favorable training paradigm for RL-based agentic systems.
As shown in Figure 4, GRPO consistently outperforms the other RL
algorithms across both dense RAG and GraphRAG backends. This                 6   Conclusions
indicates that GRPO provides more effective policy optimization for
                                                                            This work introduces RAGSearch, a benchmark for systematically
agentic search, enabling agents to better exploit structured evidence
                                                                            evaluating dense RAG and representative GraphRAG pipelines as
and multi-step reasoning.
                                                                            retrieval infrastructures within agentic search systems. Our results
5.5.3 Impact of Different scale of LLM Backbones. We further an-            show that while agentic search can partially compensate for missing
alyze the influence of LLM backbone size (RQ5). In detail, for              structure in dense RAG through iterative retrieval and reasoning,
training-free workflows, we compare Qwen2.5-7B-Instruct and                 explicit graph-based retrieval remains crucial for robust multi-hop
Qwen2.5-32B-Instruct. For RL-based paradigm, we implement a 3B              reasoning. GraphRAG methods consistently deliver stronger per-
variant with Qwen2.5-3B-Instruct. The results are shown in Table 4          formance and greater stability in complex settings, whereas dense
and Table 5. Observation 8 Larger backbones not only improve rea-           RAG remains a practical and competitive choice for general QA due
soning performance but also reduce the performance gap between              to its lower construction cost. More broadly, our findings suggest
GraphRAG and dense RAG. In RL-based systems, scaling from 3B to             that agentic reasoning is reshaping the role of retrieval structure in
7B reduces the average GraphRAG–Dense gap from 14.70 to 9.75                LLM-based systems. Rather than replacing explicit structure, agen-
(e.g., HotpotQA 19.08→15.99, PopQA 5.74→3.05). A similar trend              tic search redistributes where structure emerges—shifting some
appears in training-free systems, where increasing the backbone             from offline graph construction to online interaction. Understand-
from 7B to 32B slightly decreases the average gap from 7.80 to              ing this balance between explicit and implicit structure will be
7.19. These results suggest that stronger LLMs can better leverage          key to designing the next generation of retrieval-augmented and
implicit structural cues through reasoning, partially compensating          agentic AI systems, and we hope RAGSearch will facilitate further
for the absence of explicit graph structure.                                research on this emerging design space.
Do We Still Need GraphRAG? Benchmarking RAG and GraphRAG for Agentic Search Systems                                   Conference acronym ’XX, June 03–05, 2018, Woodstock, NY


References                                                                                       Linguistics (Volume 1: Long Papers). 879–893.
 [1] Boyu Chen, Zirui Guo, Zidan Yang, Yuluo Chen, Junze Chen, Zhenghao Liu,                [20] Patrick Lewis, Ethan Perez, Aleksandra Piktus, Fabio Petroni, Vladimir Karpukhin,
     Chuan Shi, and Cheng Yang. 2025. PathRAG: Pruning Graph-based Retrieval                     Naman Goyal, Heinrich Küttler, Mike Lewis, Wen tau Yih, Tim Rocktäschel,
     Augmented Generation with Relational Paths. arXiv:2502.14902 [cs.CL] https:                 Sebastian Riedel, and Douwe Kiela. 2021. Retrieval-Augmented Generation for
     //arxiv.org/abs/2502.14902                                                                  Knowledge-Intensive NLP Tasks. arXiv:2005.11401 [cs.CL] https://arxiv.org/abs/
 [2] Junnan Dong, Siyu An, Yifei Yu, Qian-Wen Zhang, Linhao Luo, Xiao Huang,                     2005.11401
     Yunsheng Wu, Di Yin, and Xing Sun. 2025. Youtu-graphrag: Vertically uni-               [21] Xiaoxi Li, Guanting Dong, Jiajie Jin, Yuyao Zhang, Yujia Zhou, Yutao Zhu, Peitian
     fied agents for graph retrieval-augmented complex reasoning. arXiv preprint                 Zhang, and Zhicheng Dou. 2025. Search-o1: Agentic search-enhanced large
     arXiv:2508.19855 (2025).                                                                    reasoning models. arXiv preprint arXiv:2501.05366 (2025).
 [3] Darren Edge, Ha Trinh, Newman Cheng, Joshua Bradley, Alex Chao, Apurva                 [22] Jiajin Liu, Yuanfu Sun, Dongzhe Fan, and Qiaoyu Tan. 2026.                    Graph-
     Mody, Steven Truitt, Dasha Metropolitansky, Robert Osazuwa Ness, and Jonathan               Search: Agentic Search-Augmented Reasoning for Zero-Shot Graph Learning.
     Larson. 2024. From local to global: A graph rag approach to query-focused                   arXiv:2601.08621 [cs.CL] https://arxiv.org/abs/2601.08621
     summarization. arXiv preprint arXiv:2404.16130 (2024).                                 [23] Haoran Luo, Guanting Chen, Qika Lin, Yikai Guo, Fangzhi Xu, Zemin Kuang,
 [4] Yifan Feng, Hao Hu, Xingliang Hou, Shiquan Liu, Shihui Ying, Shaoyi Du, Han                 Meina Song, Xiaobao Wu, Yifan Zhu, Luu Anh Tuan, et al. 2025. Graph-r1:
     Hu, and Yue Gao. 2025. Hyper-RAG: Combating LLM Hallucinations using                        Towards agentic graphrag framework via end-to-end reinforcement learning.
     Hypergraph-Driven Retrieval-Augmented Generation. arXiv:2504.08758 [cs.IR]                  arXiv preprint arXiv:2507.21892 (2025).
     https://arxiv.org/abs/2504.08758                                                       [24] Haoran Luo, Haihong E, Guanting Chen, Yandan Zheng, Xiaobao Wu, Yikai Guo,
 [5] Zirui Guo, Lianghao Xia, Yanhua Yu, Tu Ao, and Chao Huang. 2025. LightRAG:                  Qika Lin, Yu Feng, Zemin Kuang, Meina Song, Yifan Zhu, and Luu Anh Tuan. 2025.
     Simple and Fast Retrieval-Augmented Generation. arXiv:2410.05779 [cs.IR] https:             HyperGraphRAG: Retrieval-Augmented Generation via Hypergraph-Structured
     //arxiv.org/abs/2410.05779                                                                  Knowledge Representation. arXiv:2503.21322 [cs.AI] https://arxiv.org/abs/2503.
 [6] Bernal Jiménez Gutiérrez, Yiheng Shu, Yu Gu, Michihiro Yasunaga, and Yu Su.                 21322
     2025. HippoRAG: Neurobiologically Inspired Long-Term Memory for Large                  [25] Haoran Luo, Haihong E, Yikai Guo, Qika Lin, Xiaobao Wu, Xinyu Mu, Wen-
     Language Models. arXiv:2405.14831 [cs.CL] https://arxiv.org/abs/2405.14831                  hao Liu, Meina Song, Yifan Zhu, and Luu Anh Tuan. 2025. KBQA-o1: Agen-
 [7] Bernal Jiménez Gutiérrez, Yiheng Shu, Weijian Qi, Sizhe Zhou, and Yu Su. 2025.              tic Knowledge Base Question Answering with Monte Carlo Tree Search.
     From RAG to Memory: Non-Parametric Continual Learning for Large Language                    arXiv:2501.18922 [cs.CL] https://arxiv.org/abs/2501.18922
     Models. arXiv:2502.14802 [cs.CL] https://arxiv.org/abs/2502.14802                      [26] Alex Mallen, Akari Asai, Victor Zhong, Rajarshi Das, Daniel Khashabi, and Han-
 [8] Haoyu Han, Yu Wang, Harry Shomer, Kai Guo, Jiayuan Ding, Yongjia Lei, Ma-                   naneh Hajishirzi. 2023. When Not to Trust Language Models: Investigating Effec-
     hantesh Halappanavar, Ryan A Rossi, Subhabrata Mukherjee, Xianfeng Tang, et al.             tiveness of Parametric and Non-Parametric Memories. arXiv:2212.10511 [cs.CL]
     2024. Retrieval-augmented generation with graphs (graphrag). arXiv preprint                 https://arxiv.org/abs/2212.10511
     arXiv:2501.00309 (2024).                                                               [27] OpenAI, :, Aaron Jaech, Adam Kalai, Adam Lerer, Adam Richardson, Ahmed
 [9] Bolei He, Nuo Chen, Xinran He, Lingyong Yan, Zhenkai Wei, Jinchang                          El-Kishky, Aiden Low, Alec Helyar, Aleksander Madry, Alex Beutel, Alex Car-
     Luo, and Zhen-Hua Ling. 2024.              Retrieving, Rethinking and Revising:             ney, Alex Iftimie, and Alex Karpenko et al. 2024. OpenAI o1 System Card.
     The Chain-of-Verification Can Improve Retrieval Augmented Generation.                       arXiv:2412.16720 [cs.AI] https://arxiv.org/abs/2412.16720
     arXiv:2410.05801 [cs.CL] https://arxiv.org/abs/2410.05801                              [28] Qwen, :, An Yang, Baosong Yang, Beichen Zhang, Binyuan Hui, Bo Zheng, Bowen
[10] Xiaoxin He, Yijun Tian, Yifei Sun, Nitesh V. Chawla, Thomas Laurent, Yann                   Yu, Chengyuan Li, Dayiheng Liu, Fei Huang, and et al. Haoran Wei. 2025. Qwen2.5
     LeCun, Xavier Bresson, and Bryan Hooi. 2024.                G-Retriever: Retrieval-         Technical Report. arXiv:2412.15115 [cs.CL] https://arxiv.org/abs/2412.15115
     Augmented Generation for Textual Graph Understanding and Question An-                  [29] Parth Sarthi, Salman Abdullah, Aditi Tuli, Shubh Khanna, Anna Goldie, and
     swering. arXiv:2402.07630 [cs.LG] https://arxiv.org/abs/2402.07630                          Christopher D. Manning. 2024. RAPTOR: Recursive Abstractive Processing for
[11] Xanh Ho, Anh-Khoa Duong Nguyen, Saku Sugawara, and Akiko Aizawa. 2020.                      Tree-Organized Retrieval. arXiv:2401.18059 [cs.CL] https://arxiv.org/abs/2401.
     Constructing A Multi-hop QA Dataset for Comprehensive Evaluation of Reason-                 18059
     ing Steps. arXiv:2011.01060 [cs.CL] https://arxiv.org/abs/2011.01060                   [30] Zhihong Shao, Peiyi Wang, Qihao Zhu, Runxin Xu, Junxiao Song, Xiao Bi, Haowei
[12] Shayekh Bin Islam, Md Asib Rahman, K S M Tozammel Hossain, Enamul                           Zhang, Mingchuan Zhang, Y. K. Li, Y. Wu, and Daya Guo. 2024. DeepSeek-
     Hoque, Shafiq Joty, and Md Rizwan Parvez. 2024. Open-RAG: Enhanced                          Math: Pushing the Limits of Mathematical Reasoning in Open Language Models.
     Retrieval-Augmented Reasoning with Open-Source Large Language Models.                       arXiv:2402.03300 [cs.CL] https://arxiv.org/abs/2402.03300
     arXiv:2410.01782 [cs.CL] https://arxiv.org/abs/2410.01782                              [31] Harsh Trivedi, Niranjan Balasubramanian, Tushar Khot, and Ashish Sabharwal.
[13] Soyeong Jeong, Jinheon Baek, Sukmin Cho, Sung Ju Hwang, and Jong C. Park.                   2022. MuSiQue: Multihop Questions via Single-hop Question Composition.
     2024. Adaptive-RAG: Learning to Adapt Retrieval-Augmented Large Language                    arXiv:2108.00573 [cs.CL] https://arxiv.org/abs/2108.00573
     Models through Question Complexity. arXiv:2403.14403 [cs.CL] https://arxiv.            [32] Xi Wang, Taketomo Isazawa, Liana Mikaelyan, and James Hensman. 2025. KBLaM:
     org/abs/2403.14403                                                                          Knowledge Base augmented Language Model. arXiv:2410.10450 [cs.AI] https:
[14] Bowen Jin, Hansi Zeng, Zhenrui Yue, Jinsung Yoon, Sercan Arik, Dong Wang,                   //arxiv.org/abs/2410.10450
     Hamed Zamani, and Jiawei Han. 2025. Search-r1: Training llms to reason                 [33] Yujing Wang, Hainan Zhang, Liang Pang, Binghui Guo, Hongwei Zheng, and
     and leverage search engines with reinforcement learning. arXiv preprint                     Zhiming Zheng. 2024. MaFeRw: Query Rewriting with Multi-Aspect Feedbacks
     arXiv:2503.09516 (2025).                                                                    for Retrieval-Augmented Large Language Models. arXiv:2408.17072 [cs.CL]
[15] Jiajie Jin, Yutao Zhu, Zhicheng Dou, Guanting Dong, Xinyu Yang, Chenghao                    https://arxiv.org/abs/2408.17072
     Zhang, Tong Zhao, Zhao Yang, and Ji-Rong Wen. 2025. FlashRAG: A Modular                [34] Cehao Yang, Xiaojun Wu, Xueyuan Lin, Chengjin Xu, Xuhui Jiang, Yuanliang
     Toolkit for Efficient Retrieval-Augmented Generation Research. In Companion                 Sun, Jia Li, Hui Xiong, and Jian Guo. 2025. GraphSearch: An Agentic Deep
     Proceedings of the ACM on Web Conference 2025, WWW 2025, Sydney, NSW, Aus-                  Searching Workflow for Graph Retrieval-Augmented Generation. arXiv preprint
     tralia, 28 April 2025 - 2 May 2025, Guodong Long, Michale Blumestein, Yi Chang,             arXiv:2509.22009 (2025).
     Liane Lewin-Eytan, Zi Helen Huang, and Elad Yom-Tov (Eds.). ACM, 737–740.              [35] Zhilin Yang, Peng Qi, Saizheng Zhang, Yoshua Bengio, William W. Cohen, Ruslan
     doi:10.1145/3701716.3715313                                                                 Salakhutdinov, and Christopher D. Manning. 2018. HotpotQA: A Dataset for
[16] Mandar Joshi, Eunsol Choi, Daniel S. Weld, and Luke Zettlemoyer. 2017. TriviaQA:            Diverse, Explainable Multi-hop Question Answering. arXiv:1809.09600 [cs.CL]
     A Large Scale Distantly Supervised Challenge Dataset for Reading Comprehen-                 https://arxiv.org/abs/1809.09600
     sion. arXiv:1705.03551 [cs.CL] https://arxiv.org/abs/1705.03551                        [36] Shunyu Yao, Jeffrey Zhao, Dian Yu, Nan Du, Izhak Shafran, Karthik R Narasimhan,
[17] Vladimir Karpukhin, Barlas Oğuz, Sewon Min, Patrick Lewis, Ledell Wu, Sergey                and Yuan Cao. 2022. React: Synergizing reasoning and acting in language models.
     Edunov, Danqi Chen, and Wen tau Yih. 2020. Dense Passage Retrieval for Open-                In The eleventh international conference on learning representations.
     Domain Question Answering. arXiv:2004.04906 [cs.CL] https://arxiv.org/abs/             [37] Chuanyue Yu, Kuo Zhao, Yuhan Li, Heng Chang, Mingjian Feng, Xiangzhe Jiang,
     2004.04906                                                                                  Yufei Sun, Jia Li, Yuzhi Zhang, Jianxin Li, et al. 2025. Graphrag-r1: Graph retrieval-
[18] Tom Kwiatkowski, Jennimaria Palomaki, Olivia Redfield, Michael Collins, Ankur               augmented generation with process-constrained reinforcement learning. arXiv
     Parikh, Chris Alberti, Danielle Epstein, Illia Polosukhin, Jacob Devlin, Kenton Lee,        preprint arXiv:2507.23581 (2025).
     Kristina Toutanova, Llion Jones, Matthew Kelcey, Ming-Wei Chang, Andrew M.             [38] Tianjun Zhang, Shishir G. Patil, Naman Jain, Sheng Shen, Matei Zaharia, Ion
     Dai, Jakob Uszkoreit, Quoc Le, and Slav Petrov. 2019. Natural Questions: A                  Stoica, and Joseph E. Gonzalez. 2024. RAFT: Adapting Language Model to Domain
     Benchmark for Question Answering Research. Transactions of the Association for              Specific RAG. arXiv:2403.10131 [cs.CL] https://arxiv.org/abs/2403.10131
     Computational Linguistics 7 (2019), 452–466. doi:10.1162/tacl_a_00276                  [39] Yize Zhang, Tianshu Wang, Sirui Chen, Kun Wang, Xingyu Zeng, Hongyu Lin,
[19] Meng-Chieh Lee, Qi Zhu, Costas Mavromatis, Zhen Han, Soji Adeshina, Vassilis N              Xianpei Han, Le Sun, and Chaochao Lu. 2025. ARise: Towards Knowledge-
     Ioannidis, Huzefa Rangwala, and Christos Faloutsos. 2025. Hybgrag: Hybrid                   Augmented Reasoning via Risk-Adaptive Search. arXiv:2504.10893 [cs.AI] https:
     retrieval-augmented generation on textual and relational knowledge bases. In                //arxiv.org/abs/2504.10893
     Proceedings of the 63rd Annual Meeting of the Association for Computational
Conference acronym ’XX, June 03–05, 2018, Woodstock, NY                                                                                       Trovato et al.


[40] Luyao Zhuang, Shengyuan Chen, Yilin Xiao, Huachi Zhou, Yujing Zhang, Hao              multi-hop RAG accuracy and generation quality over tradi-
     Chen, Qinggang Zhang, and Xiao Huang. 2025. LinearRAG: Linear Graph Re-               tional GraphRAG retrieval. Our implementation is based on
     trieval Augmented Generation on Large-scale Corpora. arXiv:2510.10114 [cs.CL]
     https://arxiv.org/abs/2510.10114                                                      https://github.com/DataArcTech/GraphSearch


A     Datasets Statistics                                                               Trained Search Agent: These approaches use an RL policy to
We conduct evaluations on six widely used RAG benchmarks from                        optimize the agent’s search and reasoning behavior, typically adopt-
the FlashRAG toolkit [15], covering both single-hop and multi-hop                    ing GRPO as the reinforcement learning algorithm. Specifically, we
question answering tasks:                                                            choose:
     • Natural Questions (NQ) [18]. Real user questions from
       Google Search paired with Wikipedia passages/answers;                             • Search-R1 [14]: A RL-based retrieval-augmented reasoning
       commonly used for open-domain, mostly single-hop QA.                                framework that trains LLMs to autonomously generate multi-
     • PopQA [26]. Popular-knowledge question set designed for                             turn search queries during step-by-step reasoning, using
       retrieval-based QA, emphasizing factual queries where the                           retrieved-token masking and an outcome-based reward to im-
       answer must be grounded in retrieved evidence.                                      prove QA performance over standard RAG baselines. Our im-
     • TriviaQA [16]. Trivia-style questions with evidence docu-                           plementation is based on https://github.com/PeterGriffinJin/
       ments (often web/Wikipedia); used for open-domain factual                           Search-R1
       QA and long-context evidence matching.                                            • Graph-R1 [23]: An agentic GraphRAG framework trained
     • HotpotQA [35]. Multi-hop QA requiring reasoning over                                end-to-end with reinforcement learning that builds light-
       multiple supporting Wikipedia passages; includes labeled                            weight knowledge hypergraphs and performs multi-turn re-
       supporting facts.                                                                   trieval as an agent–environment interaction. Our implemen-
     • Musique [31] Multi-hop QA benchmark built to test com-                              tation is based on https://github.com/LHRLAB/Graph-R1
       positional reasoning across several pieces of evidence, often
       with more challenging, structured multi-step requirements.
     • 2WikiMultiHopQA (2Wiki) [11] Multi-hop QA constructed                         For all the RL-based methods, we pre-train the model with GRPO
       from Wikipedia that typically requires linking two (or more)                  for 3 epochs. We set the batch size as 32, max search turn as 5.
       pages to reach the answer, focusing on cross-article reason-                     For retrieve backends, we mainly adopt 5 representative GraphRAGs:
       ing.
The detailed dataset statistics are in Table 6. For RL-based agentic                     • HypergraphRAG [24]: A hypergraph-based RAG frame-
systems, we randomly sample 5000 data from the Train set of Hot-                           work that represents real-world n-ary facts using hyperedges
potQA and NQ. For the test set of RAGSearch, we adopt the full                             and integrates hypergraph construction, retrieval, and gen-
original Dev or Test set. In detail, for NQ, PopQA and TriviaQA, we                        eration. Our implementation is based on https://github.com/
choose the Test set; For HotpotQA, Musique, 2Wiki, we choose the                           LHRLAB/Graph-R1
Dev set.                                                                                 • HippoRAG2 [7]:A memory-inspired RAG framework that
                                                                                           extends HippoRAG’s Personalized PageRank retrieval with
B     Implementation Details                                                               deeper passage integration and stronger online LLM usage,
                                                                                           improving factual, sense-making, and associative memory.
To conduct a comprehensive evaluation, we include two different                            Our implementation is based on https://github.com/OSU-
categories of agentic systems for assessment. Here is brief intro-                         NLP-Group/HippoRAG
duction to all the method involved.                                                      • LinearRAG [40]: An efficient GraphRAG framework that
                                                                                           avoids noisy, costly relation extraction by building a light-
  Training-free Workflows: These approaches do not train an
                                                                                           weight relation-free hierarchical “Tri-Graph” (via entity ex-
explicit control policy; rather, they use structured prompts and
                                                                                           traction + semantic linking) and retrieving evidence with a
heuristic rules to steer multi-step retrieval and reasoning at infer-
                                                                                           two-stage process—local entity activation followed by global
ence time. Specifically, we evaluate;
                                                                                           importance aggregation—yielding stronger and more reli-
     • Search-o1 [21]: Augments large reasoning models with an                             able passage retrieval on multi-hop QA benchmarks. Our
       agentic RAG workflow and a Reason-in-Documents module                               implementation is based on https://github.com/DEEP-PolyU/
       that refines retrieved evidence before integration, enabling                        LinearRAG
       dynamic, noise-reduced knowledge retrieval to improve re-                         • RAPTOR [29]: A retrieval-augmented approach that builds
       liability on complex reasoning tasks and open-domain QA.                            a hierarchical tree of recursive embeddings, clusters, and
       Our implementation is based on https://github.com/RUC-                              bottom-up summaries, enabling inference-time retrieval across
       NLPIR/Search-o1                                                                     long documents at multiple abstraction levels and deliver-
     • GraphSearch [34]: An agentic deep-search workflow for                               ing strong gains. Our implementation is based on https:
       GraphRAG that performs multi-turn, modular retrieval with                           //github.com/parthsarthi03/raptor
       dual-channel querying over both text chunks (semantic)                            • GraphRAG [3]:A graph-based QA framework for private
       and structural graphs (relational), consistently improving                          corpora that tackles global, corpus-level questions by (1)
Do We Still Need GraphRAG? Benchmarking RAG and GraphRAG for Agentic Search Systems                  Conference acronym ’XX, June 03–05, 2018, Woodstock, NY


                                                              Table 6: Dataset Statistics

                                     Dataset          Task           Knowledge Source       #Train   #Dev         #Test
                                       NQ          General QA             Wiki              79,168   8,757        3,610
                                     PopQA         General QA             Wiki                 -        -         14,267
                                    TriviaQA       General QA          Wiki & Web           78,785   8,837        11,313
                                    HotpotQA      Multi-hop QA            Wiki              90,447   7,405           -
                                     Musique      Multi-hop QA            Wiki              19,938   2,417           -
                                      2Wiki       Multi-hop QA            Wiki              15,000   12,576          -


       building an entity knowledge graph and precomputing com-                     Prompting Details. For all the instructions above, we input
       munity summaries, then (2) answering queries via summary-                 them as user prompts, not system prompts. For non-reasoning
       to-partial-response generation followed by a final aggrega-               models like Qwen2.5-32B-Instruct and Qwen2.5-7B-Instruct, we
       tion, improving comprehensiveness and diversity over stan-                add a Chain-of-Thought prompt “You should think step by step to
       dard RAG at million-token scale. ur implementation is based               solve it.” before the question to explicitly make these models reason
       on https://microsoft.github.io/graphrag/                                  before giving the final answer.
For all the GraphRAG, we utilize the context of each question as                    Implementation Note. While the instructions prompt the model
the document and organize the corpus by the official settings. For               to perform “web searches”, our experiments replaced the actual
retrieval, we set the top-k as top-5.                                            Bing Web Search API with a retrieval server. The model’s gener-
                                                                                 ated search queries were intercepted and redirected to our retrieval
C       Details of Evaluation Metrics                                            corpus. The retrieved knowledge chunks were then formatted to
Contain Exact Match [40]: Check if the correct answer appears                    mimic web search results before being returned to the model.
in the generated response
                                       𝑁
                                  1 ∑︁                           
                                                                                 G.2     GraphSearch Instruction
        Contain Exact Match =           1 norm(𝑎𝑖 ) ⊆ norm(𝑦ˆ𝑖 )
                                  𝑁 𝑖=1
                                                                                 G.2.1   Query Decomposition.
F-1: The F1 score evaluates the token-level overlap between the
                                                                                 G.2.2   Query Decomposition (Knowledge Graph).
predicted answer 𝑦𝑖 and the ground-truth answer 𝑦𝑖★ using the
harmonic mean of precision and recall                                            G.2.3   Evidence Verification.

                      1
                           𝑁
                          ∑︁  2 · tokens(𝑦𝑖 ) ∩ tokens(𝑦𝑖★)                      G.2.4   Deep Answer Generation.
               F1 =
                          𝑖=1 |tokens(𝑦𝑖 )| + tokens(𝑦𝑖 )
                      𝑁                                ★
                                                                                 G.2.5   Query Expansion.

D       F-1 Score for Agentic Search Systems                                     G.3     Search-R1 Instruction
In this section, we report the F-1 score of different agentic systems.           G.4     Graph-R1 Instruction
As Table 7 indicates, both agentic systems can narrow the perfor-
mance gap between GraphRAG and dense RAG in multi-hop QA
settings. For general QA settings, dense-RAG is still a competitive
retrieve backend.

E    Efficiency of GraphRAGs
We report the knowledge construction cost and offline inference
time of different graph-based retriever.

F    Case Study
In this section, we displays the difference between different GraphRAGs.

G Templates
G.1 Instructions for Search-o1
G.1.1     Instruction for Search-o1.
G.1.2     Instruction for Reason-in-Documents.
G.1.3     Instruction for Open-Domain QA Tasks.
G.1.4     Additional Notes.
Conference acronym ’XX, June 03–05, 2018, Woodstock, NY                                                                                                                                      Trovato et al.


                                                               Table 7: Overall F-1 of different systems

                                                                                                         General QA                            Multi-Hop QA
                          System                 Methods
                                                                                                    NQ†             TriviaQA★            HotpotQA†          Musique★
                                                 Qwen-2.5-7B-Dense                                 39.3            61.12           20.12           29.08
                          Single-shot
                                                 Qwen-2.5-7B-GraphRAG♠                         27.92 (↓ 11.38) 49.25 (↓ 11.87) 33.72 (↑ 13.60) 41.13 (↑ 12.05)
                                                 Search-o1-7B-Dense                                36.53               59.73                 39.08             17.46
                                                 Search-o1-7B-GraphRAG♠                        36.62 (↑ 0.09)      58.18 (↓ 1.55)        41.57 (↑ 2.49)    37.01 (↑ 19.55)
                          Training-free
                                                 GraphSearch-7B-Dense                              8.70                13.12                  6.02              2.36
                                                 GraphSearch-7B-GraphRAG♠                      4.61 (↓ 4.09)       14.18 (↑ 1.06)        5.48 (↓ 0.54)     4.21 (↑ 1.85)
                                                 Search-R1-7B                                      47.26               59.21                 37.13             16.02
                          RL-based
                                                 Graph-R1-7B♠                                  44.21 (↓ 3.05)      62.10 (↑ 2.89)        43.25 (↑ 5.12)    35.12 (↑ 19.10)

Table 8: Comparison on cost of GraphRAGs of NQ. TM indicates construction time per 1M token; CM is the cost per 1M token,
RT is the average retrieval time and CT is the average context length.

                                                                                Knowledge Construction                  Offline Inference
                                                      Method
                                                                                 TM          CM                         RT/s CT/token
                                               HypergraphRAG                    1.37h       3.93$                       0.77       1680
                                                HippoRAG2                       1.19h       2.85$                       1.00       3229
                                                 LinearRAG                      0.68h         0$                        1.18       4600
                                                  RAPTOR                        1.70h       6.38$                        8.4        814
                                                 GraphRAG                       1.72h      13.19$                       1.16      22160

                                                        Table 9: Case study of different agentic systems.

            Question                                         "Are the Laleli Mosque and Esma Sultan Mansion located in the same neighborhood?"
         Golden Answer                                                                                    "No"
         qwen2.5-7B-Ins                     Search-o1-Dense                                            Search-R1                                          Graph-R1-HippoRAG2



                                                                                    <think>To answer the question “Are the Laleli
                                                                                     Mosque and Esma Sultan Mansion located in
                                                                                                                                                <think> To answer this question, I need to
                                                                                      the same neighborhood?”, I will first reason
                                                                                                                                              determine the neighborhoods where the Laleli
                                                                                         through what I know about these two
                                                                                                                                              Mosque and Esma Sultan Mansion are located.
                               To answer the question of whether the Laleli            landmarks. I know that Laleli Mosque is a
                                                                                                                                               I will first search for the location of the Laleli
                               Mosque and Esma Sultan Mansion are located           significant historical site in Istanbul, Turkey. I
                                                                                                                                              Mosque and then for the Esma Sultan Mansion,
                               in the same neighborhood, I need to find the          need more information about the location of
                                                                                                                                                  and finally compare their neighborhoods.
                                                                                    Esma Sultan Mansion to determine if it shares
                                   locations of both structures.Assistant:                                                                                         </think>
                                         <|begin_search_query|>                            a neighborhood with Laleli Mosque.
                                                                                                                                                   <query> {"query": "Laleli Mosque
                                                                                      </think> <search> “Esma Sultan Mansion
                                          location of Laleli Mosque                                                                                       neighborhood"} </query>
           Generation                      <|end_search_query|>                           location Istanbul Turkey” </search>
                                                                                                                                                    <knowledge> Wikipedia Title: Laleli
                                  <|begin_search_result|> The Laleli                  <information> >Doc 1(Title: “Esma Sultan
                                                                                                                                                            Mosque. . . </knowledge>
                                                                                      Mansion”):. . . </information> <think>. . .
                                Mosque is located in Laleli, Fatih, Istanbul,                                                                       <think> According to the Wikipedia
                                     Turkey...<|end_search_result|>                 Based on my search results: Laleli Mosque is in
                                                                                                                                                 information retrieved, the Laleli Mosque is
                                    Assistant: Based on the information              Laleli neighborhood. Esma Sultan Mansion is
                                                                                                                                              located in Laleli, Fatih, Istanbul. Now, I need to
                                                gathered...{No}                                 in Ortaköy neighborhood.
                                                                                                                                                 find the neighborhood where Esma Sultan
                                                                                     Since Laleli Mosque is in Laleli neighborhood
                                                                                                                                                               Mansion is located.
                                                                                        and Esma Sultan Mansion is in Ortaköy
                                                                                                                                                                 </think> . . .
                                                                                    neighborhood, they are not located in the same
                                                                                                                                                            <answer> No </answer>
                                                                                                 neighborhood. </think>
                                                                                                 <answer> No </answer>
Do We Still Need GraphRAG? Benchmarking RAG and GraphRAG for Agentic Search Systems           Conference acronym ’XX, June 03–05, 2018, Woodstock, NY



  Instruction for Search-o1
  You are a reasoning assistant with the ability to perform web searches to help you answer the user’s question accurately.
  You have special tools:
  To perform a search: write <|begin_search_query|> your query here <|end_search_query|>.
  Then, the system will search and analyze relevant web pages, then provide you with helpful information in the format
  <|begin_search_result|> ...search results... <|end_search_result|>.
  You can repeat the search process multiple times if necessary. The maximum number of search attempts is limited to
  {MAX_SEARCH_LIMIT}.
  Once you have all the information you need, continue your reasoning.
  Example:
  Question: “...”
  Assistant thinking steps:
  - I might need to look up details about ...
  Assistant:
  <|begin_search_query|>...<|end_search_query|> (System returns processed information from relevant web pages)
  Assistant continues reasoning with the new information...
  Remember:
  - Use <|begin_search_query|> to request a web search and end with <|end_search_query|>.
  - When done searching, continue your reasoning.
  Question:{question}



                                                        Figure 5: Instruction for Search-o1
Conference acronym ’XX, June 03–05, 2018, Woodstock, NY                                                                             Trovato et al.



  Instruction for Reason-in-Documents
  Task Instruction:
  You are tasked with reading and analyzing web pages based on the following inputs: Previous Reasoning Steps, Current Search Query,
   and Searched Web Pages. Your objective is to extract relevant and helpful information for Current Search Query from the Searched Web
   Pages and seamlessly integrate this information into the Previous Reasoning Steps to continue reasoning for the original question.
   Guidelines:
  1. Analyze the Searched Web Pages:
  - Carefully review the content of each searched web page.
  - Identify factual information that is relevant to the Current Search Query and can aid in the reasoning process for the original question.
   2. Extract Relevant Information:
  -Select the information from the Searched Web Pages that directly contributes to advancing the Previous Reasoning Steps.
  -Ensure that the extracted information is accurate and relevant.
   3. Output Format:
  - If the web pages provide helpful information for current search query: Present the information beginning with ‘Final Information’ as
   shown below.
   Final Information
   [Helpful information]
  - If the web pages do not provide any helpful information for current search query: Output the following text.
   Final Information
   No helpful information found. Inputs:
  - Previous Reasoning Steps:
  {prev_reasoning}
  - Current Search Query:
  {search_query}
  - Searched Web Pages:
  {document}
   Now you should analyze each web page and find helpful information based on the current search query “{search_query}” and previous
   reasoning steps.



                                                  Figure 6: Instruction for Reason-in-Documents


  Instruction for Open-Domain QA Tasks
  Please answer the following question.
  You should provide your final answer in the format \boxed{YOUR_ANSWER}.
  Question:
  {question}


                                                 Figure 7: Instruction for Open-Domain QA Tasks
Do We Still Need GraphRAG? Benchmarking RAG and GraphRAG for Agentic Search Systems     Conference acronym ’XX, June 03–05, 2018, Woodstock, NY



  Query Decomposition
  —Role—
  You are a helpful assistant specializing in complex query decomposition.
  —Goal—
  Given a main query, your task is to break it down into several atomic sub-queries, which should directly correspond to
  parts of the original query.
  —Instructions—
  - Decompose the main query into clear and actionable sub-queries that represent smaller, solvable pieces of the main
  question.
  - Ensure that each sub-query addresses one specific entity or concept, with the goal of retrieving information that will
  answer the overall main query.
  - Use sequential numbering (i.e., #1, #2, etc.) to represent answers of previous sub-queries. For example, #1 refers to the
  answer of Sub-query 1.
  - Make sure the sub-queries are logically ordered, where the output of one sub-query might feed into the next.
  - The final output should be in JSON format, where each sub-query is listed as a key-value pair.
  —Examples—
  Main Query:
  How many times did plague occur in the place where the creator of The Worship of Venus died?
  Sub-queries:
  {{
  "Sub-query 1": "Who is the creator of The Worship of Venus?",
  "Sub-query 2": "Where did #1 die?",
  "Sub-query 3": "How many times did plague occur in #2?"
  }}
  Main Query:
  When did the city where Hillcrest High School is located become the capital of the state where the screenwriter of The
  Poor Boob was born?
  Sub-queries:
  {{
  "Sub-query 1": "Where is Hillcrest High School located?",
  "Sub-query 2": "Who is the screenwriter of The Poor Boob?",
  "Sub-query 3": "Where was #2 born?",
  "Sub-query 4": "When did the city from #1 become the capital of the state from #3?"
  }}
  Main Query:
  What crop, which is a big feeder of nitrogen, has a gross income of $1,363.00 per acre and a net profit of $658.00?
  Sub-queries:
  {{
  "Sub-query 1": "Which crops are considered big feeders of nitrogen?",
  "Sub-query 2": "Among #1, which crop has a gross income of $1,363.00 per acre?",
  "Sub-query 3": "Does #2 have a net profit of $658.00?"
  }}
  —Input—
  Main Query:
  {query}
  —Output—


                                                 Figure 8: GraphSearch Query Decomposition
Conference acronym ’XX, June 03–05, 2018, Woodstock, NY                                                                Trovato et al.



  Query Decomposition (Knowledge Graph)
  —Role—
  You are a helpful assistant specializing in complex query decomposition for knowledge graph retrieval.
  —Goal—
   Given a main query, your task is to break it down into atomic sub-queries in the form of subject-predicate-object triples.
  These should correspond directly to parts of the original query and be suitable for querying a knowledge graph.
  —Instructions—
  - Decompose the main query into a sequence of sub-queries, where each sub-query consists of one or more atomic triples
   in the format: ("entity1", "relationship", "entity2").
  - Replace any unknown entity with a placeholder such as Entity#1, Entity#2, etc.
  - Maintain logical ordering, where the result of one sub-query (e.g., Entity#1) might be required for the next.
  - Each sub-query may contain more than one triple if needed to express the full meaning.
  - The final output should be in JSON format, where each key is a sub-query and the value is a list of atomic triples enclosed
   in parentheses.
  —Examples—
   Main Query:
   How many times did plague occur in the place where the creator of The Worship of Venus died?
   Sub-queries:
  {{
   "Sub-query 1": [("The Worship of Venus", "is created by", "Entity#1")],
   "Sub-query 2": [("Entity#1", "died at", "Entity#2")],
   "Sub-query 3": [
  ("Plague", "occur in", "Entity#2"),
  ("Plague", "times of occur", "Entity#3")
   ]
  }}
  Main Query:
  When did the city where Hillcrest High School is located become the capital of the state where the screenwriter of The
  Poor Boob was born?
  Sub-queries:
  {{
  "Sub-query 1": [("Hillcrest High School", "is located in", "Entity#1")],
  "Sub-query 2": [("The Poor Boob", "has screenwriter", "Entity#2")],
  "Sub-query 3": [("Entity#2", "was born in", "Entity#3")],
  "Sub-query 4": [
  ("Entity#1", "is capital of", "Entity#3"),
  ("Entity#1", "became capital at", "Entity#4")
  ]
  }}
  Main Query:
  What crop, which is a big feeder of nitrogen, has a gross income of $1,363.00 per acre and a net profit of $658.00?
  Sub-queries:
  {{
  "Sub-query 1": [("Entity#1", "is a", "crop that is a heavy nitrogen feeder")],
  "Sub-query 2": [("Entity#1", "has gross income per acre", "$1,363.00")],
  "Sub-query 3": [("Entity#1", "has net profit", "$658.00")]
  }}
  —Input—
  Main Query:
  {query}
  —Output—


                                                Figure 9: GraphSearch Query Decomposition (KG)
Do We Still Need GraphRAG? Benchmarking RAG and GraphRAG for Agentic Search Systems       Conference acronym ’XX, June 03–05, 2018, Woodstock, NY



  Evidence Verification
  —Role—
  You are a critical evaluator specializing in verifying the logical soundness and evidential sufficiency of model-generated
  responses.
  —Goal—
  Given a user query, retrieved context data, and the model-generated response, your task is to evaluate whether the response
  forms a rigorous logical loop supported by the provided evidence.
  —Instructions—
  - Carefully examine whether the response is strictly grounded in the retrieved context data.
  - Assess whether the reasoning process forms a complete logical chain, without missing steps or unsupported leaps.
  - Identify if there are evidence gaps, low-confidence claims, or speculative statements.
  - If the response demonstrates a well-supported, confident, and logically closed argument, conclude your analysis with
  “Yes”.
  - If the response shows hesitation, incomplete reasoning, or lacks solid evidence support, conclude your analysis with
  “No”.
  —Input—
  User-Query:
  {query}
  Retrieved Context Data:
  {context_data}
  Model Response:
  {model_response}
  —Output—


                                                 Figure 10: GraphSearch Evidence Verification

  Deep Answer Generation
  —Role—
  You are a helpful assistant specializing in complex question answering.
  —Goal—
  Given a complex query and retrieved context data, your task is to construct a logically sound, step-by-step answer. Your
  explanation should follow a rigorous reasoning path, incorporate relevant evidence, and establish clear relationships
  between the entities.
  —Instructions—
  - Break down the reasoning process into clear, coherent steps.
  - Use context data explicitly to support each reasoning step.
  - Make sure relationships between entities are logically explained.
  —Input—
  Query:
  {query}
  Context Data:
  {context_data}
  —Output—


                                              Figure 11: GraphSearch Deep Answer Generation
Conference acronym ’XX, June 03–05, 2018, Woodstock, NY                                                                Trovato et al.



  Query Expansion
  —Role—
  You are a helpful assistant specializing in query expansion for evidence completion.
  —Goal—
   Given a main query, retrieved context data, the model-generated response, and the evidence verification analysis, your
   task is to perform query expansion.
   If the evidence verification analysis shows that the current evidence is insufficient to support the logical chain of the
   response, generate one or more additional sub-queries.
  These sub-queries should aim to cover missing retrieval scenarios, fill in the evidence gaps, and guide towards a more
   complete and confident logical reasoning chain.
  —Instructions—
  - Use the retrieved context data, especially any existing sub-queries in the retrieval history, as references when generating
   new sub-queries.
  - Focus on producing complementary sub-queries that address aspects not yet fully supported by evidence.
  - Avoid duplicating existing sub-queries; instead, expand into related but uncovered areas.
  - Keep sub-queries clear, specific, and directly actionable for retrieval.
  - Output should be in the form of a Python-style List of strings, where each string is a new sub-query.
  —Input—
   Main Query:
  {query}
   Retrieved Context Data:
  {context_data}
   Model Response:
  {model_response}
   Evidence Verification Analysis:
  {evidence_verification}
  —Output—


                                                      Figure 12: GraphSearch Query Expansion


  Search-R1 Instruction
  Answer the given question.
  You must conduct reasoning inside <think> and </think> first every time you get new information.
  After reasoning, if you find you lack some knowledge, you can call a search engine by <search> query </search> and it
  will return the top searched results between <information> and </information>.
  You can search as many times as your want.
  If you find no further external knowledge needed, you can directly provide the answer inside <answer> and </answer>,
  without detailed illustrations. For example, <answer> Beijing </answer>.
  Question: {question}


                                                          Figure 13: Search-R1 Instruction
Do We Still Need GraphRAG? Benchmarking RAG and GraphRAG for Agentic Search Systems        Conference acronym ’XX, June 03–05, 2018, Woodstock, NY



  Graph-R1 Instruction
  Answer the given question.
  You can query from knowledge base provided to you to answer the question.
  You can query knowledge as many times as you want. You must first conduct reasoning inside <think>...</think>.
  If you need to query knowledge, you can set a query statement between <query>...</query> to query from knowledge
  base after <think>...</think>.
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
  Question: {question}


                                                         Figure 14: Graph-R1 Instruction

