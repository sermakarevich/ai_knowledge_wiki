> [[index|Wiki]] | [[summary|Summary]]

# Do We Still Need GraphRAG? Benchmarking RAG and GraphRAG for Agentic Search Systems — Digest

## 1. [[wiki/01-do-we-still-need-graphrag-benchmarking|Do We Still Need GraphRAG? Benchmarking]]

**In one sentence:** The paper introduces RAGSearch, a unified benchmark that tests whether dynamic multi-round agentic search lets simple dense RAG match costly explicit-graph GraphRAG, finding it substantially narrows the gap (especially with RL) while GraphRAG stays advantageous for complex multi-hop reasoning.

- RAG grounds LLMs with retrieved documents or chunks at inference time, while GraphRAG explicitly organizes retrieved content into hierarchical trees, entity graphs, or hypergraphs for multi-hop reasoning and evidence aggregation.
- Most existing RAG and GraphRAG systems use static or one-shot retrieval, where a fixed set of documents is provided to the LLM in a single pass.
- Recent agentic search systems enable dynamic, multi-round retrieval and sequential decision-making during inference, with strong gains when combined with vanilla RAG by introducing implicit structure through interaction.
- The central question is: "can agentic search compensate for the absence of explicit graph structure, reducing the need for costly GraphRAG pipelines?"
- RAGSearch evaluates dense RAG and representative GraphRAG methods as retrieval infrastructures under agentic search, covering both training-free and training-based agentic inference across multiple question answering benchmarks.
- For fair comparison it standardizes the LLM backbone, retrieval budgets, and inference protocols, reports results on full test sets, and reports offline preprocessing cost, online inference efficiency, and stability beyond answer accuracy.
- Result: "agentic search substantially improves dense RAG and narrows the performance gap to GraphRAG, particularly in RL-based settings."
- Result: "GraphRAG remains advantageous for complex multi-hop reasoning, exhibiting more stable agentic search behavior when its offline cost is amortized."

## 2. [[wiki/02-ccs-concepts-who-got-the-first|CCS Concepts Who Got the First — Front Matter and Background Setup]]

**In one sentence:** This chunk carries the paper's front matter and setup, framing dense RAG as structure-free, GraphRAG as explicit graph structure, and agentic search as implicit structure through interaction, then asking whether agents can substitute for graphs and introducing RAGSearch plus related work to answer it.

- Dense RAG retrieves and ranks text chunks independently by semantic similarity without explicitly modeling relationships among retrieved units.
- GraphRAG injects explicit graph structure as relational inductive bias to guide multi-step retrieval and reasoning, per Figure 1's contrast.
- Agentic search introduces implicit structure through interaction, using sequential control and multi-round retrieval to organize information access during inference.
- The central question is: can agentic search compensate for the lack of explicit graph structure in dense RAG, or does GraphRAG remain necessary under agentic inference?
- Prior evaluations are deemed inconclusive because of inconsistent protocols, partial test sets, uncontrolled retrieval calls and token usage, and treating GraphRAG as monolithic end-to-end systems rather than reusable retrieval infrastructures.
- RAGSearch is introduced as a unified benchmark treating dense RAG and graph-based RAG as alternative retrieval infrastructures evaluated under unified protocols, matched retrieval budgets, and full test-set evaluation.
- Beyond accuracy, the benchmark reports offline preprocessing cost, online inference efficiency, and stability under agentic control, with code, configurations, and leaderboards released.

## 3. [[wiki/03-graphrag-for-complex-multi-hop-reasoning-besides|GraphRAG for Complex Multi-Hop Reasoning]]

**In one sentence:** The chunk formalizes standard reasoning, one-shot RAG/GraphRAG, and train-free vs RL-based agentic search, and introduces RAGSearch as a unified benchmark that treats dense RAG and GraphRAG as interchangeable retrieval backends for iterative inference.

