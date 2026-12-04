> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Baselines and Results on LOCOMO

**In one sentence:** The paper feeds all of OpenAI's generated memories as full context and adds Zep as a commercial baseline, then shows that Mem0 and Mem0g beat all baselines on most LOCOMO question types (single-hop, multi-hop, temporal) while Zep narrowly wins open-domain and OpenAI collapses on temporal questions.

## Key points
- OpenAI's ChatGPT memory feature was evaluated with gpt-4o-mini: whole LOCOMO conversations were ingested into single chat sessions, with a prompt asking for memories with timestamps, participant names and conversation text.
- The OpenAI baseline was deliberately given "privileged access to all memories rather than only question-relevant ones", because OpenAI offers no external API for selective memory retrieval.
- Zep (Rasmussen et al., 2025) was run on its platform version, with timestamps preserved alongside conversational content so time-sensitive queries can be answered.
- Single-hop: Mem0 is best (F1=38.72, B1=27.13, J=67.13); Mem0g is slightly lower (J=65.71), so graph structure adds little when the answer sits in one turn. OpenAI is next-best on J (63.79); LangMem and Zep score about 8% relatively less than the paper's models on J.
- Multi-hop: Mem0 leads (F1=28.64, J=51.15); Mem0g adds no gain (J=47.19), which the paper links to possible inefficiency or redundancy of graph representations for integrative tasks.
- Open-domain: Zep wins (F1=49.56, J=76.60), 0.89 points above Mem0g (75.71) and 3.67 above Mem0 (72.93).
- Temporal: Mem0g is best (F1=51.55, J=58.13), Mem0 gets J=55.51; OpenAI scores below 15% (F1 14.04, J 21.71) because most of its generated memories lacked timestamps despite explicit prompting.
- Overall, the paper claims new state-of-the-art marks on all three metrics (F1, B1, J) for most question types.

---

## Proprietary models: OpenAI memory
> "We evaluate OpenAI's memory feature available in their ChatGPT interface, specifically using gpt-4o-mini for consistency."

