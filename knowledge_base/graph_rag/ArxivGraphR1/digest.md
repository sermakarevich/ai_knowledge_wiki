> [[index|Wiki]] | [[summary|Summary]]

# Graph-R1: Towards Agentic GraphRAG Framework via End-to-end Reinforcement Learning — Digest

## 1. [[wiki/01-graph-r1-towards-agentic-graphrag-framework-via|Graph-R1: Towards Agentic GraphRAG Framework via End-to-End Reinforcement Learning]]

**In one sentence:** Graph-R1 is presented as an agentic GraphRAG framework in which a Graph-R1 agent answers questions by multi-turn think-query interaction that reasons through a Knowledge HyperGraph.

- Retrieval-Augmented Generation (RAG) mitigates hallucination in LLMs by incorporating external knowledge, but relies on chunk-based retrieval that lacks structural semantics.
- GraphRAG methods improve RAG by modeling knowledge as entity-relation graphs.
- Existing GraphRAG methods still face challenges in high construction cost, fixed one-time retrieval, and reliance on long-context reasoning.
- Graph-R1 is framed as an agent that says "Ask me anything — I'll reason through the Knowledge HyperGraph to find the answer!".
- The illustrated interaction is multi-turn: alternate Think and Query steps against the Knowledge HyperGraph before answering.
- The worked example question is "Who is the spouse of the director of film In Memory Of Sergo Ordzhonikidze?".
- The agent's first Think step decomposes this into finding who directed the film and then finding that director's spouse, identifying "In Memory Of Sergo Ordzhonikidze" as a 1937 Soviet documentary film directed by Dziga Vertov.
- The Knowledge HyperGraph is shown with entities (e.g., Dziga Vertov, Yelizaveta Svilova, Boris Kaufman, Cinema Theorist) linked by hyperedges (hyper edge_1, edge_2, edge_3) carrying coherence scores (e.g., 1.0, 1.5, 1.2, 1.8, 0.5).

## 2. [[wiki/02-ing-and-prompt-design-to-address|Problem Framing and Prompt Design Motivating End-to-End RL]]

**In one sentence:** Standard RAG suffers hallucinations and chunk-based limits while GraphRAG adds graph structure but faces high construction cost, semantic loss, and fixed retrieval, motivating Graph-R1 as the first agentic GraphRAG framework via end-to-end RL with hypergraph construction, multi-turn agent-environment interaction, and end-to-end rewards.

- LLMs suffer the hallucination problem in knowledge-intensive applications, generating inaccurate content, which motivates Retrieval-Augmented Generation (RAG) for credibility and factual consistency.
- Standard RAG relies on chunk-based text blocks, which makes it difficult to capture complex knowledge structures among entities.
- GraphRAG represents knowledge as entity-relation graphs with three processes: knowledge graph construction, graph retrieval, and answer generation.
- Graph construction typically uses LLMs to extract entities and relations from text, retrieval queries subgraphs or paths via subgraph retrieval or path pruning, and generation prompts LLMs on retrieved graph knowledge.
- Challenge (i) is high cost and semantic loss in knowledge construction: converting natural language into graph structures with LLMs is costly and loses semantics relative to the original content.
- Graph-R1 proposes lightweight knowledge hypergraph construction, multi-turn agent-environment retrieval, and end-to-end reward optimization of the agent process.
- Experiments on standard RAG datasets show Graph-R1 outperforms traditional GraphRAG and RL-enhanced RAG methods in reasoning accuracy, retrieval efficiency, and generation quality.

## 3. [[wiki/03-with-only-one-time-interaction-in-graph|With Only One-Time Interaction in Graph]]

**In one sentence:** Existing GraphRAG methods are limited by single fixed retrieval, dependence on large LLMs for long-context reasoning, and lack of multi-turn agency, which Graph-R1 addresses with lightweight hypergraph construction, a "think-retrieve-rethink-generate" interaction loop, and an end-to-end RL reward unifying generation quality, retrieval relevance, and structural reliability.

- Most existing GraphRAG methods gather sufficient knowledge in a single fixed retrieval (Chen et al., 2026), which limits performance on complex queries.
- Generation over retrieved graph-structured knowledge often requires strong long-context reasoning, making output quality highly dependent on LLM parameter size and prompt design (Guo et al., 2025b).
- Graph-R1 is presented as the first agentic GraphRAG framework enhanced by end-to-end RL, inspired by DeepSeek-R1 (Guo et al., 2025a).
- Graph-R1 proposes a lightweight knowledge hypergraph construction method to establish a standard agent environment for the query action space.
- Graph-R1 models retrieval as a multi-turn agentic interaction process enabling repeated "think-retrieve-rethink-generate" loops within the knowledge hypergraph environment.
- Graph-R1 designs an end-to-end reward mechanism integrating generation quality, retrieval relevance, and structural reliability of graph paths into a unified optimization objective.
- Experiments on standard RAG datasets (Jin et al., 2025b) show Graph-R1 outperforms traditional GraphRAG methods and RAG combined with RL methods (Jin et al., 2025a; Song et al., 2025) in reasoning accuracy, retrieval efficiency, and generation quality.

## 4. [[wiki/04-3-preliminaries-4-methodology-graph-r1-we|Preliminaries and Methodology: Graph-R1 Setup]]

**In one sentence:** Graph-R1 formalizes GraphRAG as construction → retrieval-pruning → generation and initializes an LLM agent over a knowledge hypergraph with a four-part action space under a fixed prompt template.

