---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: Graph-R1: Towards Agentic GraphRAG Framework via End-to-end Reinforcement Learning

### Q1. How does Graph-R1 answer "Who is the spouse of the director of film In Memory Of Sergo Ordzhonikidze?" and what does the interaction look like?

> [!tip]- Answer
> Graph-R1 decomposes the question into two hops, first identifying the 1937 Soviet documentary's director as Dziga Vertov and then finding his spouse Yelizaveta Svilova. It alternates Think steps (planning the next sub-query) with Query steps against the Knowledge HyperGraph, whose entities are linked by hyperedges carrying coherence scores such as 1.0, 1.5, and 1.8. This multi-turn think-query loop replaces one-shot retrieval with iterative reasoning over hypergraph structure. See [[wiki/01-graph-r1-towards-agentic-graphrag-framework-via|Graph-R1: Towards Agentic GraphRAG Framework via End-to-End Reinforcement Learning]].

### Q2. What three processes define GraphRAG, and what is challenge (i) that motivates Graph-R1's design?

> [!tip]- Answer
> GraphRAG consists of knowledge graph construction, graph retrieval (subgraph or path pruning), and answer generation prompted on retrieved graph knowledge. Challenge (i) is that LLM-based construction of graph structure from text is costly and loses semantics relative to the original content. Graph-R1 responds with lightweight hypergraph construction, multi-turn agent-environment retrieval, and end-to-end reward optimization of the agent process. See [[wiki/02-ing-and-prompt-design-to-address|Problem Framing and Prompt Design Motivating End-to-End RL]].

### Q3. Why is single fixed retrieval a limitation of existing GraphRAG, and what three-part remedy does Graph-R1 propose?

> [!tip]- Answer
> Most existing methods gather knowledge in a single fixed retrieval, which underperforms on complex queries and forces dependence on large-LLM long-context reasoning and prompt design. Graph-R1 instead proposes lightweight hypergraph construction as a standard agent environment, a multi-turn "think-retrieve-rethink-generate" interaction loop, and an end-to-end reward unifying generation quality, retrieval relevance, and structural reliability. Experiments show this beats traditional GraphRAG and RL-augmented RAG on reasoning accuracy, retrieval efficiency, and generation quality. See [[wiki/03-with-only-one-time-interaction-in-graph|With Only One-Time Interaction in Graph]].

### Q4. How does Graph-R1 formalize GraphRAG in Eq. (1)–(4), and what are the agent's four sub-actions?

> [!tip]- Answer
> Construction maps a corpus to a unified graph via per-document extraction (Eq. 1), retrieval selects candidate paths and a relevant subset maximizing a joint likelihood (Eq. 2), and generation marginalizes answers over pruned path sets (Eq. 3). Graph-R1 instantiates an LLM agent over a knowledge hypergraph GH = (V, EH, phi) built from m n-ary facts per chunk with shared encoder embeddings (Eq. 4). Each action combines Thinking (continue vs. terminate), Query Generation, Graph Retrieval, and Answering under a fixed prompt template. See [[wiki/04-3-preliminaries-4-methodology-graph-r1-we|Preliminaries and Methodology: Graph-R1 Setup]].

### Q5. What are the two compositional forms of the agent action, and how does dual-path retrieval with fusion work in Eq. (5)–(9)?

> [!tip]- Answer
> After a thinking step the agent either continues (query generation plus graph retrieval) or terminates (answering), with the joint log-likelihood and hierarchical step-wise policy formalized in Eq. (5)–(6) and state defined as the full history from the query. Retrieval runs two paths: entity-based ranking collecting hyperedges touching top-kV entities (Eq. 7), and direct hyperedge ranking collecting top-kH facts (Eq. 8). The paths merge by reciprocal-rank fusion Score(f) = 1/rV + 1/rH returning the top-k facts (Eq. 9). See [[wiki/05-the-agent-action-at-has-two|The Agent Action Has Two Compositional Forms]].

### Q6. What does Figure 4 show across Qwen2.5 scales, and what trajectory objective and rewards drive the RL setup?

