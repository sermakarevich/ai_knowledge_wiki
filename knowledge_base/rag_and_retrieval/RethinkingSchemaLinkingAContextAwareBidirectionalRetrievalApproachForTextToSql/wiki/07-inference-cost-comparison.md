[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Table 7: Comparison of Inference Cost
**In one sentence:** On BIRD the authors' framework uses just 6 LLM calls, 10.5k tokens per sample, and 2.6 seconds latency versus a competing method's 300k+ tokens per query and ~47 seconds latency, presenting this as a practical efficiency–performance trade-off supporting scalability and deployability.
## Key points
- Table 7 compares inference cost on the BIRD dataset along three dimensions: number of LLM calls, tokens, and latency.
- The authors report their framework uses just 6 LLM calls per sample.
- The authors report their framework uses 10.5k tokens per sample.
- The authors report their framework has a latency of 2.6 seconds.
- The contrasted costly approach uses "over 300k tokens per query" with "latency close to 47 seconds".
- The authors frame their result as "a balanced trade-off" / "a practical compromise between efficiency and performance".
- The authors state this analysis "strengthens the case for the scalability and deployability of our system in real-world applications".
- The chunk's Limitations note concedes the framework still "requires multiple LLM calls, which can increase latency and computational costs compared to single-pass retrieval methods", while reducing token usage versus full-schema settings.
---
## Table 7 — inference-cost comparison on BIRD
**Covers:** Table 7: Comparison of inference cost (# LLM calls, tokens, latency) on the BIRD dataset.

| System | LLM calls | Tokens | Latency |
|---|---|---|---|
| Costly baseline (name truncated in chunk) | not stated in visible fragment ("calls and over 300k tokens per query") | over 300k tokens per query | close to 47 seconds |
| Our framework | 6 LLM calls | 10.5k tokens per sample | 2.6 seconds |

Verbatim quotes from the chunk:

> "calls and over 300k tokens per query, resulting in latency close to 47 seconds. In contrast, our frame- work achieves a balanced trade-off with just 6 LLM calls, 10.5k tokens per sample, and a latency of 2.6 seconds—demonstrating a practical compromise between efficiency and performance."

> "We believe this analysis strengthens the case for the scalabil- ity and deployability of our system in real-world applications."

## Discussion (Section 5.6, as present in chunk)
**Covers:** Section 5.6 Discussion fragment included in chunk.

- The chunk states the bidirectional approach combines "table-first and column-first retrieval strategies" to refine schema selection, "reducing irrelevant elements while preserving high recall".
- It claims "competitive accuracy with significantly fewer false positives, improving SQL generation by minimizing schema-induced distractions—especially crucial for large-scale databases".
- It claims a strength is being "fully prompt-based and easily adaptable across LLMs", unlike methods "requiring fine-tuning or costly similarity computations (Liu et al., 2024a)".
- It claims the "multi-stage retrieval efficiently reduces schema size and LLM calls" and "may boost the performance of smaller LLMs by simplifying schema context".
- It explicitly scopes out reliance on "multiple selection, self-consistency, or the complex query refinement strategies prevalent in recent work".
- Future direction quoted: "An interesting direction for future work is to develop adaptive retrieval strategies that estimate query complexity and selectively execute only a single retrieval path in simpler scenarios, aiming to reduce redundant LLM calls while maintaining accuracy."

## Conclusion, Limitations, and Ethical Considerations (as present in chunk)
**Covers:** Section 6 Conclusion, Limitations, and Ethical Considerations fragments included in chunk.

- Conclusion restates combining "table-first and column-first retrieval strategies with augmentation techniques such as question decomposition and keyword extraction" to improve precision/recall while "reducing false positives".
- Limitations: reliance on LLMs for schema linking and question augmentation is non-deterministic and "may introduce inconsistencies in schema selection, especially for complex or ambiguous queries".
- Limitations: "requires multiple LLM calls, which can increase latency and computational costs compared to single-pass retrieval methods", though it "significantly reduces token usage compared to full schema settings".
- Limitations: "highly similar column names across multiple tables may still lead to selection errors, affecting SQL generation accuracy".
- Ethical Considerations: LLMs "may inherit biases from training data"; real-world use "must ensure privacy and security when handling proprietary database schemas"; "computational cost of multiple LLM calls contributes to energy consumption"; real-world deployment requires attention to "fairness and unintended information exposure".
