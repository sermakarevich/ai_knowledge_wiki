---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: Do We Still Need GraphRAG? Benchmarking RAG and GraphRAG for Agentic Search Systems

### Q1. What central question does RAGSearch benchmark, and what are its two headline findings?

> [!tip]- Answer
> RAGSearch asks whether dynamic multi-round agentic search can compensate for the absence of explicit graph structure and reduce the need for costly GraphRAG pipelines. It standardizes backbones, retrieval budgets, and protocols over full test sets plus cost, efficiency, and stability. It finds agentic search substantially improves dense RAG and narrows the gap to GraphRAG especially with RL, while GraphRAG stays advantageous for complex multi-hop reasoning with more stable behavior. See [[wiki/01-do-we-still-need-graphrag-benchmarking|Do We Still Need GraphRAG? Benchmarking]].

### Q2. How does Figure 1 contrast explicit versus implicit structure, and why were prior evaluations deemed inconclusive?

> [!tip]- Answer
> Dense RAG retrieves chunks independently by semantic similarity without modeling relations, GraphRAG injects explicit graph structure as relational inductive bias, and agentic search adds implicit structure through sequential multi-round interaction. Prior work was deemed inconclusive for using inconsistent protocols, partial test sets, and uncontrolled retrieval calls and token usage. It also evaluated GraphRAG as monolithic end-to-end systems rather than reusable retrieval infrastructures. See [[wiki/02-ccs-concepts-who-got-the-first|CCS Concepts Who Got the First — Front Matter and Background Setup]].

### Q3. How are standard reasoning, RAG, GraphRAG, and agentic search formalized?

> [!tip]- Answer
> Standard reasoning is y ~ M(q) on parametric knowledge only, RAG is Cq = R(q|K) with y ~ M(q, Cq) retrieved once before decoding, and GraphRAG is G = (V, E) with y ~ M(q, Zq) over nodes, paths, or subgraphs Zq ⊆ G for structural inductive bias. RAGSearch instead integrates retrieval iteratively during decoding under one ReAct-style loop. Each step reasons in <think>, emits <search>qt</search>, receives It = Retrieve(qt, B) in <information>, and ends with <answer>. See [[wiki/03-graphrag-for-complex-multi-hop-reasoning-besides|GraphRAG for Complex Multi-Hop Reasoning]].

### Q4. What are the two training-free agentic paradigms and their loops?

> [!tip]- Answer
> Reasoning-driven on-demand search, exemplified by Search-o1, triggers retrieval adaptively and follows Query → Think → Search → Knowledge Refinement → Answer with iteration, compressing each result into a concise evidence summary. Orchestrated multi-agent workflows, exemplified by GraphSearch, follow Query → Decomposition → Search → Verification → Answer, splitting q into {q1, ..., qi} = Decomposition(q), drafting chain L, and verifying grounding before re-retrieving. Search-o1 and GraphSearch are framed as the same training-free framework differing only in unstructured versus graph-structured retrieval environment. See [[wiki/04-direct-final-answer-after-nrg-stadium|Direct Final Answer After NRG Stadium]].

### Q5. How does RAGSearch learn the agent policy with GRPO, and what backends and datasets does it use?

> [!tip]- Answer
> The policy πθ interacts with backend B to yield trajectory τ = (s1, a1, ..., sT, aT) maximizing E[r(q, y, τ)], sampling K trajectories per query and updating by group-normalized advantage with clipping and KL regularization toward πref. Rewards are trajectory-level and identical across backends: outcome correctness plus format adherence, so differences reflect policy × infrastructure interaction. Six interchangeable backends are tested (dense RAG plus GraphRAG, RAPTOR, HippoRAG2, HypergraphRAG, LinearRAG) on NQ, PopQA, TriviaQA, HotpotQA, Musique, and 2Wiki for RQ1–RQ5. See [[wiki/05-control-policy-from-domain-specific-data-enablin|Control Policy from Domain-Specific Data, Enabling Adaptive Retrieval]].

### Q6. What do the four-system comparison and single-shot versus agentic results show?

> [!tip]- Answer
> The benchmark compares training-free Search-o1 and GraphSearch with RL-based Search-R1 and Graph-R1 over all six backends plus one-shot baselines on Wikipedia, using Qwen2.5-7B/32B training-free and Qwen2.5-3B/7B with GRPO on 5000 HotpotQA+NQ samples. Single-shot GraphRAG gains only +0.47 on general QA but +27.23 averaged over HotpotQA, 2Wiki, and Musique multi-hop QA. Search-o1 gives mixed dense-RAG results while GraphSearch improves dense RAG via decomposition, cutting the multi-hop gap to +26.59, yet RL agents still generally trail strong training-free GraphSearch. See [[wiki/06-four-representative-agentic-search-systems-two|Four Representative Agentic Search Systems: Benchmark Design and Overall Comparison]].

### Q7. What do RQ2–RQ5 find about backends, robustness, RL algorithms, and backbone scale?

