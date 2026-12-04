[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# To Align Graph Usage with Answer
**In one sentence:** End-to-end RL binds graph retrieval to answer generation via a trajectory-level format-plus-answer reward whose policy-gradient optimization reinforces grounded trajectories, raises gold-answer likelihood, and lowers conditional entropy, as implemented in the three-phase Algorithm 1 workflow.
## Key points
- Trajectory reward is `R(τ) = r_fmt(τ) + I{r_fmt(τ) = 1} · r_ans(y_T, y_q⋆) − 1` (Eq. 26), so only valid, grounded answers receive positive reward.
- `r_fmt` enforces proper structure (e.g., retrieve before answer) while `r_ans` measures answer quality against the gold answer `y_q⋆`.
- Policy gradient `∇_θ J(θ) ∝ E_{τ∼π_θ}[ Σ_{t=1}^{T} ∇_θ log π_θ(a_t | s_t; G_H) · Â(τ) ]` (Eq. 27) reinforces trajectories that retrieve the right subgraph and generate correct answers.
- Training objective `L_θ = −log Σ_τ π_θ(τ | q, G_H) P(y_q⋆ | τ)` (Eq. 28) lower-bounds the ideal `log P(y_q⋆ | q, G_H)`, approaching `P_θ(· | q, G_H) → P⋆(· | q, G_H)` (Eq. 29) in the limit.
- Graph grounding reduces conditional entropy `H_θ(Y | Q, G_H) < H(Y | Q)` (Eq. 30), and by Fano's inequality lower entropy implies lower error.
- Algorithm 1 has three phases: (1) hypergraph construction `G_H = (V, E_H, φ)` via extractor `π_ext` and encoder `Enc(·)`, (2) multi-turn reasoning over T steps with reflection, intent selection, and dual-path retrieval, (3) GRPO optimization with format and answer rewards and clipped advantage-weighted updates.
- Complexity is `O(T_K) + O(F)` for construction, `O((|V| + |E_H|)d)` per reasoning step for dual-path similarity, and `O(NTd)` for GRPO over N trajectories of max length T.
- Experiments use 6 FlashRAG benchmarks (2Wiki, HotpotQA, Musique, NQ, PopQA, TriviaQA) with 5,120 training and 128 testing instances uniformly sampled per dataset.
---
## Trajectory-level reward
**Covers:** To align graph usage with answer generation, Eq. (26)

> "To align graph usage with answer generation, we define a trajectory-level reward: R(τ) = r_fmt(τ) + I{r_fmt(τ) = 1} · r_ans(y_T, y_q⋆) − 1, (26) where r_fmt ensures proper structure (e.g., retrieve before answer), and r_ans measures answer quality. Only valid, grounded answers receive positive reward."

## Policy gradient linking retrieval to accuracy
**Covers:** Expected-reward maximization, Eq. (27)

> "The expected reward is maximized via policy gradient: ∇_θ J(θ) ∝ E_{τ∼π_θ} [ Σ_{t=1}^{T} ∇_θ log π_θ(a_t | s_t; G_H) · Â(τ) ], (27) where Â(τ) derives from R(τ). Trajectories that retrieve the right subgraph and generate correct answers are reinforced, linking graph retrieval to accuracy."

## Likelihood bound and convergence
**Covers:** Expected log-likelihood increase, Eqs. (28)–(29)

| Item | Form in chunk |
|---|---|
| Objective | `L_θ = −log Σ_τ π_θ(τ \| q, G_H) P(y_q⋆ \| τ)` (28) |
| Bound claim | Lower-bounds the ideal `log P(y_q⋆ \| q, G_H)` |
| Limit | `P_θ(· \| q, G_H) → P⋆(· \| q, G_H)` (29) |

> "As training progresses, the expected log-likelihood of the gold answer increases" (Eq. 28), and "[i]n the limit, we approach" Eq. (29).

## Entropy reduction
**Covers:** Conditional entropy and Fano's inequality, Eq. (30)

> "This also manifests as a reduction in conditional entropy: H_θ(Y \| Q, G_H) < H(Y \| Q), (30) since ungrounded answers are discouraged and graph-consistent ones are promoted. By Fano's inequality, lower entropy implies lower error."

> "Thus, end-to-end RL not only learns to query the graph but also binds retrieved knowledge to answer generation, effectively bridging the gap between structure and language."

## Graph-R1 algorithm details
**Covers:** Appendix C, Algorithm 1 three phases

Three key phases stated in chunk:

1. **Hypergraph Construction:** "An LLM-based extractor π_ext extracts n-ary relational facts from the corpus K to build a semantic hypergraph G_H = (V, E_H, φ), where all elements are encoded via Enc(·)."
2. **Multi-turn Agentic Reasoning:** "Given query q, the agent performs reflection, intent selection, and action generation over T steps under policy π_θ. Queries trigger dual-path hypergraph retrieval; answers terminate reasoning."
3. **End-to-end RL Optimization:** "The policy is optimized using GRPO, guided by format and answer rewards. The objective J_GRPO is computed from sampled trajectories {τ_i} with clipped advantage-weighted updates."

Algorithm 1 header and key update (verbatim):

- `Require: Query q, knowledge corpus K = {d_1, ..., d_N}, policy π_θ, reward function R(τ)`
- `Ensure: Final answer y_q`
- Construction loop: `Extract relational facts: {(h_i, V_{h_i})} ∼ π_ext(d)`; `E_H ← E_H ∪ {h_i}, V ← V ∪ V_{h_i}`; `φ(h_i) ← Enc(h_i), φ(v) ← Enc(v) for v ∈ V_{h_i}`
- Reasoning loop: `Generate reasoning plan: a^{think}_t ∼ π_θ(· \| s_t)`; `Choose intent: α_t ∼ π_θ(· \| a^{think}_t, s_t)`; if `α_t = (answer)` output `a^{ans}_t` and return `y_q = a^{ans}_t`; if `α_t = (query, retrieve)` generate `a^{query}_t`, do entity retrieval `R_V` and hyperedge retrieval `R_H`, then `Rank fusion: a^{ret}_t = Top-k F_V ∪ F_H, Score(f) = r_V^{-1}(f) + r_H^{-1}(f)`.
- GRPO: `Compute reward: R(τ_i) = −1 + R_format(τ_i) + I{R_format = 1} · R_answer(y_T, y_q⋆)`; `Compute advantage: Â(τ_i) = (R(τ_i) − mean({R(τ_j)})) / std({R(τ_j)})`; `Update policy via GRPO: J_GRPO ∼ Σ_{i=1}^{N} Σ_{t=1}^{|τ_i|} min(ρ_θ(a^{(i)}_t)Â(τ_i), clip(ρ_θ(a^{(i)}_t), 1 ± ε)Â(τ_i))` with `ρ_θ(a^{(i)}_t) = π_θ(a^{(i)}_t \| s^{(i)}_{t−1}) / π_{θ_old}(a^{(i)}_t \| s^{(i)}_{t−1})`.

## Complexity analysis
**Covers:** Appendix C complexity paragraph

| Component | Complexity in chunk |
|---|---|
| Hypergraph construction (corpus tokens T_K, facts F) | `O(T_K) + O(F)` |
| Multi-turn reasoning per step (nodes \|V\|, hyperedges \|E_H\|, dim d) | `O((\|V\| + \|E_H\|)d)` per step over T steps |
| GRPO (N trajectories, max length T, dim d) | `O(N T d)` |

> "Each component is computationally tractable and benefits from parallelization and localized retrieval over compact hypergraph subsets."

## Dataset details
**Covers:** Appendix D, six RAG benchmarks from FlashRAG toolkit

| Dataset | Character in chunk |
|---|---|
| 2WikiMultiHopQA (2Wiki) | Multi-hop reasoning across two Wikipedia documents |
| HotpotQA | Challenging multi-hop QA with sentence-level supporting facts and diverse question types |
| Musique | Multi-hop chains of inference, often 3+ reasoning steps |
| Natural Questions (NQ) | Large-scale single-hop QA from real Google search questions with Wikipedia passages |
| PopQA | Open-domain QA on popular culture from Wikipedia |
| TriviaQA | Large-scale trivia-style questions with distantly supervised evidence documents |

Sampling: "we uniformly sample 5,120 instances per dataset for training and 128 instances for testing."

## Baseline details
**Covers:** Appendix E.1–E.2, baselines by backbone

| Backbone | Baselines listed in chunk |
|---|---|
| GPT-4o-mini | NaiveGeneration, StandardRAG, GraphRAG, LightRAG, PathRAG, HippoRAG2, HyperGraphRAG |
| Qwen2.5 (1.5B, 3B, 7B) | NaiveGeneration, StandardRAG, SFT, R1, Search-R1, R1-Searcher |

Notes verbatim from chunk: NaiveGeneration (GPT-4o-mini) is "Zero-shot generation ... without retrieval"; StandardRAG is "Chunk-based RAG"; GraphRAG "constructs entity graphs and performs one-shot retrieval"; LightRAG "builds compact graphs"; PathRAG uses "path-based pruning"; HippoRAG2 is "Hierarchical path planner"; HyperGraphRAG "Constructs n-ary relational hypergraphs to support a single retrieval step". Qwen2.5 SFT is "without multi-turn reasoning or reinforcement optimization"; R1 "generates final answers directly ... without retrieval, optimized only on answer quality"; Search-R1 is "multi-turn chunk-based retrieval ... trained with GRPO"; R1-Searcher is "two-stage GRPO-based ... first using only format-level rewards ..., then adding answer rewards."
**Covers:** Chunk 16, Eqs. (26)–(30) + Appendix C (Algorithm 1 + complexity) + Appendix D (datasets) + Appendix E (baselines), pp. 15–17
