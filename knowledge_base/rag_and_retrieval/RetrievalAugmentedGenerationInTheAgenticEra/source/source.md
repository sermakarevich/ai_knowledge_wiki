# Retrieval-Augmented Generation in the Agentic Era: Tradition, Present, and Prospect
Source: https://arxiv.org/pdf/2611.30181
Kind: pdf
Fetched: 2026-12-04T05:47:39.368813+00:00
Tool: pdftotext

                                              Retrieval-Augmented Generation in the Agentic Era:
                                                                    Tradition, Present, and Prospect

                                                              Chenming Tang1 Haolin Li1 Yiran Li1 Zixian Yang1
                                                              Lizhu Zhai2 Rui Sun2 Qizhou Huang2 Yunfang Wu1,†
                                         1
                                             State Key Laboratory of Multimedia Information Processing, School of Computer Science, Peking University
                                                                     2
                                                                       China United Network Communications Group Co., Ltd.
                                                                            tangchenming@stu.pku.edu.cn     wuyf@pku.edu.cn




arXiv:2611.30181v1 [cs.CL] 23 Nov 2026
                                                      Abstract. Retrieval-augmented generation (RAG) couples frozen language models
                                                      with external, updatable knowledge, so that generation is grounded in retrieved
                                                      evidence rather than in parametric memory alone. This work maps RAG in the
                                                      agentic era by joining them on a single lifecycle axis, from offline indexing through pre-
                                                      retrieval, retrieval, post-retrieval, and orchestration over these stages. It treats indexing
                                                      and orchestration as first-class components and agentic workflows as a paradigm of
                                                      their own, and it covers the agentic work that has appeared since those reviews.
                                                      Beyond these components, it covers evaluation, applications, and the questions that
                                                      remain open for future exploration. From tradition to present and beyond, this work
                                                      systematically reviews RAG from a perspective of the agentic era.

                                         1 Introduction
                                             Language models (LMs) have become remarkably capable, yet adapting them to the virtually
                                         infinite world knowledge is still non-trivial. Once training ends, what a model knows is frozen
                                         into its parameters, and it can be incomplete, incorrect, or out of date. A model cannot answer
                                         questions about knowledge it was not trained on: a client’s files, a product catalogue, yesterday’s
                                         news. Teaching it that knowledge by fine-tuning is often not an option at all: it needs the weights,
                                         and a black-box model does not expose them. Even with the weights, the run scales with the data
                                         and degrades what the model could already do [1]. Nor does the model fail quietly: it invents
                                         answers [2], it cannot point to the passage that supports a right answer, and it cannot make full use
                                         of its context [3]. Retrieval-augmented generation (RAG) has therefore become the default way to
                                         adapt a model to knowledge that does not live in its parameters.
                                             RAG couples a frozen language model, the generator, with external knowledge, held in corpora
                                         that can be updated and that a retriever searches: given a query, it retrieves relevant evidence and
                                         conditions generation on both the query and that evidence. Lewis et al. [4] introduced the term
                                         with a dense retriever and a sequence-to-sequence generator on knowledge-intensive tasks, and it
                                         has since spread to nearly every setting where an LM answers from external text.
                                             Every step of that chain is a design decision: what is stored offline (indexing), how the query is
                                         prepared (pre-retrieval), how evidence is matched (retrieval), what evidence reaches the model and
                                         in what form (post-retrieval), and in what order the steps run (orchestration). Together they form
                                         the lifecycle this review follows. Figure 1 shows the stages end to end, and Figure 2 previews the
                                         taxonomy that organizes the rest of the review.
                                                †
                                                    Corresponding author.



                                                                                                   1
                                 Offline
     Offline     Corpus                          Index
                                Indexing

                                                     Orchestration
                                                      & workflow

                                  Pre-                             Post-
     Online      Query                         Retrieval                      Generation         Answer
                                retrieval                        retrieval




                                                    iterate / re-retrieve


Figure 1 The RAG lifecycle. The offline row builds the index from the corpus; the online row reuses that index
for every query, passing it through pre-retrieval, retrieval, and post-retrieval to generation. Orchestration
decides whether the online stages run once, branch, iterate, recurse, or are driven by an agent.


    One question cuts across all five: who decides the control flow. In a pipeline the designer fixes it
in advance, loops included; in an agent the model chooses at run time whether to retrieve, what to
retrieve, and how often. The stages are the same in both cases, but in the second none of them is
scheduled ahead of time. Because these systems differ in who decides rather than in which stage
they alter, we discuss agentic RAG separately.
    Existing RAG reviews fall into two groups (Section 2): those that map the pre-agent pipeline,
and those that treat agentic RAG in isolation with that pipeline as background. The two are only
weakly connected. A reader of the former cannot tell what RAG is like in the agentic era, what
is changed by agents, and what remains unchanged; a reader of the latter has limited idea of the
underlying layers beneath the agent, and what RAG is like before agents. This review connects
them, and aims at a compact and coherent map walking through RAG from tradition to present and
beyond. It puts both on a single lifecycle axis, so that a 2020 retriever and a 2026 agent are read at
the same points in the same sequence. Table 1 shows how this review differs from existing ones.
    The review proceeds as follows. Section 2 situates it against prior RAG reviews; Sections 3–7 take
the five lifecycle components in turn; Section 8 turns to agentic RAG; Section 9 covers evaluation,
Section 10 applications, and Section 11 the questions that remain open for future exploration.


2 Related Work
    RAG has attracted a large and rapidly growing review literature spanning multiple topics. In
this section, we categorize and introduce the most representative and impactful RAG reviews.

General RAG reviews. These reviews focus on the general RAG literature. To the best of our
knowledge, Li et al. [121] is the earliest review on RAG and consolidate pre-LLM retrieval-augmented
text generation, focusing on sources, metrics, models, and tasks. With the rise of large-scale LMs,
general reviews pivot to the RAG–LM interface. Fan et al. [122] review retrieval-augmented language
models with a special focus on techniques of retrieval, generation, and training. Gao et al. [123]
introduce three paradigms with respect to the development of RAG approaches: naive RAG,
advanced RAG, and modular RAG. Sharma [124] organize RAG architectures based on their focuses:
retriever-centric, generator-centric, hybrid, and robustness-oriented. Cheng et al. [125] bring a
linearized review of both basic RAG techniques and advanced RAG approaches. Wu et al. [126]


                                                      2
                                    Chunking (§3.1)          Late Chunking [5], LumberChunker [6], Meta-Chunking [7], MoC [8]

                                      Document
                                                             Doc2query [9], QBR [10]
                                   augmentation (§3.2)
                                                             MemWalker [11], RAPTOR [12], TreeRAG [13], DiscoRAG [14],
                                       Trees (§3.3)
                                                             DISRetrieval [15], SproutRAG [16]
           Offline Indexing (§3)
                                                             GraphRAG [17], HippoRAG [18], LightRAG [19], AutoGraph-R1 [20],
                                      Graphs (§3.3)          SubgraphRAG [21], MiniRAG [22], SURGE [23], T-Retriever [24],
                                                             LinearRAG [25], TIGRAG [26]

                                   Hypergraphs (§3.3)        HyperGraphRAG [27], PropRAG [28]

                                     Ontology (§3.3)         OG-RAG [29], MultiCube-RAG [30]

                                                             SKR [31], Rowen [32], Adaptive-RAG [33], RAGRouter [34], UAR [35],
                                     Routing (§4.1)
                                                             Flare-Aug [36]
             Pre-retrieval (§4)
                                        Query                DSP [37], QE [38], HyDE [39], Query2Doc [40], Query Rewriting [41],
                                   augmentation (§4.2)       GAR-meets-RAG [42], RQ-RAG [43], UniRAG [44]

                                      Sparse (§5.1)          BM25 [45]

                                      Dense (§5.2)           DPR [46], ColBERT [47], AAR [48], Multi-head RAG [49]


              Retrieval (§5)          Hybrid (§5.3)          sparse–dense fusion [50, 51], RRF [52]

                                                             MemWalker [11], RAPTOR [12], TreeRAG [13], DISRetrieval [15],
 RAG                                                         T-Retriever [24], HippoRAG [18], GraphRAG [17], LightRAG [19],
                                    Structured (§5.4)
                                                             SubgraphRAG [21], PropRAG [28], HyperGraphRAG [27],
                                                             TaSR-RAG [53], PyRAG [54]

                                                             Re2G [55], GenRT [56], RankGPT [57], PRP [58], ChunkRAG [59],
                                    Reranking (§6.1)         RankRAG [60], SparseRAG [61], DynamicRAG [62], EBCAR [63],
                                                             CoRank [64], SANE [65]

                                                             FilCo [66], PRCA [67], Token Elimination [68], RECOMP [69],
            Post-retrieval (§6)     Refinement (§6.2)        Provence [70], Corrective RAG [71], StructRAG [72], DTCRS [73],
                                                             LongRefiner [74], SARG [75], RAS [76], SLIDERS [77], RAG-CSM [78]

                                                             In-Context RALM [79], RA-DIT [80], FiD [81], FiD-Light [82],
                                      Fusion (§6.3)          COCOM [83], xRAG [84], REFRAG [85], Retro [86], kNN-LM [87],
                                                             Efficient kNN-LM [88], REST [89], RePlug [90], P-RAG [91]

                                      Linear (§7.1)          RAG [4], Re2G [55], MedRGAG [92]

                                    Branching (§7.2)         GRG [93], BlendFilter [94], RePlug [90]

                                                             IRCoT [95], Iter-RetGen [96], FLARE [97], Self-Memory [98],
                                     Iterative (§7.3)
                                                             ReflectiveRAG [99], RAS [76], Q-RAG [100]
            Orchestration (§7)
                                    Recursive (§7.4)         ToC [101], RA-ISF [102], TreeRare [103]

                                                             Self-RAG [104], MA-RAG [105], Graph-R1 [106], Search-R1 [107],
                                                             Search-o1 [108], DeepRAG [109], HiPRAG [110], Search-R2 [111],
                                      Agentic (§8)           JADE [112], A-RAG [113], DocNavRAG [114], VecTree-RAG [115],
                                                             CoRAG [116], LogicRAG [117], MMOA-RAG [118], TeaRAG [119],
                                                             IGPO [120]



Figure 2 The five-component taxonomy of the RAG lifecycle. Section numbers (§) point to the section or
subsection that discusses each stage and category.




                                                         3
Review                  Scope            Organizing axis               Traditional RAG Agentic RAG
Li et al. [121]         General          Text generation                       ✓                ✗
Fan et al. [122]        General          Pipeline                              ✓                ✗
Gao et al. [123]        General          Paradigms                             ✓                ✗
Sharma [124]            General          Architecture focuses                  ✓                ✗
Cheng et al. [125]      General          Techniques                            ✓                ✗
Wu et al. [126]         General          Pipeline                              ✓                ✗
Huang and Huang [127]   General          Pipeline                              ✓                ✗
Peng et al. [128]       Graph RAG        Pipeline                              △                ✗
Zhang et al. [129]      Graph RAG        Knowledge operations                  △                ✗
Singh et al. [130]      Agentic RAG      Agent techniques                      ✗                ✓
Mishra et al. [131]     Agentic RAG      Architectures and patterns            ✗                ✓
Yu et al. [132]         Evaluation       Evaluation components                 ✓                ✗
Ni et al. [133]         Trustworthy      Trustworthy dimensions                ✓                △
Mei et al. [134]        Multi-modality   Pipeline                              ✓                △
Zhao et al. [135]       Multi-modality   Modality                              ✓                ✗
Ours                    General          RAG lifecycle                         ✓                ✓

Table 1 Representative RAG reviews and how this review is positioned. ✓ = covered; △ = partially covered;
✗ = not addressed.


review RAG from a pipeline perspective with an emphasis on retrieval fusion (query-based, logits-
based, latent, and parametric). Huang and Huang [127] adopt a four-stage pipeline (pre-retrieval,
retrieval, post-retrieval, generation) to organize RAG approaches. Our organization, focusing on
the whole lifecycle of RAG, is inspired by Huang and Huang [127], but we treat indexing and
orchestration as first-class components and additionally discuss the recent stream of agentic RAG
that has appeared since those reviews.

Graph RAG reviews. A fast-growing family studies explicit graph structure, which is widely
adopted. Peng et al. [128] give a comprehensive overview for Graph RAG, focusing on indexing,
retrieval, generation, and training. Zhang et al. [129] introduce techniques for organization, retrieval,
and integration of knowledge in Graph RAG. In this review, we treat graph methods as one option
inside indexing (Section 3) rather than as a separate first-class paradigm.

Agentic RAG reviews. A dedicated agentic RAG literature emerged with the development
of agents. Singh et al. [130] review agentic RAG with an emphasis on techniques in the agent
literature (e.g., planning, memory, reflection), while Mishra et al. [131] systematize architectural
components and workflow design patterns. These reviews are deep on autonomy but largely assume
the traditional RAG pipeline as background. Meanwhile, there have been a lot of novel and modern
agentic approaches for RAG emerging after their publications, which have never been reviewed.
Although agentic RAG can be categorized as a type of orchestration (Section 7), we discuss it in a
separate section (Section 8) since its paradigm is significantly different from prior ones.

Reviews of specific facets. There are a few reviews focusing on different perspectives of RAG
like evaluation, trustworthiness, and multi-modality. Yu et al. [132] review evaluation for RAG,
focusing on target, dataset, and metric. Ni et al. [133] review trustworthy RAG across multiple
dimensions of trustworthiness. Mei et al. [134] review multimodal RAG, while Zhao et al. [135]
review RAG for AI-generated content across modalities. We primarily review the general aspects of


                                                       4
                                                                Document
                                                               augmentation


                          Documents           Chunking                               Index


                                                                Topology &
                                                                 structures


Figure 3 Offline indexing. Documents are chunked and an index is built (solid); the two middle steps
are optional and corpus-specific (dashed). Augmentation enriches what is indexed, while trees, graphs and
hypergraphs change how it is organized.


RAG: methods, evaluation, and application.

How this review differs. Existing reviews typically either (i) focus on traditional pre-agent
RAG, or (ii) dive deep into agentic RAG in isolation, so the two worlds are only weakly connected
in prior review treatments. Our goal is a review of RAG in the agentic era: we cover both the
traditional pipeline and modern agentic workflows, organized around a single end-to-end lifecycle
axis.1 Indexing and orchestration are treated as first-class components, and the agentic literature
published since those reviews is included. The account is compact but systematic, spanning the
whole lifecycle and placing classic pipeline design under agent-era constraints; Table 1 compares the
closest reviews along these lines. What we review is textual RAG. Multimodal retrieval (tables,
databases, images, audio, video) and production system design fall outside it.


3 Offline Indexing
    Indexing is an offline stage that processes the corpus before any queries: how documents are split,
enriched, and organized so that a retriever can later find the right evidence. We cover three families
of indexing techniques: chunking, document augmentation, and advanced structures (Figure 3).

3.1 Chunking
   A corpus is typically a set of long documents, but retrieval needs units of a workable size, which
necessitates chunking. The naive solution, a fixed window of n tokens with some overlap, is fast
and predictable but severs content mid-thought, and a chunk’s embedding then reflects a fragment
rather than a coherent idea. Late chunking makes the embedding contextualized, and adaptive
chunking makes chunks coherent.

Late chunking. Conventional pipelines chunk first and embed each chunk in isolation, so a chunk
embedding never sees the surrounding document. Late chunking [5] inverts the order: embed the
entire long document with a long-context encoder, then pool the token embeddings into chunk vectors.
Each chunk embedding is thus contextualized by its document, at the cost of one long-context
forward pass per document.
   1
     We define RAG lifecycle as the pipeline containing indexing, pre-retrieval, retrieval, and post-retrieval (which
includes generation) stages, and an orchestration component controlling over these stages.




                                                         5
Adaptive chunking. Rather than fixing a length, several methods decide boundaries adaptively.
LumberChunker [6] feeds successive windows to an LM and asks where the next semantic split falls,
producing variable-length, content-defined segments. Meta-Chunking [7] uses a cheaper signal: it
cuts where model uncertainty or a perplexity threshold indicates a semantic boundary, avoiding an
LM call per decision. MoC [8] first classifies the appropriate chunking granularity and then routes
to a matching splitting rule. The cost of adaptivity is typically an extra model pass of the corpus.

3.2 Document Augmentation
    Raw documents can be imperfect retrieval targets: a document states facts, while a query asks
about them, and the two are distributionally misaligned. Document augmentation narrows this
gap by enriching documents with query-like text. Doc2query [9] generates hypothetical queries
for each document and appends them before indexing, so a query is more likely to match. A later
enterprise-oriented method [10] splits a document into atomic units, generates several questions per
unit, and retrieves against the questions while mapping hits back to the unit. This is more faithful
to multi-interest documents, though the question generation can still lose information.

3.3 Advanced Structures
   Text is unstructured, but the knowledge inside it is not: sections contain subsections, arguments
