[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Related Work References, Failed Native Read-outs, and Layer Selection
**In one sentence:** This chunk lists the tail of the references and Appendix A–B, showing three native-machinery read-outs that fail and fixing the glance as a single randomly-initialized trained map at layer 44, the entropy floor.
## Key points
- Native attention-key matching is unusable at full-library scale: best of 24 configurations reaches Hit@1 .001 on the 10,123-skill SkillRet validation library versus .918 for the trained glance, scores exact zeros on SRA-Bench, and falls below random ranking at recall@20.
- The same native key read-out scores only .099 when restricted to a 20-candidate shortlist (twice in-pool chance), and most of the loss comes from calibration because native scores are not comparable across documents encoded in separate sequences.
- Training a mixer over per-head scores makes a usable shortlist reranker but drops 7.6 points on the full library, is library-bound (losing 1.2 points on the fitted library and 24 on another), while equal-weight and non-negative mixtures collapse further.
- Native heads carry a real but faint signal (one to two orders of magnitude too faint): the best single head reaches .084 alone with stable head ranking across libraries, yet no a priori criterion finds the good ones — the head placing the most attention mass on the gold ranks 29th by retrieval.
- Initializing or shaping the glance from native heads hurts: native initialization ends 0.7 points below random, the six-head averaged shape 0.6 points below the single wide head, the two combined lose 4.6, and six randomly chosen heads beat the six the mixer weights highest by 1.3 points — so the glance stays a single randomly-initialized map.
- Replacing the hand-crafted decay `w_i` with 64 trained retrieval tokens fails: trained on the same corpus as the glance they learn a recency read-out on the most recent stretch rather than content-selective allocation, attributed to clean single-turn supervision where recency is sufficient, so the hand-crafted decay is kept.
- Layer 44 of 64 (output of block 45, ~70% depth) is selected as `l*` because median matrix-based entropy over 500 rendered skills collapses from 4.01 to 1.83 across one block and bottoms at layer 44, and the trained scan at layers 32, 44, 55, 58, 60, 63 ranks layer 44 first on R@20.
- Zero-shot raw cosine inverts that ranking: on a 4,000-document library layer 44 is second-worst of 34 banked depths (R@20 .503 versus .916 at layer 60, 44-point spread), showing compressed states at the entropy floor are readable only through trained projections.
---
## References tail
**Covers:** Reference list, pp. 14–15 in chunk

| Citation in chunk | Venue / identifier |
|---|---|
| Skean, O., Arefin, M. R., Zhao, D., Patel, N., Naghiyev, J., LeCun, Y., and Shwartz-Ziv, R. Layer by layer: Uncovering hidden representations in language models. | ICML, 2025 |
| Springer, J. M., Kotha, S., Fried, D., Neubig, G., and Raghunathan, A. Repetition improves language model embeddings. | ICLR, 2025 |
| Su, W. et al. Skill retrieval augmentation for agentic AI. | arXiv:2604.24594, 2026 |
| Sun, W. et al. Is ChatGPT good at search? investigating large language models as re-ranking agents. | EMNLP, 2023 |
| Thakur, N. et al. BEIR: A heterogeneous benchmark for zero-shot evaluation of information retrieval models. | NeurIPS Datasets and Benchmarks Track, 2021 |
| van den Oord, A., Li, Y., and Vinyals, O. Representation learning with contrastive predictive coding. | arXiv:1807.03748, 2018 |
| Wang, L. et al. Improving text embeddings with large language models. | ACL, 2024 |
| Wang, Z. et al. Skill is not document: Query-conditioned compatibility for LLM agent skill routing. | arXiv:2606.03565, 2026 |
| Xu, R. and Yan, Y. Agent skills for large language models: Architecture, acquisition, security, and the path forward. | arXiv:2602.12430, 2026 |
| Yang, A. et al. Qwen3 technical report. | arXiv:2505.09388, 2025 |
| Yang, J. et al. SWE-agent: Agent-computer interfaces enable automated software engineering. | NeurIPS, 2024 |
| Zhang, Y. et al. Qwen3 embedding: Advancing text embedding and reranking through foundation models. | arXiv:2506.05176, 2025 |
| Zheng, Y. et al. Skillrouter: Skill routing for LLM agents at scale. | arXiv:2603.22455, 2026 |
| Zhuang, S. et al. Open-source large language models are strong zero-shot query likelihood models for document ranking. | Findings of EMNLP 2023, 2023 |

Appendix table of contents in chunk (p. 15): A Native read-outs that fail (16); B Layer selection (17); C Training details (17); D Compression guarantees (18); E A non-Qwen backbone (19); F Additional ablations (20) with F.1–F.3; G Prompt templates (21); H Benchmark details and disclosures (24) with H.1–H.4; I Deployment walkthroughs (31); J The cost of routing (34); K Discussion (35).

## A. Native read-outs that fail
**Covers:** Appendix A, p. 16 in chunk

The adopted glance per chunk:

> "The glance reads M through two trained maps and aggregates the per-token scores under a hand-crafted decay 𝑤𝑖, rather than through machinery the model already owns."

Appendix framing verbatim:

> "This appendix records three alternatives that lean further toward the native machinery. Each fails, and each failure fixes one piece of the adopted design."

### A1. Native attention keys as the matching space
- Design: index a skill by the pre-rotary keys the backbone's own heads assign to its tokens; match the task's native queries against that bank.
- Result: best of 24 configurations of head selection, low-rank whitening, and aggregation reaches "Hit@1 .001 on the SkillRet validation library of 10,123 skills, against .918 for the trained glance head."
- SRA-Bench: "scores exact zeros, and even its recall at 20 falls below random ranking."
- Diagnosis verbatim: "Most of the loss comes from calibration, since native scores are not comparable across documents encoded in separate sequences."
- Shortlist-only: "Restricted to a 20-candidate shortlist, the same read-out scores .099, twice in-pool chance."
- Trained mixer over per-head scores: "becomes a usable shortlist reranker but drops 7.6 points when asked to rank the full library, and its weights are library-bound, losing 1.2 points on the library they were fitted on and 24 on another."
- "Equal-weight and non-negative mixtures collapse further, which rules out negative weights as the cause."
- Signal characterization: "The native keys do carry a real signal, one to two orders of magnitude too faint."
- "The best single head reaches .084 alone, and the ranking of heads is stable across libraries, yet no a priori criterion finds the good ones (the head placing the most attention mass on the gold document ranks 29th by retrieval)."
- Conclusion: "Trained projections are what turn this signal into a usable one."

### A2. Initializing from native heads
- Tested initialization: stack query and key maps of six strong native heads up to the glance's dimension and start `W_q` and `W_s` from them.
- Tested shape: keep six separate heads and average their scores.
- Numbers: "native initialization ends 0.7 points below random initialization, the multi-head shape 0.6 points below the single wide head, and the two combined lose 4.6."
- Head selection: "six randomly chosen heads beat the six the mixer above weights highest by 1.3 points."
- Decision verbatim: "The glance head is therefore a single map, randomly initialized."

### A3. Trained retrieval tokens
- Design: append 64 trained retrieval tokens to the context, let each aggregate preceding tokens through the backbone's own attention, pass hidden states through `W_q`, average votes; intended to replace the decay `w_i`, described as "the one hand-crafted piece of the glance."
- Training: same corpus as the glance.
- Outcome: "the tokens learn a recency read-out instead, settling their attention on the most recent stretch of context rather than allocating it by content."
- Attribution verbatim: "We attribute this more to the data than to the idea. The plentiful supervision consists of clean single-turn requests, where the recent context is the task and recency is a sufficient policy, so nothing forces the tokens to allocate attention selectively."
- Requirement: "the router must survive contexts whose trigger sits buried mid-history."
- Decision: "We therefore keep the hand-crafted decay, and leave learned aggregation, trained on data that rewards selectivity, to future work."

## B. Layer selection
**Covers:** Appendix B with Figure 7, pp. 16–17 in chunk

- Criterion: "We locate ℓ∗ with a criterion measured on our own backbone and corpus."
- For one rendered skill, let `Z` stack its layer-ℓ token states; matrix-based entropy `S_1 = − Σ_k p_k log p_k` over normalized spectrum `p = λ(ZZ^⊤)/tr(ZZ^⊤)` "measures how many directions the states occupy (Skean et al., 2025)."
- Sink handling: "A massive-activation token dominates this spectrum wherever it appears, turning the entropy into a measure of the sink rather than the representation (Queipo-de Llano et al., 2026). Since the spans the glance reads never contain that token, we drop the top-norm token before taking the spectrum."
- Figure 7 (median over 500 skills in render `r(s)`, sink token removed; left axis matrix entropy, right axis R@20 of read-out trained at each of six candidate depths): "The entropy climbs through the first two thirds of the depth, collapses from 4.01 to 1.83 across a single block, bottoms out at layer 44 of 64, and recovers toward the final layer."
- Identification: "Layer 44 is the output of block 45, roughly 70% of the way through the model. We set ℓ∗ = 44."
- Trained-scan check: "At each of six candidate depths (layers 32, 44, 55, 58, 60, 63) we train 𝑊𝑞 and 𝑊𝑠 under one frozen recipe and rank the full library for the validation queries. Layer 44 comes first on R@20 (Figure 7)."
- Zero-shot inversion: "Run zero-shot, the same comparison inverts. By raw cosine over span-pooled states of the same render on a 4,000-document library, layer 44 is the second-worst of the 34 depths we banked (R@20 .503, against .916 at layer 60), and the spread across depths is 44 points."
- Interpretation verbatim: "Embedding read-outs peak in the compression phase (Skean et al., 2025). Here they do so only through trained projections, as raw similarity cannot read the compressed states."

**Covers:** References tail (Skean through Zhuang) + Appendix A (Native read-outs that fail) + Appendix B (Layer selection, Figure 7, layers 32/44/55/58/60/63); planned Covers was "Related work and references" but chunk body contains only the above.