- GraphRAG is formalized into three stages: (a) knowledge graph construction, (b) graph retrieval, and (c) answer generation.
- Construction maps a collection K = {d1, d2, ..., dN} to a unified graph via GK ~ Σ_{d∈K} π_ext(fd | d), where each fd = {(ri, Vri)} is relation-entity pairs (Eq. 1).
- Retrieval is a two-step process over GK: retrieve candidate reasoning paths Xq = {x1, ..., xm}, then select a relevant subset Zq ⊆ Xq, maximizing the joint likelihood in Eq. (2) with Tx and Tz retrieved/selected path counts.
- Generation is P(y | q, GK) = Σ_{Zq⊆Xq} P(y | q, Zq) · P(Zq | q, GK), separating generation likelihood from retrieval-pruning distribution (Eq. 3).
- Graph-R1 (Figure 3) comprises agent initialization, multi-turn graph interaction, and outcome-directed end-to-end RL optimization.
- Agent initialization provides an LLM-driven agent with knowledge hypergraph environment GH, action space A, state space S, and answer target yq given q.
- Hypergraph construction extracts m n-ary facts π_ext(d) → {(hi, Vhi)}^m_{i=1} per chunk, with shared encoder embeddings ϕ(v) = Enc(v), ϕ(hi) = Enc(hi), yielding GH = (V, EH, ϕ) where each hi ∈ EH connects Vhi (Eq. 4).
- Each action at ∈ A has four sub-actions: Thinking a^think_t (continue vs terminate), Query Generation a^query_t, Graph Retrieval a^ret_t, and Answering a^ans_t.

## 5. [[wiki/05-the-agent-action-at-has-two|The Agent Action Has Two Compositional Forms]]

**In one sentence:** At each step the Graph-R1 agent first thinks and then either continues (query generation + graph retrieval) or terminates (answering), with the joint action log-likelihood, hierarchical step-wise policy, state definition, and dual-path hypergraph retrieval with reciprocal-rank fusion formalized in Eq. (5)–(9).

- The agent action has two compositional forms: a continue branch (query generation and graph retrieval) versus a terminate branch (answering), selected after a thinking step.
- The joint action log-likelihood `log π(at | st)` is defined piecewise in Eq. (5): continue adds `log GH + log π(αt|...) + log π(athink|st)`, while terminate adds `log π(aans|...) + log π(athink|st)`.
- The agent state at step `t` is the full history `st = (s1, a1, ..., at−1)` with `s1` initialized from input query `q`, and the final answer `yq ∼ aans_T` is produced when termination action `aT` is issued at total steps `T`.
- The step-wise policy is factorized hierarchically in Eq. (6) as `πθ(athink_t, αt, aout_t | st) = πθ(aout_t | αt, athink_t, st) · πθ(αt | athink_t, st) · πθ(athink_t | st)`, with composition indicator `αt ∈ {(query, retrieve), (answer)}`.
- Each reasoning step generates a structured output of (i) thinking reflection `athink_t` summarizing state and knowledge gaps, (ii) composition indicator `αt`, and (iii) content output `aout_t` that is either a retrieval query or a final answer.
- Entity-based hyperedge retrieval (Eq. 7) ranks entities by `sim(ϕ(Vaquery_t), ϕ(v))` to get top-`kV` set `RV`, then collects all hyperedges `FV* = {(eH, VeH) | vi ∈ VeH}` touching any retrieved entity.
- Direct hyperedge retrieval (Eq. 8) ranks hyperedges by `sim(ϕ(aquery_t), ϕ(eH))` to get top-`kH` set `RH`, collecting facts `FH* = {(ei, Vei)}`; the two paths are merged by reciprocal-rank fusion in Eq. (9) as `Score(f) = 1/rV + 1/rH` with top-`k` facts `aret_t` returned.
- Proposition 1 claims graph-structured knowledge boosts agent accuracy via richer representation, with quantitative evidence deferred to Section 5.2 and qualitative proofs to Appendix B.1.

## 6. [[wiki/06-0-6-0-6-0-6-f1-score-f1|Step-wise F1 Scores and Outcome-Directed RL Setup]]

**In one sentence:** Figure 4 plots step-wise F1 (0.0–0.6, steps 0–40) for Qwen2.5 1.5B/3B/7B where Graph-R1 outperforms baselines and GPT-4o-mini variants, while the surrounding text defines the trajectory objective max E[log P(y_q | τ)], states Proposition 2 on multi-turn graph interaction, and introduces the GRPO objective plus format (0.5/step, cap 1.0) and token-level F1 answer rewards.

- Figure 4 reports step-wise F1 score on three panels: (a) Qwen2.5-1.5B-Instruct, (b) Qwen2.5-3B-Instruct, and (c) Qwen2.5-7B-Instruct.
- All three F1 axes run 0.0–0.6 and all step axes run 0–40, with x-axis labeled Step and y-axis labeled F1 Score.
- The figure claim in the chunk is that Graph-R1 outperforms baselines and GPT-4o-mini variants across these step-wise curves.
- The agent aims to learn a trajectory τ ∈ T_q yielding a faithful and grounded answer y_q, where τ = ((s_1,a_1),…,(s_T,a_T)) is a sequence of actions over G_H.
- The trajectory objective is max_θ E_{τ∼π_θ(T_q|q;G_H)} [log P(y_q | τ)] (Eq. 10), guiding π_θ toward answer-consistent reasoning.
- Proposition 2 states that multi-turn interaction with the graph environment improves retrieval efficiency, with quantitative proof deferred to Section 5.5 and qualitative proof to Appendix B.2.
- The policy is optimized end-to-end with a GRPO-based objective J_GRPO(θ) over groups {τ_i}^N_{i=1} sampled from the hypergraph environment, using importance ratio ρ_θ, normalized advantage Â via F_norm, clip(·), and a KL term D_KL(π_θ ∥ π_ref) with weight β.
- The outcome reward R(τ) has a format part R_format(τ) = min(1.0, 0.5 · Σ I(a_think_t, α_t, a_out_t)) requiring a well-formed block per step, and an answer part R_answer(a_ans_T) measuring token-level F1 against ground truth y*_q.