have premises and conclusions, and entities relate to one another. A large family of methods imposes
an explicit structure — a tree, a graph, or a hypergraph — so that retrieval can follow hierarchies
and relationships rather than rely on flat similarity.

Trees. Trees express a hierarchical structure. MemWalker [11] builds a summary tree and lets
an LM walk it interactively, expanding subtrees on demand. RAPTOR [12] is the canonical
method: it clusters chunks, summarizes each cluster, then recursively clusters and summarizes
the summaries, forming a tree retrieved top-down. SproutRAG [16] adds attention-guided tree
search with progressive embeddings. TreeRAG [13] uses the document’s own section hierarchy.
Discourse-aware methods build a tree from rhetorical structure: DiscoRAG [14] and DISRetrieval
[15] use discourse relations as retrieval paths.

Graphs. Graphs capture relationships that trees cannot, and Graph RAG has been a widely-
studied paradigm [129]. Earlier graph-augmented language models such as SURGE [23] encoded a
knowledge graph with a graph network. Microsoft’s GraphRAG [17] extracts entities and relations
into a knowledge graph, detects communities, summarizes them, and answers from both community
summaries and entity paths. HippoRAG [18] is inspired by the hippocampus: it extracts triples,
links the query to graph nodes, and retrieves by Personalized PageRank, so activating one memory
activates its neighbours. LightRAG [19] features simpler construction and leverages both low-
level and high-level keys to boost retrieval. AutoGraph-R1 [20] trains graph construction with
reinforcement learning from downstream accuracy. A hybrid tree-on-graph method, T-Retriever
[24], builds a hierarchy over a textual graph. Several works reduce cost or pursue simplicity:
SubgraphRAG [21] argues that simple subgraph retrieval with an LM is competitive, MiniRAG
[22] targets extreme simplicity, LinearRAG [25] explores a relation-free hierarchical graph linking
passages and sentences with co-occurring entities, and TIGRAG [26] performs retrieval based on
simple token co-occurrence graphs that are cheap to construct.




                                                 6
Hypergraphs. Ordinary edges are binary, but many facts are n-ary. HyperGraphRAG [27]
represents such facts as hyperedges (e.g., a clinical definition that binds three entities at once),
stored as nodes for compatibility with graph databases. PropRAG [28] builds a hypergraph over
extracted propositions and retrieves by beam search over proposition paths.

Ontology-guided Structures. Ontology-guided RAG, being increasingly popular in enterprise
application domains recently due to its reliability and faithfulness, pushes further. OG-RAG [29] fills
documents into a domain ontology so that types and fields become typed edges. MultiCube-RAG
[30] maps entities into an ontology cube of typed dimensions. The appeal is typed, rule-constrained
construction rather than aimless extraction; the cost is that ontologies must be authored by hand
and maintained as the domain evolves.

3.4 Discussion
    Chunking, augmentation, and structuring all spend offline time to change what the online budget
buys, though the first two are cheap next to the third. An index is a bet that construction time
returns either higher quality at the same online cost, or the same quality at a lower cost. Indexing
also decides something before a query exists, and cannot learn at index time the correctness of
the decision: chunking fixes where evidence may sit, augmentation fixes the wording that reaches
it, structure fixes the paths retrieval may follow. Only the first commitment is unavoidable, so
the other two carry the burden of proof: augmentation pays when the corpus is stable and the
form of its queries is predictable, and structure pays only when the task’s reasoning follows the
structure, which must then supply information that similarity cannot, a bar that rises with every
new embedding model. Ontology-guided construction, now common in practice, pushes this further:
documents are fitted to a domain ontology, so an edge carries a type rather than whatever an
extractor guessed. That is also its cost, the hand-authored part: an ontology has to be written and
then rewritten as the domain changes. The question worth asking is therefore how much of this
guessing can be moved to retrieval time. On the evidence of this section, very little: every method
here decides at index time, and the corpus is fixed before the first query arrives.


4 Pre-retrieval Processing
    After receiving the query, there can be a few pre-retrieval processes to decide what the retriever
is asked to do. It has two families: routing, which picks a retrieval strategy per query, and query
augmentation, which reshapes the query itself (Figure 4).

4.1 Routing
   Queries can be very diverse. Some need no retrieval at all, some need higher budget, while some
need different models. Routing chooses a retrieval strategy per query: whether to retrieve at all,
how large a lookup budget to spend, and which model to run.

Whether to retrieve. Self-knowledge routing [31] asks the model whether it already knows the
answer and retrieves only if it does not. The approach is cheap, but it inherits a familiar failure
mode: models are poor judges of their own knowledge boundary. Rowen [32] targets exactly this gap
with consistency, a more robust signal: generate an initial answer, perturb the query (paraphrase,
other languages, other models), and measure agreement; high agreement suggests the model knows,



                                                  7
                            Pre-retrieval: both optional, in any order


                                                 Routing                                 Retriever
                                retrieve at all, how much, which model

            Query

                                       Query augmentation
                                                                          no retrieval
                                     expand, rewrite, decompose                          Generator



Figure 4 Pre-retrieval. Two families of preparation, both optional and applicable in either order (dashed).
Routing picks a retrieval strategy per query and may answer without retrieving; query augmentation reshapes
the query before it is retrieved.


low agreement suggests retrieval is needed. Unified Active Retrieval [35] deploys a few classifiers to
decide whether to retrieve from multiple perspectives.

How much to retrieve. Adaptive-RAG [33] trains a classifier that sorts queries into three regimes:
trivial (answer directly), simple (one retrieval), and complex multi-hop (multi-round retrieval).
Flare-Aug [36] exposes this trade-off to the user as an accuracy-versus-cost dial.

Which model. RAGRouter [34] routes a query to one of several retrieval-augmented language
models, learned from models’ downstream performance. This can be useful when a system mixes
models of different cost and competence.

4.2 Query Augmentation
  User queries are short, ambiguous, and often not phrased like the evidence that answers them.
Query augmentation rewrites, expands, or decomposes the query before retrieval.

Expansion. Expansion adds terms to improve recall. Prompting an LM for a pseudo answer
[38] is the simplest form. HyDE [39] generates a hypothetical answer and retrieves with it, on the
intuition that a document looks more like an answer than like a question. Query2Doc [40] is the
mirror image of Doc2Query: it generates a pseudo-document from the query and retrieves with
both. The two together nicely illustrate the alignment problem: queries and documents can be
brought closer from either side.

Rewriting. Queries can be imperfect for direct retrieval, and rewriting restates it. Query Rewriting
[41] trains such a rewriter in front of a frozen retriever and reader, and finds that a complex question
is often a poor search query, so rewriting pays off most where queries and evidence are least
alike. GAR-meets-RAG [42] instead closes a loop, alternating rewriting and retrieval over several
rounds before reranking, so that recall and precision are bought in separate stages. UniRAG
[44] unifies various operations (no augmentation, paraphrasing, expansion, abstraction) under one
query-understanding module, emitting a special token that selects the operation.

Decomposition. Complex queries may need subquery decomposition to be properly answered.
DSP [37] prompts models to decompose queries with in-context demonstrations. RQ-RAG [43]
learns to refine queries through decomposition for multi-hop questions.


                                                       8
                                                     Query




                               Sparse        Dense           Hybrid   Structured



                                                    Top-k
                                                  candidates


Figure 5 Retrieval. Any one of these may feed the pipeline: sparse and dense score the query against the
index directly, hybrid fuses the two, and structured retrieval walks an explicit structure. Structured retrieval
is dashed because it requires an explicit structure built during indexing.


4.3 Discussion
    Routing and augmentation both work the query side of the match, and both decide before any
evidence is seen: routing picks the machinery, augmentation rewrites the text that enters it. Neither
can observe its own error: a decision that spends too little and one that rewrites too freely both
return an answer, and the loss surfaces as a weaker answer with no trace of where it was lost. Both
also decide from an estimate of what the model knows rather than from a check of it, and the
estimate is what the decision inherits. The two families then differ in which way they bet: routing
bets that spending less costs nothing, augmentation bets that spending more pays. Augmentation’s
risk is also closer to its gain than it looks, since the text it adds is generated and the retriever will
match it whether or not the corpus supports it. What is missing is a check that does not cost a
second run, since knowing whether a decision was wrong means running the path it did not take.


5 Retrieval
    The retrieval stage goes to the corpus: it searches the units built in Section 3 and returns the
ones the answer should be built from. Its methods come largely from information retrieval, so the
sparse, dense, and hybrid families are adopted here rather than invented, and structured retrieval
searches the structures of Section 3.3 rather than flat chunks (Figure 5).

5.1 Sparse retrieval
    Sparse retrieval, exemplified by BM25 [45], matches terms exactly and remains a strong, cheap
baseline: in a study of retrieval for language modelling, an off-the-shelf BM25 retriever outperformed
three popular dense retrievers [79]. Its weakness is paraphrase: it cannot match a query and a
passage that share meaning but not vocabulary. In practice it is retained as a complement to dense
retrieval rather than used alone, and it is often the safer choice for rare tokens such as identifiers,
proper names, and code snippets.

5.2 Dense retrieval
    Dense retrieval dominates modern RAG. DPR [46] established the dual-encoder recipe: embed
query and passage separately, train with in-batch negatives so that positives score higher than hard
negatives, and retrieve by inner product. It is fast because the corpus is embedded once, but the lack
of query–document interaction limits its precision. ColBERT [47] restores interaction cheaply with


                                                       9
late interaction: it keeps a vector per token and scores a pair by the sum over query tokens of the
maximum similarity to any passage token. This is more expressive than a single-vector dot product
and far cheaper than a full cross-encoder. Multi-head RAG [49] takes a different angle, retrieving
with per-attention-head representations and taking the top-k per head, which helps queries that
have several distinct aspects. Augmentation-Adapted Retriever [48] adapts the retriever to the
generator so that the two cooperate as a plug-in.

5.3 Hybrid retrieval
    Hybrid retrieval runs a sparse and a dense retriever and fuses their rankings, typically by
weighted score combination or reciprocal rank fusion [52]. It is a robust default: dense retrieval
covers paraphrase, sparse retrieval covers exact matches, and the two fail in different places. Sparse–
dense hybrids were designed precisely to capitalize on the precision of sparse retrieval, and they
sit at or near the top on large-scale retrieval benchmarks [50]; a systematic study of RAG design
choices likewise makes hybrid search its default retriever, combining BM25 with dense retrieval for
strong performance at relatively low latency [51]. Its cost is two indexes and a fusion step, and its
main design question is how to weight the two signals, which is usually tuned on a validation set.

5.4 Structured retrieval
    Structured retrieval is the query-time counterpart of the structures built in Section 3.3: the index
already holds a tree, a graph, or a hypergraph, and retrieval walks it instead of scoring flat chunks.
Tree traversal is usually top-down — descend layer by layer (RAPTOR [12]), or let the LM navigate
(MemWalker [11]) — while TreeRAG [13], DISRetrieval [15], and T-Retriever [24] walk a document,
discourse, or graph-derived hierarchy to collect the enclosing evidence. Graph retrieval either spreads
activation — HippoRAG [18] runs Personalized PageRank from the query’s entities and returns
the subgraph it activates — or cuts a subgraph out, by scoring triples (SubgraphRAG [21]) or
beam-searching proposition paths (PropRAG [28]); GraphRAG [17] instead summarizes communities
and answers by map-reducing over them, while LightRAG [19] retrieves at two granularities, from
specific entities and relations to broader themes. Hypergraphs [27] are matched directly against
entity and hyperedge embeddings. Where the structure is a taxonomy, TaSR-RAG [53] bridges the
query and documents through it. PyRAG [54] decomposes a question into sub-questions and writes
executable code for each: retrieving, answering, and post-processing in a small program.

5.5 Discussion
    The first three subsections ask a single question: which units score highest against this query.
Their answers are all subsets of one index, so the outputs are the same kind of object and can be
put side by side. The fourth asks what should be assembled for this query, and its answers need not
be subsets at all: a summary of a region, a path of extracted propositions, a program that retrieves
and then answers. A tradeoff exists: retrieval requiring LM calls adds inference latency and cost,
while LM-free approaches may not be that adaptive.


6 Post-retrieval Processing
   Retrieval returns candidates, not answers. Candidates can be noisy, redundant, and often
too long for the model to use well: the more context is injected, the more the model suffers the



                                                  10
                                                                Fusion (choose one)

                                                                  prompt (default)

                                                                 encoder, attention
                 Candidates                                                              Generator
                                                                    decoder logits

                                                                       weights
                                 Reranking       Refinement



Figure 6 Post-retrieval. Candidates may go straight on (solid), or be reranked and refined first (dashed).
Fusion is the interface at which the evidence enters the model, and a system picks exactly one: the prompt
(the default), the encoder, the decoder’s logits, or the weights.


lost-in-the-middle effect [3]. Post-retrieval processing reranks, refines, and finally fuses2 the retrieved
evidence into the generation process (Figure 6).

6.1 Reranking
    A first-stage retriever is optimized for recall; reranking reorders its output for precision. Normal
reranking directly reranks based on a fixed budget, while dynamic reranking outputs different
numbers of documents per query dynamically to be more adaptive.

Normal reranking. Early frameworks such as Re2 G [55] simply inserted a reranker between
retrieval and generation. With LMs, reranking became a prompting problem: RankGPT [57] asks
the model to rank a sliding window of candidates and slides the window forward, listwise; Pairwise
Ranking Prompting [58] instead compares candidates in pairs. RankRAG [60] unifies reranking
and generation in a single model. CoRank [64] and SANE [65] perform LM-based reranking with
compact features extracted from candidates for efficiency.

Dynamic reranking. ChunkRAG [59] filters at the chunk level. Sparse RAG [61] judges all
candidates in parallel to determine whether each should be kept or dropped and reuses key-value
cache during generation for efficiency. GenRT [56] jointly models reranking and truncation, choosing
how many documents to keep as well as their order. DynamicRAG [62] uses the generator’s output
as feedback to train a reranker supporting dynamic evidence budget, and EBCAR [63] reranks with
embedding-based context awareness to judge each candidate. The theme is the same: make the
reranker adaptive to the query and can output arbitrary numbers of evidence documents.

6.2 Refinement
    After reranking, the retrieved text may still be long and noisy, and much of it is actually
redundant for the query. Refinement improves the content of the context by extraction, pruning, or
restructuring before it is passed on.

Extraction and pruning. FilCo [66] learns to filter context, keeping sentences that actually help
generation. PRCA [67] treats the generator as a black-box and trains a reward-driven contextual
    2
      We include fusion — the choice of where the retrieved evidence enters the model, which characterizes how
generation is performed — in post-retrieval processing, because once the evidence has entered, generation itself is a
trivial language modeling process that does not merit a section of its own.



                                                         11
adapter to extract helpful context. Token Elimination [68] removes tokens that the reader does
not need between decoder layers. RECOMP [69] compresses retrieved text into summaries, saving
substantial context tokens. Provence [70] prunes context by training a sequence-to-sequence model
jointly performing reranking and pruning using LM-labeled data. Corrective RAG [71] adds a
corrective step that evaluates retrieved evidence and performs refinement and web search for plausible
and poor knowledge, respectively. RAG-CSM [78] trains a surrogate model to judge the contextual
influence value for each evidence that guides pruning. These approaches directly prune noise and
extract key information.

Query-time structuring. A newer line builds structure at inference rather than at index time,
because index-time structures may not be sufficiently general to meet the requirements of all queries.
StructRAG [72] selects a structure (graph, chunk, catalogue, algorithm, table) best suited to the
question and organizes the retrieved documents into it. DTCRS [73] builds trees for recursive
summarization of long inputs, and LongRefiner [74] refines documents based on hierarchical document
trees. RAS [76] iteratively retrieves and structures relevant text into a growing knowledge graph;
SARG [75] augments reasoning with a knowledge graph constructed based on retrieved context;
and SLIDERS [77] organizes relevant long documents into relational databases to support complex
reasoning. These methods trade inference cost for the ability to adapt the structure to each query.

6.3 Fusion
    Fusion decides how evidence is combined with the model. The design space is a ladder of
increasingly invasive interventions: at the shallow end the evidence is concatenated into the prompt
and the model is left untouched, and at the deep end it is written into the weights. The paragraphs
below climb that ladder, passing through the encoder and the output distribution on the way.

In-context level. Concatenating query and passages into the prompt is the default, studied
systematically by In-Context RALM [79]; RA-DIT [80] tunes both retriever and generator with
instruction data so that they cooperate in this setting. No architectural change is needed, so it
works with any model that can take a longer prompt.

Encoder and token level. Fusion-in-Decoder [81] encodes the query with each passage separately
and lets the decoder attend to all of them, which scales to many passages; FiD-Light [82] and
COCOM [83] make it more efficient with compact context embeddings. xRAG [84] compresses a
passage into a single token via a learned projector, and REFRAG [85] adaptively expand chunk
embeddings based on a learned policy. Retro [86] introduces chunked cross-attention for the
interaction between query and document embeddings.

