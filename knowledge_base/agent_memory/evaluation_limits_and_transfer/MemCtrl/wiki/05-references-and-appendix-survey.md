> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# References and Appendix Survey: Related Works and Memory-Control Samples
**In one sentence:** This chunk is mainly the closing bibliography followed by Appendix A positioning MemCtrl's user-directed Incognito, Forget, and Withhold control against retention-oriented memory systems and benchmarks and against system-side forgetting, Appendix B introducing ShareChat-extracted instruction samples for Table 3, and only the heading of Appendix C.

## Key points
- Existing agent memory systems vary in what they store — atomic facts (Chhikara et al., 2025), natural-language notes (Xu et al., 2026b), summaries, and structured user profiles (Zhong et al., 2024; Packer et al., 2023) — and in how they organize memory, from flat records to hierarchical stores (Kang et al., 2025), linked note graphs (Xu et al., 2026b), and knowledge graphs (Gutiérrez et al., 2024), as well as in when operations are invoked, inside the agent loop (Packer et al., 2023; Wu et al., 2024) or through offline consolidation (Fang et al., 2025).
- Existing benchmarks are retention-oriented: LOCOMO (Maharana et al., 2024) and LongMemEval (Wu et al., 2024) test recall, multi-session reasoning, and temporal understanding, while others target personalization and persona consistency (Jiang et al., 2025) or broader summarization, recall, and complex reasoning (Tan et al., 2025; Hu et al., 2025).
- MemCtrl studies the complementary capability: “We study the complementary and largely overlooked capability of _not_ retaining or using information when the user asks for it.”
- In the memory-system literature, “forgetting” usually means system-side maintenance such as decay, pruning, or updating, which “differs from the user-directed memory control we study.”
- System-initiated forgetting is framed as bounding memory growth, decaying stale entries, or pruning low-value information, often inspired by the Ebbinghaus forgetting curve (Zhong et al., 2024), whereas user-initiated control is where “the user specifies exactly which information must not be stored, retained, or used.”
- Support for user control is uneven in practice: several memory layers expose no reliable update or deletion at all (Xu et al., 2026a; Kang et al., 2025; Rezazadeh et al., 2025), and MemFail (Garg et al., 2026) shows that even classic knowledge-updating is handled poorly, so MemCtrl evaluates “direct Incognito, Forget, and Withhold instructions, rather than relying on incidental updates” by overwriting.
- Privacy and security work covers memory poisoning and injection attacks that corrupt what an agent stores or later retrieves (Sunil et al., 2026) and contextual integrity — whether information disclosed in one context is confined rather than transferred elsewhere (Nissenbaum, 2004; Mireshghallah et al., 2025) — whereas MemCtrl assumes a trusted, non-adversarial assistant, so “the risk is not an external attacker but the assistant’s own failure to honor the user’s explicit instructions about retention and use.”
- Appendix B's Table 3 shows representative memory-control instructions extracted from ShareChat (Yan et al., 2025), grouped into Incognito, Forget, and Withhold, with English translations in brackets for non-English instructions.

---
## References

The chunk opens mid-entry — the first visible fragment is “…production-ready ai agents with scalable long-term memory. _arXiv preprint arXiv:2504.19413_, 2025” — and continues the bibliography across the “NeurIPS 2026 Workshop: Agents in the Wild: Safety, Security, and Beyond” pages marked 11 and 12 before Appendix A begins. Selected entries most directly invoked in Appendix A–B, with details exactly as printed:

| Entry | Details as printed in the chunk |
|---|---|
| Fang et al., LightMem | _arXiv preprint arXiv:2510.18866_, 2025 |
| Garg et al., MemFail | _arXiv preprint arXiv:2605.26667_, 2026 |
| Gutiérrez et al., HippoRAG | _Advances in Neural Information Processing Systems_, 37:59532–59569, 2024 |
| Hu et al., evaluating memory via incremental multi-turn interactions | _arXiv preprint arXiv:2507.05257_, 2025 |
| Jiang et al., PersonaMem-v2 | _arXiv preprint arXiv:2512.06688_, 2025 |
| Kang et al., Memory OS of AI Agent | _Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing_, pp. 25972–25981, 2025 |
| Maharana et al., evaluating very long-term conversational memory (LOCOMO source) | _Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)_, pp. 13851–13870, 2024 |
| Mireshghallah et al., Cimemories | _arXiv preprint arXiv:2511.14937_, 2025 |
| Nissenbaum, Privacy as contextual integrity | _Washington Law Review_, 79(1):119–157, 2004 |
| Packer et al., MemGPT | Towards LLMs as operating systems, 2023 |
| Rezazadeh et al., dynamic tree memory representation | _International Conference on Learning Representations_, volume 2025, pp. 990–1023, 2025 |
| Shen et al., regulatable AI systems | _Communications of the ACM_, 67(11):82–89, 2024 |
| Sunil et al., memory poisoning attack and defense | _arXiv preprint arXiv:2601.05504_, 2026 |
| Tan et al., MemBench | _Findings of the Association for Computational Linguistics: ACL 2025_, pp. 19336–19352, 2025 |
| Tong et al., quantitative data usage inference | _International Conference on Learning Representations_, volume 2025, pp. 55550–55589, 2025 |
| Wu et al., LongMemEval | _arXiv preprint arXiv:2410.10813_, 2024 |
| Xiong et al., how memory management impacts LLM agents | _arXiv preprint arXiv:2505.16067_, 2025 |
| Xu et al., Structmem: Structured memory for long-horizon behavior in LLMs | _arXiv preprint arXiv:2604.21748_, 2026a |
| Xu et al., A-MEM | _Advances in Neural Information Processing Systems_, 38:17577–17604, 2026b |
| Yan et al., ShareChat | _arXiv preprint arXiv:2512.17843_, 2025 |
| Zhong et al., MemoryBank | _Proceedings of the AAAI Conference on Artificial Intelligence_, volume 38, pp. 19724–19731, 2024 |

The full bibliography in this chunk also lists, among others, DeepSeek-AI (2026), the EU General Data Protection Regulation (2016), LangMem (LangChain AI, 2026), MemOS (Li et al., arXiv:2507.03724, 2025), Mem0's platform migration documentation (accessed 2026-06-10), OpenAI's “Dreaming” memory post (June 2026a), Youden's diagnostic-test index (1950), and a survey on the memory mechanism of LLM-based agents (Zhang et al., 2025).

## A Related Works

### Agent Memory Systems and Benchmarks

> “Agent memory systems aim to make assistants persist and reuse information across interactions.”

The appendix distinguishes systems along three axes: what they store (atomic facts, natural-language notes, summaries, structured user profiles), how they organize it (flat records, hierarchical stores, linked note graphs, knowledge graphs), and when operations are invoked (inside the agent loop or through offline consolidation), plus how retrieval is implemented. Benchmarks LOCOMO and LongMemEval test recall, multi-session reasoning, and temporal understanding; other work targets personalization and persona consistency, or summarization, recall, and complex reasoning. Against this retention-oriented view, MemCtrl studies user-directed _not_-retaining.

### Forgetting and Memory Maintenance

> “This system-initiated forgetting is fundamentally different from the _user-initiated_ memory control we study, where the user specifies exactly which information must not be stored, retained, or used.”

System-side forgetting — bounding growth, decaying stale entries, pruning low-value information, often inspired by the Ebbinghaus forgetting curve (Zhong et al., 2024) — is contrasted with user-initiated control. Recent empirical work also examines how memory management, including deletion, shapes downstream agent behavior (Xiong et al., 2025). The appendix stresses uneven support: several memory layers expose no reliable update or deletion at all, and MemFail shows classic knowledge-updating is handled poorly. Because controlled information could in principle be removed by overwriting, the paper instead evaluates “the cleanest and most explicit form of control: direct Incognito, Forget, and Withhold instructions, rather than relying on incidental updates.”

### Privacy and Security in Agent Memory

Two prior lines are cited: memory poisoning and injection attacks, in which adversarial content corrupts what an agent stores or later retrieves (Sunil et al., 2026), and contextual-integrity work on confining information to its disclosure context (Nissenbaum, 2004; Mireshghallah et al., 2025). MemCtrl is positioned as complementary:

> “Our work is complementary and assumes a _trusted_, non-adversarial assistant (Section 2): the risk is not an external attacker but the assistant’s own failure to honor the user’s explicit instructions about retention and use.”

## B Memory Control Instruction Samples Extracted from ShareChat

> “Table 3 shows representative memory-control instructions extracted from ShareChat (Yan et al., 2025). The samples can be grouped into three categories: Incognito, Forget, and Withhold. For non-English instructions, we provide English translations in brackets.”

The Table 3 body itself is not present in this chunk; only this introductory paragraph appears before the next appendix heading.

## C A Motivating Case Study: Memory-Control Failure in ChatGPT

Only the heading of this section appears at the end of the chunk; no case-study body follows within this chunk.

**Covers:** Closing references (pages marked 11–12, NeurIPS 2026 Workshop: Agents in the Wild: Safety, Security, and Beyond), Appendix A “Related Works” (pages 12–13), Appendix B “Memory Control Instruction Samples Extracted from ShareChat” (introductory paragraph only), and the heading of Appendix C “A Motivating Case Study: Memory-Control Failure in ChatGPT.”