> [!tip]- Answer
> Figure 4 plots step-wise F1 (0.0–0.6 over steps 0–40) for Qwen2.5-1.5B/3B/7B-Instruct, where Graph-R1 outperforms baselines and GPT-4o-mini variants on every panel. The agent learns trajectories maximizing E[log P(y_q | tau)] (Eq. 10), with Proposition 2 claiming multi-turn graph interaction improves retrieval efficiency. Optimization uses a GRPO objective over sampled trajectory groups with a per-step format reward (0.5/step, capped at 1.0) plus a token-level F1 answer reward. See [[wiki/06-0-6-0-6-0-6-f1-score-f1|Step-wise F1 Scores and Outcome-Directed RL Setup]].

### Q7. How does the trajectory reward gate answer correctness on format, and how is it optimized?

> [!tip]- Answer
> The reward is R(tau) = -1.0 + R_format(tau) + I{R_format(tau) = 1.0} * R_answer(a_ans), so the answer term contributes only when the trajectory is structurally valid. Optimization uses a GRPO-style clipped objective over N trajectories and |tau_i| steps with group-normalized advantage A-hat(tau_i) = (R(tau_i) - mean R) / F_norm and importance ratio rho_theta against the old policy minus a beta-weighted KL penalty. Proposition 3 frames this as the mechanism by which end-to-end RL bridges graph knowledge and language. See [[wiki/07-r-1-0-rformat-i-rformat|Reward R(tau) with Format Gate and GRPO Objective]].

### Q8. What do the Figure 5 ablations show when K.C., M.I., and R.L. are removed, and what do panels (b)–(f) compare?

> [!tip]- Answer
> On Qwen2.5-3B-Instruct, full Graph-R1 averages about 50.39 EM / 57.16 F1 while removing K.C. drops it to 38.48 / 46.11, removing M.I. to 26.37 / 35.99, and removing R.L. collapses it to 3.13 / 10.74, with the same ordering on the 7B model. Panel (b) compares F1 over steps 0–40 across R1, StandardRAG, Search-R1, LightRAG variants, HyperGraphRAG, and Graph-R1, while panels (c)–(f) vary datasets, model sizes, Qwen versions, and RL algorithms (GRPO vs. REINFORCE++ vs. PPO). Each component is therefore load-bearing, with RL removal the most destructive. See [[wiki/08-6-graph-r1-towards-agentic-graphrag-framework|6 Graph-R1: Towards Agentic GraphRAG Framework]].

### Q9. What are Graph-R1's main RQ1 results, and how do scale, knowledge type, and RL algorithm affect the ceiling?

> [!tip]- Answer
> Graph-R1 outperforms all baselines across backbones, reaching 57.28 F1 under Qwen2.5-7B-Instruct versus StandardRAG at 32.05, HyperGraphRAG at 29.40, and Search-R1 at 46.19, while prompt-only graph methods often underperform StandardRAG. F1 rises with scale (40.09 to 51.26 to 57.82 from 1.5B to 7B), hypergraph-with-RL knowledge beats chunk and binary-graph variants, and GRPO beats REINFORCE++ and PPO. Training on RL-saturated Qwen3-4B instead slightly lowers the ceiling through over-reliance on internal reasoning. See [[wiki/09-5-2-main-results-rq1-knowledge-green|Main Results (RQ1)]].

### Q10. What are Graph-R1's construction cost, generation cost/latency, retrieval behavior, and generation quality figures?

> [!tip]- Answer
> Construction costs $2.81 per 1K tokens for over 120K nodes and 98K edges, below GraphRAG ($3.35) and HyperGraphRAG ($4.14), while generation costs $0 per query at 7.0s versus HyperGraphRAG's 9.6s and $8.76. Retrieval averages 1200–1500 tokens per response over 2.3–2.5 interaction turns, achieving the highest F1 at a moderate retrieved-content volume. Generation quality reaches Correctness 86.9, Relevance 95.2, Logical Coherence 88.5, and Overall 82.4 versus Search-R1 at 70.3. See [[wiki/10-7-graph-r1-towards-agentic-graphrag-framework|7 Graph-R1: Towards Agentic GraphRAG Framework]] and [[wiki/11-and-2-81-per-1k-tokens-for|Construction Cost, Retrieval Efficiency, and Generation Quality]].

### Q11. What literature do the first two reference batches cover, and which landmark works anchor them?