Decoding and distribution level. kNN-LM [87] interpolates the language model’s next-token
distribution with a distribution read off the retrieved neighbours. Efficient kNN-LM [88] makes
this practical by adaptive retrieval and more compact datastore and dimensions, and REST [89]
turns retrieved continuations into draft tokens for speculative decoding. RePlug [90] ensembles each
individual retrieved document at decoding time for black-box models. These methods fuse at the
level of output distributions, which requires access to logits.

Parametric level. The deepest option writes the evidence into the weights: P-RAG [91] trains
document-specific parameter deltas and merges the retrieved document’s delta into the model at


                                                 12
    Linear               Branching                  Iterative               Recursive              Agentic
  one fixed pass     parallel paths, merged   retrieve–generate rounds   parts solved in turn   the model decides




Figure 7 The orchestration spectrum. Orange marks the model itself and dashed arrows mark run-time,
adaptive control; in the recursive column the dashed box marks one part being decomposed again by the
same procedure.


inference, turning retrieval into a weight-space operation. This offers deep knowledge use and avoids
context-length limits, but it requires white-box access and enormous storage.

6.4 Discussion
    The three stages differ in what they cost and when the cost is paid. Reranking and refinement
are paid while answering, and their cost follows the size of what retrieval returned: one pass to order
it, and another to organize it. Fusion is paid by building the system a certain way, committing
the architecture or the weights before any query arrives. That decides how each can be used. The
first two can be added to a system that already exists; the third decides what that system can
be. Post-retrieval processing adds extra cost at inference time, which pays only when the final
performance is improved.


7 Orchestration and Workflow
    The previous stages describe what each step does; orchestration describes how they are sequenced.
We distinguish five classes, ordered by how much freedom the workflow has (Figure 7): linear,
a single fixed pass; branching, parallel paths whose results are merged; iterative, retrieval and
generation interleaved over rounds; recursive, a query decomposed and its parts handled in turn;
and agentic, in which the model itself chooses the workflow. The first four keep the control flow
fixed in advance and share a common vocabulary, so we treat them here. Agentic RAG breaks with
that vocabulary — the path is inferred at run time rather than designed — and it has grown into a
paradigm of its own; we therefore give it a dedicated Section 8.

7.1 Linear
     The linear workflow runs each stage once, in a fixed order: the retrieve-then-read baseline. RAG
[4] is its canonical instance: a dense retriever feeds passages to a sequence-to-sequence generator, and
Re2G [55] slots a reranker between retrieval and generation. The chain can run longer: MedRGAG
[92] uses three sequential stages for medical question answering, retrieving from several medical
corpora, generating the background documents that cover the knowledge gaps the retrieval left, and
then selecting a final evidence set from the retrieved and generated documents together. Most early
methods are linear, and it remains the right default when queries are simple and the corpus is well
indexed. Its limitation is that a single retrieval cannot recover from a bad first query, and a single
generation cannot request more evidence.

                                                         13
7.2 Branching
    Branching splits the workflow into parallel paths and merges their results. GRG [93] uses a
generator–retriever–generator pattern: the generator receives both model-generated and retrieved
documents based on the query. BlendFilter [94] blends knowledge retrieved based on queries
augmented by both external and internal knowledge. RePlug [90] sends each retrieved document
into the model on its own pass and ensembles the resulting output distributions, trading compute
for accuracy. Branching is attractive when a query can be attacked from several angles at once, at
the cost of more inference per query.

7.3 Iterative
    Iterative workflows interleave retrieval and generation. IRCoT [95] retrieves, then generates a
chain of thought whose content becomes the next retrieval query, and repeats. Iter-RetGen [96]
uses the query augmented by the generated answer as the next retrieval key. FLARE [97] drives
iteration by generation uncertainty: it generates sentence by sentence and retrieves when the model
is unsure of the next sentence. Self-Memory [98] lifts generation by retrieving from its own past
outputs. RAS [76] interleaves retrieval planning with incremental construction of a question-specific
knowledge graph, so what grows across rounds is the evidence structure itself. ReflectiveRAG [99]
deploys a small model to judge whether the retrieval is sufficient and refine the query for the next
retrieval if not. Iteration is the simplest way to handle multi-step questions, and its main cost is
latency: each round is a full retrieve-and-generate pass. This cost is mitigated by Q-RAG [100],
which performs multi-turn generation-free retrieval with a tuned embedder.

7.4 Recursive
   Recursive workflows decompose a query and recurse on the parts. Tree of Clarifications [101]
recursively decomposes an ambiguous question into interpretations until each is answerable, then
aggregates. RA-ISF [102] decomposes a query if it can be answered by neither the model’s own
knowledge nor retrieved documents. TreeRare [103] builds a syntax tree for the query and uses
subtrees as retrieval keys. Recursion suits questions that are genuinely composite.

7.5 Discussion
    The spectrum trades cost for adaptivity: linear is cheapest and the most predictable, and each
added degree of freedom buys robustness on harder questions at a cost in latency and tokens. The
classes differ, though, in whether anything decides that another step should be taken. Linear fixes
the sequence before the query arrives and branching runs every path it was given, so neither does.
Iteration and recursion have to, because a loop needs a rule for going round again, and that rule is
a component that can be wrong in a way a fixed sequence cannot: it can stop a round that was
needed. Such a rule answers only whether to continue. Agentic RAG hands the same control to the
model, which then decides what the next step is as well; Section 8 follows that change through.


8 Agentic RAG
   In Agentic RAG, the LM itself decides the control flow of retrieval at inference time (Figure 8).
Based on its current reasoning state and retrieved evidence, the model can decide whether to retrieve,
how to formulate a query, which information source to use, and when to stop. What matters is



                                                 14
                                                               User Query



                                                                Reasoning
                                                                  State



                                                               Agent/Policy


                       Evidence
                       Feedback             Retrieve/Search


                                            Tool/Source                       Answer


                                                   Result


                                            Observation



Figure 8 A typical agentic retrieval loop. The agent selects actions from its current reasoning state, interacts
with external tools or information sources, and updates its state from the resulting observations.


who makes these decisions, not whether the system involves multiple retrieval rounds, multiple
components, or external tools. Recent work extends this control in several directions.

8.1 Self-Reflective retrieval
    An early step toward agentic retrieval is to make retrieval conditional. Self-reflective methods
let the model decide whether external evidence is needed and evaluate what comes back, instead
of retrieving whenever the pipeline reaches a predefined stage. Self-RAG [104] illustrates this
shift. It uses reflection tokens to support selective retrieval and to assess both retrieved passages
and generated responses. Part of retrieval control thus moves from a fixed pipeline to the model
itself. From an agentic perspective, what matters is not the reflection mechanism itself but the two
capabilities it introduces, selective retrieval and self-evaluation. Later systems take this further,
extending model control from whether to retrieve to how the retrieval process should proceed.

8.2 Controlling the retrieval trajectory
    Beyond deciding whether retrieval is needed, an agent can also control how the retrieval process
unfolds. The key change is from executing a predetermined sequence of retrieval steps to adjusting
the search trajectory based on intermediate reasoning and newly observed evidence. Search-o1
[108] searches on demand during reasoning, and CoRAG [116] and DeepRAG [109] decide the next
retrieval step based on earlier results or the current reasoning state. Other methods move from
sequential search to structured navigation. A-RAG [113], DocNavRAG [114], and VecTree-RAG
[115] organize retrieval over hierarchical, document-level, or tree-structured information, while
Graph-R1 [106] and LogicRAG [117] let retrieval follow graph structures or dependencies between
subqueries. Iteration or decomposition alone does not make retrieval agentic, since both can be
implemented by a fixed pipeline. The real difference is whether the search path can be adjusted
during inference by the model based on the information obtained so far.




                                                          15
8.3 Multi-Agent retrieval
    Retrieval control can also be distributed across multiple LM agents with specialized roles.
Existing methods differ mainly in how this specialization is organized. MA-RAG [105] separates
planning, step definition, evidence extraction, and answer generation; JADE [112] uses multiple
specialized agent roles coordinated by a central planner; and Search-R2 [111] splits search-integrated
reasoning into actor and refiner roles. This flexibility brings coordination costs, mainly from extra
communication and duplicated evidence, so whether multi-agent design is worth it depends on
whether specialization gains exceed these costs.

8.4 Learning agentic retrieval policies
    Recent work does not only expand which parts of retrieval are under model control. It also
asks how that control is acquired. The main change is from specifying retrieval behavior through
prompts or hand-written rules to learning a retrieval policy from interaction. Search-R1 [107]
uses reinforcement learning to teach the model to interleave reasoning and search, and DeepRAG
[109] learns when external retrieval is better than internal reasoning. Learned retrieval control
also extends to different retrieval mechanisms. Graph-R1 [106] learns policies for interacting with
graph-based retrieval, and MMOA-RAG [118] jointly optimizes cooperating agents across query
rewriting, retrieval, selection, and generation. In these systems, control that was once specified by
hand is increasingly learned from interaction. This shift makes credit assignment and retrieval cost
central problems. If rewards are computed only from the final answer, they cannot show which
intermediate searches were actually useful, so finer supervision is needed, such as the hierarchical
process rewards in HiPRAG [110], the information-gain-based turn-level rewards in IGPO [120],
and the fine-grained, efficiency-aware rewards in TeaRAG [119]. Learning an effective retrieval
policy is not just about learning to search per se. The policy has to judge which retrieval actions
provide useful information and which calls are unnecessary. It therefore has to weigh information
gain against retrieval cost and decide when further retrieval is no longer worth it.

8.5 Discussion
    What defines Agentic RAG is who decides the retrieval control flow. The extent of agentic
behavior depends on how much control the model has, from individual retrieval decisions to the
entire search trajectory. This model-directed control also connects Agentic RAG to recursive
self-improvement (RSI). Both use feedback from previous actions to guide later decisions. In Agentic
RAG, retrieved evidence updates the model’s reasoning state, which determines whether to retrieve
again and when to stop. More control, however, is not always better. Dynamic retrieval is useful
when the retrieval path cannot be specified in advance, while a fixed workflow may be cheaper and
more reliable for simpler queries. Agentic systems therefore need to be evaluated on retrieval cost,
latency, stopping behavior, and evidence quality, not just final-answer quality. The hard part is
giving the model enough flexibility to search well without paying for searches that do not help.


9 Evaluation
    Evaluation requires four choices: the task, the basis for judging results, the evaluation procedure,
and the metrics to report. RAG evaluation examines retrieval and generation. Retrieval evaluation
asks whether the system obtains the evidence, while generation evaluation asks whether the answer
is correct and supported [136]. Agentic RAG also requires accounting for the number and cost of
search calls [137].

                                                  16
9.1 A framework for evaluation
    Each of these four choices shapes what an evaluation can establish. First, the sources of the
questions and evidence distinguish open-domain QA [138, 139], multi-hop QA [140, 141], and
long-document QA [142, 143]. Second, annotations and reference materials determine which errors
can be detected. Answer-only labels support correctness judgments, while annotations of evidence
or claims enable checks of whether answers are supported, as illustrated by the supporting facts in
HotpotQA [140] and the citations in ALCE [144]. Third, the evaluation procedure may measure
retrieval and generation separately [145] or score the system end to end [140]. Fourth, common
metrics include exact match (EM) and F1 for short answers [138], ROUGE for long answers [142],
and nDCG for retrieval [145]. Faithfulness and citation quality call for model judgments or human
verification [144, 146]. Table 2 compares representative resources along these dimensions.
    In practice, the most widely used settings are short-answer open-domain and multi-hop QA
with Wikipedia as a retrieval corpus [138–141, 147]. String matching, fixed corpora within a shared
experimental setting, and public baselines make results easy to compare. When evaluation uses
final-answer correctness alone, it conflates evidence that was retrieved but ignored with evidence
that was never retrieved [136]. Standard setups of this kind also leave variation in context length,
domain, and information freshness outside the test conditions [143, 148, 149].
    Other resources address these gaps. Long-document and domain benchmarks vary how evidence is
distributed [142, 143, 150, 151]. Controlled resources vary the evidence supplied to expose sensitivity
to noise, abstention behavior, and reasoning across documents [149, 152]. Calibration and diagnostic
frameworks change the granularity of assessment to help locate errors in retrieval or generation [136,
153]. Toolkits standardize the implementation to make experiments reproducible [154, 155]. These
resources remain less common in routine reporting. Diagnostic frameworks score claims, spans, or
citations [136, 144], automatic metrics can rely on model judges [146], and calibrated judgments can
incorporate human labels [153]. The resulting scores are difficult to align with established baselines,
so routine benchmark reporting and diagnostic evaluation coexist as distinct practices.
Table 2: Data sources and measurement procedures used in RAG evaluation. Task answers, provenance,
and claim- or span-level annotations make different parts of the retrieval–generation process observable.

Resource                   Data                      Annotations and            Procedure            Metrics
                                                     references
Test corpora and labeled tasks
Natural Questions [138],
                       Search queries with          Human short-answer           Retrieve, then       EM, F1, accuracy
TriviaQA [139],        Wikipedia; trivia questions; annotations, with            answer, in an
PopQA [156],           entity-centric long-tail     evidence documents           open-domain or
WebQuestions [157],    questions; Freebase fact     varying by resource;         open-book setting
SQuAD [158]            questions; Wikipedia         PopQA questions are
                       passages with answer spans template-generated;
                                                    SQuAD annotates answer
                                                    spans
HotpotQA [140],        Wikipedia passages with      Human supporting facts Score final answers Answer EM/F1;
2WikiMultiHopQA [141], linked or composed           in HotpotQA; structured and, where                evidence and joint
MuSiQue [147],         multi-hop questions;         construction or manual       annotated,           scores
Bamboogle [159],       human-written two-hop        decomposition in the         supporting evidence
StrategyQA [160]       questions; yes/no questions others
                       requiring implicit reasoning
NarrativeQA [142],     Books and scripts; research Human questions with          Evaluate summary BLEU/ROUGE-L;
QASPER [150],          papers; long articles;       free-form answers;           versus full-story    answer and evidence
QuALITY [151],         English/Chinese              evidence spans; options      reading, paper QA, F1; accuracy;
LongBench [143],       long-context tasks;          and validation; task labels; long-passage choice, completeness and
RAGEval [148]          generated finance, law and LLM generation with            and task             hallucination
                       medicine scenarios           human quality checks         performance
                                                                                                 Continued on next page


                                                           17
Table 2 continued
Resource                 Data                        Annotations and             Procedure            Metrics
                                                     references

BEIR [145], MS           Heterogeneous               Dataset-specific document Document ranking nDCG@10,
MARCO [161]              query-corpus collections;   relevance judgments;       and large-scale      MRR@10, recall
                         real queries with web       query logs and human       passage retrieval
                         passages                    relevance judgments
KILT [162]               Knowledge-intensive tasks   Task answers and           Evaluate task        Task scores,
                         aligned to one Wikipedia    provenance mapped to the performance and        provenance retrieval,
                         snapshot                    shared corpus              evidence provenance KILT score
                                                                                together
RGB [152], CRAG [149] English/Chinese QA with        LLM-generated QA with Fix the question          Accuracy and
                      controlled context; factual    manual verification and    and vary the         rejection by
                      questions with web and         controlled evidence edits; evidence; controlled condition;
                      structured resources           expert review              resource access with abstention-aware
                                                                                abstention           score
FEVER [163]               Claims rewritten from      Human veracity labels      Verify claims        Label accuracy,
                          Wikipedia sentences        with supporting evidence against Wikipedia      evidence retrieval
Scoring, diagnosis, and experimental procedures
RAGAs [146]              User-supplied questions, Basic metrics need no         LLM or                Faithfulness, answer
                         retrieved contexts and   gold answer                   embedding-based       relevance,
                         answers                                                scoring               correctness
ARES [153],              Target-domain passages   Synthetic labels with         Train judges and      Relevance,
RAGChecker [136]         with synthetic samples;  human calibration;            correct aggregate     faithfulness,
                         adapted public QA or RAG reference answers, claims     estimates;            confidence intervals;
                         traces                   and entailment checks         decompose answers claim P/R/F1 and
                                                                                to diagnose retrieval context utilization
                                                                                and generation
                                                                                errors
ALCE [144] (with         ASQA, QAMPARI and           References and generated Score answer quality Correctness,
ASQA [164])              ELI5 with retrieval corpora citations, with human      and whether cited     coverage, citation
                                                     checks for meta-evaluation passages support      precision and recall
                                                                                claims
BERGEN [154],            Configurable corpora, task Use the selected task’s     Run reproducible      Task metrics set by
FlashRAG [155]           data and system             labels                     baselines and         the experimental
                         components                                             component             configuration
                                                                                combinations



9.2 Evaluating agentic retrieval
    Agentic RAG still primarily uses benchmarks inherited from non-agentic systems. Open-domain
and multi-hop QA remain central [138–141, 147]. Evaluation mainly uses end-to-end metrics; some
studies also report token cost and latency [165]. Final-answer scores leave the search process
unobserved, including how often the system searched, when it stopped, and which steps were
necessary. Under such evaluation, ablations can provide indirect evidence about search trajectories.
    Three designs address this gap. AgenticRAGTracer [166] uses questions with hop-level annota-