> [!tip]- Answer
> In training-free and RL settings GraphRAG backends take best or second-best on multi-hop QA with entity-centric HippoRAG2 strongest, while dense RAG matches or beats some graph variants on general QA such as NQ and TriviaQA. GraphRAG is more robust with higher document hit rates and lower Contain-EM variance at comparable search depths, and GRPO beats other RL algorithms on both backend families. Larger backbones shrink the dense–graph gap from 14.70 to 9.75 going 3B→7B under RL and from 7.80 to 7.19 going 7B→32B training-free. See [[wiki/07-reasoning-partially-mitigating-the-absence-of|Reasoning Partially Mitigating the Absence of Explicit Graph Structure]].

### Q8. What do references [1]–[39] cover?

> [!tip]- Answer
> The block lists refs [1]–[39] spanning GraphRAG, RAG, agentic search, and QA datasets. GraphRAG entries include PathRAG, Youtu-GraphRAG, Edge et al. GraphRAG, Hyper-RAG, LightRAG, HippoRAG, G-Retriever, HybGRAG, GraphSearch, Graph-R1, HyperGraphRAG, and GraphRAG-R1. Agentic, retrieval, dataset, and model entries include Search-o1, Search-R1, ReAct, DPR, FlashRAG, HotpotQA, MuSiQue, TriviaQA, NQ, Qwen2.5, and DeepSeek-Math. See [[wiki/08-references-linguistics-volume-1-long-papers|References Linguistics (Volume 1: Long Papers)]].

### Q9. What datasets, training sample, and retrieval settings ground the benchmark?

> [!tip]- Answer
> Reference [40] is Zhuang et al. 2025 LinearRAG, a relation-free hierarchical Tri-Graph with local activation plus global aggregation. Evaluation uses six FlashRAG sets with Table 6 counts such as NQ 79,168/8,757/3,610 and HotpotQA 90,447/7,405/–, training RL on 5000 HotpotQA+NQ items and testing full Test for NQ/PopQA/TriviaQA and Dev for HotpotQA/Musique/2Wiki. All five GraphRAG backends use top-k top-5 over per-question contexts, GRPO runs 3 epochs with batch 32 and max 5 search turns, and web-search calls are redirected to a retrieval server mimicking web results. See [[wiki/09-40-luyao-zhuang-shengyuan-chen-yilin|Reference [40] and Appendices A–C: Datasets, Implementation, and Metrics]].

### Q10. What do the F-1, efficiency, and case-study appendices report?

> [!tip]- Answer
> Table 7 F-1 shows both agentic systems narrow the GraphRAG–dense gap on multi-hop QA while dense RAG stays competitive on general QA, with e.g. Search-o1-7B-GraphRAG +19.55 over dense on Musique and Graph-R1-7B +19.10. Table 8 costs per 1M tokens range from LinearRAG at 0.68h and $0 to GraphRAG at 1.72h and $13.19, with context lengths from 814 to 22160 tokens. The Table 9 case study asks whether Laleli Mosque and Esma Sultan Mansion share a neighborhood, golden answer No, contrasting traces that place them in Laleli/Fatih versus Ortakoy. See [[wiki/10-d-f-1-score-for-agentic-search|D F-1 Score for Agentic Search]].

### Q11. What do the Figure 6–13 prompts require?

> [!tip]- Answer
> Reason-in-Documents fuses {prev_reasoning}, {search_query}, and {document} into Final Information or No helpful information found, while Open-Domain QA requires \boxed{YOUR_ANSWER} for {question}. GraphSearch decomposition emits numbered JSON sub-queries with #1/#2 chaining or KG triples with Entity#1/Entity#2 placeholders, followed by Yes/No evidence verification and Python-list query expansion for gaps. Search-R1 mandates <think> reasoning on every observation, <search> queries answered in <information>, and the final answer in <answer>. See [[wiki/11-figure-5-instruction-for-search-o1-conference|Figure 5: Instruction for Search-o1 Conference]].

### Q12. What control format does the Graph-R1 instruction enforce?

> [!tip]- Answer
> The agent must first reason inside <think>...</think> before any knowledge query, then issue queries as <query>...</query> as many times as needed. A query turn is a <think> block followed by a <query> block. The answer turn is a <think> block followed by <answer>...</answer>, with the slot Question: {question}. See [[wiki/12-graph-r1-instruction-answer-the-given-question|Graph-R1 Instruction — Answer the given question]].

### Q13. Should a team use dense RAG with agentic search or pay for GraphRAG?

> [!tip]- Answer
> Choose by task and cost: use dense RAG with a structured agent such as GraphSearch for general QA where gaps are small and offline graph cost is hard to amortize. Pay for GraphRAG, preferably entity-centric HippoRAG2, for complex multi-hop workloads where it adds roughly +26 points, higher hit rates, and lower variance. Scale the backbone and use GRPO-learned control when the budget allows, since both shrink the dense–graph gap without eliminating it. See [[wiki/07-reasoning-partially-mitigating-the-absence-of|Reasoning Partially Mitigating the Absence of Explicit Graph Structure]].