- Standard LLM reasoning is formalized as `y ~ M(q)`, which relies only on parametric knowledge and fails on knowledge-intensive or multi-hop tasks requiring external information.
- RAG is formalized as retriever `R` plus LLM `M` over corpus `K = {d1, ..., dN}` with `Cq = R(q|K)` and `y ~ M(q, Cq)`, but retrieval is done once before decoding and stays fixed.
- GraphRAG is abstracted as `G = (V, E)` where nodes are textual units (documents, entities, summaries) and edges encode relationships, with retrieval of nodes/paths/subgraphs `Zq ⊆ G` and `y ~ M(q, Zq)`, adding structural inductive bias for multi-hop reasoning and evidence aggregation.
- Like dense RAG, GraphRAG retrieval is typically a single preprocessing step; the work instead benchmarks both under agentic search where retrieval is integrated iteratively during decoding with multi-round adaptive access.
- Agentic search is formalized ReAct-style: at each step `t` the agent reasons in `<think>...</think>`, emits `<search>qt</search>`, receives `It = Retrieve(qt, B)` wrapped in `<information>...</information>`, and ends with `<answer>...</answer>`.
- RAGSearch defines two agentic pipelines: training-free search via structured prompting and heuristic control (cf. Search-o1, GraphSearch), and RL-based search where the policy is optimized on domain-specific data (cf. Search-R1, Graph-R1).
- Train-based context in chunk: Search-R1 [14] teaches an LLM with RL to interleave step-by-step reasoning with multi-turn dense retrieval; Graph-R1 [23] extends multi-turn search to GraphRAG settings.

## 4. [[wiki/04-direct-final-answer-after-nrg-stadium|Direct Final Answer After NRG Stadium]]

**In one sentence:** RAGSearch unifies training-free agentic search — reasoning-driven on-demand retrieval (Search-o1) and orchestrated multi-agent workflows (GraphSearch) — over interchangeable dense-RAG or GraphRAG backends, with RL-based training proposed to overcome the fixed prompt-driven control of training-free agents.

- Figure 2 defines RAGSearch as an LLM agent interacting with interchangeable retrieval backends (dense RAG or GraphRAG) through a unified interface, benchmarking both training-free and RL-based agentic search under standardized protocols.
- Contemporary training-free agentic search falls into two paradigms: (i) reasoning-driven on-demand search where the model triggers retrieval adaptively based on uncertainty or information needs (e.g., Search-o1), and (ii) orchestrated multi-agent workflows with modular roles for decomposition, verification, and iterative retrieval (e.g., GraphSearch).
- Reasoning-driven on-demand search augments the basic ReAct-style loop with Reason-in-Documents components, following the loop `Query → Think → Search → Knowledge Refinement → Answer` with iteration.
- Knowledge Refinement compresses each retrieval result into a concise summary capturing the most salient evidence for the current reasoning goal (following Search-o1 [21]) to support long-horizon reasoning without exceeding context limits.
- Orchestrated multi-agent workflows follow `Query → Decomposition → Search → Verification → Answer` with iteration, decomposing the original question via `{q1, q2, ..., qi} = Decomposition(q)` (Eq. 3), where each sub-query resolves a single entity, relation, or contextual dependency.
- Each sub-query qi and its retrieved documents I_qi are processed by a Logic Drafting module to construct a reasoning chain L that resolves the original problem, enabling fine-grained evidence access and reducing reasoning complexity.
- Evidence Verification evaluates whether accumulated evidence in L is sufficient and logically consistent via factual grounding, coherence, and potential contradictions, expanding sub-queries and re-retrieving when evidence is missing or inconsistent.
- The chunk's Remark states Search-o1 and GraphSearch are different instantiations of the same training-free agentic framework differing primarily in retrieval environment (unstructured text chunks vs. structured graph-based evidence) with unchanged agentic control, while RL-based training is motivated because training-free control is entirely prompt-driven, fixed at inference time, and cannot adapt retrieval strategies to task distributions.

## 5. [[wiki/05-control-policy-from-domain-specific-data-enablin|Control Policy from Domain-Specific Data, Enabling Adaptive Retrieval]]

**In one sentence:** RAGSearch keeps retrieval backends and interaction protocol fixed and learns only the agent policy via GRPO on trajectory-level correctness + format rewards, enabling a controlled comparison of training-free versus RL-learned control over identical dense RAG and GraphRAG infrastructures.