## 7. [[wiki/07-r-1-0-rformat-i-rformat|Reward R(τ) with Format Gate and GRPO Objective (Eq. 11 / Eq. 13)]]

**In one sentence:** The trajectory reward is `R(τ) = −1.0 + Rformat(τ) + I{Rformat(τ) = 1.0}·Ranswer(a_ans)` so answer correctness is only rewarded when the format is structurally valid, and trajectories are optimized with a GRPO-style clipped objective with group-normalized advantage and KL penalty, stated as the mechanism behind Proposition 3.

- Outcome reward is `R(τ) = −1.0 + Rformat(τ) + I{Rformat(τ) = 1.0}·Ranswer(a_ans)` with `a_ans^T ∈ τ`, so the answer term contributes only when `Rformat(τ) = 1.0`.
- The base offset is `−1.0` added to the format reward plus the gated answer reward.
- Optimization uses Eq. (13): mean over `N` trajectories and `|τ_i|` steps of `min(ρ_θ(a_t)Â(τ_i), clip(ρ_θ(a_t), 1±ϵ)Â(τ_i))` minus `β D_KL(π_θ ∥ π_ref)`.
- Importance ratio is `ρ_θ(a_t) = π_θ(a_t^(i) | s_{t−1}; G_H) / π_{θ_old}(a_t^(i) | s_{t−1}; G_H)`.
- Advantage is group-normalized: `Â(τ_i) = (R(τ_i) − mean{R(τ_j)}) / Fnorm{R(τ_j)}` over the `N` sampled trajectories.
- Proposition 3 states: “End-to-end RL bridges the gap between graph-based knowledge and language,” with quantitative evidence in Sec. 5.6 and qualitative proofs in Appendix B.3.
- The same chunk carries Table 2 main-results header and Sec. 5 / 5.1 experimental-setup text (six RAG datasets, baselines, EM/F1/R-S/G-E metrics, GPT-4o-mini construction and bge-large-en-v1.5 retrieval on 4×A100 80GB).

## 8. [[wiki/08-6-graph-r1-towards-agentic-graphrag-framework|6 Graph-R1: Towards Agentic GraphRAG Framework]]

**In one sentence:** This chunk presents Figure 5's ablation study and performance comparisons showing Graph-R1's scores under removal of K.C., M.I., and R.L. and its F1-score trajectories against other knowledge representations, datasets, model sizes, Qwen versions, and RL algorithms.

- The table reports Qwen2.5-3B-Instruct Graph-R1 at 50.00 EM / 57.56 F1 / 55.78 R-S / 76.45 G-E in the first block, 50.78 EM / 56.75 F1 / 54.74 R-S / 77.46 G-E in the second block, and 50.39 EM / 57.16 F1 / 55.26 R-S / 76.96 G-E in the third (Avg.) block.
- Removing K.C. (w/o K.C.) on Qwen2.5-3B-Instruct drops scores to 36.33 / 44.94 / 53.46 / 65.83, 40.63 / 47.27 / 53.23 / 72.69, and 38.48 / 46.11 / 53.35 / 69.26 across the three blocks.
- Removing M.I. (w/o M.I.) on Qwen2.5-3B-Instruct further lowers scores to 21.88 / 34.34 / 54.70 / 66.59, 30.86 / 37.64 / 53.34 / 64.75, and 26.37 / 35.99 / 54.02 / 65.67.
- Removing R.L. (w/o R.L.) on Qwen2.5-3B-Instruct collapses scores to 0.78 / 8.91 / 10.16 / 47.14, 5.47 / 12.56 / 14.44 / 58.60, and 3.13 / 10.74 / 12.30 / 52.87.
- On Qwen2.5-7B-Instruct, Graph-R1 reaches 55.47 / 65.04 / 55.24 / 82.42, 57.03 / 62.69 / 56.27 / 80.03, and 56.25 / 63.87 / 55.76 / 81.23, with w/o K.C., w/o M.I., and w/o R.L. rows all lower (e.g., w/o R.L. falls to 0.00 / 18.25 / 54.63 / 75.81 in the first block).
- Panel (b) compares F1 score over steps 0–40 for R1 (3B), NaiveGeneration (GPT-4o-mini), R1-Searcher (3B), StandardRAG (GPT-4o-mini), Search-R1 (3B), LightRAG (GPT-4o-mini), R1+LightRAG (3B), HyperGraphRAG (GPT-4o-mini), and Graph-R1 (3B) (Ours).
- Panels (c)–(f) plot F1 score over steps for datasets (2WikiMultiHopQA, HotpotQA, Musique for Graph-R1 3B vs GPT-4o-mini), parameters (Graph-R1 1.5B / 3B / 7B vs HyperGraphRAG GPT-4o-mini), Qwen versions (Graph-R1 Qwen2.5-3B-Instruct vs Graph-R1 Qwen3-4B vs HyperGraphRAG GPT-4o-mini), and RL algorithms (GRPO vs REINFORCE++ vs PPO for Graph-R1 3B vs HyperGraphRAG GPT-4o-mini).

## 9. [[wiki/09-5-2-main-results-rq1-knowledge-green|Main Results (RQ1)]]

**In one sentence:** Graph-R1 consistently outperforms all baselines because multi-turn RL unlocks graph representations, with larger base models and stronger (hypergraph) knowledge plus GRPO yielding the highest performance ceiling.

