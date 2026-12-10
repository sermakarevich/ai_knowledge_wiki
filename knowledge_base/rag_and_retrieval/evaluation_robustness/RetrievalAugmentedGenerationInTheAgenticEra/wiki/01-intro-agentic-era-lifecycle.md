[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Intro: RAG in the Agentic Era and the Lifecycle Axis
**In one sentence:** This review maps RAG from tradition to the agentic present on a single lifecycle axis — offline indexing, pre-retrieval, retrieval, post-retrieval, and orchestration — treating indexing and orchestration as first-class and agentic workflows as their own paradigm.
## Key points
- RAG couples a frozen language-model generator with external, updatable corpora searched by a retriever, grounding generation in retrieved evidence rather than parametric memory alone.
- Frozen knowledge is the motive: once training ends, model knowledge is fixed and can be incomplete, incorrect, or out of date, failing on unseen sources such as client files, product catalogues, or yesterday's news.
- Fine-tuning is often not an option (black-box models expose no weights; with weights the run scales with data and degrades prior abilities), and models invent answers, cannot cite supporting passages, and cannot fully use context.
- The term originates with Lewis et al. [4] with a dense retriever plus sequence-to-sequence generator on knowledge-intensive tasks, since spread to nearly every LM-answers-from-external-text setting.
- Every query passes the same five design decisions: what is stored offline (indexing), how the query is prepared (pre-retrieval), how evidence is matched (retrieval), what evidence reaches the model and in what form (post-retrieval), and in what order steps run (orchestration).
- The cross-cutting question is who decides control flow: in a pipeline the designer fixes it in advance (loops included); in an agent the model chooses at run time whether, what, and how often to retrieve — same stages, none scheduled ahead of time.
- Prior reviews split into two weakly connected groups — pre-agent pipeline maps vs. agentic-RAG-in-isolation treatments — and this review joins both on one lifecycle axis so a 2020 retriever and a 2026 agent are read at the same sequence points.
## Title and abstract
**Covers:** Title block, authors, arXiv:2611.30181v1 [cs.CL] 23 Nov 2026, Abstract

> "Retrieval-augmented generation (RAG) couples frozen language models with external, updatable knowledge, so that generation is grounded in retrieved evidence rather than in parametric memory alone."

- Authors: Chenming Tang, Haolin Li, Yiran Li, Zixian Yang, Lizhu Zhai, Rui Sun, Qizhou Huang, Yunfang Wu (corresponding).
- Affiliations: State Key Laboratory of Multimedia Information Processing, School of Computer Science, Peking University; China United Network Communications Group Co., Ltd.
- Scope claimed: maps RAG in the agentic era on a single lifecycle axis from offline indexing through pre-retrieval, retrieval, post-retrieval, and orchestration over these stages.
- Indexing and orchestration are treated as first-class components; agentic workflows as a paradigm of their own; coverage includes agentic work since prior reviews, plus evaluation, applications, and open questions.
## 1 Introduction
**Covers:** Section 1 (pp. 1–2)

- Language models are capable but world-knowledge adaptation is non-trivial: post-training knowledge is frozen into parameters.
- Fine-tuning limits: needs weights (unavailable for black-box models); even with weights it scales with data and degrades what the model could already do [1].
- Failure modes: invents answers [2], cannot point to the supporting passage for a right answer, cannot make full use of context [3].
- Definition restated: given a query, the retriever retrieves relevant evidence and generation is conditioned on both query and evidence.
- Lifecycle framing: Figure 1 (offline row builds index from corpus; online row reuses it per query through pre-retrieval → retrieval → post-retrieval → generation); orchestration decides whether online stages run once, branch, iterate, recurse, or are agent-driven, including iterate / re-retrieve.
- Agent vs. pipeline distinction is about who decides, not which stage is altered, so agentic RAG is discussed separately (Section 8).
- Roadmap given in chunk: Section 2 situates against prior reviews; Sections 3–7 take the five lifecycle components in turn; Section 8 agentic RAG; Section 9 evaluation; Section 10 applications; Section 11 open questions.
## 2 Related Work (opening)
**Covers:** Section 2 start (p. 2, General RAG reviews)

- Claim: RAG has a large, rapidly growing review literature; this section categorizes the most representative and impactful reviews.
- Earliest review cited: Li et al. [121] consolidates pre-LLM retrieval-augmented text generation (sources, metrics, models, tasks).
- With large-scale LMs, reviews pivot to the RAG–LM interface: Fan et al. [122] on retrieval, generation, and training techniques.
- Paradigm framing: Gao et al. [123] introduce naive RAG, advanced RAG, and modular RAG.
- Architecture focuses: Sharma [124] organizes retriever-centric, generator-centric, hybrid, and robustness-oriented.
- Cheng et al. [125] linearize basic plus advanced techniques; Wu et al. [126] begins at the chunk cut-off (content not in this chunk).
## Figures and taxonomy preview
**Covers:** Figure 1 caption; Figure 2 preview / taxonomy fragment (§3–§6 entries)

- Figure 1 caption (verbatim): "The RAG lifecycle. The offline row builds the index from the corpus; the online row reuses that index for every query, passing it through pre-retrieval, retrieval, and post-retrieval to generation. Orchestration decides whether the online stages run once, branch, iterate, recurse, or are driven by an agent."
- Table 1 (how this review differs from existing ones) is referenced but not present in this chunk.
- Figure 2 preview fragment lists lifecycle sections with cited methods (entries as printed, §§3–6 only in this chunk):
  - Offline Indexing (§3): Chunking (§3.1) — Late Chunking [5], LumberChunker [6], Meta-Chunking [7], MoC [8]; Document augmentation (§3.2) — Doc2query [9], QBR [10]; Trees (§3.3) — MemWalker [11], RAPTOR [12], TreeRAG [13], DiscoRAG [14], DISRetrieval [15], SproutRAG [16]; Graphs (§3.3) — GraphRAG [17], HippoRAG [18], LightRAG [19], AutoGraph-R1 [20], SubgraphRAG [21], MiniRAG [22], SURGE [23], T-Retriever [24], LinearRAG [25], TIGRAG [26]; Hypergraphs (§3.3) — HyperGraphRAG [27], PropRAG [28]; Ontology (§3.3) — OG-RAG [29], MultiCube-RAG [30].
  - Pre-retrieval (§4): Routing (§4.1) — SKR [31], Rowen [32], Adaptive-RAG [33], RAGRouter [34], UAR [35], Flare-Aug [36]; Query augmentation (§4.2) — DSP [37], QE [38], HyDE [39], Query2Doc [40], Query Rewriting [41], GAR-meets-RAG [42], RQ-RAG [43], UniRAG [44].
  - Retrieval (§5): Sparse (§5.1) — BM25 [45]; Dense (§5.2) — DPR [46], ColBERT [47], AAR [48], Multi-head RAG [49]; Hybrid (§5.3) — sparse–dense fusion [50, 51], RRF [52]; Structured (§5.4) — MemWalker [11], RAPTOR [12], TreeRAG [13], DISRetrieval [15], T-Retriever [24], HippoRAG [18], GraphRAG [17], LightRAG [19], SubgraphRAG [21], PropRAG [28], HyperGraphRAG [27], TaSR-RAG [53], PyRAG [54].
  - Post-retrieval (§6, partial in chunk): Reranking (§6.1) — Re2G [55], GenRT [56], RankGPT [57], PRP [58], ChunkRAG [59], RankRAG [60], SparseRAG [61], DynamicRAG [62], EBCAR [63], CoRank [64], SANE [65]; Refinement (§6.2) — FilCo [66], PRCA [67], Token Elimination [68], RECOMP [69], Provence [70], Corrective RAG [71], StructRAG [72], DTCRS [73], LongRefiner [74], SARG [75], RAS [76], SLIDERS [77], RAG-CSM [78].
