> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Encoder Reranker Hit@1 Hit@3 Hit@5 Hit@10
**In one sentence:** The compact 1.2B SkillRouter pipeline reaches .641 Hit@1 on the 256-query SkillBench-Supp transfer check (edging the 16B Qwen3 base at .637), the 8B recipe reaches .730 Hit@1, and routing gains transfer to +1.78pp/+2.33pp agent success at 5.8× lower latency.
## Key points
- SkillBench-Supp is a 256 single-label query transfer check over a 77K-skill pool with 100 GT skills, built with Claude Sonnet queries and 30 pool-selected GT skills held out from training.
- The compact 1.2B pipeline (SR-Emb-0.6B × SR-Rank-0.6B) reaches .641 Hit@1, .746 Hit@3, .781 Hit@5, .809 Hit@10, .840 Hit@20, and .699 MRR@10, edging the 16B Qwen3 base pipeline (.637 Hit@1) without re-tuning.
- The 8B SkillRouter recipe (SR-Emb-8B × SR-Rank-8B) reaches .730 Hit@1, .828 Hit@3, .859 Hit@5, .895 Hit@10, .910 Hit@20, and .784 MRR@10.
- Downstream, SkillRouter improves average agent task success by +1.78pp (top-1) and +2.33pp (top-10), recovering ~71–73% of the no-skill→gold-skill uplift versus 59–61% for the base router.
- Top-1 and top-10 yield similar overall success (~27.6–27.8%), suggesting diminishing returns from expanding the shortlist beyond a quality threshold.
- The benefit is larger for stronger agents (Claude Sonnet/Opus 4.6: +3.22pp average) than for glm-5 and Kimi-K2.5 (+0.89pp).
- The 1.2B pipeline serves at 495.8 ms median latency — 5.8× faster than the 16B base pipeline while using 15.8% less GPU memory.
---
## Retrieve-and-rerank results (Table 7)
**Covers:** Table 7 caption and rows (SkillBench-Supp, 256 queries, 77K pool)

| Encoder | Reranker | Hit@1 | Hit@3 | Hit@5 | Hit@10 | Hit@20 | MRR@10 |
|---|---|---|---|---|---|---|---|
| Qwen3-Emb-0.6B | Qwen3-Rank-0.6B | .516 | .664 | .707 | .781 | .812 | .603 |
| Qwen3-Emb-8B | Qwen3-Rank-8B | .637 | .762 | .801 | .852 | .863 | .707 |
| SR-Emb-0.6B | Qwen3-Rank-0.6B | .574 | .707 | .762 | .805 | .828 | .652 |
| SR-Emb-0.6B | SR-Rank-0.6B | .641 | .746 | .781 | .809 | .840 | .699 |
| SR-Emb-8B | Qwen3-Rank-8B | .699 | .816 | .855 | .895 | .914 | .764 |
| SR-Emb-8B | SR-Rank-8B | .730 | .828 | .859 | .895 | .910 | .784 |

> "Table 7: SkillBench-Supp retrieve-and-rerank results on 256 single-label queries over a 77K pool. The compact 1.2B tuned pipeline (highlighted) reaches the highest Hit@1 among non-scaling configurations, while gray rows show 8B-component scaling variants. Bold and underlined values denote the best and second-best non-scaling results. Checkpoints are transferred without re-tuning."

## Supplementary benchmark validation (§5.4)
**Covers:** §5.4

- SkillBench-Supp has "100 GT skills from three sources and 256 single-label LLM-generated evaluation queries over a 77K-skill pool."
- "Query generation uses Claude Sonnet rather than the GPT-4o-mini training generator, with different prompts and source mix; the 30 pool-selected GT skills are explicitly held out from training, and functionally equivalent pool entries are filtered before evaluation."
- "Using the same checkpoints without re-tuning, the compact 1.2B SKILLROUTER pipeline edges out the 16B Qwen3 base pipeline on Hit@1 (.641 vs. .637), while the 8B recipe reaches .730."