tions and logical decompositions to diagnose individual steps while allowing multiple valid action
sequences. BrowseComp-Plus [137] fixes the corpus and supporting documents, enabling separate
comparisons of retriever capability and agent policy. DeepResearch Bench [167] uses expert-authored
tasks and RACE and FACT to assess final reports. The designs specify, respectively, the question
structure, the evidence supply, and the criteria for judging the output. However, these approaches
have not yet been widely applied and appear mainly in evaluation research.

9.3 Discussion
    A RAG score admits two explanations: the model already possessed the relevant knowledge, or
its answer depended on the supplied evidence. Public test material may overlap with training data,


                                                           18
and the RETRO analysis [86] shows how filtering out overlapping material changes the interpretation
of scores. Comparing closed-book answering, answering with retrieved context, and answering
with gold evidence helps distinguish the two explanations, as in FRAMES [168]. A correct answer
given gold evidence can still draw on prior knowledge. A citation may simply supply a source
for an answer the model already knew, so citation accuracy alone cannot establish that the cited
passage caused the response [144, 169]. CounterMem [169] holds the system configuration fixed
and removes retrieved evidence or supplies contradictory evidence to observe directly whether the
answer changes. Attributing a gain in answer correctness to retrieval on a given question therefore
requires showing that the model could not answer correctly without the evidence and that the
supplied evidence changed its answer. Without either condition, the same score remains open to a
different explanation. Meanwhile, even on the same dataset, results can vary with the task subset,
corpus, passage boundaries, or scoring procedure [143, 145, 162]. Agentic evaluations also differ in
the search paths and resource budgets available [137, 165, 166]. Comparing gains from external
knowledge thus requires recording which evidence was available to the system, whether its answer
depended on that evidence, and the cost of retrieving it [137, 168, 169].


10 Applications
   RAG has been widely applied in a wide range of tasks and domains. We hereby discuss
representative applications of RAG, including general question answering and assistance, domain-
specific question answering, summarization and synthesis, creation and ideation, fact verification
and text revision, and code completion.

General question answering and personalized assistance. In general QA, retrieval supplies
evidence for the answer. ChatQA [170] pairs a conversational dense retriever with an instruction-
tuned generator. In personalized assistance, user-specific context can help interpret the request
or justify the response. The retrieval baselines in LaMP-QA [171] use past questions and their
descriptions to infer the user’s preferences for long-form answers. G-Refer [172] draws on paths and
textual attributes in a user–item graph to explain recommendations.

Domain-specific question answering. Domain QA can fail when the relevant knowledge is
missing in the generator LM’s training. The MedRAG [173] toolkit compares choices of corpus,
retriever, and generator in medical QA. FinGEAR [174] uses financial terminology and filing
hierarchies to locate relevant passages. Once passages are in context, the problem shifts to evidence
use. The pipeline evaluated on JustifIT-QA [175] uses judge feedback and the same retrieved
provisions to revise a legal answer. RAFT [176] addresses evidence use at training time by teaching
the generator to identify supporting passages among distractors.

Summarization and research synthesis. Long-form synthesis needs evidence for several parts
of the output. Two design choices are how to organize this evidence and when to collect it. GoR [177]
links document chunks to earlier model responses in a graph for summarization. STORM [178]
collects sources from several perspectives before outlining to cover the topic broadly. Retrieval
during writing can target specific gaps: OpenScholar [179] uses feedback on a cited draft to decide
whether to revise it or seek more evidence; WebThinker [180] interleaves web search with drafting.

Content creation and scientific ideation. Retrieval gives open-ended generation a starting
point. RACo [181] uses commonsense text to connect a given set of concepts in a plausible sentence.

                                                 19
In scientific ideation, prior work can also help screen the output: SciMON [182] draws on the
literature to propose ideas and revises proposals that resemble earlier work too closely.

Fact verification and text revision. Verification and revision both retrieve evidence for claims
in existing text. FIRE [183] checks whether the evidence is sufficient for a verdict and searches
again if needed. RARR [184] turns a passage into search questions and uses the results to edit
unsupported claims. Evidence thus gives verification a stopping rule and helps revision preserve
supported text.

Repository-level code completion. A code prefix may omit identifiers that point to relevant
files elsewhere in the repository. RepoCoder [185] uses an initial completion to expand the query for
the next retrieval pass. Repository structure can also help find related code when token overlap
is weak. AIRCoder [186] preserves code structure during chunking. Its retriever weights textual,
dependency, and structural signals for each query.


11 Open Challenges and Opportunities
    RAG research has produced a family of methods for every stage of the lifecycle, and agentic
systems have moved the choice of workflow from the designer to the model at run time. Both leave
questions open, and this chapter discusses four of them: what a query is allowed to spend and who
decides that, what an agent is allowed to change, which step in the pipeline earned the credit, and
what the benchmarks actually measure.

Cost is per query. Every stage has grown a family of methods of its own, and a deployed system
draws on several at once: a retriever, a reranker, a refiner, and a controller now run in series. Each
query pays for that complexity in tokens and latency, however much the query actually needs.
What keeps it affordable is a per-query control decision: how much of the pipeline to run, and
when. There are three ways to make it. It can be read off a signal the model already produces, as
FLARE [97] does when generation uncertainty rises; it can come from a separate trained model, as
Adaptive-RAG [33] and RAGRouter [34] do; or it can be asked of the LM itself, which then decides
in a pass of its own [32, 187]. Each way costs something different. A signal read off the model is
a proxy for knowing, and Section 4.1 notes how poorly models judge what they know. A trained
decision needs labelled decisions and the compute to fit them, and it is fit to one model and one
corpus, so a change to either degrades it. A decision taken by the LM costs at least one extra pass,
and when the step it skips is a single lexical lookup, that pass costs more than the lookup. The
gap between regimes is large: Adaptive-RAG’s three regimes cost 0.35, 3.08, and 27.18 seconds per
query, and its trained router sends 9%, 53%, and 38% of queries to them [33]. Choosing wrongly is
expensive: on the queries that need only a single step, forcing the multi-step path costs nine times
as much and returns 3.7 F1 less [33]. What is missing is a decision that costs less than the step it
skips and is right more often than a fixed policy.

The index the agent cannot touch. An agent chooses whether and what to retrieve, but never
what exists to be retrieved: in the systems we examined the corpus is assembled before inference
and is not modified by the agent. Search-R1 [107] trains its policy against the 2018 Wikipedia
dump with a single retriever; A-RAG [113] builds a light hierarchy offline and notes that it avoids
constructing graphs at all; Graph-R1’s reinforcement learning runs over a hypergraph built before
training begins [106]. The mirror image exists: AutoGraph-R1 [20] optimizes the constructor with

                                                 20
reward taken from a downstream RAG pipeline, while the retrieval server and answer generator stay
frozen. The two papers are the same loop cut at opposite ends, and neither closes it: “end-to-end”
in their titles is end-to-end over a trajectory or over a construction, never over both. The cost is
that the index is never a variable: every policy the agent learns is optimal for the index it was given,
and the global optimum over index and policy is never sought. The next step is to put indexing
under the agent’s control.

Credit assignment for retrieval decisions. Reinforcement learning made the retrieval policy
trainable, and reward is now the binding constraint. Search-R1 [107] optimizes a simple outcome
reward on the final answer, and Search-R2 [111] names the consequence: a trajectory-level signal is
sparse, fails to distinguish good reasoning from a lucky guess, and induces credit misattribution
across retrieval and reasoning steps. Step-level supervision exists at two prices, and neither buys
a signal whose validity is easy to check. It can be constructed offline, as DeepRAG [109] does
by searching a binary tree of retrieval decisions; the labels then cover the branches the search
visited, and a decision outside them gets none. It can be bought online, as HiPRAG [110] does by
regenerating each step’s answer and asking an external judge whether the search was necessary,
with a cheaper non-reasoning judge to contain the cost; the label is now a second model’s opinion,
and the cheaper judge is the less reliable one. The challenge is to get a reliable step-level signal that
is cheap and verifiable at once, which points at what retrieval already returns [120].

Benchmarks that no longer match the task. The agentic systems of Section 8 are evaluated
almost exclusively on HotpotQA, MuSiQue, 2WikiMultihopQA, Natural Questions, TriviaQA, or
PopQA. All six share three properties. The evidence for a question is a sentence or two, so what
they reward is locating and combining a few passages rather than reaching knowledge the model
lacks; that evidence also fits inside a modern context window, and where the comparison has been
run a long-context model wins by 3.6–13.1% on average, at a much higher price [187]. The corpus is
a public dump older than the models now evaluated on it, so part of every score is recall rather
than retrieval. And the corpus is fixed, so nothing tests a system that has to keep an index current.
None of the three is the case RAG is made for, which Section 1 states: knowledge the model was
not trained on, such as a client’s files or yesterday’s news. The benchmarks that do supply such
corpora are small. A benchmark with a private or growing corpus, evidence that does not fit a single
retrieval step, and leakage controlled by construction is missing, and building one is a contribution
in its own right.


12 Conclusion
    The lifecycle this review follows has five components: offline indexing, pre-retrieval, retrieval,
post-retrieval, and orchestration, each with a family of methods of its own, and agentic systems
change who decides the control flow. For each component the review moves from the problem,
to the families of methods that address it, to the costs and limitations that remain. Evaluation
and applications are discussed for better grounding. Four questions remain open: what a query is
allowed to spend and who decides that, what an agent controls, which step earned the credit, and
what the benchmarks measure. From tradition to present and beyond, this work provides a review
of RAG from a perspective of the agentic era.




                                                   21
Declaration on the Use of AI
    During the preparation of this manuscript, AI assistants based on generative language models
were used to integrate manual notes and collected materials into draft prose, and to assist with
language editing and proofreading, internal consistency checks of references and terminology, and
the preparation of figures, tables, and the bibliography. The surveying itself was carried out entirely
by the authors, who alone searched for and selected the literature, read and analyzed the surveyed
papers, and formed the core viewpoints and organizing arguments of this review. All AI-assisted
output was reviewed, verified, and edited by the authors, who take full responsibility for the content.
No AI tool is listed as an author of this work. The use of AI does not impact the scientific rigor or
originality of this work.


References
  [1] Yun Luo, Zhen Yang, Fandong Meng, Yafu Li, Jie Zhou, and Yue Zhang. An empirical study
      of catastrophic forgetting in large language models during continual fine-tuning, 2023. URL
      https://arxiv.org/abs/2308.08747.

  [2] Ziwei Ji, Nayeon Lee, Rita Frieske, Tiezheng Yu, Dan Su, Yan Xu, Etsuko Ishii, Ye Jin Bang,
      Andrea Madotto, and Pascale Fung. Survey of hallucination in natural language generation.
      ACM Computing Surveys, 2023. URL https://doi.org/10.1145/3571730.

  [3] Nelson F. Liu, Kevin Lin, John Hewitt, Ashwin Paranjape, Michele Bevilacqua, Fabio Petroni,
      and Percy Liang. Lost in the middle: How language models use long contexts. Transactions
      of the Association for Computational Linguistics, 2024. URL https://aclanthology.org/
      2024.tacl-1.9/.

  [4] Patrick Lewis, Ethan Perez, Aleksandra Piktus, Fabio Petroni, Vladimir Karpukhin, Naman
      Goyal, Heinrich Küttler, Mike Lewis, Wen-tau Yih, Tim Rocktäschel, Sebastian Riedel, and
      Douwe Kiela. Retrieval-augmented generation for knowledge-intensive nlp tasks. In Advances
      in Neural Information Processing Systems, 2020. URL https://proceedings.neurips.cc/
      paper_files/paper/2020/file/6b493230205f780e1bc26945df7481e5-Paper.pdf.

  [5] Michael Günther, Isabelle Mohr, Daniel James Williams, Bo Wang, and Han Xiao. Late
      chunking: Contextual chunk embeddings using long-context embedding models, 2025. URL
      https://arxiv.org/abs/2409.04701.

  [6] André V. Duarte, João DS Marques, Miguel Graça, Miguel Freire, Lei Li, and Arlindo L.
      Oliveira. LumberChunker: Long-form narrative document segmentation. In Findings of the
      Association for Computational Linguistics: EMNLP 2024, 2024. URL https://aclanthology.
      org/2024.findings-emnlp.377/.

  [7] Jihao Zhao, Zhiyuan Ji, Yuchen Feng, Pengnian Qi, Simin Niu, Bo Tang, Feiyu Xiong, and
      Zhiyu Li. Meta-chunking: Learning text segmentation and semantic completion via logical
      perception, 2025. URL https://arxiv.org/abs/2410.12788.

  [8] Jihao Zhao, Zhiyuan Ji, Zhaoxin Fan, Hanyu Wang, Simin Niu, Bo Tang, Feiyu Xiong, and
      Zhiyu Li. MoC: Mixtures of text chunking learners for retrieval-augmented generation system.
      In Proceedings of the 63rd Annual Meeting of the Association for Computational Linguistics
      (Volume 1: Long Papers), 2025. URL https://aclanthology.org/2025.acl-long.258/.

                                                  22
 [9] Rodrigo Nogueira, Wei Yang, Jimmy Lin, and Kyunghyun Cho. Document expansion by
     query prediction, 2019. URL https://arxiv.org/abs/1904.08375.

[10] Vatsal Raina and Mark Gales. Question-based retrieval using atomic units for enterprise RAG.
     In Proceedings of the Seventh Fact Extraction and VERification Workshop (FEVER), 2024.
     URL https://aclanthology.org/2024.fever-1.25/.

[11] Howard Chen, Ramakanth Pasunuru, Jason Weston, and Asli Celikyilmaz. Walking down
     the memory maze: Beyond context limit through interactive reading, 2023. URL https:
     //arxiv.org/abs/2310.05029.

[12] Parth Sarthi, Salman Abdullah, Aditi Tuli, Shubh Khanna, Anna Goldie, and Christo-
     pher D Manning. RAPTOR: Recursive abstractive processing for tree-organized retrieval.
     In The Twelfth International Conference on Learning Representations, 2024. URL https:
     //openreview.net/forum?id=GN921JHCRw.

[13] Wenyu Tao, Xiaofen Xing, Yirong Chen, Linyi Huang, and Xiangmin Xu. TreeRAG: Unleashing
     the power of hierarchical storage for enhanced knowledge retrieval in long documents. In
     Findings of the Association for Computational Linguistics: ACL 2025, 2025. URL https:
     //aclanthology.org/2025.findings-acl.20/.

[14] Alexander Chernyavskiy, Lidiia Ostyakova, and Dmitry Ilvovsky. Discorag: A discourse-aware
     agent for query-based summarization of long documents. In Proceedings of the Fifteenth
     Language Resources and Evaluation Conference (LREC 2026), 2026. URL http://dx.doi.
     org/10.63317/2u9sjkc357ro.

[15] Huiyao Chen, Yi Yang, Yinghui Li, Meishan Zhang, Baotian Hu, and Min Zhang. Beyond
     chunking: Discourse-aware hierarchical retrieval for long document question answering. In
     Proceedings of the 64th Annual Meeting of the Association for Computational Linguistics
     (Volume 1: Long Papers), 2026. URL https://aclanthology.org/2026.acl-long.829/.

[16] Amirhossein Abaskohi, Issam H. Laradji, Peter West, and Giuseppe Carenini. Sproutrag:
     Attention-guided tree search with progressive embeddings for long-document rag, 2026. URL
     https://arxiv.org/abs/2606.18381.

[17] Darren Edge, Ha Trinh, Newman Cheng, Joshua Bradley, Alex Chao, Apurva Mody, Steven
     Truitt, Dasha Metropolitansky, Robert Osazuwa Ness, and Jonathan Larson. From local to
     global: A graph rag approach to query-focused summarization, 2025. URL https://arxiv.
     org/abs/2404.16130.

[18] Bernal Jiménez Gutiérrez, Yiheng Shu, Yu Gu, Michihiro Yasunaga, and Yu Su. Hipporag:
     Neurobiologically inspired long-term memory for large language models. In Advances in Neural
     Information Processing Systems, 2024. URL https://proceedings.neurips.cc/paper_
     files/paper/2024/file/6ddc001d07ca4f319af96a3024f6dbd1-Paper-Conference.pdf.

[19] Zirui Guo, Lianghao Xia, Yanhua Yu, Tu Ao, and Chao Huang. LightRAG: Simple and fast
     retrieval-augmented generation. In Findings of the Association for Computational Linguistics:
     EMNLP 2025, 2025. URL https://aclanthology.org/2025.findings-emnlp.568/.

[20] Hong Ting Tsang, Jiaxin Bai, Haoyu Huang, Qiao Xiao, Tianshi Zheng, Baixuan Xu,
     Shujie Liu, and Yangqiu Song. AutoGraph-r1: End-to-end reinforcement learning for


                                               23
    knowledge graph construction. In Proceedings of the 64th Annual Meeting of the As-
    sociation for Computational Linguistics (Volume 1: Long Papers), 2026. URL https:
    //aclanthology.org/2026.acl-long.1070/.