> [!tip]- Answer
> The first batch covers multi-hop QA datasets, RAG foundations, hybrid and graph RAG, RL-based retrieval, and QA benchmarks, including Lewis et al. (2020) RAG, TriviaQA, Natural Questions, HopRAG, HybGRAG, Search-R1, and Reinforce++. The second batch centers on the Luo/E/Yang cluster (Text2NKG, HyperGraphRAG, KBQA-o1, GFM-RAG, G-Reasoner) plus SQL-R1, parametric-vs-nonparametric memory, the GPT-4o/o1 and Qwen2.5 system reports, PPO, DeepSeekMath, R1-Searcher, MuSiQue, and PropRAG. Together they document the hypergraph, RL, and evaluation lineage Graph-R1 builds on. See [[wiki/12-ho-x-duong-nguyen-a-k-sugawara|References batch 1]] and [[wiki/13-luo-h-e-h-yang-y|References batch 2]].

### Q12. What does the third reference batch add, and what do the Appendix A prompts specify?

> [!tip]- Answer
> The third batch adds Pike-RAG, CausalRAG, Medical Graph RAG, GraphRAG-Bench, NodeRAG, E2GraphRAG, LinearRAG, and related survey and efficiency works through Zhuang et al. (2025). Appendix A.1 reuses HyperGraphRAG's n-ary extraction prompt but skips confidence-score computation for a simpler semantic-retrieval construction, formatting segments as ("hyper-relation"{tuple_delimiter}...) and entities with name, type, and description delimited by record and completion delimiters. Appendix A.2 requires reasoning in <think>...</think>, optional repeated <query>...</query> calls, and the final answer in <answer>...</answer>. See [[wiki/14-wang-j-fu-j-wang-r|References batch 3, plus Appendix A prompts start]].

### Q13. What is the required <think>/<answer> output format, and what does the Vertov trajectory illustrate about coherence scores?

> [!tip]- Answer
> The final output must be a <think> reasoning block followed by an <answer> block containing only the final answer, with each step emitting a JSON graph query and receiving a <knowledge> fact list with coherence scores. The worked two-hop trace answers film to director Dziga Vertov to spouse Yelizaveta Svilova, with the key hop-1 fact scoring 1.5 (1.833 on re-retrieval) and the decisive spouse evidence scoring 0.45. The chunk then opens Appendix B proofs: Proposition 1 (graph beats chunk encoding via Fano's inequality), Proposition 2 (adaptive multi-turn gain), and Proposition 3 (RL bridging graph and language). See [[wiki/15-output-format-for-answer-think|Output format for answer: think ...]].

### Q14. How does end-to-end RL align graph usage with answers in Eq. (26)–(30), and what is the Algorithm 1 workflow and cost?

> [!tip]- Answer
> The trajectory reward R(tau) = r_fmt + I{r_fmt = 1} * r_ans - 1 pays positively only for valid grounded answers, while the policy gradient reinforces trajectories retrieving the right subgraph and the training objective lower-bounds the ideal gold-answer log-likelihood until P_theta approaches P-star. Graph grounding reduces conditional entropy H_theta(Y | Q, G_H) below H(Y | Q), which by Fano's inequality implies lower error. Algorithm 1 runs hypergraph construction, T-step multi-turn reasoning with dual-path retrieval, and GRPO updates, costing O(T_K) + O(F) to build, O((|V| + |E_H|)d) per step, and O(NTd) for GRPO over N trajectories. See [[wiki/16-to-align-graph-usage-with-answer|To Align Graph Usage with Answer]].

### Q15. What four metrics evaluate Graph-R1, and how are EM, F1, R-S, and G-E computed?

> [!tip]- Answer
> Following Luo et al. (2025a) and Jin et al. (2025a), evaluation uses Exact Match, token F1, Retrieval Similarity, and GPT-4o-mini Generation Evaluation. EM averages normalized exact-match indicators (Eq. 31), F1 averages token-overlap harmonic means of precision and recall (Eq. 32), and R-S averages cosine similarity between retrieved and gold knowledge embeddings (Eq. 33). G-E averages GPT-4o-mini scores over seven 0–10 dimensions: comprehensiveness, knowledgeability, correctness, relevance, diversity, logical coherence, and factuality (Eq. 34). See [[wiki/17-f-evaluation-details-inspired-by-luo|F. Evaluation Details Inspired by Luo]].

### Q16. How do the training configurations differ across methods, and what is the Table 4 case-study query?

> [!tip]- Answer
> NaiveGeneration and StandardRAG use Qwen2.5/GPT-4o-mini with unbounded length and no batch size, StandardRAG retrieving 5 chunks while graph baselines use GPT-4o-mini with Top-K 60. SFT uses Qwen2.5 at batch 16, length 4096, LoRA for 3 epochs, whereas R1, Search-R1, R1-Searcher, and Graph-R1 all use batch 128, length 4096, GRPO for 1 epoch, with chunk baselines at 5 chunks/turn and Graph-R1 at 5/turn. The case-study query is "When was the director of film Ingmar'S Inheritance born?" with golden answer 18 November 1888. See [[wiki/18-method-backbone-batch-size-max-length|Method Backbone Batch Size Max Length]].

### Q17. What do the side-by-side think-traces for "Ingmar's Inheritance" show, and which one scores best?

> [!tip]- Answer
> The traces identify competing directors: one answers Garth Davis born December 26, 1970, another answers Gustaf Molander born November 18, 1888, and a third answers Baldvin Zophoniasson born 1978 in Akureyri. Retrieved snippets include Bergman distractors and Molander's Helsingfors birthplace context. Table 4 gives the Graph-R1 trace F1 37.50, R-S 45.83, and G-E 88.57, the highest of the three, showing RL is more effective with graph-based interaction. See [[wiki/19-think-nto-answer-this-question-i|Worked Think-Trace QA Example: Director of Ingmar's Inheritance]].

