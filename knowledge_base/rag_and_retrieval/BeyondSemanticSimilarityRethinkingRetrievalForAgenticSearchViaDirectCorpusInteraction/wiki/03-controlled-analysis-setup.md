[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Controlled Analysis Setup: Context Policies, Coverage/Localization, and Experiments
**In one sentence:** For controlled analysis the paper fixes the retrieval interface and varies only context-management policies (L0–L4), defines trajectory-level Coverage and Localization metrics to separate broad evidence access from within-document evidence isolation, and sets up DCI-Agent-Lite/CC experiments with multi-hop QA and IR ranking benchmarks and results.
## Key points
- Context policies L0–L4 change only how much tool-mediated evidence survives in working context, not the retrieval interface itself.
- L1 caps each tool result at 50,000 characters, while L2–L4 use a stricter 20,000-character cap.
- L3 adds compaction once accumulated tool-result content exceeds 240,000 characters, compacting all but the most recent 12 turns.
- L4 adds post-compaction summarization retaining the most recent 20,000 tokens, suppressed after three consecutive summarization failures.
- Coverage measures whether a trajectory surfaces gold documents at all (reach), with coverage-any, coverage-mean, and coverage-all aggregates.
- Localization averages each surfaced gold document's best seg-score, testing whether the trajectory narrows to a small usable span given the document was reached.
- DCI-Agent-Lite uses GPT-5.4 nano with high reasoning effort; DCI-Agent-CC uses Claude Sonnet 4.6 with medium effort, both with a 300-turn budget.
- Reported tables show DCI-Agent-CC averaging 83.0 multi-hop QA accuracy (+30.7 over ASearcher-Local-14B) and 68.5 NDCG@10 (+21.5 over ReasonRank-32B).
---
## Context-management policies (L0–L4)
**Covers:** Table 1 reference / controlled-analysis policies

> "For controlled analysis, as shown in Table 1, we implement a small family of context-management policies, each enabling a different subset of these mechanisms with different aggressiveness."

| Policy | Rule in chunk |
|---|---|
| L0 | Does not perform any context management. |
| L1 | Applies only truncation (capping each tool result at 50,000 characters). |
| L2–L4 | Use a stricter 20,000-character cap. |
| L3 | Additionally enables compaction, triggering once accumulated tool-result content exceeds 240,000 characters and compacting all but the most recent 12 turns. |
| L4 | Further invokes summarization after compaction: if the estimated context tokens still exceed a threshold, the runtime replaces the compacted history with a model-generated summary while retaining the most recent 20,000 tokens, and it suppresses further attempts after three consecutive summarization failures within a session. |

> "Note that these policies do not change the retrieval interface itself. They only change how much tool-mediated evidence survives in the model's working context during long-horizon search."

## Evaluating DCI: Coverage and Localization
**Covers:** Section 3.3

> "Answer accuracy on downstream tasks is of course an important metric for evaluating DCI. However, accuracy alone is insufficient to capture how DCI and conventional retriever-mediated access succeed or fail in qualitatively different ways."

- Retriever-mediated access "typically provides high-level recall but offers limited control over exact string matches, conjunctions of weak lexical signals, and precise span-level triggers for the next hop."
- DCI "exposes a higher-resolution search interface: once the agent reaches a useful document, it can directly probe for specific terms, open the full file, extract new entities or constraints, and immediately launch follow-up searches grounded in localized evidence."
- Coverage reflects broad evidence access; Localization reflects within-document evidence isolation.
- Formal setup: "let D* (q) denote the gold documents for question q, and let M(q, τ) ⊆ D* (q) be those surfaced along trajectory τ. Here, a document is surfaced when it appears explicitly in the recorded trace, either as a retrieved snippet or as a file returned by a tool call."

### Coverage
**Covers:** Section 3.3, Eq. (1)

coverage-any(q, τ) = 1[|M(q, τ)| ≥ 1]; coverage-mean(q, τ) = |M(q, τ)| / |D*(q)|; coverage-all(q, τ) = 1[|M(q, τ)| = |D*(q)|].

- "coverageany measures whether the trajectory surfaces at least one gold document, coveragemean is the average over gold documents of whether each document is surfaced, and coverageall measures whether the full gold set is surfaced."
- "They therefore reflect broad evidence access rather than fine-grained evidence use within a surfaced document."

### Localization
**Covers:** Section 3.3, Eqs. (2)–(5)

- Trajectory τ = (o1, ..., oT); each observation ot has R(ot) = {(dt,1, σt,1), ..., (dt,n, σt,n)}, with snippet character lengths ℓt,i = |σt,i|.
- Uses "fixed-width character segments (whose length is cseg in characters) rather than lines as the unit of analysis, since many web and PDF exports collapse layout into long lines where line boundaries are not a reliable proxy for evidence granularity."
- Normalizations in Eq. (2): ν(x) maps character length to segment count; ψ(a; b) "assigns a higher score when a is small relative to b," with ψ(a; 1) = 1.
- Eq. (3): seg-score(dt,i; d*) = ψ(ν(ℓt,i); ν(|d*|)), where ℓt,i is the exposed snippet length and |d*| is the full gold-document length; higher when the exposed span is smaller relative to the document.
- Eq. (4): s(d*, τ) = max over aligned candidates in H(d*, τ) of seg-score(dt,i; d*).
- Eq. (5): localization(q, τ) = (1 / |M(q, τ)|) Σ s(d*, τ) over d* in M(q, τ); i.e., "the trajectory-level average of the best segment-level score attained for each surfaced gold document."
- "A high localization score thus indicates the agent is not merely reaching relevant documents but also extracting concentrated evidence from them."
- "The DCI-specific mapping from tool outputs to snippets is implementation-dependent. One can refer to §A.3 for details."

## Experiments: setup and reported tables
**Covers:** Section 4 / 4.1 Experimental Setup

### Implementation details
- "DCI-Agent-Lite is a minimal Pi-based harness that exposes only bash and read, with lightweight runtime context management to support long-horizon exploration. (Unless otherwise noted, we use L3 in the main results and L4 in ablation experiments.)"
- "DCI-Agent-ClaudeCode (CC) is built on Claude Code and otherwise follows its default configuration, except that we disable web-search, web-fetch, and subagents, and we block access to the data directory to prevent answer leakage."
- "Unless otherwise noted, DCI-Agent-Lite uses GPT-5.4 nano (OpenAI, 2026) as its base model" with reasoning effort high; "DCI-Agent-ClaudeCode (CC) uses Claude Sonnet 4.6 (Anthropic, 2026)" with reasoning effort medium; "maximum turn budget of 300 for both agents."
- "Further details on agent prompts are provided in §C."

### Benchmarks
- Agentic Search: "BrowseComp Plus (Chen et al., 2025b)"; "officially released corpus, which includes both gold documents supporting the QA and distractors"; retrieval-agent baselines use "released FAISS index built from Qwen3-Embedding-8B embeddings (Zhang et al., 2025)."
- Knowledge-Intensive QA: "NQ (Kwiatkowski et al., 2019), TriviaQA (Joshi et al., 2017), Bamboogle (Press et al., 2023), HotpotQA (Yang et al., 2018), 2WikiMultiHopQA (Ho et al., 2020), and MuSiQue (Trivedi et al., 2022)"; corpus is "the 2018 Wikipedia dump (Karpukhin et al., 2020)"; retrieval-agent baselines build the index "with E5 embeddings (Wang et al., 2022)."
- IR Ranking: "four datasets (Biology, Earth Science, Economics, and Robotics) from the BRIGHT benchmark (Su et al., 2025) and two datasets (ArguAna and SciFact) from the BEIR benchmark (Thakur et al., 2021)."
- "More benchmark details are provided in §A.1."

### Table 2: Accuracy on multi-hop QA benchmarks
**Covers:** Table 2 (Δ Avg. over ASearcher-Local-14B)

| Model | NQ | Trivia | Bam. | Hotpot | 2Wiki | MuSiQue | Avg. | Δ Avg. |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| R1-Searcher-7B | 58 | 50 | 54 | 46 | 40 | 24 | 45.3 | ↓ 7.0 |
| Search-R1-32B | 56 | 46 | 52 | 44 | 50 | 32 | 46.7 | ↓ 5.6 |
| ZeroSearch-7B | 26 | 30 | 18 | 10 | 18 | 4 | 17.7 | ↓ 34.6 |
| Verl-Tool-Search-7B-DAPO | 56 | 44 | 32 | 50 | 32 | 12 | 37.7 | ↓ 14.6 |
| ASearcher-Local-14B | 56 | 58 | 62 | 58 | 56 | 24 | 52.3 | – |
| DCI-Agent-Lite (GPT-5.4 nano) | 72 | 84 | 72 | 72 | 68 | 40 | 68.0 | ↑ 15.7 |
| DCI-Agent-CC (Sonnet 4.6) | 78 | 96 | 80 | 88 | 82 | 74 | 83.0 | ↑ 30.7 |

### Table 3: NDCG@10 on IR ranking benchmarks
**Covers:** Table 3 (Δ Avg. over ReasonRank-32B)

| Method | Bio. | Earth. | Econ. | Robotics | ArguAna | SciFact | Avg. | Δ Avg. |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BM25 | 18.9 | 27.2 | 14.9 | 13.6 | 31.5 | 15.8 | 20.3 | ↓ 26.7 |
| OpenAI-text-emb-3-large | 23.3 | 26.7 | 19.5 | 12.8 | 58.1 | 58.1 | 33.1 | ↓ 13.9 |
| GTE-Qwen2-7B-Instruct | 30.6 | 36.4 | 17.8 | 13.2 | 62.7 | 75.3 | 39.3 | ↓ 7.7 |
| Rank-R1-14B | 31.2 | 38.5 | 21.2 | 22.6 | 31.3 | 72.2 | 36.2 | ↓ 10.8 |
| Rank1-32B | 49.7 | 35.8 | 22.0 | 22.5 | 57.6 | 74.8 | 43.7 | ↓ 3.3 |
| ReasonRank-32B | 58.2 | 48.9 | 36.6 | 33.9 | 28.7 | 75.5 | 47.0 | – |
| DCI-Agent-Lite (GPT-5.4 nano) | 60.0 | 50.8 | 32.3 | 42.4 | 81.9 | 72.7 | 56.7 | ↑ 9.7 |
| DCI-Agent-CC (Sonnet 4.6) | 77.1 | 69.0 | 46.8 | 56.8 | 85.3 | 75.7 | 68.5 | ↑ 21.5 |

### Baselines
- Chunk ends with: "Baselines. We include two categories of baselines to contextualize results:" (categories not present in this chunk).
