> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Reinforcement Learning for CLMs

**In one sentence:** Post-training Qwen3.5-9B with RL lets a Context Language Model (CLM) gain 13.7 points on BrowseComp-Plus to 42.5%, matching the trained summary harness at lower compute (1.34 vs 2.19 PFLOPs per question), while Suffix Cache Reuse (SCR) cuts serving re-prefill cost and the paper flags safety risks and future directions for editable context.

## Key points
- RL post-training uses Qwen3.5-9B on OpenResearcher with the reward from Section 4.2, evaluated on held-out BrowseComp-Plus (BCP).
- Before training, the CLM (28.8%) underperforms the summary harness (34.7%) by about six points, because the smaller model has limited context-management capability.
- After RL the CLM gains 13.7 points to 42.5%, matching the trained summary harness (42.1%).
- The CLM is cheaper after RL: 1.34 PFLOPs per question vs 2.19 for the trained summary harness (CLM before RL: 1.52; summary before RL: 4.01).
- Adding the efficiency reward further reduces inference cost without a clear accuracy loss, for both CLM and the summary harness.
- Suffix Cache Reuse (SCR) matches standard SGLang serving with 65.0% of its empirical prefix-reuse FLOPs on BCP (Qwen3.6-27B): 7.14 vs 10.98 PFLOPs per question, with the same 60.2% accuracy.
- SCR is not limited to CLMs: it also reduces re-prefilling when serving engines strip prior reasoning tokens from chat histories.
- The discussion warns that model-editable context is a new channel for persistent prompt injection, and proposes scaling CLM RL and distilling harnesses into CLMs.

---

## RL results on BrowseComp-Plus (Table 2)

Qwen3.5-9B, trained on OpenResearcher, evaluated on held-out BrowseComp-Plus. The RL checkpoint is selected on a held-out validation set.

| Method | Acc. (%) ↑ | PFLOPs / Q ↓ |
|---|---|---|
| Summary | 34.7 → 42.1 | 4.01 → 2.19 |
| CLM | 28.8 → 42.5 | 1.52 → 1.34 |

Quote: "Before training, CLM with Qwen3.5-9B underperforms the summary harness by six points due to the smaller model's limited context-management capabilities. After RL, it gains 13.7 points to 42.5%, matching the trained summary harness while using 1.34 versus 2.19 PFLOPs per question. Adding the efficiency reward further reduces inference cost without a clear loss in accuracy for either CLM or the summary harness." Full results and reward ablations are in Appendix F.

## (More) Efficient serving with Suffix Cache Reuse (Section 5.3, Figure 9)

- SCR effectively reduces cache re-prefilling, matching standard SGLang serving with 65.0% of its empirical prefix-reuse FLOPs on BCP.
- SCR also applies more generally: serving engines commonly strip prior reasoning tokens from chat histories, so subsequent preserved tokens get re-prefilled; SCR reduces this cost too.
- Appendix B covers SCR for hybrid models with interleaved full- and linear-attention layers, handling of multiple surviving post-edit spans, a decomposition of savings from reasoning-token stripping, and remaining opportunities in SGLang serving with SCR.

Figure 9 (BCP, Qwen3.6-27B):

| | Standard SGLang | Suffix Cache Reuse |
|---|---|---|
| Task accuracy (%) | 60.2 | 60.2 |
| PFLOPs per question (prefix-reuse) | 10.98 | 7.14 |

Server-side compute decomposition, % of prompt tokens measured:

| Scope | Method | Prefix-cache hit | Reused by SCR | Prefilled |
|---|---|---|---|---|
| All turns | Standard SGLang | 72.9 | – | 27.1 |
| All turns | Suffix Cache Reuse | 73.9 | 7.8 | 18.3 |
| Edited turns | Standard SGLang | 24.2 | – | 75.8 |
| Edited turns | Suffix Cache Reuse | 29.9 | 28.2 | 41.8 |

(The figure text was extracted from a chart; the column assignment above follows the bar order in the legend.)

## Discussion and future work (Section 6)

**Safety implications of a model-editable context.** Write access to live context enables flexible on-the-fly management but creates new safety challenges. Editable context can become another channel through which prompt injections or self-generated instructions persist across turns. Recent work observed this in compaction summaries, including a model inserting unauthorized instructions into its own summary that later affected task behavior (OpenAI, 2026b). Future work should characterize these attack surfaces and develop defenses that keep the flexibility while maintaining integrity.

**Future directions.**
- Scale CLM RL so CLMs can explore and learn effective context-management strategies.
- Build a harness-to-CLM pipeline that distills strategies from existing harnesses into CLMs.
- Motivation: standard LMs only map input tokens to next-token distributions, while harnesses determine how the context is constructed and updated. Many harness operations are context transformations, so they could be translated into CLM actions and eventually internalized into weights. Harnesses act as "a form of procedural memory or task-specific skill that can be developed externally and later absorbed by CLMs for more general use."

## Acknowledgments and references

Thanks to Sewon Min, Steven Zijian Chen, Ilia Kulikov and Mickel Liu. Funded by the Singapore National Research Foundation and National AI Group (AI Visiting Professorship Programme, AIVP-2024-001) and the AI2050 program at Schmidt Sciences. The chunk begins the reference list (GEPA, Arora & Zanette on efficient reasoning, Cursor's self-summarization blog and Composer 2 report, BrowseComp-Plus, Prompt Cache, EPIC, Memento, and others).

**Covers:** RL results paragraph and Table 2 (page 9 start), Section 5.3 with Figure 9, Section 6 Discussion and Future Work, Acknowledgments, start of References.
