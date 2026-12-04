> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Datasets, Baselines, and Metrics: NQ and Evaluation Benchmarks
**In one sentence:** The chunk defines the single-hop and multi-hop QA benchmarks, IR ranking benchmarks, retrieval corpora statistics, compared proprietary/agent/retrieval baselines, and accuracy plus resolution metrics used for evaluation.
## Key points
- NQ (Kwiatkowski et al., 2019) is a large-scale open-domain QA benchmark from real Google search queries with Wikipedia passages, testing single-hop factual retrieval.
- Multi-hop QA spans Bamboogle (exactly 2 inferential steps, ≥2 documents required), HotpotQA (bridge and comparison over 2 documents), 2WikiMultiHopQA (Wikidata + Wikipedia with annotated reasoning chains), and MuSiQue (composed single-hop chains minimizing shortcuts).
- IR ranking covers 4 BRIGHT datasets — Biology (103 queries), Earth Science (116), Economics (103), Robotics (101) — plus 2 sampled BEIR datasets: ArguAna (1,406 queries, sample 50) and SciFact (300 queries, sample 50).
- Retrieval corpora range from 5,183 docs (BEIR-SciFact, avg 214 words) to 21,015,324 docs (Wikipedia-18 for 6 QA benchmarks, avg 100 words), with BrowseComp-Plus at 100,195 docs averaging 5,179 words.
- Baselines combine proprietary backbones (OpenAI o3/GPT-5.2/GPT-5.4 nano, Claude Sonnet 4.6/4.5/Haiku 4.5, GLM-4.7, Kimi K2), 5 open-weight retrieval agents (7B–32B), and sparse/dense retrievers plus 3 reasoning rerankers.
- Accuracy uses GPT-4.1 as LLM judge against short reference answers for QA, and NDCG@10 for IR ranking benchmarks.
- Resolution metrics reconstruct R(ot) from DCI tool outputs: grep/rg matched lines as snippets, read spans on sufficient overlap, and full-document length fallback (ℓt,i = |d∗|) for path-only surfacing yielding low seg-scores.
---
## Single-hop QA benchmarks
**Covers:** chunk lines 3–8; NQ and TriviaQA descriptions

- "NQ (Kwiatkowski et al., 2019) is a large-scale open-domain QA benchmark derived from real Google search queries, paired with Wikipedia passages as evidence. It primarily tests single-hop factual retrieval."
- "TriviaQA (Joshi et al., 2017) contains trivia questions authored by enthusiasts, with evidence gathered from Wikipedia and the web, evaluating single-hop retrieval under diverse, naturally occurring questions."

## Multi-hop QA benchmarks
**Covers:** chunk lines 9–23; Bamboogle through MuSiQue plus exclusion rule

- "Bamboogle (Press et al., 2023) is a manually constructed multi-hop dataset designed to resist shortcut answers by requiring exactly two inferential steps. Each question is unanswerable without combining evidence from at least two documents."
- "HotpotQA (Yang et al., 2018) is a widely used multi-hop benchmark built from Wikipedia, featuring bridge and comparison questions that require reasoning across two supporting documents."
- "2WikiMultiHopQA (Ho et al., 2020) is a multi-hop QA dataset that combines structured Wikidata knowledge with unstructured Wikipedia text and provides annotated reasoning chains to support interpretable sequential inference across interconnected facts."
- "MuSiQue (Trivedi et al., 2022) is a challenging multi-hop reasoning benchmark constructed by composing single-hop questions into multi-step chains, where each reasoning step depends on information derived from the preceding one. It is designed to minimize reasoning shortcuts and requires genuine sequential inference."
- Exclusion: "We exclude ambiguous questions and time-sensitive cases whose correct answers may have changed since the corpus was collected."

## IR ranking benchmarks
**Covers:** chunk lines 24–33; BRIGHT and BEIR