[21] Mufei Li, Siqi Miao, and Pan Li. Simple is effective: The roles of graphs and large language
     models in knowledge-graph-based retrieval-augmented generation. In The Thirteenth Inter-
     national Conference on Learning Representations, 2025. URL https://openreview.net/
     forum?id=JvkuZZ04O7.
[22] Tianyu Fan, Jingyuan Wang, Xubin Ren, and Chao Huang. Minirag: Towards extremely
     simple retrieval-augmented generation, 2025. URL https://arxiv.org/abs/2501.06713.
[23] Minki Kang, Jin Myung Kwak, Jinheon Baek, and Sung Ju Hwang. Knowledge graph-
     augmented language models for knowledge-grounded dialogue generation, 2023. URL https:
     //arxiv.org/abs/2305.18846.
[24] Chunyu Wei, Huaiyu Qin, Siyuan He, Yunhai Wang, and Yueguo Chen. T-retriever: Tree-
     based hierarchical retrieval augmented generation for textual graphs. Proceedings of the AAAI
     Conference on Artificial Intelligence, 2026. URL http://dx.doi.org/10.1609/aaai.v40i19.
     38625.
[25] Luyao Zhuang, Shengyuan Chen, Yilin Xiao, Huachi Zhou, Yujing Zhang, Hao Chen,
     Qinggang Zhang, and Xiao Huang.      Linearrag: Linear graph retrieval augmented
     generation on large-scale corpora. In International Conference on Learning Repre-
     sentations, 2026. URL https://proceedings.iclr.cc/paper_files/paper/2026/file/
     ee1955739b91db042e659b6f782a5e79-Paper-Conference.pdf.
[26] Gianluca Bonifazi, Christopher Buratti, Michele Marchetti, Federica Parlapiano, Giulia
     Quaglieri, Davide Traini, Domenico Ursino, and Luca Virgili. Efficient retrieval-augmented
     generation via token co-occurrence graphs, 2026. URL https://arxiv.org/abs/2606.30093.
[27] Haoran Luo, Haihong E, Guanting Chen, Yandan Zheng, Xiaobao Wu, Yikai Guo, Qika
     Lin, Yu Feng, Zemin Kuang, Meina Song, Yifan Zhu, and Anh Tuan Luu. HypergraphRAG:
     Retrieval-augmented generation via hypergraph-structured knowledge representation. In
     The Thirty-ninth Annual Conference on Neural Information Processing Systems, 2025. URL
     https://openreview.net/forum?id=ravS5h8MNg.
[28] Jingjin Wang and Jiawei Han. PropRAG: Guiding retrieval with beam search over proposition
     paths. In Proceedings of the 2025 Conference on Empirical Methods in Natural Language
     Processing, 2025. URL https://aclanthology.org/2025.emnlp-main.317/.
[29] Kartik Sharma, Peeyush Kumar, and Yunqing Li. OG-RAG: Ontology-grounded retrieval-
     augmented generation for large language models. In Proceedings of the 2025 Conference on
     Empirical Methods in Natural Language Processing, 2025. URL https://aclanthology.org/
     2025.emnlp-main.1674/.
[30] Jimeng Shi, Wei Hu, Runchu Tian, Bowen Jin, Wonbin Kweon, SeongKu Kang, Yunfan Kang,
     Dingqi Ye, Sizhe Zhou, Shaowen Wang, and Jiawei Han. Multicube-rag for multi-hop question
     answering, 2026. URL https://arxiv.org/abs/2602.15898.
[31] Yile Wang, Peng Li, Maosong Sun, and Yang Liu. Self-knowledge guided retrieval augmentation
     for large language models. In Findings of the Association for Computational Linguistics:
     EMNLP 2023, 2023. URL https://aclanthology.org/2023.findings-emnlp.691/.

                                              24
[32] Hanxing Ding, Liang Pang, Zihao Wei, Huawei Shen, and Xueqi Cheng. Rowen: Adaptive
     retrieval-augmented generation for hallucination mitigation in llms. In Proceedings of the 2025
     Annual International ACM SIGIR Conference on Research and Development in Information
     Retrieval in the Asia Pacific Region, 2025. URL http://dx.doi.org/10.1145/3767695.
     3769500.

[33] Soyeong Jeong, Jinheon Baek, Sukmin Cho, Sung Ju Hwang, and Jong Park. Adaptive-RAG:
     Learning to adapt retrieval-augmented large language models through question complexity.
     In Proceedings of the 2024 Conference of the North American Chapter of the Association for
     Computational Linguistics: Human Language Technologies (Volume 1: Long Papers), 2024.
     URL https://aclanthology.org/2024.naacl-long.389/.

[34] Jiarui Zhang, Xiangyu Liu, Yong Hu, Chaoyue Niu, Fan Wu, and Guihai Chen. Ragrouter:
     Learning to route queries to multiple retrieval-augmented language models, 2025. URL
     https://arxiv.org/abs/2505.23052.

[35] Qinyuan Cheng, Xiaonan Li, Shimin Li, Qin Zhu, Zhangyue Yin, Yunfan Shao, Linyang Li,
     Tianxiang Sun, Hang Yan, and Xipeng Qiu. Unified active retrieval for retrieval augmented
     generation. In Findings of the Association for Computational Linguistics: EMNLP 2024, 2024.
     URL https://aclanthology.org/2024.findings-emnlp.999/.

[36] Jinyan Su, Jennifer Healey, Preslav Nakov, and Claire Cardie. Fast or better? balancing
     accuracy and cost in retrieval-augmented generation with flexible user control, 2025. URL
     https://arxiv.org/abs/2502.12145.

[37] Omar Khattab, Keshav Santhanam, Xiang Lisa Li, David Hall, Percy Liang, Christopher
     Potts, and Matei Zaharia. Demonstrate-search-predict: Composing retrieval and language
     models for knowledge-intensive nlp, 2023. URL https://arxiv.org/abs/2212.14024.

[38] Rolf Jagerman, Honglei Zhuang, Zhen Qin, Xuanhui Wang, and Michael Bendersky. Query
     expansion by prompting large language models, 2023. URL https://arxiv.org/abs/2305.
     03653.

[39] Luyu Gao, Xueguang Ma, Jimmy Lin, and Jamie Callan. Precise zero-shot dense retrieval
     without relevance labels. In Proceedings of the 61st Annual Meeting of the Association for
     Computational Linguistics (Volume 1: Long Papers), 2023. URL https://aclanthology.
     org/2023.acl-long.99/.

[40] Liang Wang, Nan Yang, and Furu Wei. Query2doc: Query expansion with large language
     models. In Proceedings of the 2023 Conference on Empirical Methods in Natural Language
     Processing, 2023. URL https://aclanthology.org/2023.emnlp-main.585/.

[41] Xinbei Ma, Yeyun Gong, Pengcheng He, Hai Zhao, and Nan Duan. Query rewriting in retrieval-
     augmented large language models. In Proceedings of the 2023 Conference on Empirical Methods
     in Natural Language Processing, 2023. URL https://aclanthology.org/2023.emnlp-main.
     322/.

[42] Daman Arora, Anush Kini, Sayak Ray Chowdhury, Nagarajan Natarajan, Gaurav Sinha,
     and Amit Sharma. Gar-meets-rag paradigm for zero-shot information retrieval, 2023. URL
     https://arxiv.org/abs/2310.20158.



                                               25
[43] Chi-Min Chan, Chunpu Xu, Ruibin Yuan, Hongyin Luo, Wei Xue, Yike Guo, and Jie Fu.
     RQ-RAG: Learning to refine queries for retrieval augmented generation. In First Conference
     on Language Modeling, 2024. URL https://openreview.net/forum?id=tzE7VqsaJ4.
[44] Rui Li, Liyang He, Qi Liu, Zheng Zhang, Heng Yu, Yuyang Ye, Linbo Zhu, and Yu Su. UniRAG:
     Unified query understanding method for retrieval augmented generation. In Proceedings of
     the 63rd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long
     Papers), 2025. URL https://aclanthology.org/2025.acl-long.693/.
[45] Stephen Robertson and Hugo Zaragoza. The probabilistic relevance framework: BM25 and
     beyond. Foundations and Trends in Information Retrieval, 2009. URL http://dx.doi.org/
     10.1561/1500000019.
[46] Vladimir Karpukhin, Barlas Oguz, Sewon Min, Patrick Lewis, Ledell Wu, Sergey Edunov,
     Danqi Chen, and Wen-tau Yih. Dense passage retrieval for open-domain question answering.
     In Proceedings of the 2020 Conference on Empirical Methods in Natural Language Processing
     (EMNLP), 2020. URL https://aclanthology.org/2020.emnlp-main.550/.
[47] Omar Khattab and Matei Zaharia. Colbert: Efficient and effective passage search via
     contextualized late interaction over bert. In Proceedings of the 43rd International ACM
     SIGIR Conference on Research and Development in Information Retrieval, 2020. URL
     http://dx.doi.org/10.1145/3397271.3401075.
[48] Zichun Yu, Chenyan Xiong, Shi Yu, and Zhiyuan Liu. Augmentation-adapted retriever
     improves generalization of language models as generic plug-in. In Proceedings of the 61st
     Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers),
     2023. URL https://aclanthology.org/2023.acl-long.136/.
[49] Maciej Besta, Ales Kubicek, Robert Gerstenberger, Marcin Chrapek, Roman Niggli, Patrik
     Okanovic, Yi Zhu, Patrick Iff, Michal Podstawski, Lucas Weitzendorf, Mingyuan Chi, Joanna
     Gajda, Piotr Nyczyk, Jürgen Müller, Hubert Niewiadomski, and Torsten Hoefler. Multi-head
     rag: Solving multi-aspect problems with llms, 2026. URL https://arxiv.org/abs/2406.
     05085.
[50] Yi Luan, Jacob Eisenstein, Kristina Toutanova, and Michael Collins. Sparse, dense, and
     attentional representations for text retrieval. Transactions of the Association for Computational
     Linguistics, 2021. URL https://aclanthology.org/2021.tacl-1.20/.
[51] Xiaohua Wang, Zhenghua Wang, Xuan Gao, Feiran Zhang, Yixin Wu, Zhibo Xu, Tianyuan
     Shi, Zhengyuan Wang, Shizheng Li, Qi Qian, Ruicheng Yin, Changze Lv, Xiaoqing Zheng,
     and Xuanjing Huang. Searching for best practices in retrieval-augmented generation. In
     Proceedings of the 2024 Conference on Empirical Methods in Natural Language Processing,
     2024. URL https://aclanthology.org/2024.emnlp-main.981/.
[52] Gordon V. Cormack, Charles L. A. Clarke, and Stefan Buettcher. Reciprocal rank fusion
     outperforms condorcet and individual rank learning methods. In Proceedings of the 32nd
     International ACM SIGIR Conference on Research and Development in Information Retrieval,
     2009. URL https://doi.org/10.1145/1571941.1572114.
[53] Jiashuo Sun, Yixuan Xie, Jimeng Shi, Shaowen Wang, and Jiawei Han. Tasr-rag: Taxonomy-
     guided structured reasoning for retrieval-augmented generation, 2026. URL https://arxiv.
     org/abs/2603.09341.

                                                 26
[54] Jiashuo Sun, Jimeng Shi, Yixuan Xie, Saizhuo Wang, Jash Rajesh Parekh, Pengcheng Jiang,
     Zhiyi Shi, Jiajun Fan, Qinglong Zheng, Peiran Li, Shaowen Wang, Ge Liu, and Jiawei Han.
     Retrieval is cheap, show me the code: Executable multi-hop reasoning for retrieval-augmented
     generation, 2026. URL https://arxiv.org/abs/2605.12975.

[55] Michael Glass, Gaetano Rossiello, Md Faisal Mahbub Chowdhury, Ankita Rajaram Naik,
     Pengshan Cai, and Alfio Gliozzo. Re2G: Retrieve, rerank, generate. In Proceedings of the 2022
     Conference of the North American Chapter of the Association for Computational Linguistics:
     Human Language Technologies, 2022. URL https://aclanthology.org/2022.naacl-main.
     194/.

[56] Shicheng Xu, Liang Pang, Jun Xu, Huawei Shen, and Xueqi Cheng. List-aware reranking-
     truncation joint model for search and retrieval-augmented generation. In Proceedings of the
     ACM Web Conference 2024, 2024. URL http://dx.doi.org/10.1145/3589334.3645336.

[57] Weiwei Sun, Lingyong Yan, Xinyu Ma, Shuaiqiang Wang, Pengjie Ren, Zhumin Chen, Dawei
     Yin, and Zhaochun Ren. Is ChatGPT good at search? investigating large language models as
     re-ranking agents. In Proceedings of the 2023 Conference on Empirical Methods in Natural
     Language Processing, 2023. URL https://aclanthology.org/2023.emnlp-main.923/.

[58] Zhen Qin, Rolf Jagerman, Kai Hui, Honglei Zhuang, Junru Wu, Le Yan, Jiaming Shen, Tianqi
     Liu, Jialu Liu, Donald Metzler, Xuanhui Wang, and Michael Bendersky. Large language models
     are effective text rankers with pairwise ranking prompting. In Findings of the Association
     for Computational Linguistics: NAACL 2024, 2024. URL https://aclanthology.org/2024.
     findings-naacl.97/.

[59] Ishneet Sukhvinder Singh, Ritvik Aggarwal, Ibrahim Allahverdiyev, Muhammad Taha, Aslihan
     Akalin, Kevin Zhu, and Sean O’Brien. Chunkrag: Novel llm-chunk filtering method for rag
     systems, 2025. URL https://arxiv.org/abs/2410.19572.

[60] Yue Yu, Wei Ping, Zihan Liu, Boxin Wang, Jiaxuan You, Chao Zhang, Mohammad
     Shoeybi, and Bryan Catanzaro. Rankrag: Unifying context ranking with retrieval-
     augmented generation in llms. In Advances in Neural Information Processing Sys-
     tems, 2024. URL https://proceedings.neurips.cc/paper_files/paper/2024/file/
     db93ccb6cf392f352570dd5af0a223d3-Paper-Conference.pdf.

[61] Yun Zhu, Jia-Chen Gu, Caitlin Sikora, Ho Ko, Yinxiao Liu, Chu-Cheng Lin, Lei Shu, Liangchen
     Luo, Lei Meng, Bang Liu, and Jindong Chen. Accelerating inference of retrieval-augmented
     generation via sparse context selection. In The Thirteenth International Conference on
     Learning Representations, 2025. URL https://openreview.net/forum?id=HE6pJoNnFp.

[62] Jiashuo Sun, Xianrui Zhong, Sizhe Zhou, and Jiawei Han. DynamicRAG: Leveraging outputs
     of large language model as feedback for dynamic reranking in retrieval-augmented generation.
     In The Thirty-ninth Annual Conference on Neural Information Processing Systems, 2025.
     URL https://openreview.net/forum?id=NuCtKoflsV.

[63] Ye Yuan, Mohammad Amin Shabani, and Siqi Liu. Embedding-based context-aware reranker.
     In The Fourteenth International Conference on Learning Representations, 2026. URL https:
     //openreview.net/forum?id=OBMcxeSK5U.




                                              27
[64] Runchu Tian, Xueqiang Xu, Bowen Jin, SeongKu Kang, and Jiawei Han. Corank: Llm-based
     compact reranking with document features for scientific retrieval. In Proceedings of the
     32nd ACM SIGKDD Conference on Knowledge Discovery and Data Mining V.2, 2026. URL
     https://doi.org/10.1145/3770855.3818844.

[65] Chenming Tang and Jiawei Han. Select-and-extract: A lightweight plugin for retrieval-
     augmented generation, 2026. URL https://arxiv.org/abs/2608.00658.

[66] Zhiruo Wang, Jun Araki, Zhengbao Jiang, Md Rizwan Parvez, and Graham Neubig. Learning
     to filter context for retrieval-augmented generation, 2023. URL https://arxiv.org/abs/
     2311.08377.

[67] Haoyan Yang, Zhitao Li, Yong Zhang, Jianzong Wang, Ning Cheng, Ming Li, and Jing Xiao.
     PRCA: Fitting black-box large language models for retrieval question answering via pluggable
     reward-driven contextual adapter. In Proceedings of the 2023 Conference on Empirical Methods
     in Natural Language Processing, 2023. URL https://aclanthology.org/2023.emnlp-main.
     326/.

[68] Moshe Berchansky, Peter Izsak, Avi Caciularu, Ido Dagan, and Moshe Wasserblat. Optimizing
     retrieval-augmented reader models via token elimination. In Proceedings of the 2023 Conference
     on Empirical Methods in Natural Language Processing, 2023. URL https://aclanthology.
     org/2023.emnlp-main.93/.