- Agentic search is formulated as RL where LLM-parameterized policy πθ interacts with retrieval environment B (dense RAG or GraphRAG) to produce trajectory τ = (s1, a1, ..., sT, aT) ending in answer y with trajectory reward r(q, y, τ), maximizing E over q∼D and τ∼πθ(·|q,B).
- Optimization uses Group Relative Policy Optimization (GRPO): sample K trajectories per query, normalize rewards within the group to compute relative advantage Â(τi), then upweight positive-advantage trajectories under clipping and KL regularization toward πref with strength β.
- Rewards are trajectory-level and identical across backends — (i) outcome-based correctness (e.g., exact match or task-specific accuracy) plus (ii) format-based adherence — so learned differences reflect policy × retrieval-infrastructure interaction, not reward design.
- Backends and protocol stay unchanged under RL; only the policy is optimized with domain-specific supervision, allowing systematic comparison of training-free vs learned control and how policy learning interacts with explicit graph structure.
- RAGSearch instantiates six interchangeable backends behind a unified interface: one unstructured dense RAG baseline (semantic similarity over text chunks) plus five GraphRAG variants (Tree-based GraphRAG and RAPTOR, Entity-graph HippoRAG2, HyperGraph HypergraphRAG, Tri-Graph LinearRAG).
- All GraphRAG backends require offline graph construction but are accessed via the same agentic protocol without backend-specific agent changes, enabling direct dense-vs-graph comparison under both training-free and RL-based inference.
- Experiments target five research questions (RQ1–RQ5) on six QA datasets — General QA: NQ, PopQA, TriviaQA; Multi-hop QA: HotpotQA, Musique, 2WikiMultiHopQA — with Table 1 reporting Contain Exact Match (EM) across single-shot, training-free, and RL-based systems.

## 6. [[wiki/06-four-representative-agentic-search-systems-two|Four Representative Agentic Search Systems: Benchmark Design and Overall Comparison]]

**In one sentence:** The paper benchmarks two training-free agents (Search-o1, GraphSearch) and two RL-based agents (Search-R1, Graph-R1) over vanilla dense RAG and five GraphRAG backends, finding GraphRAG wins decisively only on multi-hop QA in single-shot (+27.23) while structured agentic search partially narrows the gap without fully replacing explicit graphs.

- The benchmark compares four agentic systems: training-free Search-o1 and GraphSearch, plus RL-based Search-R1 and Graph-R1, each implemented with all six retrieval backends, alongside static one-shot retrieval baselines.
- Dense RAG uses vanilla RAG over the 2018 Wikipedia dump, while GraphRAG covers five methods: GraphRAG, RAPTOR, HippoRAG2, HyperGraphRAG, and LinearRAG.
- Training-free agents use Qwen2.5-7B-Instruct and Qwen2.5-32B-Instruct; RL-based agents use Qwen2.5-3B-Instruct and Qwen2.5-7B-Instruct trained with GRPO, jointly pre-trained on 5000 sampled HotpotQA+NQ train nodes and tested on full test/dev sets on 2x NVIDIA A100 80GB.
- Knowledge construction for graph-based retrieval uses GPT-4o-mini; evaluation uses F-1 and Contain Exact Match (Contain EM).
- Under single-shot inference, vanilla dense RAG is competitive on general QA (GraphRAG average gain only +0.47) but GraphRAG gains +27.23 on average across HotpotQA, 2Wiki, and Musique multi-hop QA.
- Under training-free agents, Search-o1 gives mixed results for dense RAG with drops on several benchmarks, while GraphSearch substantially improves dense RAG over single-shot on general and multi-hop QA except Musique via query decomposition and iterative retrieval.
- Quantitatively, the averaged Dense–GraphRAG gap on multi-hop QA drops from +27.23 (single-shot) to +26.59 under structured agentic search, reduced by 32.3% relative to the second-best GraphRAG variant.
- RL-based Search-R1/Graph-R1 improve over training-free baselines on general and multi-hop QA, but training-free GraphSearch systems generally still outperform both RL variants via query decomposition and structured retrieval.

## 7. [[wiki/07-reasoning-partially-mitigating-the-absence-of|Reasoning Partially Mitigating the Absence of Explicit Graph Structure]]