- Entire LOCOMO conversations are ingested with a prompt (Appendix A) into single chat sessions, prompting memory generation with timestamps, participant names and conversation text.
- The generated memories are used as complete context for answering questions about each conversation.
- This "intentionally" grants OpenAI privileged access to all memories; it accommodates the lack of external API access for selective retrieval.
- Footnotes cite LangMem (https://langchain-ai.github.io/langmem/) and OpenAI's memory announcement (https://openai.com/index/memory-and-new-controls-for-chatgpt/).

## Memory providers: Zep
- Zep is "a memory management platform designed for AI agents", run in its platform version across LOCOMO.
- Timestamp information is kept with the conversation to keep temporal fidelity, which matters for chronology-based questions.
- Described as "an important commercial implementation of memory management specifically engineered for AI agents."

## 4.1 Table 1: performance by question type
Metrics: F1, BLEU-1 (B1), LLM-as-a-Judge (J); higher is better. A-Mem* is the authors' re-run with temperature 0 to obtain J scores. Mem0g is Mem0 with graph memory.

| Method | Single F1 | B1 | J | Multi F1 | B1 | J | Open F1 | B1 | J | Temporal F1 | B1 | J |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LoCoMo | 25.02 | 19.75 | – | 12.04 | 11.16 | – | 40.36 | 29.05 | – | 18.41 | 14.77 | – |
| ReadAgent | 9.15 | 6.48 | – | 5.31 | 5.12 | – | 9.67 | 7.66 | – | 12.60 | 8.87 | – |
| MemoryBank | 5.00 | 4.77 | – | 5.56 | 5.94 | – | 6.61 | 5.16 | – | 9.68 | 6.99 | – |
| MemGPT | 26.65 | 17.72 | – | 9.15 | 7.44 | – | 41.04 | 34.34 | – | 25.52 | 19.44 | – |
| A-Mem | 27.02 | 20.09 | – | 12.14 | 12.00 | – | 44.65 | 37.06 | – | 45.85 | 36.67 | – |
| A-Mem* | 20.76 | 14.90 | 39.79 ± 0.38 | 9.22 | 8.81 | 18.85 ± 0.31 | 33.34 | 27.58 | 54.05 ± 0.22 | 35.40 | 31.08 | 49.91 ± 0.31 |
| LangMem | 35.51 | 26.86 | 62.23 ± 0.75 | 26.04 | 22.32 | 47.92 ± 0.47 | 40.91 | 33.63 | 71.12 ± 0.20 | 30.75 | 25.84 | 23.43 ± 0.39 |
| Zep | 35.74 | 23.30 | 61.70 ± 0.32 | 19.37 | 14.82 | 41.35 ± 0.48 | 49.56 | 38.92 | 76.60 ± 0.13 | 42.00 | 34.53 | 49.31 ± 0.50 |
| OpenAI | 34.30 | 23.72 | 63.79 ± 0.46 | 20.09 | 15.42 | 42.92 ± 0.63 | 39.31 | 31.16 | 62.29 ± 0.12 | 14.04 | 11.25 | 21.71 ± 0.20 |
| Mem0 | 38.72 | 27.13 | 67.13 ± 0.65 | 28.64 | 21.58 | 51.15 ± 0.31 | 47.65 | 38.72 | 72.93 ± 0.11 | 48.93 | 40.51 | 55.51 ± 0.34 |
| Mem0g | 38.09 | 26.03 | 65.71 ± 0.45 | 24.32 | 18.82 | 47.19 ± 0.67 | 49.27 | 40.30 | 75.71 ± 0.21 | 51.55 | 40.28 | 58.13 ± 0.44 |

### Single-hop
Queries locate one factual span in one dialogue turn. Mem0, with dense natural-language memories, gets F1=38.72, B1=27.13, J=67.13. Mem0g gives a marginal drop, so relational structure has limited use for single-turn targets. OpenAI's full-context run is next-best on J, "reflecting the benefits of retaining the entire conversation in context". Previous LOCOMO benchmarks such as A-Mem lag by more than 25 points in J, "underscoring the necessity of fine-grained, structured memory indexing even for simple retrieval tasks."

### Multi-hop
Queries synthesize information across sessions. Mem0 wins with F1 28.64 and J 51.15. Mem0g gives no gain, "indicating potential inefficiencies or redundancies in structured graph representations for complex integrative tasks". LangMem is competitive but trails substantially.

### Open-domain
Zep has the highest F1 (49.56) and J (76.60), by a narrow margin: +0.89 J over Mem0g (75.71), +3.67 over Mem0 (72.93). Mem0g is the runner-up. The paper concedes Zep "maintains a small but meaningful lead".

### Temporal reasoning
Mem0g has the highest F1 (51.55) and J (58.13), suggesting structured relational representations help temporal judgments. Mem0 also gives J=55.51, so natural language alone helps too. OpenAI "notably underperforms, with scores below 15%, primarily due to missing timestamps in most generated memories despite explicit prompting in the OpenAI ChatGPT to extract memories with timestamps." A-Mem is respectable.

## 4.2 Cross-category analysis
- Mem0 and Mem0g "consistently achieve superior performance compared to baseline systems".
- Single-hop: Mem0 benefits from its dense natural-language memory. Mem0g lags in lexical overlap metrics but stays competitive on J, so graphs help more with nuanced relational context than with straightforward retrieval.
- Multi-hop: Mem0 synthesizes dispersed information across sessions, confirming natural-language memories are rich enough for integrative tasks.
- The text is cut off at "Surprisingly, the" before Table 2 (latency) begins; Table 2's caption defines p50/p95 search and total latency in seconds plus overall J on all of LOCOMO.

**Covers:** Section 3 end (proprietary OpenAI memory baseline, Zep memory provider) through 4.1 Performance Comparison (Table 1) and the start of 4.2 Cross-Category Analysis (pp. 8–11).