- "BRIGHT (Su et al., 2025) is a reasoning-intensive retrieval benchmark where queries require nontrivial domain inference beyond surface keyword overlap. We evaluate four BRIGHT datasets spanning distinct scientific domains: Biology (103 queries), Earth Science (116 queries), Economics (103 queries), and Robotics (101 queries)."
- "BEIR (Thakur et al., 2021) is a heterogeneous IR benchmark covering diverse domains and tasks. We evaluate two BEIR datasets: ArguAna (Wachsmuth et al., 2018), a counter-argument retrieval task (1,406 queries; we sample 50), and SciFact (Wadden et al., 2020), a scientific fact-checking task that retrieves abstracts supporting or refuting a claim (300 queries; we sample 50)."

## Retrieval corpora (Table 7)
**Covers:** chunk lines 35–50; Table 7 corpus statistics

| Corpus | Used by | # Docs | Avg. len. (words) |
| --- | --- | --- | --- |
| BrowseComp-Plus | BrowseComp-Plus | 100,195 | 5,179 |
| BRIGHT-Biology | BRIGHT-Biology | 57,359 | 48 |
| BRIGHT-Earth Science | BRIGHT-Earth Science | 121,249 | 28 |
| BRIGHT-Economics | BRIGHT-Economics | 50,220 | 52 |
| BRIGHT-Robotics | BRIGHT-Robotics | 61,961 | 25 |
| Wikipedia-18 | NQ, TriviaQA, Bamboogle, HotpotQA, 2WikiMHQA, MuSiQue | 21,015,324 | 100 |
| BEIR-ArguAna | BEIR-ArguAna | 8,674 | 167 |
| BEIR-SciFact | BEIR-SciFact | 5,183 | 214 |

- "Avg. len. is the mean document length measured in whitespace-split words."

## Compared baselines
**Covers:** chunk lines 51–112; A.2 Proprietary Models, Retrieval Agents, Sparse & Dense Retrieval

Proprietary backbones:
- "OpenAI Series (OpenAI): o3 (OpenAI, 2025d), GPT-5.2 (OpenAI, 2025c), and GPT-5.4 nano (OpenAI, 2026). In our experiments, o3 delivers the strongest retrieval-augmented performance on BrowseComp-Plus among all baseline agents. GPT-5.2 serves as a standard retrieval agent backbone. GPT-5.4 nano is a lightweight model used as the backbone for DCI-Agent-Lite across all comprehensive evaluations and controlled ablations."
- "Claude 4 Series (Anthropic): Claude Sonnet 4.6 (Anthropic, 2026), Claude Sonnet 4.5 (Anthropic, 2025), and Claude Haiku 4.5. Each model is evaluated as a retrieval agent backbone on BrowseComp-Plus, with Claude Sonnet 4.6 further serving as the primary backbone for DCI-Agent-CC across all evaluations."
- "GLM Series (Z.AI): GLM-4.7 (Z.AI, 2025), a frontier model evaluated as a retrieval-agent backbone on BrowseComp-Plus."
- "Kimi Series (Moonshot AI): Kimi K2, a frontier model evaluated as a retrieval-agent backbone on BrowseComp-Plus."

Retrieval agents:
- "R1-Searcher-7B (Song et al., 2025): an open-weight agent that enables LLMs to invoke external search systems via a two-stage outcome-supervised RL framework, without process rewards or distillation."
- "Search-R1-32B (Jin et al., 2025): an open-weight agent that interleaves reasoning and retrieval through RL."
- "ZeroSearch-7B (Sun et al., 2025): an open-weight agent trained to use search without live engines during training, using SFT to simulate retrieval and a curriculum that degrades document quality to strengthen reasoning."
- "Verl-Tool-Search-7B-DAPO (Jiang et al., 2025): an open-weight agent built on a unified framework for tool-use RL, supporting multi-turn stateful interactions via asynchronous rollouts and standardized tool APIs; trained with DAPO (Yu et al., 2025)."
- "ASearcher-Local-14B (Gao et al., 2025): an open-weight deep research agent trained with fully asynchronous RL that decouples trajectory collection from model training, enabling up to 128 interaction turns."