[69] Fangyuan Xu, Weijia Shi, and Eunsol Choi. RECOMP: Improving retrieval-augmented LMs
     with context compression and selective augmentation. In The Twelfth International Conference
     on Learning Representations, 2024. URL https://openreview.net/forum?id=mlJLVigNHp.

[70] Nadezhda Chirkova, Thibault Formal, Vassilina Nikoulina, and Stéphane CLINCHANT.
     Provence: efficient and robust context pruning for retrieval-augmented generation. In The
     Thirteenth International Conference on Learning Representations, 2025. URL https://
     openreview.net/forum?id=TDy5Ih78b4.

[71] Shi-Qi Yan, Jia-Chen Gu, Yun Zhu, and Zhen-Hua Ling. Corrective retrieval augmented
     generation, 2024. URL https://arxiv.org/abs/2401.15884.

[72] Zhuoqun Li, Xuanang Chen, Haiyang Yu, Hongyu Lin, Yaojie Lu, Qiaoyu Tang, Fei Huang,
     Xianpei Han, Le Sun, and Yongbin Li. StructRAG: Boosting knowledge intensive reasoning of
     LLMs via inference-time hybrid information structurization. In The Thirteenth International
     Conference on Learning Representations, 2025. URL https://openreview.net/forum?id=
     GhexuBLxbO.

[73] Guanran Luo, Zhongquan Jian, Wentao Qiu, Meihong Wang, and Qingqiang Wu. DTCRS:
     Dynamic tree construction for recursive summarization. In Proceedings of the 63rd Annual
     Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), 2025.
     URL https://aclanthology.org/2025.acl-long.536/.

[74] Jiajie Jin, Xiaoxi Li, Guanting Dong, Yuyao Zhang, Yutao Zhu, Yongkang Wu, Zhonghua
     Li, Ye Qi, and Zhicheng Dou. Hierarchical document refinement for long-context retrieval-
     augmented generation. In Proceedings of the 63rd Annual Meeting of the Association for
     Computational Linguistics (Volume 1: Long Papers), 2025. URL https://aclanthology.
     org/2025.acl-long.176/.


                                               28
[75] Jash Rajesh Parekh, Pengcheng Jiang, and Jiawei Han. Structure-augmented reasoning
     generation, 2026. URL https://arxiv.org/abs/2506.08364.

[76] Pengcheng Jiang, Lang Cao, Ruike Zhu, Minhao Jiang, Yunyi Zhang, Jiaming Shen, Jimeng
     Sun, and Jiawei Han. RAS: Retrieval-and-structuring for knowledge-intensive LLM generation.
     In The Fourteenth International Conference on Learning Representations, 2026. URL https:
     //openreview.net/forum?id=fqqmeg61yd.

[77] Harshit Joshi, Priyank Shethia, Jadelynn Dao, and Monica S. Lam. Sliders: Systematic
     reviews via automated evidence synthesis and reconciliation, 2026. URL https://arxiv.org/
     abs/2604.22294.

[78] Jiale Deng, Yanyan Shen, Ziyuan Pei, Youmin Chen, and Linpeng Huang. Influence guided
     context selection for effective retrieval-augmented generation. In Advances in Neural Infor-
     mation Processing Systems, 2025. URL https://proceedings.neurips.cc/paper_files/
     paper/2025/file/2a07497c94cd24b20faa3fd14d847037-Paper-Conference.pdf.

[79] Ori Ram, Yoav Levine, Itay Dalmedigos, Dor Muhlgay, Amnon Shashua, Kevin Leyton-Brown,
     and Yoav Shoham. In-context retrieval-augmented language models. Transactions of the
     Association for Computational Linguistics, 2023. URL https://aclanthology.org/2023.
     tacl-1.75/.

[80] Xi Victoria Lin, Xilun Chen, Mingda Chen, Weijia Shi, Maria Lomeli, Richard James, Pedro
     Rodriguez, Jacob Kahn, Gergely Szilvasy, Mike Lewis, Luke Zettlemoyer, and Wen tau Yih. RA-
     DIT: Retrieval-augmented dual instruction tuning. In The Twelfth International Conference
     on Learning Representations, 2024. URL https://openreview.net/forum?id=22OTbutug9.

[81] Gautier Izacard and Edouard Grave. Leveraging passage retrieval with generative models
     for open domain question answering. In Proceedings of the 16th Conference of the European
     Chapter of the Association for Computational Linguistics: Main Volume, 2021. URL https:
     //aclanthology.org/2021.eacl-main.74/.

[82] Sebastian Hofstätter, Jiecao Chen, Karthik Raman, and Hamed Zamani. Fid-light: Efficient
     and effective retrieval-augmented text generation. In Proceedings of the 46th International
     ACM SIGIR Conference on Research and Development in Information Retrieval, 2023. URL
     http://dx.doi.org/10.1145/3539618.3591687.

[83] David Rau, Shuai Wang, Hervé Déjean, Stéphane Clinchant, and Jaap Kamps. Context
     embeddings for efficient answer generation in retrieval-augmented generation. In Proceedings
     of the Eighteenth ACM International Conference on Web Search and Data Mining, 2025. URL
     http://dx.doi.org/10.1145/3701551.3703527.

[84] Xin Cheng, Xun Wang, Xingxing Zhang, Tao Ge, Si-Qing Chen, Furu Wei, Huishuai
     Zhang, and Dongyan Zhao. xrag: Extreme context compression for retrieval-augmented
     generation with one token.   In Advances in Neural Information Processing Sys-
     tems, 2024. URL https://proceedings.neurips.cc/paper_files/paper/2024/file/
     c5cf13bfd3762821ef7607e63ee90075-Paper-Conference.pdf.

[85] Xiaoqiang Lin, Aritra Ghosh, Bryan Kian Hsiang Low, Anshumali Shrivastava, and Vijai
     Mohan. Refrag: Rethinking rag based decoding, 2025. URL https://arxiv.org/abs/2509.
     01092.


                                              29
[86] Sebastian Borgeaud, Arthur Mensch, Jordan Hoffmann, Trevor Cai, Eliza Rutherford, Katie
     Millican, George Bm Van Den Driessche, Jean-Baptiste Lespiau, Bogdan Damoc, Aidan
     Clark, Diego De Las Casas, Aurelia Guy, Jacob Menick, Roman Ring, Tom Hennigan,
     Saffron Huang, Loren Maggiore, Chris Jones, Albin Cassirer, Andy Brock, Michela Paganini,
     Geoffrey Irving, Oriol Vinyals, Simon Osindero, Karen Simonyan, Jack Rae, Erich Elsen,
     and Laurent Sifre. Improving language models by retrieving from trillions of tokens. In
     Proceedings of the 39th International Conference on Machine Learning, 2022. URL https:
     //proceedings.mlr.press/v162/borgeaud22a.html.

[87] Urvashi Khandelwal, Omer Levy, Dan Jurafsky, Luke Zettlemoyer, and Mike Lewis. General-
     ization through memorization: Nearest neighbor language models. In International Conference
     on Learning Representations, 2020. URL https://openreview.net/forum?id=HklBjCEKvH.

[88] Junxian He, Graham Neubig, and Taylor Berg-Kirkpatrick. Efficient nearest neighbor language
     models. In Proceedings of the 2021 Conference on Empirical Methods in Natural Language
     Processing, 2021. URL https://aclanthology.org/2021.emnlp-main.461/.

[89] Zhenyu He, Zexuan Zhong, Tianle Cai, Jason Lee, and Di He. REST: Retrieval-based
     speculative decoding. In Proceedings of the 2024 Conference of the North American Chapter
     of the Association for Computational Linguistics: Human Language Technologies (Volume 1:
     Long Papers), 2024. URL https://aclanthology.org/2024.naacl-long.88/.

[90] Weijia Shi, Sewon Min, Michihiro Yasunaga, Minjoon Seo, Richard James, Mike Lewis, Luke
     Zettlemoyer, and Wen-tau Yih. REPLUG: Retrieval-augmented black-box language models.
     In Proceedings of the 2024 Conference of the North American Chapter of the Association for
     Computational Linguistics: Human Language Technologies (Volume 1: Long Papers), 2024.
     URL https://aclanthology.org/2024.naacl-long.463/.

[91] Weihang Su, Yichen Tang, Qingyao Ai, Junxi Yan, Changyue Wang, Hongning Wang, Ziyi
     Ye, Yujia Zhou, and Yiqun Liu. Parametric retrieval augmented generation, 2025. URL
     https://arxiv.org/abs/2501.15915.

[92] Lei Li, Xiao Zhou, Yingying Zhang, and Xian Wu. From retrieval to generation: Unifying
     external and parametric knowledge for medical question answering, 2025. URL https:
     //arxiv.org/abs/2510.18297.

[93] Abdelrahman Abdallah and Adam Jatowt. Generator-retriever-generator approach for open-
     domain question answering, 2024. URL https://arxiv.org/abs/2307.11278.

[94] Haoyu Wang, Ruirui Li, Haoming Jiang, Jinjin Tian, Zhengyang Wang, Chen Luo, Xianfeng
     Tang, Monica Xiao Cheng, Tuo Zhao, and Jing Gao. BlendFilter: Advancing retrieval-
     augmented large language models via query generation blending and knowledge filtering. In
     Proceedings of the 2024 Conference on Empirical Methods in Natural Language Processing,
     2024. URL https://aclanthology.org/2024.emnlp-main.58/.

[95] Harsh Trivedi, Niranjan Balasubramanian, Tushar Khot, and Ashish Sabharwal. Interleaving
     retrieval with chain-of-thought reasoning for knowledge-intensive multi-step questions. In
     Proceedings of the 61st Annual Meeting of the Association for Computational Linguistics
     (Volume 1: Long Papers), 2023. URL https://aclanthology.org/2023.acl-long.557/.




                                              30
 [96] Zhihong Shao, Yeyun Gong, Yelong Shen, Minlie Huang, Nan Duan, and Weizhu Chen.
      Enhancing retrieval-augmented large language models with iterative retrieval-generation
      synergy. In Findings of the Association for Computational Linguistics: EMNLP 2023, 2023.
      URL https://aclanthology.org/2023.findings-emnlp.620/.

 [97] Zhengbao Jiang, Frank Xu, Luyu Gao, Zhiqing Sun, Qian Liu, Jane Dwivedi-Yu, Yiming Yang,
      Jamie Callan, and Graham Neubig. Active retrieval augmented generation. In Proceedings
      of the 2023 Conference on Empirical Methods in Natural Language Processing, 2023. URL
      https://aclanthology.org/2023.emnlp-main.495/.

 [98] Xin Cheng, Di Luo, Xiuying Chen, Lemao Liu, Dongyan Zhao, and Rui Yan. Lift yourself up:
      Retrieval-augmented text generation with self-memory. In Advances in Neural Information
      Processing Systems, 2023. URL https://proceedings.neurips.cc/paper_files/paper/
      2023/file/887262aeb3eafb01ef0fd0e3a87a8831-Paper-Conference.pdf.

 [99] Akshay Verma, Swapnil Gupta, Siddharth Pillai, Prateek Sircar, and Deepak Gupta. Reflec-
      tiveRAG: Rethinking adaptivity in retrieval-augmented generation. In Proceedings of the 19th
      Conference of the European Chapter of the Association for Computational Linguistics (Volume
      5: Industry Track), 2026. URL https://aclanthology.org/2026.eacl-industry.27/.

[100] Artyom Sorokin, Nazar Buzun, Aleksandr Anokhin, Egor KONSTANTINOVICH VED-
      ERNIKOV, Petr Anokhin, Mikhail Burtsev, and Evgeny Burnaev. Q-RAG: Long context mul-
      ti-step retrieval via value-based embedder training. In The Fourteenth International Conference
      on Learning Representations, 2026. URL https://openreview.net/forum?id=MS9nWFY7LG.

[101] Gangwoo Kim, Sungdong Kim, Byeongguk Jeon, Joonsuk Park, and Jaewoo Kang. Tree
      of clarifications: Answering ambiguous questions with retrieval-augmented large language
      models. In Proceedings of the 2023 Conference on Empirical Methods in Natural Language
      Processing, 2023. URL https://aclanthology.org/2023.emnlp-main.63/.

[102] Yanming Liu, Xinyue Peng, Xuhong Zhang, Weihao Liu, Jianwei Yin, Jiannan Cao, and
      Tianyu Du. RA-ISF: Learning to answer and understand from retrieval augmentation via
      iterative self-feedback. In Findings of the Association for Computational Linguistics: ACL
      2024, 2024. URL https://aclanthology.org/2024.findings-acl.281/.

[103] Boyi Zhang, Zhuo Liu, and Hangfeng He. TreeRare: Syntax tree-guided retrieval and
      reasoning for knowledge-intensive question answering. In Proceedings of the 2025 Conference
      on Empirical Methods in Natural Language Processing, 2025. URL https://aclanthology.
      org/2025.emnlp-main.947/.

[104] Akari Asai, Zeqiu Wu, Yizhong Wang, Avirup Sil, and Hannaneh Hajishirzi. Self-RAG:
      Learning to retrieve, generate, and critique through self-reflection. In The Twelfth International
      Conference on Learning Representations, 2024. URL https://openreview.net/forum?id=
      hSyW5go0v8.

[105] Thang Nguyen, Peter Chin, and Yu-Wing Tai. Ma-rag: Multi-agent retrieval-augmented
      generation via collaborative chain-of-thought reasoning, 2025. URL https://arxiv.org/
      abs/2505.20096.

[106] Haoran Luo, Haihong E, Guanting Chen, Qika Lin, Yikai Guo, Fangzhi Xu, Zemin Kuang,
      Meina Song, Xiaobao Wu, Yifan Zhu, and Luu Anh Tuan. Graph-r1: Towards agentic graphrag


                                                  31
     framework via end-to-end reinforcement learning, 2026. URL https://arxiv.org/abs/2507.
     21892.

[107] Bowen Jin, Hansi Zeng, Zhenrui Yue, Jinsung Yoon, Sercan O Arik, Dong Wang, Hamed
      Zamani, and Jiawei Han. Search-r1: Training LLMs to reason and leverage search engines
      with reinforcement learning. In Second Conference on Language Modeling, 2025. URL
      https://openreview.net/forum?id=Rwhi91ideu.

[108] Xiaoxi Li, Guanting Dong, Jiajie Jin, Yuyao Zhang, Yujia Zhou, Yutao Zhu, Peitian Zhang,
      and Zhicheng Dou. Search-o1: Agentic search-enhanced large reasoning models. In Proceedings
      of the 2025 Conference on Empirical Methods in Natural Language Processing, 2025. URL
      https://aclanthology.org/2025.emnlp-main.276/.

[109] Xinyan Guan, Jiali Zeng, Fandong Meng, Chunlei Xin, Yaojie Lu, Hongyu Lin, Xianpei
      Han, Le Sun, and Jie Zhou. DeepRAG: Thinking to retrieve step by step for large language
      models. In The Fourteenth International Conference on Learning Representations, 2026. URL
      https://openreview.net/forum?id=VI2YaggHIF.

[110] Peilin Wu, Mian Zhang, Kun Wan, Wentian Zhao, Kaiyu He, Xinya Du, and Zhiyu Chen.
      HiPRAG: Hierarchical process rewards for efficient agentic retrieval augmented generation.
      In The Fourteenth International Conference on Learning Representations, 2026. URL https:
      //openreview.net/forum?id=Gt4v9WBPzm.

[111] Bowei He, Minda Hu, Zenan Xu, Hongru Wang, Licheng Zong, Yankai Chen, Chen Ma,
      Xue Liu, Pluto Zhou, and Irwin King. Search-r2: Enhancing search-integrated reasoning via
      actor-refiner collaboration, 2026. URL https://arxiv.org/abs/2602.03647.

[112] Yiqun Chen, Erhan Zhang, Tianyi Hu, Shijie Wang, Zixuan Yang, Meizhi Zhong, Xiaochi
      Wei, Yan Gao, Yi Wu, Yao Hu, and Jiaxin Mao. Jade: Bridging the strategic-operational gap
      in dynamic agentic rag, 2026. URL https://arxiv.org/abs/2601.21916.

[113] Mingxuan Du, Benfeng Xu, Chiwei Zhu, Shaohan Wang, Pengyu Wang, Xiaorui Wang, and
      Zhendong Mao. A-rag: Scaling agentic retrieval-augmented generation via hierarchical retrieval
      interfaces, 2026. URL https://arxiv.org/abs/2602.03442.

[114] Dongyang Xie, Yao Tian, Hao Zhang, Yifei Yuan, Tieyun Qian, Ming Zhong, Jiawei Jiang, and
      Yuanyuan Zhu. Docnavrag: Document-structured graph rag with stateful evidence construction
      for complex document question answering, 2026. URL https://arxiv.org/abs/2608.01565.

[115] Xinyan Zhong, Yuwei Shi, Yuqi Wei, Chen Shen, Tianhang Zhou, and Zhenghao Wu. Vectree-
      rag: An agentic retrieval-augmented generation framework combining vector and tree retrieval
      for efficiency and accuracy, 2026. URL https://arxiv.org/abs/2607.23006.