**In one sentence:** Agentic reasoning through iterative retrieval partially compensates for missing explicit graph structure in dense RAG, yet GraphRAG still delivers the strongest and most stable performance on complex multi-hop reasoning while dense RAG remains competitive for general QA.

- For general QA, agentic search and GraphRAG gains are comparatively modest, with average improvements of +2.43 vs. +26.25 for multi-hop QA.
- Given GraphRAG's offline construction and latency overhead (Table 8), dense RAG paired with well-designed agentic workflows remains a practical and competitive alternative for general QA.
- In training-free workflows (Search-o1 and GraphSearch), GraphRAG backends achieve best or second-best on multi-hop QA, with entity-centric HippoRAG2 yielding the largest gains over dense RAG.
- In training-free workflows on general QA, dense RAG remains highly competitive and in some cases outperforms LinearRAG and RAPTOR on TriviaQA.
- In RL-based agentic systems, graph-based retrievers yield larger gains on multi-hop QA, with HippoRAG2 strongest on HotpotQA, PopQA, and 2Wiki, while dense RAG achieves the best results on NQ.
- GraphRAG is more robust and stable than dense RAG in agentic search, achieving higher document hit rates and lower Contain-EM variance at comparable search depths (Table 3).
- GRPO consistently outperforms other RL algorithms across both dense RAG and GraphRAG backends, enabling agents to better exploit structured evidence and multi-step reasoning.
- Larger LLM backbones reduce the GraphRAG–Dense gap: scaling RL systems from 3B to 7B reduces the average gap from 14.70 to 9.75, and scaling training-free systems from 7B to 32B reduces it from 7.80 to 7.19.

## 8. [[wiki/08-references-linguistics-volume-1-long-papers|References Linguistics (Volume 1: Long Papers)]]

**In one sentence:** This chunk is the paper's references [1]–[39] block (pages 879–893 header) listing GraphRAG, RAG, and agentic-search sources cited by the benchmark.

- The block contains references numbered [1] through [39], spanning GraphRAG methods, RAG baselines, agentic search, and QA datasets.
- GraphRAG-specific entries include PathRAG [1], Youtu-GraphRAG [2], GraphRAG query-focused summarization [3], Hyper-RAG [4], LightRAG [5], HippoRAG [6], G-Retriever [10], HybGRAG [19], GraphSearch [22]/GraphSearch workflow [34], Graph-R1 [23], HyperGraphRAG [24], and GraphRAG-R1 [37].
- Agentic-search and reasoning entries include Search-o1 [21], Search-R1 [14], KBQA-o1 [25], ARise [36 in text: ref 36 is ReAct; ARise is 39], RAPTOR [29], ReAct [36], RAFT [38], and KBLaM [32].
- Retrieval/RAG-method entries include Retrieval-Augmented Generation [20], Dense Passage Retrieval [17], Chain-of-Verification [9], Open-RAG [12], Adaptive-RAG [13], FlashRAG toolkit [15], and MaFeRw query rewriting [33].
- Multi-hop QA dataset entries include 2WikiMultiHopQA-style construction [11], MuSiQue [31], HotpotQA [35], TriviaQA [16], and Natural Questions [18].
- Model/system entries include OpenAI o1 System Card [27], Qwen2.5 Technical Report [28], and DeepSeek-Math [30].
- Parametric vs non-parametric memory discussion is cited via Mallen et al. [26], and continual learning via From RAG to Memory [7], plus the GraphRAG survey [8].

## 9. [[wiki/09-40-luyao-zhuang-shengyuan-chen-yilin|Reference [40] and Appendices A–C: Datasets, Implementation, and Metrics]]

**In one sentence:** Starting from reference [40] LinearRAG, the chunk documents the benchmark setup — six RAG datasets with full train/dev/test counts, two agentic system categories with five GraphRAG backends and exact RL/retrieval settings, and the start of the Contain-EM and F1 metric definitions.

