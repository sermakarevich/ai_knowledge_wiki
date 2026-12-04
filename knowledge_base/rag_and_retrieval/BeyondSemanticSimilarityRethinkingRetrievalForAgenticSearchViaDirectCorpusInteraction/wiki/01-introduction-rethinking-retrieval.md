> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Beyond Semantic Similarity: Rethinking Retrieval for Agentic Search via Direct Corpus Interaction
**In one sentence:** Conventional lexical/semantic retrieval exposes the corpus through a fixed top-k similarity interface that bottlenecks agentic search, so the paper proposes direct corpus interaction (DCI) — letting the agent search the raw corpus with terminal tools and no retriever/index — which substantially outperforms strong baselines while lowering cost.
## Key points
- Modern lexical or semantic systems compress corpus access into a single top-k retrieval step before reasoning, so exact lexical constraints, sparse clue conjunctions, local context checks, and multi-step hypothesis refinement are hard and early-filtered evidence cannot be recovered.
- Direct corpus interaction (DCI) searches the raw corpus directly with general-purpose terminal tools (grep, file reads, shell commands, lightweight scripts) with no embedding model, vector index, or retrieval API and no offline indexing.
- On BrowseComp-Plus, replacing the Qwen3-Embedding-8B retrieval tool with DCI under the same Claude Sonnet 4.6 backbone improves accuracy from 69.0% to 80.0% (+11.0 points) while reducing cost from $1,440 to $1,016 (−29.4%).
- On multi-hop QA, DCI combined with Claude Code as the command-line interface agent achieves 83.0 average accuracy, surpassing the strongest retrieval-agent baseline (Gao et al., 2025) by 30.7 points.
- On IR ranking, the same DCI + Claude Code setup reaches 68.5 average NDCG@10, outperforming the best retrieval baseline (Liu et al., 2025) by 21.5 points.
- A minimal terminal-based coding harness built on Pi and GPT-5.4 nano (rather than Claude Code and Sonnet 4.6), using only bash and read with truncation and compaction, also consistently outperforms baselines and improves performance while reducing cost on BrowseComp-Plus.
- DCI's advantage does not come primarily from surfacing more gold documents: on BrowseComp-Plus it often prevails even when retrieval agents already surfaced some or all gold evidence, with the largest gains from converting surfaced evidence into higher-value fine-grained local search and verification steps, termed "retrieval interface resolution".
---
## Abstract: fixed similarity interface as bottleneck
**Covers:** Title, authors, arXiv:2605.05242v1 [cs.IR] 3 May 2026, Abstract

The paper frames modern retrieval as exposing "a corpus through a fixed similarity interface that compresses access into a single top-k retrieval step before reasoning," which is efficient but becomes a bottleneck for agentic search because "exact lexical constraints, sparse clue conjunctions, local context checks, and multi-step hypothesis refinement are difficult to implement by calling a conventional off-the-shelf retriever, and evidence filtered out early cannot be recovered by stronger downstream reasoning."

Verbatim thesis for DCI:

> "To tackle the limitation, we study direct corpus interaction (DCI), where an agent searches the raw corpus directly with general-purpose terminal tools (e.g., grep, file reads, shell commands, lightweight scripts), without any embedding model, vector index, or retrieval API."

Claimed properties from the Abstract:

| Claim | Detail in chunk |
| --- | --- |
| Indexing | "requires no offline indexing and adapts naturally to evolving local corpora" |
| IR result | "substantially outperforms strong sparse, dense, and reranking baselines on several BRIGHT and BEIR datasets" |
| Agentic result | "attains strong accuracy on BrowseComp-Plus and multi-hop QA without relying on any conventional semantic retriever" |
| Interface conclusion | "retrieval quality depends not only on reasoning ability but also on the resolution of the interface through which the model interacts with the corpus, with which DCI opens a broader interface-design space for agentic search" |

