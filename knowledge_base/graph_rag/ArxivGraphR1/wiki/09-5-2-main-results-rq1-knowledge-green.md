[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Main Results (RQ1)
**In one sentence:** Graph-R1 consistently outperforms all baselines because multi-turn RL unlocks graph representations, with larger base models and stronger (hypergraph) knowledge plus GRPO yielding the highest performance ceiling.
## Key points
- Graph-R1 consistently outperforms all baselines across different base models (Table 2).
- Prompt-only GraphRAG methods often underperform StandardRAG, showing graph structures alone are not sufficient.
- With multi-turn RL optimization, Graph-R1 achieves 57.28 F1 under Qwen2.5-7B-Instruct, surpassing StandardRAG (32.05), HyperGraphRAG (29.40), and Search-R1 (46.19).
- As base model size increases from 1.5B to 3B to 7B, Graph-R1 F1 rises steadily: 40.09, 51.26, and 57.82.
- The gap over other RL-enhanced baselines such as Search-R1 and R1-Searcher becomes increasingly evident with larger models.
- Knowledge ranking with RL: no external knowledge (green) performs worst, chunk-based knowledge with RL (blue) is better but inferior to binary-relation graph methods (pink), while hypergraph-based knowledge with RL (red) achieves the highest ceiling.
- Graph-R1 outperforms baselines across datasets and parameter sizes (Figures 5c and 5d), but training on RL-saturated Qwen3 (4B) leads to over-reliance on internal reasoning with a slightly lower ceiling (Figure 5e).
- GRPO significantly outperforms REINFORCE++ and PPO with the highest F1, indicating more stable training and stronger multi-turn graph reasoning (Figure 5f).
---
## 5.2. Main Results (RQ1)
**Covers:** Section 5.2

As shown in Table 2, Graph-R1 is compared with baselines across different base models, and Graph-R1 "consistently outperforms all baselines."

### RL Unlocks the Power of Graph Representations
> "Prompt-only GraphRAG methods often underperform StandardRAG, showing that graph structures alone are not sufficient."

Graph-R1, with multi-turn RL optimization, "fully exploits structural signals", achieving:

| Model (Qwen2.5-7B-Instruct) | F1 |
|---|---|
| Graph-R1 | 57.28 |
| StandardRAG | 32.05 |
| HyperGraphRAG | 29.40 |
| Search-R1 | 46.19 |

### Larger Base Model Further Enhances Performance

| Base model size | Graph-R1 F1 |
|---|---|
| 1.5B | 40.09 |
| 3B | 51.26 |
| 7B | 57.82 |

Its gap over other RL-enhanced baselines such as Search-R1 and R1-Searcher becomes increasingly evident, showing "larger models better exploit the synergy between graph structures and RL."

## Comparison with Different Knowledge Representations
**Covers:** Figures 4 and 5b

> "models without external knowledge (green) perform the worst. Chunk-based knowledge with RL (blue) performs better, but is still inferior to graph-based methods using binary relations (pink), while hypergraph-based knowledge with RL (red) achieves the highest ceiling."

> "This demonstrates that, when combined with RL, stronger knowledge representations yield higher performance potential."

## Comparison across Datasets and Base Models
**Covers:** Figures 5c, 5d, 5e

As shown in Figures 5c and 5d, Graph-R1 "consistently outperforms baselines across different datasets and parameter sizes, showcasing strong scalability."

Figure 5e: when Graph-R1 is trained on Qwen3 (4B) (Yang et al., 2025a), "which is already well trained by RL, the model tends to over-rely on its own internal reasoning. Despite a stronger starting point, its overall performance ceiling appears slightly lower."

## Comparison with Different RL Algorithms
**Covers:** Figure 5f

Figure 5f compares different RL strategies:

> "GRPO significantly outperforms REINFORCE++ (Hu et al., 2025) and PPO (Schulman et al., 2017), achieving the highest F1."

> "This confirms that GRPO facilitates more stable training and stronger multi-turn graph reasoning, making it a favorable choice for training agentic GraphRAG models."

## Adjacent context present in chunk (RQ2/RQ3 lead-in)
**Covers:** Sections 5.3–5.4 lead-in

- Ablation study removes three core components — knowledge construction (K.C.), multi-turn interaction (M.I.), and reinforcement learning (R.L.); as shown in Figure 5a, "removing any module leads to performance degradation."
- Construction-cost metrics listed for Table 6a: "time per 1K tokens (TP1KT), cost per 1M tokens (CP1MT), number of nodes & edges, time per query (TPQ), cost per 1K queries (CP1KQ), and final F1 score."
- Construction cost lead: "Graph-R1 requires only 5.69 seconds" (sentence truncated in chunk).