- Reference [40] is Luyao Zhuang et al. 2025, LinearRAG (arXiv:2510.10114), a relation-free hierarchical Tri-Graph with two-stage local-activation plus global-aggregation retrieval for multi-hop QA.
- Evaluation uses six FlashRAG benchmarks: NQ, PopQA, TriviaQA for general/single-hop QA and HotpotQA, Musique, 2WikiMultiHopQA for multi-hop QA, with Table 6 counts (e.g., NQ 79,168/8,757/3,610; HotpotQA 90,447/7,405/–).
- RL-based agentic systems sample 5,000 training items from HotpotQA and NQ Train sets; RAGSearch testing uses full original Dev or Test sets (Test for NQ/PopQA/TriviaQA, Dev for HotpotQA/Musique/2Wiki).
- Training-free workflows evaluated are Search-o1 (Reason-in-Documents refinement) and GraphSearch (multi-turn modular retrieval with dual-channel text-chunk plus structural-graph querying).
- Trained search agents are Search-R1 (multi-turn query generation with retrieved-token masking and outcome reward) and Graph-R1 (lightweight knowledge hypergraphs with multi-turn agent–environment retrieval), both pre-trained with GRPO for 3 epochs, batch size 32, max search turn 5.
- Five GraphRAG retrieval backends are HypergraphRAG, HippoRAG2, LinearRAG, RAPTOR, and GraphRAG (Microsoft), all run with top-k = top-5 and corpus organized by official settings using each question's context as the document.
- Prompting detail: all instructions are user prompts not system prompts; Qwen2.5-32B/7B-Instruct get the added Chain-of-Thought prompt "You should think step by step to solve it."; model "web search" calls are intercepted and redirected to a retrieval server formatted to mimic web results.

## 10. [[wiki/10-d-f-1-score-for-agentic-search|D F-1 Score for Agentic Search]]

**In one sentence:** Table 7 F-1 results show both agentic systems narrow the GraphRAG versus dense RAG performance gap in multi-hop QA while dense RAG remains a competitive retrieval backend in general QA.

- The chunk reports the F-1 score of different agentic systems in Section D, with Table 7 as the evidence.
- Verbatim claim: "As Table 7 indicates, both agentic systems can narrow the performance gap between GraphRAG and dense RAG in multi-hop QA settings."
- Verbatim claim: "For general QA settings, dense-RAG is still a competitive retrieve backend."
- Single-shot Qwen-2.5-7B-Dense scores 39.3 (NQ), 61.12 (TriviaQA), 20.12 (HotpotQA), 29.08 (Musique), while Qwen-2.5-7B-GraphRAG scores 27.92 (↓ 11.38), 49.25 (↓ 11.87), 33.72 (↑ 13.60), 41.13 (↑ 12.05).
- Search-o1-7B-Dense scores 36.53, 59.73, 39.08, 17.46, while Search-o1-7B-GraphRAG scores 36.62 (↑ 0.09), 58.18 (↓ 1.55), 41.57 (↑ 2.49), 37.01 (↑ 19.55).
- GraphSearch-7B-Dense scores 8.70, 13.12, 6.02, 2.36, while GraphSearch-7B-GraphRAG scores 4.61 (↓ 4.09), 14.18 (↑ 1.06), 5.48 (↓ 0.54), 4.21 (↑ 1.85).
- RL-based Search-R1-7B scores 47.26, 59.21, 37.13, 16.02, while Graph-R1-7B scores 44.21 (↓ 3.05), 62.10 (↑ 2.89), 43.25 (↑ 5.12), 35.12 (↑ 19.10).
- The same chunk fragment also carries the headers and tables for Section E Efficiency of GraphRAGs (Table 8 construction/inference cost), Section F Case Study (Table 9 Laleli Mosque vs Esma Sultan Mansion, golden answer "No"), and Section G Templates (G.1–G.4 Search-o1 / Reason-in-Documents / Open-Domain QA / Additional Notes, plus Search-R1 and Graph-R1 instructions).

## 11. [[wiki/11-figure-5-instruction-for-search-o1-conference|Figure 5: Instruction for Search-o1 Conference]]

**In one sentence:** This chunk is an appendix collection of verbatim agent prompts — Reason-in-Documents, Open-Domain QA, GraphSearch decomposition (plain and KG-triple), evidence verification, deep answer generation, query expansion, and Search-R1 — all parameterized by placeholders like `{query}`, `{search_query}`, `{prev_reasoning}`, `{document}`, `{context_data}`, `{model_response}`, and `{evidence_verification}`.

