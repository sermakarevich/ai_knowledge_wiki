> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Operating on Units Smaller and More Precise Than Documents
**In one sentence:** DCI lets agents operate on corpus units smaller and more precise than entire documents or passages via direct terminal access to the raw corpus, reframing retrieval as interface design where granularity determines what the agent can observe, verify, and act upon.
## Key points
- DCI is defined as bypassing any embedding model, vector index, or retrieval API and interacting with the raw corpus through a general-purpose CLI (grep/rg, find/glob, file reads, lightweight scripts).
- Retriever-mediated observations are constrained to what the retriever exposes (typically short snippets plus document identifiers) with all evidence passing through its scoring and ranking interface, while DCI observations are tool outputs such as matched spans with surrounding context, file paths, counts, and metadata.
- The paper reframes retrieval for capable agents as an interface-design problem (granularity determines observability/verifiability) rather than solely a retriever-design problem, arguing compressed similarity indexes become a bottleneck when models search like human researchers.
- DCI via a standard bash terminal requires no offline embedding or indexing, adapts to changing local, heterogeneous, continually evolving files, and operates directly within the environment the agent reasons over.
- Two scaffolds isolate vs. push the paradigm: DCI-Agent-Lite (minimal, adapted from Pi, no indexing/retriever/reranker) and DCI-Agent-CC (Claude Code harness with stronger prompting, orchestration, and context handling, still no embedding retriever or retrieval API).
- Long-horizon DCI needs runtime context management balancing (1) retaining evidence and constraints against (2) making room for new observations, implemented as truncation, compaction, and summarization with profiles L0–L4.
- The paper claims three contributions: formalizing and systematically evaluating DCI across agentic search settings; showing DCI is competitive on document ranking, multi-hop QA, and end-to-end agentic search without external retrievers on most benchmarks; and introducing retrieval interface resolution with coverage/localization trajectory evidence.
---
## Interface thesis and contributions
**Covers:** intro tail (benefit persists; interface framing; contributions)

The chunk opens mid-claim with "ability to operate on units smaller and more precise than entire documents or passages" and states "The benefit persists even under a highly restricted tool profile."

Verbatim interface claim:

> "When models can search like human researchers (e.g., formulating hypotheses, testing exact patterns, reading local context, and refining queries), compressed similarity indexes become a bottleneck, making higher-resolution interfaces more valuable."

> "DCI is not simply another approach but evidence that retrieval for capable agents should be reframed as an interface-design problem (whose granularity determines what the agent can observe, verify, and act upon), rather than solely a retriever-design problem (Zhang et al., 2024; Singh et al., 2025)."

Dense/sparse retrieval are positioned as "scalable and effective for large, static corpora, but they occupy only one point in the broader design space of corpus interfaces."

Three contributions (verbatim list):
- "We formalize direct corpus interaction (DCI) as a retrieval paradigm and systematically evaluate it across diverse agentic search settings."
- "We show that DCI is a competitive method for document ranking, multi-hop QA, and end-to-end agentic search, outperforming competitive baselines without relying on external retrievers across most benchmarks."
- "We introduce retrieval interface resolution as a conceptual lens to explain DCI's effectiveness, and support this view with trajectory-level evidence via coverage and localization analyses."

## Related work
**Covers:** §2 Related Work (RAG; Rise of Agentic Search; Coding Agents)

Classical RAG pipeline: "given a query, the system first retrieves potentially relevant documents from a corpus, and the model conditions on the retrieved evidence to produce the final output," mediated by a prebuilt index with chunked documents in sparse (e.g., BM25) or dense (nearest-neighbor over learned vectors) form; reranking and adaptive RAG "improve individual stages but retain the same underlying retrieval structure."

Agentic-search shift: from "single-shot retrieve-then-generate pipelines to multi-step retrieval agents" that "iteratively searching, accumulating evidence, and refining plans based on intermediate observations" — yet "the model's only channel to the corpus is a fixed retriever that pushes semantic understanding upward into an index," which "fails to fully expose the corpus's semantics"; the paper "inverts this design by moving semantic understanding downward to the LLM and granting it direct, high-resolution access to the raw corpus."

Coding-agent precedent: SWE-agent, Agentless (grep-and-read matching full frameworks), OpenHands, Aider establish "terminal-based coding agents as a mature paradigm"; CLI advantage is "not just in their precision, but in their flexibility and composability via pipelines (GNU Project, 2025)"; this work treats "general-purpose terminal tools, such as grep, file reads, and shell commands, as a high-resolution interface to the corpus."

## Two retrieval interfaces (Figure 2)
**Covers:** §3 Direct Corpus Interaction (paradigm comparison)

| Interface | How agent accesses corpus | What agent observes |
| --- | --- | --- |
| Retriever-mediated | Formulates query, receives ranked top-k documents/snippets, reformulates | Short snippets plus document identifiers, constrained by retriever scoring/ranking |
| DCI | Issues grep/rg (exact/regex), find/glob (navigation), targeted reads/scripts directly on raw corpus | Tool outputs: matched spans with surrounding context, file paths, counts, metadata — not a fixed ranked list |

Figure 2 caption (verbatim): "the agent searches the raw corpus directly using general-purpose terminal tools such as grep, glob, bash, along with lightweight scripts, enabling fine-grained pattern matching and precise evidence localization."

## DCI agent implementations
**Covers:** §3.1 DCI Agent Implementations (Lite vs CC)

| Variant | Base / scaffold | Tools | Retrieval modules | Purpose |
| --- | --- | --- | --- | --- |
| DCI-Agent-Lite | Lightweight terminal agent adapted from Pi (Zechner & Pi Contributors, 2026), restricted to raw terminal interaction | bash, file reads, grep/rg, find/glob, lightweight scripts | No offline indexing, no dense retriever, no reranker | Isolate interface change; attribute improvements primarily to DCI paradigm |
| DCI-Agent-CC | Claude Code (Anthropic, 2025) off-the-shelf CLI agent | Same terminal tools over raw corpus, plus stronger prompting, orchestration, built-in context handling | No embedding retriever or retrieval API | Probe performance frontier; improve stability on long-horizon and heterogeneous corpora |

Both "search the raw corpus directly via terminal tools and file reads" and "differ only in runtime support."

## Runtime context management (Figure 3, Table 1)
**Covers:** §3.2 Runtime Context Management for DCI

Problem: "Repeated grep and rg calls may return many matches, and opening files or extracting surrounding context can expose long spans of text," which "can exceed the model's finite context window."

| Level | Truncation | Compaction | Summarization |
| --- | --- | --- | --- |
| L0 | ✗ | ✗ | ✗ |
| L1 | ✓ (max 50K chars) | ✗ | ✗ |
| L2 | ✓ (max 20K chars) | ✗ | ✗ |
| L3 | ✓ (max 20K chars) | ✓ | ✗ |
| L4 | ✓ (max 20K chars) | ✓ | ✓ |

Mechanisms (verbatim sense):
- Truncation "caps the text from each tool call before reinserting it into the live working context, preserving that an observation occurred while limiting per-turn verbosity."
- Compaction "is an in-memory, zero-LLM operation that clears the contents of older tool-result turns once accumulated tool output exceeds a configured threshold, replacing those turns with short placeholders that preserve the tool-call structure."
- Summarization "is a higher-intervention strategy that, under additional context pressure, replaces compacted history with a model-generated summary while keeping the most recent context intact."

**Covers:** intro tail + §2 Related Work + §3–§3.2 (DCI definition, agent scaffolds, context-management Table 1 / Figures 2–3); chunk body lines 1–149.
