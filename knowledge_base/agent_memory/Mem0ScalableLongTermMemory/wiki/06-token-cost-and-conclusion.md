> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Token Cost, Zep's Operational Delays, and Conclusion

**In one sentence:** Mem0 stores a conversation's memory in about 7k tokens (Mem0^g about 14k), far below Zep's 600k+ graph and even below the 26k raw conversation, and it becomes searchable in under a minute, so the paper concludes the two architectures give state-of-the-art accuracy with lower latency and cost.

## Key points
- Memory footprint per conversation (average): Mem0 about 7k tokens; Mem0^g about 14k tokens (roughly double, because graph nodes and relationships are added); Zep over 600k tokens.
- The raw full conversation context, with no memory layer, is about 26k tokens on average. The paper says this is "20 times less relative to Zep's graph".
- Zep's inflation comes from design: it caches a full abstractive summary at every node and also stores facts on the connecting edges, which causes extensive redundancy across the graph.
- Zep has an operational bottleneck: right after memories were added, retrieval often failed to answer queries correctly. Re-running the same searches several hours later gave considerably better results.
- The authors attribute this to Zep's graph construction using multiple asynchronous LLM calls and extensive background processing, which they call impractical for real-time applications.
- Mem0 graph construction finishes in under a minute even in worst-case scenarios, so new memories can be used for answers immediately.
- Conclusion on LOCOMO: relative improvements of 5% (single-hop), 11% (temporal) and 7% (multi-hop) over the best-performing method for each question type, and p95 latency reduced by over 91% versus full-context baselines.
- Future work: optimize graph operations to cut Mem0^g latency overhead, hierarchical memory mixing efficiency with relational structure, more sophisticated consolidation inspired by human cognition, and extension to procedural reasoning and multimodal settings.

---

## Token budget of the memory store

The paper measures "the average token budget required to materialise each system's long-term memory store."

| System | Average tokens per conversation | Note |
|---|---|---|
| Mem0 | ~7k | Complete dialogue turns encoded in a natural language representation |
| Mem0^g | ~14k | "roughly doubles the footprint", due to graph memories with nodes and relationships |
| Raw full conversation (no memory) | ~26k | Reference point |
| Zep | >600k | Full abstractive summary at every node plus facts on edges |

The source text has the graph superscript lost in extraction ("Where as Mem0 roughly doubles the footprint to 14k tokens"). From context, this 14k figure is for the graph variant, Mem0^g.

Verbatim on Zep: "The inflation arises from Zep's design choice to cache a full abstractive summary at every node while also storing facts on the connecting edges, leading to extensive redundancy across the graph."

## Operational bottlenecks with Zep

- After adding memories to Zep, "immediate memory retrieval attempts often failed to answer our queries correctly."
- "Interestingly, re-running identical searches after a delay of several hours yielded considerably better results."
- The authors read this as Zep's graph construction involving "multiple asynchronous LLM calls and extensive background processing", making it "impractical for real-time applications".
- By contrast: "Mem0 graph construction completes in under a minute even in worst-case scenarios, allowing users to immediately leverage newly added memories for query responses."

The authors' summary: Zep replicates identical knowledge fragments across multiple nodes and adds significant operational delays, while Mem0 and Mem0^g "preserve the same information at a fraction of the token cost and with substantially faster memory availability".

## 5. Conclusion and Future Work

- Mem0 and Mem0^g are presented as two complementary memory architectures that overcome the limits of fixed context windows by dynamically extracting, consolidating, and retrieving compact memory representations.
- Mem0 achieves state-of-the-art performance on single-hop and multi-hop reasoning; Mem0^g's graph extension brings significant gains on temporal and open-domain tasks.
- LOCOMO results: 5%, 11%, and 7% relative improvements in single-hop, temporal, and multi-hop questions over the best method per type, and p95 latency cut by over 91% against full-context baselines.
- Mem0's dense pipeline is suited to rapid retrieval for straightforward queries with minimal token use; Mem0^g's structured graphs give relational clarity for complex event sequencing and rich context integration.
- Future directions: reduce the latency overhead of graph operations in Mem0^g; hierarchical memory architectures; more sophisticated consolidation mechanisms inspired by human cognition; extension beyond conversation to procedural reasoning and multimodal interactions.

## 6. Acknowledgments and References

The chunk then thanks reviewers (Harsh Agarwal, Shyamal Anadkat, Prithvijit Chattopadhyay, Siddesh Choudhary, Rishabh Jain, Vaibhav Pandey) and lists the paper's references (pages 15-17), including Zep (Rasmussen et al., arXiv:2501.13956), LOCOMO (Maharana et al., ACL 2024), A-Mem (arXiv:2502.12110), MemGPT, Reflexion and MemoryBank. No further facts are in this part.

**Covers:** Section 4 ending (token budget and Zep operational delays), Section 5 Conclusion and Future Work, Section 6 Acknowledgments, References (pp. 14-17)
