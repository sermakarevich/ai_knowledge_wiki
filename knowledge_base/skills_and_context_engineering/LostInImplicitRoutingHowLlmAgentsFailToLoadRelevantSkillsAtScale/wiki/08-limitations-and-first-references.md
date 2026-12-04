[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Limitations and First References
**In one sentence:** The authors qualify their routing results as limited by a 37-task proprietary-model check, smaller/weaker masking and similarity controls, behavioral-only interpretation of description roles, serving-dependent latency without online embedding cost, and fixed preselection that can drop later-needed skills.
## Key points
- Proprietary-model validation covers only a 37-task subset and not every routing setting of the main study, so it is treated only as a consistency check (Appendix E).
- Field-level masking uses a small subset and fewer repetitions than full masking, so numerical proximity between conditions does not establish equivalence.
- Name-plus-location masking hides identifiers in the prompt but does not delete skill files.
- Embedding-similarity screening selects only plausible alternatives, not functionally interchangeable skills.
- The two roles attributed to descriptions are an interpretation of behavioral evidence, not a measurement of internal model processing.
- Routing latency depends on API serving conditions and does not establish end-to-end speedup.
- Because RAG used embeddings computed in advance, the setup does not capture the cost of embedding new tasks online.
- Fixed preselection can omit skills needed later (Appendix J).
---
## Limitations
**Covers:** Section 8 Limitations

The chunk states the following limits verbatim or near-verbatim:

> "For budget reasons, the proprietary-model validation covers only a 37-task subset and not every routing setting of the main study, so we treat it as a consistency check (Appendix E)."

> "Field-level masking uses a small subset and fewer repetitions than full masking, so numerical proximity between conditions does not establish equivalence."

> "Name-plus-location masking hides identifiers in the prompt but does not delete skill files."

> "Embedding similarity screens plausible alternatives, not functional interchangeability."

> "The two roles we attribute to descriptions are an interpretation of behavioral evidence, not a measurement of internal model processing."

> "Routing latency depends on API serving conditions and does not establish end-to-end speedup; because RAG used embeddings computed in advance, our setup does not capture the cost of embedding new tasks online."

> "Fixed preselection can omit skills needed later (Appendix J)."

No other quantitative results appear in this chunk.

## References (start)
**Covers:** References start (Aizawa through Bai et al. fragment)

The chunk begins the References list with:

- Ken Aizawa. 2025. Writing effective tools for AI agents—using AI agents.
- Anthropic. 2025. Agent skills. Claude Platform Docs.
- Anthropic. 2026. Extend claude with skills.
- Akari Asai, Zeqiu Wu, Yizhong Wang, Avirup Sil, and Hannaneh Hajishirzi. 2024. Self-RAG: Learning to retrieve, generate, and critique through self-reflection. In Proceedings of the International Conference on Learning Representations.
- Tongtong Bai, Yifan Bai, Yiping Bao, S. H. Cai, Yuan Cao, et al. (entry truncated in chunk).

The remainder of the chunk body is interleaved author-list extraction noise (Geng, Gong, et al.) with no additional claims.