Sparse and dense retrieval / rerankers:
- "BM25 (Robertson et al., 1994): a classical sparse method based on lexical matching and term frequency weighting. It is used as the standard sparse-retrieval baseline in IR ranking and as one of the two retrievers for retrieval agents on BrowseComp-Plus."
- "OpenAI text-embedding-3-large (OpenAI, 2024): a proprietary dense embedding model evaluated via nearest-neighbor search over a prebuilt index. It serves as a strong dense-retrieval baseline on BRIGHT and BEIR."
- "GTE-Qwen2-7B-Instruct (Li et al., 2023): an open-weight dense embedding model from the GTE family built on Qwen2, evaluated via nearest-neighbor search on IR ranking benchmarks."
- "E5 (Wang et al., 2022): an open-weight dense embedding model. It serves as the primary retriever for retrieval agent baselines on knowledge-intensive QA tasks."
- "Qwen3-Embedding-8B (Zhang et al., 2025): an open-weight embedding model from the Qwen3 family. It serves as the primary dense retriever for retrieval agent baselines on BrowseComp-Plus."
- "Rank-R1-14B (Zhuang et al., 2025): an open-weight reranker that performs explicit reasoning over the query and candidate documents, trained via RL with a small set of relevance labels and no reasoning supervision."
- "Rank1-32B (Weller et al., 2025): an open-weight reranker that applies test-time compute by distilling reasoning traces from large reasoning models (e.g., DeepSeek-R1) into a smaller model trained on MS MARCO, producing explainable chains before relevance judgments."
- "ReasonRank-32B (Liu et al., 2025): a reasoning-intensive listwise reranker trained in two stages (SFT for reasoning-pattern learning followed by RL with a multi-view ranking reward) using an automated reasoning-focused data synthesis pipeline."

## Metrics
**Covers:** chunk lines 114–149; A.3 Accuracy and Resolution metrics

- "Accuracy Metrics For Browsecomp-Plus and knowledge-intensive QA, we use GPT-4.1 (OpenAI, 2025a) as an LLM-based judge to assess the correctness of the final answers. The judge compares the predicted answer with the reference answer only."
- "Since the reference answers are short and well-defined, the comparison is largely unambiguous and reliably captures both semantic and numerical equivalence."
- "For IR Ranking benchmarks, following prior work (Voorhees & Tice, 2000; Bajaj et al., 2016; Thakur et al., 2021; Su et al., 2025), we use NDCG@10 as the main metric."
- "Resolution Metrics The resolution metrics in §3.3 operate on observation-level candidate sets R(ot) = {(dt,1, σt,1), ..., (dt,nt, σt,nt)}."
- "For retriever-mediated access, the mapping is direct: each returned result becomes one candidate (dt,i, σt,i), where dt,i is the retrieved document and σt,i is the preview text returned by the retriever. Thus, for a top-k retrieval call, nt = k, and ℓt is simply the list of preview lengths."
- "For DCI traces, R(ot) must be reconstructed from raw tool outputs rather than provided explicitly by the interface. The evaluator first aligns each observation to any surfaced gold document d∗ ∈ D∗(q), either through an explicit file path or through matched local text that can be mapped back to d∗."
- "grep/rg-style search. Each aligned matched line induces one candidate (dt,i, σt,i), with σt,i equal to that matched line."
- "read-style file inspection. If a tool reads a gold-document file and the returned text overlaps sufficiently with the annotated gold evidence, the exposed read span is used as σt,i."
- "Path-only surfacing or unmatched local text. Some observations surface a gold document through a path, listing, or other metadata without exposing a reliable local text span. In that case, the observation still contributes to coverage by marking d∗ as surfaced, but we set ℓt,i = |d∗|, equivalently treating σt,i as a full-document snippet for localization purposes. This yields a low seg-score, reflecting document reach without useful evidence localization."
- "This fallback rule matters mainly for DCI because different tools expose evidence at very different granularities. Retriever-mediated access, by contrast, already standardizes both R(ot) and σt,i through the retriever API."

## Search-pattern figure pointer
**Covers:** chunk lines 151–158; Figure 6 and §B start

- "Figure 6: Distribution of Bash command patterns in DCI-Agent-Lite trajectories across 100 cases (3,168 commands total). The ratios aggregate command usage across both correct and incorrect runs and show that the agent relies primarily on compositional search operators such as rg | head and rg | rg, with full-document reads appearing only rarely."
- Chunk ends with section header "B Further Discussion of Experimental Results / B.1 In-Depth Analysis of DCI-Agent-Lite Search Patterns" with no further body in this chunk.
