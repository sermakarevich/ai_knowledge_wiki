> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Latency Results: Mem0 and Mem0g vs RAG, Full-Context and Other Memory Systems

**In one sentence:** On LOCOMO, Mem0 has the lowest search latency (p50 0.148s, p95 0.200s) and total p95 of 1.440s, and Mem0g adds modest latency (total p95 2.590s) for the best J among memory systems (68.44%), both cutting p95 latency by 92% and 85% versus full-context, which scores highest (about 73% J) but needs about 17s.

## Key points
- Best RAG peaks at about 61% J (k=2, 256 tokens: 60.97%), while Mem0 reaches 66.88% (about 10% relative gain) and Mem0g 68.44% (about 12% relative gain), because they keep salient facts rather than large raw text chunks.
- Full-context (about 26,000 tokens) has the highest J (72.90%) but total latency of p50 9.870s and p95 17.117s, since the model reads the whole conversation on every query.
- Mem0 total p95 is 1.440s (a 92% reduction vs full-context); Mem0g total p95 is 2.590s (an 85% reduction).
- Mem0 has the lowest search latency of all methods (p50 0.148s, p95 0.200s) and lowest total median (0.708s) among methods that do search, thanks to selective retrieval and infra improvements.
- Mem0g search is slower (p50 0.476s, p95 0.657s) yet still faster than all other memory solutions and baselines; total latency p50 1.091s, p95 2.590s.
- LangMem is impractical for interactive use: search p50 17.99s, p95 59.82s, total p50 18.53s.
- A-Mem has search p50 0.668s and total p50 1.410s; Zep has total p50 1.292s; OpenAI skips search (total p50 0.466s, p95 0.889s) but relies on manually pre-extracted memories whose cost is not counted.
- Full-context and large-chunk RAG latency grows with input size (e.g. RAG k=2, 8192 tokens: total p95 9.942s), while memory-based approaches stay consistent regardless of conversation length.

---

## Table 2 (latency and overall J)

Latency in seconds. "Memory tokens" is chunk size for RAG, or average memory size for other methods.

| Method | K | Chunk size / memory tokens | Search p50 | Search p95 | Total p50 | Total p95 | Overall J |
|---|---|---|---|---|---|---|---|
| RAG | 1 | 128 | 0.281 | 0.823 | 0.774 | 1.825 | 47.77 ± 0.23% |
| RAG | 1 | 256 | 0.251 | 0.710 | 0.745 | 1.628 | 50.15 ± 0.16% |
| RAG | 1 | 512 | 0.240 | 0.639 | 0.772 | 1.710 | 46.05 ± 0.14% |
| RAG | 1 | 1024 | 0.240 | 0.723 | 0.821 | 1.957 | 40.74 ± 0.17% |
| RAG | 1 | 2048 | 0.255 | 0.752 | 0.996 | 2.182 | 37.93 ± 0.12% |
| RAG | 1 | 4096 | 0.254 | 0.719 | 1.093 | 2.711 | 36.84 ± 0.17% |
| RAG | 1 | 8192 | 0.279 | 0.838 | 1.396 | 4.416 | 44.53 ± 0.13% |
| RAG | 2 | 128 | 0.267 | 0.624 | 0.766 | 1.829 | 59.56 ± 0.19% |
| RAG | 2 | 256 | 0.255 | 0.699 | 0.802 | 1.907 | 60.97 ± 0.20% |
| RAG | 2 | 512 | 0.247 | 0.746 | 0.829 | 1.729 | 58.19 ± 0.18% |
| RAG | 2 | 1024 | 0.238 | 0.702 | 0.860 | 1.850 | 50.68 ± 0.13% |
| RAG | 2 | 2048 | 0.261 | 0.829 | 1.101 | 2.791 | 48.57 ± 0.22% |
| RAG | 2 | 4096 | 0.266 | 0.944 | 1.451 | 4.822 | 51.79 ± 0.15% |
| RAG | 2 | 8192 | 0.288 | 1.124 | 2.312 | 9.942 | 60.53 ± 0.16% |
| Full-context | | 26031 | - | - | 9.870 | 17.117 | 72.90 ± 0.19% |
| A-Mem | | 2520 | 0.668 | 1.485 | 1.410 | 4.374 | 48.38 ± 0.15% |
| LangMem | | 127 | 17.99 | 59.82 | 18.53 | 60.40 | 58.10 ± 0.21% |
| Zep | | 3911 | 0.513 | 0.778 | 1.292 | 2.926 | 65.99 ± 0.16% |
| OpenAI | | 4437 | - | - | 0.466 | 0.889 | 52.90 ± 0.14% |
| Mem0 | | 1764 | 0.148 | 0.200 | 0.708 | 1.440 | 66.88 ± 0.15% |
| Mem0g | | 3616 | 0.476 | 0.657 | 1.091 | 2.590 | 68.44 ± 0.17% |