## Downstream end-to-end agent evaluation (§5.5, Table 8)
**Covers:** §5.5 and Table 8 (75-task core set, natural pool, 3 trials × 4 agents)

- Four coding agents — "Kimi-K2.5 (Kimi Team, 2026), glm-5 (Z.AI, 2026), Claude Sonnet 4.6, and Claude Opus 4.6 (Anthropic, 2026)—run inside the Claude Code harness (Anthropic, 2025) with a 1200 s timeout."
- "The harness injects each retrieved skill's name and description into the agent context, and task setup and success criteria follow SkillsBench (Li et al., 2026b)."
- "Across both top-1 and top-10 settings, SKILLROUTER improves average task success over the strongest base router (+1.78pp and +2.33pp, respectively), recovering about 71–73% of the no-skill→gold-skill uplift compared with 59–61% for the base router."

| Skill Condition | Router / Source | Top-K | Single Success | Multi Success | Overall Success |
|---|---|---|---|---|---|
| No skills | None | – | 12.50% | 16.01% | 14.89% |
| Gold skills | Oracle ground-truth | GT | 30.90% | 33.50% | 32.67% |
| Retrieved skills | Qwen3-Emb-8B × Qwen3-Rank-8B | 1 | 26.74% | 25.33% | 25.78% |
| Retrieved skills | SR-Emb-0.6B × SR-Rank-0.6B | 1 | 29.86% | 26.47% | 27.56% |
| Retrieved skills | Qwen3-Emb-8B × Qwen3-Rank-8B | 10 | 20.49% | 27.78% | 25.45% |
| Retrieved skills | SR-Emb-0.6B × SR-Rank-0.6B | 10 | 26.04% | 28.60% | 27.78% |

> "Table 8: End-to-end agent evaluation on the 75-task core set using skills from the natural pool (without Hard-tier distractors). Results average over 3 trials × 4 coding agents. Gold skills are oracle upper bounds."

- "Both top-1 and top-10 yield similar overall success (∼27.6–27.8%), suggesting diminishing returns from expanding the shortlist beyond a quality threshold."
- "The benefit is more pronounced for stronger agents: Claude Sonnet/Opus 4.6 show an average +3.22pp gain, while glm-5 and Kimi-K2.5 show +0.89pp, consistent with a ceiling on routing utility for agents that cannot fully exploit correctly routed skills."

## Serving efficiency (§5.6)
**Covers:** §5.6 (80 timed queries, 274–5109 characters)

> "On a real-pool GPU serving benchmark over 80 timed queries (274–5109 characters), the 1.2B SKILLROUTER pipeline serves the online query path at 495.8 ms median latency—5.8× faster than the 16B base pipeline while using 15.8% less GPU memory (Appendix I)."

## Related work (§6), Conclusion (§7), Limitations
**Covers:** §6–7 plus Limitations paragraph

- Tool-retrieval context spans "fixed tool sets to large API repositories" and ToolRet's "7.6K retrieval tasks over 43K heterogeneous tools"; the chunk states "architectural novelty is not our claim" for the "standard bi-encoder/cross-encoder architecture."
- Conclusion claims: "removing body text causes 37–44pp drops," a "compact 1.2B body-aware retrieve-and-rerank pipeline reaches 74.0% Hit@1, competitive with the strongest 16B base pipeline at 5.8× lower latency," and "false-negative filtering and listwise loss are essential in homogeneous skill pools."
- Limitations: "The 75-query core is small; LLM-generated SkillBench-Supp is a transfer check, not broader human validation. Downstream results cover four agents under one budget without significance testing; FC@10 and top-10 success are distinct metrics."

**Covers:** Table 7, §5.4 Supplementary benchmark validation, §5.5 Downstream end-to-end agent evaluation with Table 8, §5.6 Serving efficiency, §6 Related work, §7 Conclusion and Limitations (chunk pp. 9–11)