[116] Liang Wang, Haonan Chen, Nan Yang, Xiaolong Huang, Zhicheng Dou, and Furu Wei.
      Chain-of-retrieval augmented generation. In Advances in Neural Information Processing
      Systems, 2025. URL https://proceedings.neurips.cc/paper_files/paper/2025/file/
      566aad4fac1acf17fd1ae8c3aef75326-Paper-Conference.pdf.

[117] Shengyuan Chen, Chuang Zhou, Zheng Yuan, Qinggang Zhang, Zeyang Cui, Hao Chen, Yilin
      Xiao, Jiannong Cao, and Xiao Huang. You don’t need pre-built graphs for rag: retrieval
      augmented generation with adaptive reasoning structures. In Proceedings of the Fortieth AAAI
      Conference on Artificial Intelligence and Thirty-Eighth Conference on Innovative Applications

                                                32
     of Artificial Intelligence and Sixteenth Symposium on Educational Advances in Artificial
     Intelligence, 2026. URL https://doi.org/10.1609/aaai.v40i36.40278.

[118] Yiqun Chen, Lingyong Yan, Weiwei Sun, Xinyu Ma, Yi Zhang, Shuaiqiang Wang, Dawei
      Yin, Yiming Yang, and Jiaxin Mao. Improving retrieval-augmented generation through
      multi-agent reinforcement learning. In Advances in Neural Information Processing Sys-
      tems, 2025. URL https://proceedings.neurips.cc/paper_files/paper/2025/file/
      af88968c84990a352cedf922b635b140-Paper-Conference.pdf.

[119] Chao Zhang, Yuhao Wang, Derong Xu, Haoxin Zhang, Yuanjie Lyu, Yuhao Chen, Shuochen
      Liu, Tong Xu, Xiangyu Zhao, Yan Gao, Yao Hu, and Enhong Chen. Tearag: A token-
      efficient agentic retrieval-augmented generation framework. ACM Trans. Inf. Syst., 2026. URL
      https://doi.org/10.1145/3818621.

[120] Guoqing Wang, Sunhao Dai, Guangze Ye, Zeyu Gan, Wei Yao, Yong Deng, Xiaofeng Wu, and
      Zhenzhe Ying. Information gain-based policy optimization: A simple and effective approach
      for multi-turn search agents. In C. Vondrick, B. Hariharan, C. Raffel, L. Pinto, D. Yang,
      and A. Faust, editors, International Conference on Learning Representations, volume 2026,
      pages 104502–104529, 2026. URL https://proceedings.iclr.cc/paper_files/paper/
      2026/file/aadaedf7fc275bf68ad217bf1b38626e-Paper-Conference.pdf.

[121] Huayang Li, Yixuan Su, Deng Cai, Yan Wang, and Lemao Liu. A survey on retrieval-augmented
      text generation, 2022. URL https://arxiv.org/abs/2202.01110.

[122] Wenqi Fan, Yujuan Ding, Liangbo Ning, Shijie Wang, Hengyun Li, Dawei Yin, Tat-Seng Chua,
      and Qing Li. A survey on rag meeting llms: Towards retrieval-augmented large language
      models, 2024. URL https://arxiv.org/abs/2405.06211.

[123] Yunfan Gao, Yun Xiong, Xinyu Gao, Kangxiang Jia, Jinliu Pan, Yuxi Bi, Yi Dai, Jiawei Sun,
      Meng Wang, and Haofen Wang. Retrieval-augmented generation for large language models: A
      survey, 2024. URL https://arxiv.org/abs/2312.10997.

[124] Chaitanya Sharma. Retrieval-augmented generation: A comprehensive survey of architectures,
      enhancements, and robustness frontiers, 2025. URL https://arxiv.org/abs/2506.00054.

[125] Mingyue Cheng, Yucong Luo, Jie Ouyang, Qi Liu, Huijie Liu, Li Li, Shuo Yu, Bohou Zhang,
      Jiawei Cao, Jie Ma, Daoyu Wang, and Enhong Chen. A survey on knowledge-oriented
      retrieval-augmented generation, 2025. URL https://arxiv.org/abs/2503.10677.

[126] Shangyu Wu, Ying Xiong, Yufei Cui, Haolun Wu, Can Chen, Ye Yuan, Lianming Huang,
      Xue Liu, Tei-Wei Kuo, Nan Guan, and Chun Jason Xue. Retrieval-augmented generation for
      natural language processing: A survey, 2026. URL https://arxiv.org/abs/2407.13193.

[127] Yizheng Huang and Jimmy Xiangji Huang. A survey on retrieval-augmented text generation
      for large language models. ACM Computing Surveys, 2026. URL http://dx.doi.org/10.
      1145/3805774.

[128] Boci Peng, Yun Zhu, Yongchao Liu, Xiaohe Bo, Haizhou Shi, Chuntao Hong, Yan Zhang,
      and Siliang Tang. Graph retrieval-augmented generation: A survey. ACM Transactions on
      Information Systems, 2025. URL http://dx.doi.org/10.1145/3777378.



                                               33
[129] Qinggang Zhang, Shengyuan Chen, Yuanchen Bei, Zheng Yuan, Huachi Zhou, Zijin Hong,
      Hao Chen, Yilin Xiao, Chuang Zhou, Junnan Dong, Yi Chang, and Xiao Huang. A survey
      of graph retrieval-augmented generation for customized large language models, 2025. URL
      https://arxiv.org/abs/2501.13958.

[130] Aditi Singh, Abul Ehtesham, Saket Kumar, Tala Talaei Khoei, and Athanasios V. Vasilakos.
      Agentic retrieval-augmented generation: A survey on agentic rag, 2026. URL https://arxiv.
      org/abs/2501.09136.

[131] Saroj Mishra, Suman Niroula, Umesh Yadav, Dilip Thakur, Srijan Gyawali, and Shiva Gaire.
      Sok: Agentic retrieval-augmented generation (rag): Taxonomy, architectures, evaluation, and
      research directions, 2026. URL https://arxiv.org/abs/2603.07379.

[132] Hao Yu, Aoran Gan, Kai Zhang, Shiwei Tong, Qi Liu, and Zhaofeng Liu. Evaluation of
      retrieval-augmented generation: A survey, 2024. URL https://arxiv.org/abs/2405.07437.

[133] Bo Ni, Zheyuan Liu, Yongjia Lei, Leyao Wang, Yuying Zhao, Xueqi Cheng, Qingkai Zeng,
      Xin Dong, Yinglong Xia, Krishnaram Kenthapadi, Ryan Rossi, Franck Dernoncourt, Mehrab
      Tanjim, Nesreen Ahmed, Xiaorui Liu, Wenqi Fan, Erik Blasch, Yu Wang, Meng Jiang, and
      Tyler Derr. Towards trustworthy retrieval augmented generation for large language models: A
      survey. ACM Computing Surveys, 2026. URL http://dx.doi.org/10.1145/3837074.

[134] Lang Mei, Siyu Mo, Zhihan Yang, and Chong Chen. A survey of multimodal retrieval-
      augmented generation, 2025. URL https://arxiv.org/abs/2504.08748.

[135] Penghao Zhao, Hailin Zhang, Qinhan Yu, Zhengren Wang, Yunteng Geng, Fangcheng Fu, Ling
      Yang, Wentao Zhang, Jie Jiang, and Bin Cui. Retrieval-augmented generation for ai-generated
      content: A survey. Data Science and Engineering, 2026. URL http://dx.doi.org/10.1007/
      s41019-025-00335-5.

[136] Dongyu Ru, Lin Qiu, Xiangkun Hu, Tianhang Zhang, Peng Shi, Shuaichen Chang,
      Cheng Jiayang, Cunxiang Wang, Shichao Sun, Huanyu Li, Zizhao Zhang, Binjie Wang,
      Jiarong Jiang, Tong He, Zhiguo Wang, Pengfei Liu, Yue Zhang, and Zheng Zhang.
      RAGChecker: A Fine-grained Framework for Diagnosing Retrieval-Augmented Gen-
      eration. In A. Globerson, L. Mackey, D. Belgrave, A. Fan, U. Paquet, J. Tom-
      czak, and C. Zhang, editors, Advances in Neural Information Processing Systems,
      volume 37, pages 21999–22027. Curran Associates, Inc., 2024.     doi: 10.52202/
      079017-0692. URL https://proceedings.neurips.cc/paper_files/paper/2024/file/
      27245589131d17368cccdfa990cbf16e-Paper-Datasets_and_Benchmarks_Track.pdf.

[137] Zijian Chen, Xueguang Ma, Shengyao Zhuang, Ping Nie, Kai Zou, Sahel Sharifymoghaddam,
      Andrew Liu, Joshua Green, Kshama Patel, Ruoxi Meng, Mingyi Su, Yanxi Li, Haoran Hong,
      Xinyu Shi, Xuye Liu, Hosna Oyarhoseini, Nandan Thakur, Crystina Zhang, Luyu Gao, Wenhu
      Chen, and Jimmy Lin. BrowseComp-Plus: A Fair and Disentangled Evaluation Benchmark
      for Deep Search Agents. In Maria Liakata, Viviane P. Moreira, Jiajun Zhang, and David
      Jurgens, editors, Proceedings of the 64th Annual Meeting of the Association for Computational
      Linguistics (Volume 1: Long Papers), pages 22349–22370, San Diego, California, United
      States, July 2026. Association for Computational Linguistics. ISBN 979-8-89176-390-6. doi:
      10.18653/v1/2026.acl-long.1023. URL https://aclanthology.org/2026.acl-long.1023/.



                                                34
[138] Tom Kwiatkowski, Jennimaria Palomaki, Olivia Redfield, Michael Collins, Ankur Parikh, Chris
      Alberti, Danielle Epstein, Illia Polosukhin, Jacob Devlin, Kenton Lee, Kristina Toutanova,
      Llion Jones, Matthew Kelcey, Ming-Wei Chang, Andrew M. Dai, Jakob Uszkoreit, Quoc Le, and
      Slav Petrov. Natural questions: A benchmark for question answering research. Transactions
      of the Association for Computational Linguistics, 7:452–466, 2019. doi: 10.1162/tacl_a_00276.
      URL https://aclanthology.org/Q19-1026/.

[139] Mandar Joshi, Eunsol Choi, Daniel Weld, and Luke Zettlemoyer. TriviaQA: A large scale
      distantly supervised challenge dataset for reading comprehension. In Proceedings of the 55th
      Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers),
      pages 1601–1611, 2017. doi: 10.18653/v1/P17-1147. URL https://aclanthology.org/
      P17-1147/.

[140] Zhilin Yang, Peng Qi, Saizheng Zhang, Yoshua Bengio, William Cohen, Ruslan Salakhutdinov,
      and Christopher D. Manning. HotpotQA: A Dataset for Diverse, Explainable Multi-hop
      Question Answering. In Ellen Riloff, David Chiang, Julia Hockenmaier, and Jun’ichi Tsujii,
      editors, Proceedings of the 2018 Conference on Empirical Methods in Natural Language
      Processing, pages 2369–2380, Brussels, Belgium, October-November 2018. Association for
      Computational Linguistics. doi: 10.18653/v1/D18-1259. URL https://aclanthology.org/
      D18-1259/.

[141] Xanh Ho, Anh-Khoa Duong Nguyen, Saku Sugawara, and Akiko Aizawa. Constructing a
      multi-hop QA dataset for comprehensive evaluation of reasoning steps. In Proceedings of
      the 28th International Conference on Computational Linguistics, pages 6609–6625, 2020. doi:
      10.18653/v1/2020.coling-main.580. URL https://aclanthology.org/2020.coling-main.
      580/.

[142] Tomáš Kočiský, Jonathan Schwarz, Phil Blunsom, Chris Dyer, Karl Moritz Hermann,
      Gábor Melis, and Edward Grefenstette. The NarrativeQA reading comprehension chal-
      lenge. Transactions of the Association for Computational Linguistics, 6:317–328, 2018. doi:
      10.1162/tacl_a_00023. URL https://aclanthology.org/Q18-1023/.

[143] Yushi Bai, Xin Lv, Jiajie Zhang, Hongchang Lyu, Jiankai Tang, Zhidian Huang, Zhengxiao
      Du, Xiao Liu, Aohan Zeng, Lei Hou, Yuxiao Dong, Jie Tang, and Juanzi Li. LongBench: A
      bilingual, multitask benchmark for long context understanding. In Proceedings of the 62nd
      Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers),
      pages 3119–3137, 2024. doi: 10.18653/v1/2024.acl-long.172. URL https://aclanthology.
      org/2024.acl-long.172/.

[144] Tianyu Gao, Howard Yen, Jiatong Yu, and Danqi Chen. Enabling large language models to
      generate text with citations. In Proceedings of the 2023 Conference on Empirical Methods in
      Natural Language Processing, pages 6465–6488, 2023. doi: 10.18653/v1/2023.emnlp-main.398.
      URL https://aclanthology.org/2023.emnlp-main.398/.

[145] Nandan Thakur, Nils Reimers, Andreas Rücklé, Abhishek Srivastava, and Iryna Gurevych.
      BEIR: A heterogeneous benchmark for zero-shot evaluation of information retrieval models.
      In International Conference on Learning Representations, 2022. URL https://openreview.
      net/forum?id=wCu6T5xFjeJ.

[146] Shahul Es, Jithin James, Luis Espinosa Anke, and Steven Schockaert. RAGAs: Automated
      Evaluation of Retrieval Augmented Generation. In Nikolaos Aletras and Orphee De Clercq,

                                                35
     editors, Proceedings of the 18th Conference of the European Chapter of the Association for
     Computational Linguistics: System Demonstrations, pages 150–158, St. Julians, Malta, March
     2024. Association for Computational Linguistics. doi: 10.18653/v1/2024.eacl-demo.16. URL
     https://aclanthology.org/2024.eacl-demo.16/.

[147] Harsh Trivedi, Niranjan Balasubramanian, Tushar Khot, and Ashish Sabharwal. MuSiQue:
      Multihop Questions via Single-hop Question Composition. Transactions of the Association
      for Computational Linguistics, 10:539–554, 2022. doi: 10.1162/tacl_a_00475. URL https:
      //aclanthology.org/2022.tacl-1.31/.

[148] Kunlun Zhu, Yifan Luo, Dingling Xu, Yukun Yan, Zhenghao Liu, Shi Yu, Ruobing Wang, Shuo
      Wang, Yishan Li, Nan Zhang, Xu Han, Zhiyuan Liu, and Maosong Sun. RAGEval: Scenario
      Specific RAG Evaluation Dataset Generation Framework. In Wanxiang Che, Joyce Nabende,
      Ekaterina Shutova, and Mohammad Taher Pilehvar, editors, Proceedings of the 63rd Annual
      Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), pages
      8520–8544, Vienna, Austria, July 2025. Association for Computational Linguistics. ISBN
      979-8-89176-251-0. doi: 10.18653/v1/2025.acl-long.418. URL https://aclanthology.org/
      2025.acl-long.418/.

[149] Xiao Yang, Kai Sun, Hao Xin, Yushi Sun, Nikita Bhalla, Xiangsen Chen, Sajal Choudhary,
      Rongze Daniel Gui, Ziran Will Jiang, Ziyu Jiang, Lingkun Kong, Brian Moran, Jiaqi Wang, Yi-
      fan Ethan Xu, An Yan, Chenyu Yang, Eting Yuan, Hanwen Zha, Nan Tang, Lei Chen, Nicolas
      Scheffer, Yue Liu, Nirav Shah, Rakesh Wanga, Anuj Kumar, Wen-tau Yih, and Xin Luna Dong.
      CRAG - Comprehensive RAG Benchmark. In A. Globerson, L. Mackey, D. Belgrave, A. Fan,
      U. Paquet, J. Tomczak, and C. Zhang, editors, Advances in Neural Information Processing
      Systems, volume 37, pages 10470–10490. Curran Associates, Inc., 2024. doi: 10.52202/
      079017-0335. URL https://proceedings.neurips.cc/paper_files/paper/2024/file/
      1435d2d0fca85a84d83ddcb754f58c29-Paper-Datasets_and_Benchmarks_Track.pdf.

[150] Pradeep Dasigi, Kyle Lo, Iz Beltagy, Arman Cohan, Noah A. Smith, and Matt Gardner.
      A dataset of information-seeking questions and answers anchored in research papers. In
      Proceedings of the 2021 Conference of the North American Chapter of the Association for
      Computational Linguistics: Human Language Technologies, pages 4599–4610, 2021. doi: 10.
      18653/v1/2021.naacl-main.365. URL https://aclanthology.org/2021.naacl-main.365/.

[151] Richard Yuanzhe Pang, Alicia Parrish, Nitish Joshi, Nikita Nangia, Jason Phang, Angelica
      Chen, Vishakh Padmakumar, Johnny Ma, Jana Thompson, He He, and Samuel R. Bowman.
      QuALITY: Question answering with long input texts, yes! In Proceedings of the 2022
      Conference of the North American Chapter of the Association for Computational Linguistics:
      Human Language Technologies, pages 5336–5358, 2022. doi: 10.18653/v1/2022.naacl-main.391.
      URL https://aclanthology.org/2022.naacl-main.391/.

