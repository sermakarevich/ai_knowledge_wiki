[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Retrieval Agents for BrowseComp-Plus and Main Results
**In one sentence:** With matched backbones, replacing a conventional retriever with Direct Corpus Interaction (DCI) substantially raises accuracy while lowering cost across agentic search, knowledge-intensive QA, and IR ranking, because gains come from fine-grained discovery, composition, and use of evidence via compositional bash commands rather than higher gold-document recall.
## Key points
- On all 830 BrowseComp-Plus questions with Claude Sonnet 4.6, replacing Qwen3-Embedding-8B with DCI raises accuracy from 69.0% to 80.0% (+11.0 points) while reducing cost from $1,440 to $1,016 (−29.4%).
- DCI-Agent-CC (80.0%) surpasses the strongest retrieval baseline overall, GPT-5 + Qwen3-Embedding-8B (71.7%), by +8.3 points on BrowseComp-Plus.
- DCI-Agent-Lite (GPT-5.4 nano) achieves 62.9% accuracy at only $93 cost, remaining competitive with o3 + Qwen3-Embedding-8B (66.0%) while reducing cost by $647.
- On knowledge-intensive QA, DCI-Agent-CC attains 83.0% average accuracy, exceeding the strongest baseline ASearcher-Local-14B (52.3%) by 30.7 points; gains are +30 on HotpotQA, +26 on 2Wiki, and +50 on MuSiQue.
- On IR ranking, DCI-Agent-CC achieves 68.5% average NDCG@10, exceeding the strongest retrieval baseline ReasonRank-32B (47.0%) by 21.5 points; DCI-Agent-Lite ranks second at 56.7, still +9.7 above the strongest retrieval baseline.
- DCI-Agent-CC correctly answers 176 BrowseComp-Plus questions the matched retrieval agent misses versus only 76 in reverse; among the 176 wins only 34 have zero gold documents retrieved, with 83 partial-chain failures (0 < recall < 100) and 59 post-retrieval failures (recall = 100).
- DCI-Agent-Lite trades exhaustive recovery for high-resolution local progress: mean coverage 28.0 vs. 56.7 for Qwen3-Embedding-8B, but coverage-any 70.0 vs. 74.0 and localization 48.4 vs. 21.7, yielding +28-point accuracy gain despite lower mean coverage and ~2x tool calls.
---
## Baseline setup
**Covers:** baseline implementation tail + §4.2–§4.3

- "Retrieval Agents. For BrowseComp-Plus, we adopt the official agentic search pipeline with a conventional retriever interface, using BM25 and Qwen3-Embedding-8B, paired with GPT-5 (OpenAI, 2025b), o3 (OpenAI, 2025d), GLM-4.7 (Z.AI, 2025), Claude Sonnet 4.5 (Anthropic, 2025), and Claude Sonnet 4.6 (Anthropic, 2026)."
- "For knowledge-intensive QA, we compare against commonly adopted agentic retrieval baselines, including R1-Searcher (Song et al., 2025), Search-R1 (Jin et al., 2025), ZeroSearch (Sun et al., 2025), Verl-Tool-Search (Jiang et al., 2025), and ASearcher (Gao et al., 2025)."
- "Sparse & Dense Retrieval. For IR-ranking, we compare against both sparse and dense retrievers, including BM25 (Robertson et al., 1994), OpenAI-text-embedding-3-large (OpenAI, 2024), GTE-Qwen2-7B-Instruct (Li et al., 2023), as well as reasoning-oriented rerankers, including Rank-R1 (Zhuang et al., 2025), Rank1 (Weller et al., 2025), and ReasonRank (Liu et al., 2025)."
- "More details on baseline implementations are provided in §A.2."

## Main results — RQ1: Can a mature DCI agent already achieve strong performance?
**Covers:** §4.2

> "RQ1: Can a mature DCI agent already achieve strong performance? The answer is affirmative."

### Agentic Search
- With same Claude Sonnet 4.6 backbone, replacing Qwen3-Embedding-8B with DCI: accuracy 69.0% → 80.0% (+11.0 points); cost $1,440 → $1,016 (−29.4%).
- DCI-Agent-CC outperforms matched retrieval counterpart and surpasses strongest retrieval baseline overall GPT-5 + Qwen3-Embedding-8B (71.7%) by +8.3 points.
- DCI-Agent-Lite (GPT-5.4 nano): 62.9% accuracy at $93 cost, competitive with o3 + Qwen3-Embedding-8B (66.0%) while reducing cost by $647.
- Interpretation given: "These results indicate that DCI can deliver strong deep-research accuracy and high cost efficiency."

### Knowledge-Intensive QA
| Method | Average accuracy | Gap vs strongest baseline |
|---|---|---|
| DCI-Agent-CC | 83.0% | +30.7 points over ASearcher-Local-14B (52.3%) |
| DCI-Agent-Lite | 68.0% | competitive |
| DCI-Agent-CC vs ASearcher-Local-14B | HotpotQA +30, 2Wiki +26, MuSiQue +50 | especially pronounced on multi-hop benchmarks |

- "Across all six datasets, DCI-Agent-CC and DCI-Agent-Lite take the top two positions, indicating that DCI is a strong alternative to conventional retrieval-augmented pipelines for complex, multi-step evidence aggregation and reasoning."

### IR Ranking
| Method | Avg NDCG@10 | Gap vs ReasonRank-32B (47.0%) |
|---|---|---|
| DCI-Agent-CC | 68.5% (best on all six datasets) | +21.5 points |
| DCI-Agent-Lite | 56.7% (second overall) | +9.7 points |

- "These results suggest that the DCI paradigm is effective for ranking."
- "Taken together, these results indicate that DCI is a promising operating regime, pairing strong performance with favorable cost efficiency across diverse retrieval and reasoning tasks."

## Controlled ablations — RQ2: Why does DCI help?
**Covers:** §4.3, RQ2 + Figure 4

> "RQ2: Why does DCI help? We find that DCI's advantage arises less from higher gold-document recall and more from fine-grained discovery, composition, and use of evidence through flexible, compositional bash commands."

- With same Sonnet 4.6 backbone, DCI-Agent-CC correctly answers 176 BrowseComp-Plus questions the matched retrieval agent misses, versus only 76 in reverse.
- Among 176 CC-win cases, only 34 contain no gold documents retrieved by the retrieval agent; remaining 142 already surface at least one gold document: 83 partial-chain failures (0 < recall < 100) and 59 post-retrieval failures (recall = 100).
- Tool distribution (Figure 4 right): DCI-Agent-CC relies primarily on Bash (62.4%) and Grep (33.0%), where "Grep is Claude Code's built-in file-search primitive, roughly analogous to grep-style lexical search."
- Within Bash: chained search (22.3%), local context peeking (18.0%), regex matching (17.0%), file localization (14.0%), while full-document reads account for only 9.1%.
- Interpretation: "these patterns indicate that DCI's gains come from exploiting the expressive, compositional nature of bash interactions to compose lexical constraints, verify exact spans, and selectively expand promising snippets into evidence."

## RQ3: What behavioral tradeoffs distinguish DCI from retrieval?
**Covers:** §4.3, RQ3 + Table 4

> "DCI-Agent-Lite does not win by exhaustively recovering more gold documents."

| Method (GPT-5.4-nano) | Avg. tools ↓ | Cost / q ($) ↓ | coverage any ↑ | coverage mean (recall) ↑ | coverage all ↑ | Avg. localization ↑ | Acc. ↑ | Δ Acc. |
|---|---|---|---|---|---|---|---|---|
| BM25 | 19.07 | 0.0527 | 63.0 | 42.8 | 17.0 | 23.5 | 32.0 | ↓ 13.0 |
| Qwen3-Embedding-8B | 17.55 | 0.0498 | 74.0 | 56.7 | 28.0 | 21.7 | 45.0 | – |
| DCI-Agent-Lite Direct interaction (L4) | 35.35 | 0.1021 | 70.0 | 28.0 | 1.0 | 48.4 | 73.0 | ↑ 28.0 |

Notes from chunk: coverage computed over per–gold-document hit lists using three aggregations: any, mean (recall), and all; Avg. localization averages best segment-level localization score across matched gold documents only; costs reflect agent-side cost only; n = 100 BrowseComp-Plus subset.
- Key pattern: mean coverage much lower for DCI (28.0 vs. 56.7), coverage-any comparable (70.0 vs. 74.0), localization dramatically higher (48.4 vs. 21.7).
- "BrowseComp-Plus questions typically have only 1–4 gold documents. In that regime, once DCI surfaces one useful gold document, it can pivot from broad retrieval to fine-grained inspection and verification."
- "In effect, DCI trades exhaustive gold-chain recovery for high-resolution local progress: it finds a relevant document often enough, then extracts substantially more value from the document it has already reached."
- "This pattern aligns with the observed +28-point accuracy gain despite lower mean coverage and roughly twice as many tool calls."

## RQ4: How does DCI scale with corpus size?
**Covers:** §4.3, RQ4 + Figure 5 + Table 5

> "DCI has a clear operating envelope: it scales well in search depth, but incurs rapidly rising costs in search breadth."

- Corpus expanded from 100K to 200K documents by injecting distractors from FineWeb (Penedo et al., 2024): DCI-Agent-CC requires far more tool calls per question (38.5 → 86.9), latency more than doubles, cost more than doubles, accuracy drops by 13.6 points.
- At 400K documents: accuracy falls to 37.5%, average tool usage rises to 122.4 calls, and 20 examples terminate after hitting maximum tool budget.
- "the high-resolution interface remains powerful once the agent reaches a promising document, but the cost of locating that first useful anchor grows sharply as the candidate space expands."

Tool-profile ablation (BrowseComp-Plus subset, n = 100):

| Method | Avg. tools ↓ | Cost / q ($) ↓ | Acc. ↑ |
|---|---|---|---|
| BM25 | 19 | 0.0527 | 32 |
| Qwen3-Embedding-8B | 18 | 0.0498 | 45 |
| DCI-Agent-Lite read + grep (L4) | 19 | 0.0355 | 61 |
| DCI-Agent-Lite Open bash (L4) | 35 | 0.1021 | 73 |

## RQ5: How does runtime context management affect DCI-Agent-Lite?
**Covers:** §4.3, RQ5 + Table 6

| Level | Avg. tools ↓ | Latency (s) ↓ | Cost / q ($) ↓ | Retained cov. ↑ | Acc. ↑ |
|---|---|---|---|---|---|
| L0 | 28.54 | 2226.22 | 0.0716 | 26.9 | 72 |
| L1 | 29.00 | 1819.78 | 0.0720 | 31.3 (+4.4) | 75 (+3) |
| L2 | 29.95 | 4412.73 | 0.0590 | 27.2 (+0.3) | 69 (−3) |
| L3 | 36.89 | 8711.81 | 0.1109 | 27.0 (+0.1) | 77 (+5) |
| L4 | 35.35 | 4531.11 | 0.1021 | 28.0 (+1.1) | 73 (+1) |

Notes: Retained cov. is fraction of gold evidence documents remaining in final conversation state; parenthesized deltas in Retained cov. and Acc. computed relative to L0 baseline; n = 100 BrowseComp-Plus examples.
- "The pattern is distinctly non-monotonic: more aggressive management does not simply yield better results."
- "L1 is the fastest and retains the most gold evidence in the final state (31.3), yet L3 achieves the best answer accuracy (77) with lower retained coverage (27.0), indicating that preserving more verbatim evidence is not the same as maintaining the right working state for continued search."
- "L2 attains the lowest cost but the worst accuracy (69), and L4 declines again after the L3 peak."
- "there is a sweet spot: policies that selectively forget are beneficial for sustaining multi-step hypothesis revision, whereas compression that is too weak allows drift and compression that is too blunt discards useful intermediate structure."
**Covers:** §4.2 Main Results through §4.3 Controlled Ablations RQ1–RQ5 (baseline tail, Figure 4–5, Tables 4–6)