- The Reason-in-Documents prompt (Figure 6) takes `Previous Reasoning Steps ({prev_reasoning})`, `Current Search Query ({search_query})`, and `Searched Web Pages ({document})` and requires integrating extracted facts into prior reasoning for the original question.
- Its output contract is strict: if helpful information exists output `Final Information` followed by `[Helpful information]`; otherwise output `Final Information` followed by `No helpful information found.`.
- The Open-Domain QA prompt (Figure 7) takes only `{question}` and requires the final answer in the format `\boxed{YOUR_ANSWER}`.
- The GraphSearch Query Decomposition prompt (Figure 8) requires breaking a main query into numbered atomic sub-queries in JSON, using `#1`, `#2` references with logical ordering where one answer feeds the next.
- The KG variant (Figure 9) requires the same decomposition as subject-predicate-object triples in the form `("entity1", "relationship", "entity2")`, using `Entity#1`, `Entity#2` placeholders, with JSON values as lists of triples.
- The Evidence Verification prompt (Figure 10) takes `{query}`, `{context_data}`, and `{model_response}` and requires a `Yes` verdict only for a strictly grounded, complete, confident logical loop, otherwise `No`.
- The Query Expansion prompt (Figure 12) takes `{query}`, `{context_data}`, `{model_response}`, and `{evidence_verification}`, and requires output as a Python-style List of strings of new, non-duplicative, complementary sub-queries when evidence is insufficient.
- The Search-R1 prompt (Figure 13) takes `{question}` and mandates reasoning inside `<think>` and `</think>` on every new observation, searching via `<search> query </search>` (results returned between `<information>` and `</information>`), and answering inside `<answer>` and `</answer>`, e.g. `<answer> Beijing </answer>`.

## 12. [[wiki/12-graph-r1-instruction-answer-the-given-question|Graph-R1 Instruction — Answer the given question]]

**In one sentence:** Figure 14 gives the Graph-R1 system instruction: reason first inside `<think>`, query the knowledge base with `<query>` as many times as needed, then output the final answer inside `<answer>`.

- The instruction headline is "Answer the given question" using the provided knowledge base.
- The agent may query knowledge as many times as it wants rather than being limited to a single retrieval.
- Reasoning must come first and must be enclosed inside `<think>...</think>` before any query.
- A knowledge query is issued by placing a query statement between `<query>...</query>` after the `<think>` block.
- When the final answer is ready, it must be output inside `<answer>...</answer>`.
- The query-turn format is a `<think>` block followed by a `<query>` block.
- The answer-turn format is a `<think>` block followed by an `<answer>` block.
- The question slot is templated as `Question: {question}` at the end of the instruction.

## The argument in five moves

1. Static one-shot retrieval leaves dense RAG structure-free and GraphRAG explicitly structured, motivating the question whether dynamic multi-round agentic search can supply implicit structure instead of costly offline graphs.
2. RAGSearch formalizes both families as interchangeable retrieval backends behind one ReAct-style interface and defines training-free control (Search-o1 on-demand reasoning, GraphSearch decomposition-verification) versus RL-learned control (GRPO on correctness plus format rewards).
3. Controlled benchmarking on six general and multi-hop QA sets shows single-shot GraphRAG wins decisively only on multi-hop (+27.23) while dense RAG matches it on general QA, and structured agentic workflows partially narrow but do not close the multi-hop gap.
4. RL with GRPO improves both backends and best exploits entity-centric graphs like HippoRAG2, yet well-designed training-free GraphSearch still often beats RL agents, and larger backbones further shrink the dense-graph gap.
5. GraphRAG remains more robust and stable at similar search depths but carries offline construction and latency overhead, so dense RAG with good agents suffices for general QA while explicit graphs stay justified for complex multi-hop reasoning.
6. The synthesis is redistribution not replacement: agentic search shifts some structure from offline construction to online interaction, requiring task- and cost-aware backend choice for next-generation retrieval-augmented systems.
