> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# RQ2 Summary: Audit-Skill Effectiveness
**In one sentence:** Audit-skill effectiveness is driven primarily by backend model capability rather than agent harness design, helping flagship models but turning marginal or negative under the weaker DeepSeek-V4-Pro backend.
## Key points
- Under flagship models, audit skills consistently improve Detect Score with 3.2%–22.8% relative gains, while effects on Disclosure Precision and Award are more limited and configuration-dependent.
- Codex/GPT-5.5 is the strongest case, improving detection effectiveness while reducing both token cost and runtime.
- Audit skills introduce non-uniform computational overhead rather than uniformly increasing cost, with runtime decreases of Claude/Opus-4.8 −28.73% and OpenCode/GLM-5.1 −11.85% alongside token-cost changes including +11.88% and OpenCode/GLM-5.1 +39.73% in the reported fragment.
- Under strong flagship models such as Codex/GPT-5.5, audit skills can substantially improve detection effectiveness with no extra computational overhead.
- Under the weaker DeepSeek-V4-Pro backend, skill benefits become marginal or negative, suggesting limited standalone effectiveness when the underlying model cannot discover, interpret, and apply skills.
- In the controlled same-backend ablation using DeepSeek-V4-Pro as the unified backend for three harnesses, observed skill effects become negative across harnesses, ranging from -5.9% to -9.4%.
- Under the fixed DeepSeek-V4-Pro backend, different agent harnesses show similar effectiveness with a consistent downward with-skills trend and variations generally within 11%, indicating harness design has limited impact once model capability is controlled.
---
## Finding 6: flagship-model effectiveness and overhead
**Covers:** RQ2 summary / Finding 6 and Fig. 9 context

> "Finding 6. Under flagship models, audit skills consistently improve Detect Score (3.2%–22.8% relative gains), while their effects on Disclosure Precision and Award are more limited and configuration-dependent."

> "They also introduce non-uniform computational overhead."

> "Codex/GPT-5.5 is the strongest case, improving detection effectiveness while reducing both token cost and runtime."

Reported cost fragment in chunk:

| Configuration | Token-cost change | Runtime change |
|---|---|---|
| Claude/Opus-4.8 | +11.88% in fragment ("4.8 +11.88%") | −28.73% |
| OpenCode/GLM-5.1 | +39.73% | −11.85% |

Interpretation stated in chunk: "This suggests that skill invocation changes execution patterns rather than uniformly increasing cost."

Fig. 9 context in chunk: "Fig. 9: Detection cost under the DeepSeek-V4-Pro setting." with "(a) Average token cost." and "(b) Average runtime." for "Claude Code (DeepSeek)", "Codex (DeepSeek)", "OpenCode (DeepSeek)".

## RQ2 takeaway: model capability over harness
**Covers:** RQ2 Summary paragraph

> "RQ2 Summary: Audit-skill effectiveness is driven primarily by backend model capability rather than agent harness design."

> "Under strong flagship models such as Codex/GPT-5.5, audit skills can substantially improve detection effectiveness with no extra computational overhead."

> "In contrast, under the weaker DeepSeek-V4-Pro backend, their benefits become marginal or negative."

> "These results suggest that audit skills have limited standalone effectiveness when the underlying model is not capable enough to discover, interpret, and apply them."

## Ablation study under the same weaker backend model
**Covers:** §V-C controlled ablation / Table VI same-backend setting

Purpose stated in chunk: "To better understand the uneven effectiveness of audit skills under native flagship configurations in §V-B, we conduct a controlled ablation to separate the effect of backend model capability from that of agent harness design."

Setup stated in chunk: "As shown in the same-backend setting of Table VI, we use the weaker yet cost-effective DeepSeek-V4-Pro as a unified backend for the three evaluated harnesses that support configurable model backends."

### Model factor
**Covers:** Model Factor comparison vs native flagship setting

> "Compared with the native flagship setting, the weaker backend model setting substantially weakens the effect of audit skills."

> "Across the three harnesses, the observed skill effects become negative, ranging from -5.9% to -9.4%."

> "This suggests that backend model capability is a key determinant of whether agents can effectively leverage audit skills."

| Setting | Observed skill effect |
|---|---|
| Three harnesses on unified DeepSeek-V4-Pro backend | Negative, -5.9% to -9.4% |

### Agent factor
**Covers:** Agent Factor under fixed DeepSeek-V4-Pro backend

> "Under the fixed DeepSeek-V4-Pro backend, different agent harnesses exhibit similar effectiveness."

> "The with-skills condition also produces a consistent downward trend across harnesses, with variations generally within 11%."

> "This suggests that, once model capability is controlled, harness design has limited impact on audit-skill effectiveness."