## End of section 4.2: graph vs dense memory by question type
The chunk opens with the tail of the question-type discussion:
- Multi-step reasoning: the "expected relational advantages of Mem0g do not translate into better outcomes here, suggesting potential overhead or redundancy when navigating more intricate graph structures in multi-step reasoning scenarios."
- Temporal reasoning: "Mem0g substantially outperforms other methods, validating that structured relational graphs excel in capturing chronological relationships and event sequences." Explicit relational context enhances temporal coherence, beating Mem0's dense memory.
- Open-domain: Mem0g "closely competes with the top-performing baseline (Zep)", which the authors read as synergy between structured memory and open-domain information synthesis.
- Overall: "dense, natural-language-based memory offers significant efficiency for simpler queries, while explicit relational modeling becomes essential for tasks demanding nuanced temporal and contextual integration."

## Figure 4: latency analysis
- (a) Search latency at p50 and p95 for Mem0, Mem0g, best RAG variant, Zep, LangMem and A-Mem. Bars are J scores (left axis); lines are search latency in seconds (right axis, log scale).
- (b) Total response latency at p50 and p95 for Mem0, Mem0g, best RAG variant, Zep, LangMem, OpenAI, full-context and A-Mem. Bars are J scores; lines are end-to-end latency (log scale).
- Subfigure (a) is search/retrieval latency before answer generation; (b) includes LLM inference.

## 4.3 Mem0 and Mem0g vs RAG and full-context
- RAG configurations vary chunk size (128–8192 tokens) and retrieve k=1 or k=2 chunks. Both Mem0 and Mem0g beat all of them on overall J.
- Best RAG is around 61%; Mem0 67% (about 10% relative); Mem0g over 68% (about 12% relative).
- Reason given: "capturing only the most salient facts in memory, rather than retrieving large chunk of original text." Concise structured representations reduce noise and surface more precise cues.
- Full-context (roughly 26,000 tokens) still has the highest J (about 73%) but total p95 of about 17s. Mem0 p95 is about 1.44s (92% reduction), Mem0g about 2.6s (85% reduction).
- Authors' conclusion: memory systems keep near-competitive quality at a fraction of token and latency cost. They claim full-context overhead grows "exponentially" with conversation length, citing larger k or chunk sizes in Table 2, while Mem0 and Mem0g "maintain consistent performance regardless of conversation length."

## 4.4 Latency analysis
- Table 2 gives p50 and p95 for search and total on the LOCOMO dataset.
- A-Mem: "despite its larger memory store, incurs substantial search overhead (p50: 0.668s), resulting in total median latencies of 1.410s."
- LangMem: search p50 17.99s, p95 59.82s, "rendering it impractical for interactive applications."
- Zep: moderate, total p50 1.292s.
- Full-context: no search overhead, but total p50 9.870s and p95 17.117s from passing 26,000 tokens.
- OpenAI: no memory search, as it uses manually extracted memories from their playground. Response times are p50 0.466s, p95 0.889s, but "it requires pre-extraction of relevant context, which is not reflected in the reported metrics."
- Mem0: lowest search latency (p50 0.148s, p95 0.200s), attributed to "selective memory retrieval mechanism and infra improvements" that retrieve only the most salient information rather than fixed-size chunks. Total p50 0.708s, p95 1.440s, suited to latency-sensitive interactive agents.
- Mem0g: "moderate latency cost", search 0.476s (still better than all existing memory solutions and baselines), total p50 1.091s, p95 2.590s, and the highest J (68.44%) of all methods apart from full-context.

**Covers:** Table 2 (latency columns), end of section 4.2, Figure 4, sections 4.3 and 4.4 (pages 11–14, up to the heading of 4.5)