[152] Jiawei Chen, Hongyu Lin, Xianpei Han, and Le Sun. Benchmarking large language models in
      retrieval-augmented generation. Proceedings of the AAAI Conference on Artificial Intelligence,
      38(16):17754–17762, 2024. doi: 10.1609/aaai.v38i16.29728. URL https://ojs.aaai.org/
      index.php/AAAI/article/view/29728.

[153] Jon Saad-Falcon, Omar Khattab, Christopher Potts, and Matei Zaharia. ARES: An Au-
      tomated Evaluation Framework for Retrieval-Augmented Generation Systems. In Kevin
      Duh, Helena Gomez, and Steven Bethard, editors, Proceedings of the 2024 Conference of


                                                36
     the North American Chapter of the Association for Computational Linguistics: Human Lan-
     guage Technologies (Volume 1: Long Papers), pages 338–354, Mexico City, Mexico, June
     2024. Association for Computational Linguistics. doi: 10.18653/v1/2024.naacl-long.20. URL
     https://aclanthology.org/2024.naacl-long.20/.

[154] David Rau, Hervé Déjean, Nadezhda Chirkova, Thibault Formal, Shuai Wang, Stéphane
      Clinchant, and Vassilina Nikoulina. BERGEN: A benchmarking library for retrieval-augmented
      generation. In Findings of the Association for Computational Linguistics: EMNLP 2024, pages
      7640–7663, 2024. doi: 10.18653/v1/2024.findings-emnlp.449. URL https://aclanthology.
      org/2024.findings-emnlp.449/.

[155] Jiajie Jin, Yutao Zhu, Guanting Dong, Yuyao Zhang, Xinyu Yang, Chenghao Zhang, Tong
      Zhao, Zhao Yang, Zhicheng Dou, and Ji-Rong Wen. FlashRAG: A modular toolkit for
      efficient retrieval-augmented generation research. In Companion Proceedings of the ACM Web
      Conference 2025, 2025. doi: 10.1145/3701716.3715313. URL https://doi.org/10.1145/
      3701716.3715313.

[156] Alex Mallen, Akari Asai, Victor Zhong, Rajarshi Das, Daniel Khashabi, and Hannaneh
      Hajishirzi. When Not to Trust Language Models: Investigating Effectiveness of Parametric
      and Non-Parametric Memories. In Proceedings of the 61st Annual Meeting of the Association for
      Computational Linguistics, 2023. URL https://aclanthology.org/2023.acl-long.546/.

[157] Jonathan Berant, Andrew Chou, Roy Frostig, and Percy Liang. Semantic Parsing on Freebase
      from Question-Answer Pairs. In Proceedings of the 2013 Conference on Empirical Methods in
      Natural Language Processing, 2013. URL https://aclanthology.org/D13-1160/.

[158] Pranav Rajpurkar, Jian Zhang, Konstantin Lopyrev, and Percy Liang. SQuAD: 100,000+
      Questions for Machine Comprehension of Text. In Proceedings of the 2016 Conference on
      Empirical Methods in Natural Language Processing, 2016. URL https://aclanthology.org/
      D16-1264/.

[159] Ofir Press, Muru Zhang, Sewon Min, Ludwig Schmidt, Noah A. Smith, and Mike Lewis.
      Measuring and Narrowing the Compositionality Gap in Language Models. In Findings of the
      Association for Computational Linguistics: EMNLP 2023, 2023. URL https://aclanthology.
      org/2023.findings-emnlp.378/.

[160] Mor Geva, Daniel Khashabi, Elad Segal, Tushar Khot, Dan Roth, and Jonathan Berant.
      Did Aristotle Use a Laptop? A Question Answering Benchmark with Implicit Reasoning
      Strategies. Transactions of the Association for Computational Linguistics, 2021. URL
      https://doi.org/10.1162/tacl_a_00370.

[161] Tri Nguyen, Mir Rosenberg, Xia Song, Jianfeng Gao, Saurabh Tiwary, Rangan Majumder,
      and Li Deng. MS MARCO: A Human Generated MAchine Reading COmprehension Dataset.
      arXiv preprint arXiv:1611.09268, 2016. URL https://arxiv.org/abs/1611.09268.

[162] Fabio Petroni, Aleksandra Piktus, Angela Fan, Patrick Lewis, Majid Yazdani, Nicola De Cao,
      James Thorne, Yacine Jernite, Vladimir Karpukhin, Jean Maillard, Vassilis Plachouras, Tim
      Rockt"aschel, and Sebastian Riedel. KILT: a benchmark for knowledge intensive language
      tasks. In Proceedings of the 2021 Conference of the North American Chapter of the Association
      for Computational Linguistics: Human Language Technologies, pages 2523–2544, 2021. doi: 10.
      18653/v1/2021.naacl-main.200. URL https://aclanthology.org/2021.naacl-main.200/.

                                                37
[163] James Thorne, Andreas Vlachos, Christos Christodoulopoulos, and Arpit Mittal. FEVER:
      a Large-scale Dataset for Fact Extraction and VERification. In Proceedings of the 2018
      Conference of the North American Chapter of the Association for Computational Linguistics,
      2018. URL https://aclanthology.org/N18-1074/.

[164] Ivan Stelmakh, Yi Luan, Bhuwan Dhingra, and Ming-Wei Chang. ASQA: Factoid Questions
      Meet Long-Form Answers. In Proceedings of the 2022 Conference on Empirical Methods in
      Natural Language Processing, 2022. URL https://aclanthology.org/2022.emnlp-main.
      566/.

[165] Shengyao Zhuang, Yuansheng Ni, Hengxin Fun, Jimmy Lin, and Xueguang Ma. Towards
      retrieving interaction spaces for agentic search, 2026. URL https://arxiv.org/abs/2606.
      06880.

[166] Qijie You, Wenkai Yu, Hao Liang, Zhen Hao Wong, and Wentao Zhang. AgenticRAGTracer:
      A Hop-Aware Benchmark for Diagnosing Multi-Step Retrieval Reasoning in Agentic RAG.
      In Maria Liakata, Viviane P. Moreira, Jiajun Zhang, and David Jurgens, editors, Findings
      of the Association for Computational Linguistics: ACL 2026, pages 1301–1335, San Diego,
      California, United States, July 2026. Association for Computational Linguistics. ISBN 979-8-
      89176-395-1. doi: 10.18653/v1/2026.findings-acl.66. URL https://aclanthology.org/2026.
      findings-acl.66/.

[167] Mingxuan Du, Benfeng Xu, Chiwei Zhu, Licheng Zhang, Xiaorui Wang, and Zhen-
      dong Mao. DeepResearch Bench: A Comprehensive Benchmark for Deep Research
      Agents. In C. Vondrick, B. Hariharan, C. Raffel, L. Pinto, D. Yang, and A. Faust,
      editors, International Conference on Learning Representations, volume 2026, pages
      42414–42448, 2026. URL https://proceedings.iclr.cc/paper_files/paper/2026/file/
      465f22be10e07b301c6ed58f0472f704-Paper-Conference.pdf.

[168] Satyapriya Krishna, Kalpesh Krishna, Anhad Mohananey, Steven Schwarcz, Adam Stambler,
      Shyam Upadhyay, and Manaal Faruqui. Fact, Fetch, and Reason: A Unified Evaluation
      of Retrieval-Augmented Generation. In Luis Chiruzzo, Alan Ritter, and Lu Wang, editors,
      Proceedings of the 2025 Conference of the Nations of the Americas Chapter of the Association
      for Computational Linguistics: Human Language Technologies (Volume 1: Long Papers),
      pages 4745–4759, Albuquerque, New Mexico, April 2025. Association for Computational
      Linguistics. ISBN 979-8-89176-189-6. doi: 10.18653/v1/2025.naacl-long.243. URL https:
      //aclanthology.org/2025.naacl-long.243/.

[169] Mikhail Baklanov, Oren Barkan, and Noam Koenigstein. CounterMem: Counterfactual
      evaluation of non-parametric memory use in retrieval-augmented generation. In Findings of
      the Association for Computational Linguistics: EMNLP 2026, pages 22332–22348, 2026. URL
      https://aclanthology.org/2026.findings-emnlp.1054/.

[170] Zihan Liu, Wei Ping, Rajarshi Roy, Peng Xu, Chankyu Lee, Mohammad Shoeybi,
      and Bryan Catanzaro.    ChatQA: Surpassing GPT-4 on conversational QA and
      RAG. In Advances in Neural Information Processing Systems, 2024. doi: 10.52202/
      079017-0493. URL https://proceedings.neurips.cc/paper_files/paper/2024/hash/
      1c0d54ebd0a6e58c4eca7d591e374b9d-Abstract-Conference.html.

[171] Alireza Salemi and Hamed Zamani. LaMP-QA: A benchmark for personalized long-form
      question answering. In Proceedings of the 2025 Conference on Empirical Methods in Natural

                                               38
     Language Processing, pages 1139–1159. Association for Computational Linguistics, 2025.
     doi: 10.18653/v1/2025.emnlp-main.60. URL https://aclanthology.org/2025.emnlp-main.
     60/.

[172] Yuhan Li, Xinni Zhang, Linhao Luo, Heng Chang, Yuxiang Ren, Irwin King, and Jia Li.
      G-Refer: Graph retrieval-augmented large language model for explainable recommendation.
      In Proceedings of the ACM Web Conference 2025, pages 240–251. Association for Computing
      Machinery, 2025. doi: 10.1145/3696410.3714727. URL https://doi.org/10.1145/3696410.
      3714727.

[173] Guangzhi Xiong, Qiao Jin, Zhiyong Lu, and Aidong Zhang. Benchmarking retrieval-augmented
      generation for medicine. In Findings of the Association for Computational Linguistics: ACL
      2024, pages 6233–6251. Association for Computational Linguistics, 2024. doi: 10.18653/v1/
      2024.findings-acl.372. URL https://aclanthology.org/2024.findings-acl.372/.

[174] Ying Li, Mengyu Wang, Miguel de Carvalho, Sotirios Sabanis, and Tiejun Ma. FinGEAR:
      Financial mapping-guided enhanced answer retrieval. In Findings of the Association for
      Computational Linguistics: EMNLP 2025, pages 7239–7255. Association for Computational
      Linguistics, 2025. doi: 10.18653/v1/2025.findings-emnlp.382. URL https://aclanthology.
      org/2025.findings-emnlp.382/.

[175] Niko Dalla Noce, Davide Bacciu, Sina Farhang Doust, and Lorenzo De Mattei. JustifIT-
      QA: Evidence-grounded legal question answering in Italian. In Proceedings of the 2026
      Conference on Empirical Methods in Natural Language Processing, pages 13661–13685. As-
      sociation for Computational Linguistics, 2026. doi: 10.18653/2026.emnlp-main.593. URL
      https://aclanthology.org/2026.emnlp-main.593/.

[176] Tianjun Zhang, Shishir G. Patil, Naman Jain, Sheng Shen, Matei Zaharia, Ion Stoica,
      and Joseph E. Gonzalez. RAFT: Adapting language model to domain specific RAG. In
      First Conference on Language Modeling, 2024. URL https://openreview.net/forum?id=
      rzQGHXNReU.

[177] Haozhen Zhang, Tao Feng, and Jiaxuan You. Graph of records: Boosting retrieval augmented
      generation for long-context summarization with graphs. In Proceedings of the 63rd Annual
      Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), pages
      23780–23799. Association for Computational Linguistics, 2025. doi: 10.18653/v1/2025.acl-long.
      1159. URL https://aclanthology.org/2025.acl-long.1159/.

[178] Yijia Shao, Yucheng Jiang, Theodore Kanell, Peter Xu, Omar Khattab, and Monica Lam.
      Assisting in writing Wikipedia-like articles from scratch with large language models. In
      Proceedings of the 2024 Conference of the North American Chapter of the Association for
      Computational Linguistics: Human Language Technologies (Volume 1: Long Papers), pages
      6252–6278. Association for Computational Linguistics, 2024. doi: 10.18653/v1/2024.naacl-long.
      347. URL https://aclanthology.org/2024.naacl-long.347/.

[179] Akari Asai, Jacqueline He, Rulin Shao, Weijia Shi, Amanpreet Singh, Joseph Chee Chang, Kyle
      Lo, Luca Soldaini, Sergey Feldman, Mike D’Arcy, David Wadden, Matt Latzke, Jenna Sparks,
      Jena D. Hwang, Varsha Kishore, Minyang Tian, Pan Ji, Shengyan Liu, Hao Tong, Bohao Wu,
      Yanyu Xiong, Luke Zettlemoyer, Graham Neubig, Daniel S. Weld, Doug Downey, Wen-tau



                                                39
     Yih, Pang Wei Koh, and Hannaneh Hajishirzi. Synthesizing scientific literature with retrieval-
     augmented language models. Nature, 650:857–863, 2026. doi: 10.1038/s41586-025-10072-4.
     URL https://www.nature.com/articles/s41586-025-10072-4.

[180] Xiaoxi Li, Jiajie Jin, Guanting Dong, Hongjin Qian, Yongkang Wu, Ji-Rong Wen, Yutao
      Zhu, and Zhicheng Dou. WebThinker: Empowering large reasoning models with deep
      research capability. In Advances in Neural Information Processing Systems, 2025. doi: 10.
      52202/085713-4011. URL https://proceedings.neurips.cc/paper_files/paper/2025/
      hash/ae03bdef276132fae089692445725635-Abstract-Conference.html.

[181] Wenhao Yu, Chenguang Zhu, Zhihan Zhang, Shuohang Wang, Zhuosheng Zhang, Yuwei Fang,
      and Meng Jiang. Retrieval augmentation for commonsense reasoning: A unified approach. In
      Proceedings of the 2022 Conference on Empirical Methods in Natural Language Processing,
      pages 4364–4377. Association for Computational Linguistics, 2022. doi: 10.18653/v1/2022.
      emnlp-main.294. URL https://aclanthology.org/2022.emnlp-main.294/.

[182] Qingyun Wang, Doug Downey, Heng Ji, and Tom Hope. SciMON: Scientific inspiration
      machines optimized for novelty. In Proceedings of the 62nd Annual Meeting of the As-
      sociation for Computational Linguistics (Volume 1: Long Papers), pages 279–299. Asso-
      ciation for Computational Linguistics, 2024. doi: 10.18653/v1/2024.acl-long.18. URL
      https://aclanthology.org/2024.acl-long.18/.

[183] Zhuohan Xie, Rui Xing, Yuxia Wang, Jiahui Geng, Hasan Iqbal, Dhruv Sahnan, Iryna
      Gurevych, and Preslav Nakov. FIRE: Fact-checking with iterative retrieval and verification.
      In Findings of the Association for Computational Linguistics: NAACL 2025, pages 2901–2914.
      Association for Computational Linguistics, 2025. doi: 10.18653/v1/2025.findings-naacl.158.
      URL https://aclanthology.org/2025.findings-naacl.158/.

[184] Luyu Gao, Zhuyun Dai, Panupong Pasupat, Anthony Chen, Arun Tejasvi Chaganty, Yicheng
      Fan, Vincent Zhao, Ni Lao, Hongrae Lee, Da-Cheng Juan, and Kelvin Guu. RARR: Researching
      and revising what language models say, using language models. In Proceedings of the 61st
      Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers),
      pages 16477–16508. Association for Computational Linguistics, 2023. doi: 10.18653/v1/2023.
      acl-long.910. URL https://aclanthology.org/2023.acl-long.910/.

[185] Fengji Zhang, Bei Chen, Yue Zhang, Jacky Keung, Jin Liu, Daoguang Zan, Yi Mao, Jian-
      Guang Lou, and Weizhu Chen. RepoCoder: Repository-level code completion through
      iterative retrieval and generation. In Proceedings of the 2023 Conference on Empirical
      Methods in Natural Language Processing, pages 2471–2484. Association for Computational
      Linguistics, 2023. doi: 10.18653/v1/2023.emnlp-main.151. URL https://aclanthology.
      org/2023.emnlp-main.151/.

[186] Chuanqi Shi, Miao Gao, and Zhiqiang Gao. AIRCoder: Adaptive integration of multi-
      dimensional retrieval for repository-level code completion. In Proceedings of the 64th Annual
      Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), pages
      25458–25470. Association for Computational Linguistics, 2026. doi: 10.18653/v1/2026.acl-long.
      1166. URL https://aclanthology.org/2026.acl-long.1166/.

[187] Zhuowan Li, Cheng Li, Mingyang Zhang, Qiaozhu Mei, and Michael Bendersky. Retrieval
      augmented generation or long-context LLMs? a comprehensive study and hybrid approach.


                                                40
In Proceedings of the 2024 Conference on Empirical Methods in Natural Language Processing:
Industry Track, 2024. URL https://aclanthology.org/2024.emnlp-industry.66/.




                                         41