- Graph-R1 consistently outperforms all baselines across different base models (Table 2).
- Prompt-only GraphRAG methods often underperform StandardRAG, showing graph structures alone are not sufficient.
- With multi-turn RL optimization, Graph-R1 achieves 57.28 F1 under Qwen2.5-7B-Instruct, surpassing StandardRAG (32.05), HyperGraphRAG (29.40), and Search-R1 (46.19).
- As base model size increases from 1.5B to 3B to 7B, Graph-R1 F1 rises steadily: 40.09, 51.26, and 57.82.
- The gap over other RL-enhanced baselines such as Search-R1 and R1-Searcher becomes increasingly evident with larger models.
- Knowledge ranking with RL: no external knowledge (green) performs worst, chunk-based knowledge with RL (blue) is better but inferior to binary-relation graph methods (pink), while hypergraph-based knowledge with RL (red) achieves the highest ceiling.
- Graph-R1 outperforms baselines across datasets and parameter sizes (Figures 5c and 5d), but training on RL-saturated Qwen3 (4B) leads to over-reliance on internal reasoning with a slightly lower ceiling (Figure 5e).
- GRPO significantly outperforms REINFORCE++ and PPO with the highest F1, indicating more stable training and stronger multi-turn graph reasoning (Figure 5f).

## 10. [[wiki/10-7-graph-r1-towards-agentic-graphrag-framework|7 Graph-R1: Towards Agentic GraphRAG Framework]]

**In one sentence:** This chunk contains only garbled OCR text of Figure 6 (time/cost table on 2Wiki and generation evaluations) and Figure 7 (step-wise response length, interaction turns, and efficiency comparison on HotpotQA), with no readable prose argument.