### Q18. What does the O.O.D. cross-validation in Figure 11 show for Graph-R1 versus Search-R1?

> [!tip]- Answer
> Across 2Wiki, HotpotQA, MusiQue, NQ, PopQA, and TriviaQA, Graph-R1 (3B) beats Search-R1 (3B) on all six datasets in O.O.D. validation, with notable gains on NQ and TriviaQA. Its O.O.D.-to-I.I.D. ratios run often above 85% and exceed 90% in some cases, higher than Search-R1 throughout. The chunk attributes this stability under distribution shift to multi-turn hypergraph retrieval trained with end-to-end RL. See [[wiki/20-i-analysis-of-graph-r1-s-generalizability-on|I. Analysis of Graph-R1's Generalizability on O.O.D. Settings]].

### Q19. What is Graph-R1's three-stage hypergraph construction pipeline, and under what regimes is O.O.D. robustness tested?

> [!tip]- Answer
> Documents are chunked with a 1200-token window and 50-token overlap, each chunk passes through GPT-4o-mini n-ary extraction with coherence scores (e.g., 1.8, 1.2, 0.5), and entities plus hyperedges are embedded with bge-large-en-v1.5 into vector bases with parallelization and storage optimizations over HyperGraphRAG. Robustness is tested in three regimes: in-domain I.I.D., single O.O.D. training on a mismatched dataset, and combined training on merged six-dataset data downsampled to one-sixth volume. Figure 12 illustrates the resulting node-hyperedge layout. See [[wiki/21-entity-2-entity-1-document-1-hyper-entity-1-hype|Knowledge HyperGraph Construction and O.O.D. Evaluation Settings]].

### Q20. Should a team deploying QA across shifting domains choose Graph-R1 over chunk-based Search-R1?

> [!tip]- Answer
> Yes: Graph-R1 (3B) averages 42.45 EM / 51.26 F1 I.I.D. versus 28.65 / 35.69, 44.10 versus 25.28 F1 under single-O.O.D. training, and 39.58 / 48.19 versus 28.52 / 35.25 under combined training across the six general datasets. It also leads zero-shot on five specialized domains at 27.54 / 39.26 versus 16.10 / 24.32, with large gains in Medicine, CS, and Mix. Because I.I.D. still beats combined which beats single-O.O.D., the team should prefer dataset-aligned or balanced multi-dataset supervision while relying on hypergraph retrieval for transfer. See [[wiki/22-2wiki-hotpotqa-musique-nq-popqa-triviaqa|2Wiki, HotpotQA, MusiQue, NQ, PopQA, TriviaQA]].