Bibliographic details in chunk: Zhuofeng Li, Haoxiang Zhang, Cong Wei, Pan Lu, Ping Nie, Yi Lu, Yuyang Bai, Shangbin Feng, Hangxiao Zhu, Ming Zhong, Yuyu Zhang, Jianwen Xie, Yejin Choi, James Zou, Jiawei Han, Wenhu Chen, Jimmy Lin, Dongfu Jiang, Yu Zhang; affiliations Texas A&M University, University of Waterloo, UC San Diego, Stanford University, University of Washington, University of Illinois Urbana-Champaign, Verdent AI, Lambda; code at https://github.com/DCI-Agent/DCI-Agent-Lite.

Figure 1 in chunk: "Pareto frontier of performance vs. cost on BrowseComp-Plus, comparing two paradigms: retrieval (Qwen3-Embed-8B retriever) and our proposed direct corpus interaction (two DCI-Agents ⋆ and ⋆). The x-axis shows the estimated API cost over the entire evaluation set."

## Introduction: why the top-k interface fails agentic search
**Covers:** Section 1 Introduction (partial, through trajectory-analysis preview)

Epigraph quoted verbatim:

> "The medium shapes and controls the scale and form of human association and action." — Marshall McLuhan

The Introduction states retrieval is "the primary interface through which external corpora are accessed and perceived," underpinning retrieval-augmented generation, open-domain QA, and deep research, where "documents are chunked, indexed, and filtered into a top-k candidate set using well-established sparse or dense techniques before downstream reasoning begins."

Agentic-era extension and its limit:

> "However, this increased flexibility is still constrained by a fixed, off-the-shelf retrieval interface that exposes only a top-k slice of the corpus at each step."

Demands cited from BrowseComp-Plus (Chen et al., 2025b): "discovering intermediate entities, aggregating sparse clues, enforcing exact lexical constraints, and revising search plans after inspecting local context"; under such demands "restricted evidence exposure hinders effective exploration" and "performance bottlenecks arise not only from post-retrieval reasoning but from the retrieval interface itself."

DCI definition restated in Introduction: "Instead of querying a conventional semantic retriever or retrieval API, the agent searches the raw corpus directly using general-purpose terminal tools such as grep, simple file reads, shell commands, and lightweight scripts. No off-the-shelf embedding model, vector index, or top-k interface mediates access: the entire corpus remains available, and semantic interpretation is delegated to the agent itself."

Composability examples given verbatim in chunk:

| Operation class | Example in chunk |
| --- | --- |
| Exploration | `find` |
| Exact matching | `grep` |
| Local inspection | `head`, `tail`, or `sed` |
| Enforce lexical constraints | `grep 'foo' file \| grep 'bar'` |
| Combine weak clues | `find . \| grep 'report' \| grep '2024'` |
| Verify hypotheses against local context | `grep -n 'keyword' file \| head` |

The chunk states this is "particularly beneficial once the agent is strong enough to search strategically (as recent systems suggest; e.g., Anthropic, 2026; OpenAI, 2026), because it can compose the search primitives on its own, preventing potentially useful evidence from being discarded before reasoning begins."

End-to-end results table as stated in chunk:

| Benchmark | DCI configuration | Result vs baseline |
| --- | --- | --- |
| BrowseComp-Plus | DCI replaces Qwen3-Embedding-8B tool, same Claude Sonnet 4.6 backbone | 69.0% → 80.0% (+11.0 points); $1,440 → $1,016 (−29.4%) |
| Multi-hop QA (Yang et al., 2018; Trivedi et al., 2022) | DCI + Claude Code | 83.0 average accuracy, +30.7 over Gao et al., 2025 |
| IR ranking (Thakur et al., 2021; Su et al., 2025) | Same DCI + Claude Code setup | 68.5 average NDCG@10, +21.5 over Liu et al., 2025 |

The chunk previews ablations covering "trajectory-level search patterns (RQ2), evidence use (RQ3), corpus scale (RQ4), context management (RQ5), and tool usage (RQ6)" and introduces "retrieval interface resolution", where the visible text breaks off at: "where 'resolution' denotes the" — the remainder is not in this chunk.

**Covers:** Title/abstract through Section 1 Introduction opening (chunk lines 1–104; final sentence truncated in chunk source).