- The chunk body is garbled figure/table OCR, not prose, so no full argument can be reconstructed from it alone.
- A legible table header lists Knowledge Construction columns (TP1KT, CP1MT, #Node, #Edge) and Retrieval & Generation columns (TPQ, CP1KQ, F1).
- The legible `Graph-R1 (7B) (ours)` table row reads approximately `5.69 s`, `2.81 $`, `120,499` nodes, `98,073` edges, `7.0 s`, `0 $`, and F1 `65.0`.
- Other legible table rows include NaiveGeneration, StandardRAG, GraphRAG, LightRAG, PathRAG, HippoRAG2, and HyperGraphRAG, but their cell values are fragmented by OCR column mixing.
- Figure 6(b) appears to be a generation-evaluation radar/bar chart mentioning Overall, Factuality, Comprehensiveness, Coherence, Knowledge-ability, Correctness, Relevance, and Diversity.
- Figure 7 is captioned "Step-wise response length & turns of interaction, and efficiency comparison on HotpotQA" with panels (a) Response Length vs Step, (b) Turns of Interaction vs Step, and (c) Efficiency Comparison (F1 Score vs Average Content Length).
- Figure 7 legends mention Graph-R1 (1.5B/3B/7B), R1-Searcher, Search-R1, R1, SFT, NaiveGeneration, StandardRAG, GraphRAG, LightRAG, PathRAG, HippoRAG2, and HyperGraphRAG, but exact curve values are not recoverable from the OCR text.

## 11. [[wiki/11-and-2-81-per-1k-tokens-for|Construction Cost, Retrieval Efficiency, and Generation Quality]]

**In one sentence:** Graph-R1 combines cheaper knowledge construction ($2.81 per 1K tokens, 120K nodes / 98K edges) and zero-cost 7.0s generation with concise multi-turn retrieval (1200–1500 tokens, 2.3–2.5 turns) and RL-driven generation quality (Overall 82.4) that matches GPT-4o-mini-based methods.

- Knowledge construction costs $2.81 per 1K tokens for Graph-R1, lower than GraphRAG ($3.35) and HyperGraphRAG ($4.14).
- Graph-R1 generates over 120K nodes and 98K edges while maintaining a semantically rich structure.
- Generation costs $0 per query with 7.0s response time via end-to-end RL and localized retrieval, versus HyperGraphRAG at 9.6s and $8.76.
- Retrieval efficiency (RQ4, Figure 7) is analyzed along response length, number of interaction turns, and performance versus average retrieval content length.
- Graph-R1 averages around 1200–1500 tokens per response with 2.3–2.5 interaction turns, yielding more stable and accurate retrieval.
- Graph-R1 achieves the highest F1 with a moderate amount of average retrieved content, balancing input length and performance through multi-turn interaction.
- Generation quality (RQ5, Figure 6b, Table 4) scores Correctness 86.9, Relevance 95.2, Logical Coherence 88.5, and Overall 82.4 versus Search-R1 at 70.3.
- HyperGraphRAG performs similarly to StandardRAG, while Graph-R1's Overall 82.4 versus Search-R1's 70.3 shows graph-based reasoning becomes effective when combined with RL.

## 12. [[wiki/12-ho-x-duong-nguyen-a-k-sugawara|References batch 1 — Ho, Nguyen, Sugawara et al.]]

**In one sentence:** This chunk is page 10 of the Graph-R1 reference list, giving full bibliographic details for works on multi-hop QA, RAG, hybrid/graph RAG, RL-based retrieval, and QA benchmarks cited by the paper.

- Ho, X., Duong Nguyen, A.-K., Sugawara, S., and Aizawa, A. contributed "Constructing a multi-hop QA dataset for comprehensive evaluation of reasoning steps," published in Proceedings of the 28th International Conference on Computational Linguistics, pp. 6609–6625, Barcelona, Spain (Online), December 2020.
- Hu, J. et al. (2025) contributed "Reinforce++: Stabilizing critic-free policy optimization with global advantage normalization" (arXiv:2501.03262).
- Jin, B. et al. (2025a) contributed "Search-r1: Training LLMs to reason and leverage search engines with reinforcement learning" in the Second Conference on Language Modeling (OpenReview forum id=Rwhi91ideu), while Jin, J. et al. (2025b) contributed "Flashrag: A modular toolkit for efficient retrieval-augmented generation research" in Companion Proceedings of WWW '25, pp. 737–740.
- Lee, M.-C. et al. (2025) contributed "HybGRAG: Hybrid retrieval-augmented generation on textual and relational knowledge bases" in Proceedings of the 63rd Annual Meeting of the ACL (Volume 1: Long Papers), pp. 879–893, Vienna, Austria, July 2025.
- Lewis, P. et al. (2020) contributed "Retrieval-augmented generation for knowledge-intensive nlp tasks" in Advances in Neural Information Processing Systems, volume 33, pp. 9459–9474.
- Joshi, M. et al. (2017) contributed "TriviaQA: A large scale distantly supervised challenge dataset for reading comprehension" in Proceedings of the 55th Annual Meeting of the ACL (Volume 1: Long Papers), pp. 1601–1611, Vancouver, Canada, July 2017, and Kwiatkowski, T. et al. contributed "Natural questions: A benchmark for question answering research" in Transactions of the ACL, 7:452–466.
- Liu, H. et al. (2025) contributed "HopRAG: Multi-hop reasoning for logic-aware retrieval-augmented generation" in Findings of the ACL 2025, pp. 1897–1913, Vienna, Austria, July 2025, and Liang, L. et al. (2025) contributed "Kag: Boosting llms in professional domains via knowledge augmented generation" in Companion Proceedings of WWW '25, pp. 334–343.

## 13. [[wiki/13-luo-h-e-h-yang-y|References batch 2 — Luo, E, Yang et al.]]

**In one sentence:** This chunk is a bibliography slice listing Graph-R1's cited works by Luo/E/Yang-cluster authors plus SQL-R1, parametric-memory, system-card, RL, and multi-hop QA references with full venue, volume, page, and URL details.

- Luo et al., "Text2nkg: Fine-grained n-ary relation extraction for n-ary relational knowledge graph construction," appears in Advances in Neural Information Processing Systems, volume 37, pp. 27417–27439, Curran Associates, Inc., 2024.
- Luo et al., "Hypergraphrag: Retrieval-augmented generation via hypergraph-structured knowledge representation," appears in Advances in Neural Information Processing Systems, volume 38, pp. 152206–152234, Curran Associates, Inc., 2025a.
- Luo et al., "KBQA-o1: Agentic knowledge base question answering with Monte Carlo tree search," appears in Proceedings of the 42nd International Conference on Machine Learning, volume 267 of Proceedings of Machine Learning Research, pp. 41177–41199, PMLR, 13–19 Jul 2025b, with URL https://proceedings.mlr.press/v267/luo25d.html.
- Luo et al., "Gfm-rag: Graph foundation model for retrieval augmented generation" and "G-reasoner: Foundation models for unified reasoning over graph-structured knowledge" are listed as NeurIPS volume 38 pp. 36371–36405 (2025c) and ICLR 2026 (URL https://openreview.net/forum?id=zJm9nmoahk) respectively.
- Ma et al., "Sql-r1: Training natural language to sql reasoning model by reinforcement learning," appears in Advances in Neural Information Processing Systems, volume 38, pp. 174505–174537, Curran Associates, Inc., 2025.
- Mallen et al., "When not to trust language models: Investigating effectiveness of parametric and non-parametric memories," is listed under Rogers, Boyd-Graber, and Okazaki (eds.), Proceedings of the 61st Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), pp. 9802–9822, Toronto, Canada, July 2023, with doi 10.18653/v1/2023.acl-long.546.
- The chunk lists system/model reports: OpenAI "Gpt-4o system card, 2024a" (https://arxiv.org/abs/2410.21276), OpenAI "Openai o1 system card, 2024b" (https://arxiv.org/abs/2412.16720), Qwen "Qwen2.5 technical report, 2025" (https://arxiv.org/abs/2412.15115), Schulman et al. "Proximal policy optimization algorithms, 2017" (https://arxiv.org/abs/1707.06347), Shao et al. "Deepseekmath, 2024" (https://arxiv.org/abs/2402.03300), and Song et al. "R1-searcher, 2025" (https://arxiv.org/abs/2503.05592).
- The chunk lists Trivedi et al., "MuSiQue: Multihop questions via single-hop question composition," Transactions of the Association for Computational Linguistics, 10:539–554, 2022, doi 10.1162/tacl_a_00475, and Wang and Han, "PropRAG: Guiding retrieval with beam search over proposition paths," Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing, pp. 6212–6227, Suzhou, China, November 2025, ISBN 979-8-89176-332-6, doi 10.18653/v1/2025.emnlp-main.317.

## 14. [[wiki/14-wang-j-fu-j-wang-r|References batch 3 — Wang, Fu, Wang et al., plus Appendix A prompts start]]

**In one sentence:** This chunk lists the Wang-through-Zhuang reference entries (Pike-RAG, CausalRAG, Medical Graph RAG, surveys, GraphRAG-Bench, NodeRAG, Qwen3, GraphSearch, HotpotQA, hallucination survey, E2GraphRAG, LlamaFactory, LinearRAG) and opens Appendix A with the knowledge-hypergraph construction and agentic reasoning prompts.

- Wang, J. et al. (2025a) is cited as Pike-RAG: specialized knowledge and rationale augmented generation, arXiv 2501.11551.
- Wang, N. et al. (2025b) is cited as CausalRAG integrating causal graphs into RAG, published in Findings of ACL 2025, pp. 22680–22693, with doi 10.18653/v1/2025.findings-acl.1165.
- Wu, J. et al. (2025) is cited as Medical Graph RAG for evidence-based medical LLM via graph RAG, in ACL 2025 Volume 1 Long Papers, pp. 28443–28467, doi 10.18653/v1/2025.acl-long.1381.
- Xiao, Y. et al. (2025) GraphRAG-Bench, Xu, T. et al. (2025) NodeRAG with heterogeneous nodes, Zhao, Y. et al. (2025b) E2GraphRAG, and Zhuang, L. et al. (2025) LinearRAG are cited as graph-RAG efficiency/benchmark works with arXiv IDs 2506.02404, 2504.11544, 2505.24226, and 2510.10114.
- Appendix A.1 states Graph-R1 reuses the same n-ary relation-extraction prompt as HyperGraphRAG (Luo et al., 2025a) but streamlines construction by skipping confidence-score calculations and adopting a simpler semantic-retrieval method to reduce cost while maintaining equivalent representation.
- The A.1 extraction prompt instructs splitting text into knowledge segments formatted as ("hyper-relation"{tuple_delimiter}<knowledge_segment>) and entities formatted as ("entity"{tuple_delimiter}<entity_name>{tuple_delimiter}<entity_type>{tuple_delimiter}<entity_description>), delimited by **{record_delimiter}** and closed with {completion_delimiter}.
- The A.2 agentic reasoning prompt requires reasoning inside <think>...</think>, optional repeated queries via <query>...</query>, and the final answer inside <answer>...</answer>, per the quoted user instruction to query the knowledge base as many times as wanted.

## 15. [[wiki/15-output-format-for-answer-think|Output format for answer: <think> ...]]

**In one sentence:** The chunk specifies the final-answer format as `<think>...</think><answer>...</answer>` and illustrates it with a two-hop graph-reasoning trajectory plus the start of the Appendix B theoretical proofs (Propositions 1–3).

- The required output format is a `<think>` reasoning block followed by an `<answer>` block containing only the final answer.
- The worked trajectory answers "Who is the spouse of the director of film In Memory Of Sergo Ordzhonikidze?" in two hops: film → director Dziga Vertov → spouse Yelizaveta Svilova.
- Each reasoning step emits a JSON graph query (e.g. `{"query": "Director of film In Memory Of Sergo Ordzhonikidze"}`), then receives a `<knowledge>` list of facts each scored with `<coherence>`.
- Top coherence scores are 1.5 for "In Memory of Sergo Ordzhonikidze is a 1937 Soviet documentary film directed by Dziga Vertov" in hop 1, and 1.833 for the same fact re-retrieved in hop 2.
- The decisive hop-2 evidence is "`Vertov's younger brothers Boris Kaufman and Mikhail Kaufman were also noted filmmakers, as was his wife, Yelizaveta Svilova`" with coherence 0.45.
- Proposition 1 (Eq. 14–17) claims graph encoding R_G beats chunk encoding R_C via higher information density, faster Lyapunov descent, and Fano's inequality: P_e(R_G) ≤ P_e(R_C).
- Proposition 2 (Eq. 18–24) claims adaptive multi-turn retrieval over T rounds with budget B = Σ B_t achieves per-token gain ρ_t ≥ ρ_static and total gain E_π[I(A⋆; H_T | Q)] ≥ I_static.
- Proposition 3 (Eq. 25, truncated) begins the claim that end-to-end RL bridges graph knowledge and language, with answer distribution P_θ(y | q, G_H) = Σ π_θ(τ | q, G_H) over trajectories whose answer(τ) = y.

## 16. [[wiki/16-to-align-graph-usage-with-answer|To Align Graph Usage with Answer]]

**In one sentence:** End-to-end RL binds graph retrieval to answer generation via a trajectory-level format-plus-answer reward whose policy-gradient optimization reinforces grounded trajectories, raises gold-answer likelihood, and lowers conditional entropy, as implemented in the three-phase Algorithm 1 workflow.

- Trajectory reward is `R(τ) = r_fmt(τ) + I{r_fmt(τ) = 1} · r_ans(y_T, y_q⋆) − 1` (Eq. 26), so only valid, grounded answers receive positive reward.
- `r_fmt` enforces proper structure (e.g., retrieve before answer) while `r_ans` measures answer quality against the gold answer `y_q⋆`.
- Policy gradient `∇_θ J(θ) ∝ E_{τ∼π_θ}[ Σ_{t=1}^{T} ∇_θ log π_θ(a_t | s_t; G_H) · Â(τ) ]` (Eq. 27) reinforces trajectories that retrieve the right subgraph and generate correct answers.
- Training objective `L_θ = −log Σ_τ π_θ(τ | q, G_H) P(y_q⋆ | τ)` (Eq. 28) lower-bounds the ideal `log P(y_q⋆ | q, G_H)`, approaching `P_θ(· | q, G_H) → P⋆(· | q, G_H)` (Eq. 29) in the limit.
- Graph grounding reduces conditional entropy `H_θ(Y | Q, G_H) < H(Y | Q)` (Eq. 30), and by Fano's inequality lower entropy implies lower error.
- Algorithm 1 has three phases: (1) hypergraph construction `G_H = (V, E_H, φ)` via extractor `π_ext` and encoder `Enc(·)`, (2) multi-turn reasoning over T steps with reflection, intent selection, and dual-path retrieval, (3) GRPO optimization with format and answer rewards and clipped advantage-weighted updates.
- Complexity is `O(T_K) + O(F)` for construction, `O((|V| + |E_H|)d)` per reasoning step for dual-path similarity, and `O(NTd)` for GRPO over N trajectories of max length T.
- Experiments use 6 FlashRAG benchmarks (2Wiki, HotpotQA, Musique, NQ, PopQA, TriviaQA) with 5,120 training and 128 testing instances uniformly sampled per dataset.

## 17. [[wiki/17-f-evaluation-details-inspired-by-luo|F. Evaluation Details Inspired by Luo]]

**In one sentence:** Inspired by Luo et al. (2025a) and Jin et al. (2025a), Graph-R1 evaluates performance with four metrics — Exact Match, F1, Retrieval Similarity, and GPT-4o-mini Generation Evaluation over 7 criteria.

- Evaluation follows Luo et al. (2025a) and Jin et al. (2025a) using four metrics: (i) Exact Match (EM), (ii) F1 Score, (iii) Retrieval Similarity (R-S), and (iv) Generation Evaluation (G-E).
- Exact Match (EM) checks whether the predicted answer exactly matches ground truth after normalization, averaged as `EM = 1/N Σ I{norm(y_i) = norm(y_i*)}` (Eq. 31).
- F1 Score measures token-level overlap via harmonic mean of precision and recall: `F1 = 1/N Σ 2·|tokens(y_i) ∩ tokens(y_i*)| / (|tokens(y_i)| + |tokens(y_i*)|)` (Eq. 32).
- Retrieval Similarity (R-S) assesses semantic similarity between retrieved and gold knowledge via cosine of embeddings: `R-S = 1/N Σ cos(Enc(k_retr^(i)), Enc(k_gold^(i)))` (Eq. 33).
- Generation Evaluation (G-E) reflects generation quality as the mean of GPT-4o-mini scores across 7 criteria: `G-E = 1/N Σ 1/7 Σ_{d=1}^{7} s_{i,d}` (Eq. 34).
- The 7 G-E dimensions in Figure 10 are comprehensiveness, knowledgeability, correctness, relevance, diversity, logical coherence, and factuality, each scored 0–10 with a detailed scoring guide.
- The chunk closes by pointing to Section G / Table 3 for hyperparameter configurations (model backbone, input limits, training configuration, retrieval setup), without giving values in this chunk.

## 18. [[wiki/18-method-backbone-batch-size-max-length|Method Backbone Batch Size Max Length]]

**In one sentence:** The chunk lists per-method backbone, batch size, max length, Top-K, algorithm, and epoch settings and opens a case-study comparison (Table 4) on the query "When was the director of film Ingmar'S Inheritance born?".

- NaiveGeneration and StandardRAG use Qwen2.5 / GPT-4o-mini backbones with Max Length "∞" and no batch size listed ("–").
- StandardRAG retrieves "5 Chunks" while GraphRAG, LightRAG, PathRAG, HippoRAG2, and HyperGraphRAG all use GPT-4o-mini with Top-K "60" and Max Length "∞".
- SFT uses Qwen2.5 (1.5B, 3B, 7B) with Batch Size 16, Max Length 4096, Top-K N/A, Algo LoRA, and 3 Epochs.
- R1, Search-R1, R1-Searcher, and Graph-R1 (ours) all use Qwen2.5 (1.5B, 3B, 7B) with Batch Size 128, Max Length 4096, Algo GRPO, and 1 Epoch.
- Search-R1 and R1-Searcher use "5 Chunks / Turn" while Graph-R1 (ours) uses "5 / Turn" as the Top-K setting.
- The case-study query is "When was the director of film Ingmar'S Inheritance born?" with Golden Answers "['18 November 1888']".
- Table 4 compares "NaiveGeneration, StandardRAG, HyperGraphRAG based on GPT-4o-mini, with R1 (7B), Search-R1 (7B), and Graph-R1 (7B)" on generation quality, reporting e.g. F1 0.00 / 3.70 / 0.00 and G-E 55.71 / 55.71 / 60.00 for the three GPT-4o-mini columns shown.

## 19. [[wiki/19-think-nto-answer-this-question-i|Worked Think-Trace QA Example: Director of "Ingmar's Inheritance"]]

**In one sentence:** The chunk shows side-by-side think-query-knowledge-answer traces for identifying the director of "Ingmar's Inheritance" and their birthdate, with Table 4 scores where only Graph-R1 gets both right and reaches G-E 88.57.

- The worked question asks for the director of the film "Ingmar's Inheritance" and then the director's birth year/date.
- One trace answers "December 26, 1970" via Garth Davis, stating "Garth Davis was born on December 26, 1970."
- One trace answers Gustaf Molander, stating "Molander was born on November 18, 1888" and "The director of the film "Ingmar's Inheritance", Gustaf Molander, was born on November 18, 1888."
- One trace answers "1978", stating "Baldvin Zophon íasson is the director of "Ingmar's Inheritance" and he was born in 1978 in Akureyri."
- Retrieved knowledge snippets include "Ernst Ingmar Bergman (14 July 1918 – 30 July 2007) was a Swedish director, writer, and producer" and "Gustaf Molander was born in Helsingfors (now Helsinki) in the Grand Duchy of Finland (in the Russian Empire), where his father was working at the Swedish Theatre."
- Table 4 Evaluation Scores report F1 0.00 / G-E 41.43 for the first column set, F1 0.00 / R-S 40.02 / G-E 64.29 for the second, and F1 37.50 / R-S 45.83 / G-E 88.57 for the third.
- The chunk states Graph-R1 "accurately identifies both the director and birthdate, achieves the highest G-E score (88.57), and demonstrates that RL is more effective with graph-based knowledge interaction."

## 20. [[wiki/20-i-analysis-of-graph-r1-s-generalizability-on|I. Analysis of Graph-R1's Generalizability on O.O.D. Settings]]

**In one sentence:** O.O.D. cross-validation of Search-R1 (3B) and Graph-R1 (3B) across six datasets shows Graph-R1 achieves higher F1 and higher O.O.D.-to-I.I.D. ratios, indicating more stable cross-domain generalization via multi-turn hypergraph retrieval trained with end-to-end RL.

- O.O.D. cross-validation compares Search-R1 (3B) and Graph-R1 (3B) across six datasets: 2Wiki, HotpotQA, MusiQue, NQ, PopQA, and TriviaQA.
- Figure 11 presents (a–b) F1 comparison and (c–d) O.O.D.-to-I.I.D. ratios for the six datasets.
- Figures 11a and 11b show Graph-R1 outperforms Search-R1 on all six datasets in O.O.D. validation.
- Notable O.O.D. F1 gains are reported on NQ and TriviaQA.
- The chunk attributes stability under distribution shifts to Graph-R1's "multi-turn interaction with hypergraph retrieval".
- Figures 11c and 11d show Graph-R1 achieves higher O.O.D.-to-I.I.D. ratios than Search-R1, "often above 85% and exceeding 90% in some cases".
- The chunk attributes this robustness and cross-domain generalizability to "end-to-end RL over knowledge hypergraph".

## 21. [[wiki/21-entity-2-entity-1-document-1-hyper-entity-1-hype|Knowledge HyperGraph Construction and O.O.D. Evaluation Settings]]

**In one sentence:** Graph-R1 builds its knowledge hypergraph via a three-stage pipeline — 1200-token chunking with 50-token overlap, GPT-4o-mini n-ary extraction with coherence scores, and bge-large-en-v1.5 embedding — and evaluates O.O.D. robustness under in-domain, single-O.O.D., and combined-dataset training regimes.

- Documents are segmented with a 1200-token window and 50-token overlap to preserve local semantics and cross-sentence continuity.
- Each chunk is processed by a GPT-4o-mini-based n-ary relation extraction module using the prompt in Appendix A.1, Figure 8.
- Each extracted relational fact is represented as a hyperedge with a coherence score reflecting internal semantic consistency and reliability.
- Nodes represent entities and hyperedges capture n-ary facts, with examples of coherence values 1.8, 1.2, and 0.5 shown in Figure 12.
- Entities and hyperedges are embedded with bge-large-en-v1.5 into an entity vector base and a hyperedge vector base for retrieval and reasoning.
- Versus HyperGraphRAG, Graph-R1 adds optimizations in parallelization, prompt efficiency, storage layout, and vectorization, reducing token consumption and overhead (Table 6a, Section 5.4).
- O.O.D. robustness is tested under three regimes: (i) in-domain I.I.D. per Table 2, (ii) single O.O.D. training on a different dataset per Figure 11, and (iii) combined training on merged six datasets downsampled to 1/6 volume.

## 22. [[wiki/22-2wiki-hotpotqa-musique-nq-popqa-triviaqa|2Wiki, HotpotQA, MusiQue, NQ, PopQA, TriviaQA]]

**In one sentence:** Graph-R1 consistently beats chunk-based Search-R1 across six general QA datasets under I.I.D., single O.O.D., and combined training regimes and across five specialized domains in zero-shot, confirming hypergraph retrieval's cross-domain robustness and transferability.

- Under Qwen2.5-3B-Instruct I.I.D. training, Graph-R1 (3B) averages 42.45 EM / 51.26 F1 versus Search-R1 (3B) at 28.65 EM / 35.69 F1 across the six datasets.
- Under single O.O.D. training (average when trained on one mismatched dataset), Graph-R1 averages 44.10 F1 versus Search-R1 at 25.28 F1.
- Under combined-datasets training, Graph-R1 averages 39.58 EM / 48.19 F1 versus Search-R1 at 28.52 EM / 35.25 F1.
- The regime ranking is stable: I.I.D. best, combined second, single O.O.D. worst — dataset-aligned supervision is most effective but balanced multi-dataset exposure beats a fully mismatched dataset.
- In zero-shot on five HyperGraphRAG specialized domains (Medicine, Agriculture, CS, Legal, Mix), Graph-R1 (3B) averages 27.54 EM / 39.26 F1 versus Search-R1 at 16.10 EM / 24.32 F1.
- On specialized domains Graph-R1 shows large gains in knowledge-intensive fields (e.g., Medicine 24.22 EM / 37.18 F1 vs 12.70 / 21.84; CS 27.54 / 37.45 vs 17.97 / 25.39; Mix 38.48 / 50.60 vs 23.83 / 31.90).
- The chunk attributes the advantage to hypergraph-structured retrieval providing more coherent, relationally grounded evidence than chunk-based retrieval, with relational inductive biases transferring to unseen verticals.

## The argument in five moves

1. Chunk-based RAG hallucinates and misses structure while prompt-only GraphRAG adds graphs but suffers high construction cost, semantic loss, single fixed retrieval, and dependence on large-LLM long-context reasoning.
2. Graph-R1 builds a lightweight knowledge hypergraph (1200-token chunks, GPT-4o-mini n-ary extraction with coherence scores, bge-large-en-v1.5 embeddings) as the standard agent environment for querying.
3. Retrieval becomes a multi-turn think-query-retrieve-rethink loop formalized by hierarchical policy, two-branch continue/terminate actions, and dual-path entity plus hyperedge retrieval fused by reciprocal-rank scoring.
4. A trajectory-level end-to-end reward (format gate plus token-F1 answer term, -1.0 offset) optimized with GRPO binds graph usage to answer generation, reduces conditional entropy, and bridges structure and language.
5. Across FlashRAG benchmarks Graph-R1 outperforms StandardRAG, GraphRAG variants, and RL chunk baselines in accuracy, efficiency, and generation quality, with ablations confirming each component and O.O.D. plus specialized-domain tests showing transferable robustness.
