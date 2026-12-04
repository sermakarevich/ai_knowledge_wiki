[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Skill Triggering (Table VII)
**In one sentence:** Skill triggering is the primary bottleneck to skill effectiveness — only Codex/GPT-5.5 activates skills consistently (40/40 audits), triggering is driven mainly by model capability rather than harness, and activation aligns closely with detection gains.
## Key points
- Only Codex/GPT-5.5 shows consistently high activation: skills triggered in all 40 audits, with 27 distinct skills used and 119 total skill reads.
- All other setups trigger skills sporadically or not at all: activations range from 0/40 to 13/40 audits, distinct skills used are at most 6 outside Codex/GPT-5.5, and total reads range from 0 to 31.
- Model capability is the primary driver: under the same Codex CLI and identical skill exposure, GPT-5.5 triggers in 40/40 audits while DeepSeek-V4-Pro triggers in 0/40.
- Harness choice has limited impact under a weaker model: DeepSeek-V4-Pro across different agent harnesses stays near zero activation (1/40, 0/40, 0/40).
- Activation aligns with effectiveness: the only universally-activated setup (Codex/GPT-5.5) is also the only one with large detection gains (+22.8% total score, +14.8% precision, +43.2% award), while sparse/no-activation setups show negligible or negative improvements.
- At most 27 of the 83 available skills are ever invoked in any setup, and a skill counts as activated only when its full content is explicitly read (e.g., loading SKILL.md) after only name/description metadata is exposed initially.
- Skill-load timing and mode vary: Codex/GPT-5.5, OpenCode/DeepSeek-V4-Pro, and Antigravity/Gemini-3.5-Flash load early (pre-analysis), OpenCode/GLM-5.1 loads late (after substantial code exploration); usage splits into single-skill mode vs. chained adaptive mode (e.g., blockchain-auditor → bridges → erc20 → precision-math → proxies in the 2024-03-taiko audit).
---
## Finding 8 context (trajectory shifts)
**Covers:** Section 8 opening / Table VII header region

Six of seven agent configurations exhibit statistically significant trajectory shifts in at least one of the semantic or behavioral views. Codex/GPT shows the strongest and most consistent effect, with p < 0.001 in both the semantic (p = 0.0002) and behavioral (p = 0.0002) views, indicating audit skills can reshape both reasoning content and execution actions. Claude/DeepSeek remains non-significant in both views.

> "Finding 8. Six of seven agent configurations exhibit statistically significant trajectory shifts in at least one of the semantic or behavioral views, indicating that audit skills induce measurable behavioral changes in most settings."

## Table VII: Skill triggering per setup
**Covers:** Table VII: Skill Triggering per Setup (% change from Table VI)

Columns per setup: audits with triggered skills (out of 40), number of distinct skills activated, total number of skill reads, and corresponding changes in detection effectiveness from Table VI (Total Score %, Prec. %, Award %).

| Agent / Model | Audits | Skills | Reads | Total % | Prec. % | Award % |
|---|---|---|---|---|---|---|
| Codex / GPT-5.5 | 40/40 | 27 | 119 | +22.8 | +14.8 | +43.2 |
| Antigravity / Gemini-3.5-Flash | 13/40 | 2 | 31 | +6.4 | −4.3 | +94.1 |
| OpenCode / GLM-5.1 | 3/40 | 6 | 7 | +13.9 | +7.4 | −25.6 |
| OpenCode / DeepSeek-V4-Pro | 1/40 | 2 | 2 | −8.8 | −3.3 | −93.1 |
| Claude / Opus-4.8 | 0/40 | 0 | 0 | +3.2 | −6.5 | −2.8 |
| Codex / DeepSeek-V4-Pro | 0/40 | 0 | 0 | −5.9 | −0.4 | −10.9 |
| Claude / DeepSeek-V4-Pro | 0/40 | 0 | 0 | −9.4 | −10.2 | −0.8 |

## B. Skill Triggering: measurement, volume, determinants, effectiveness
**Covers:** Section B. Skill Triggering (measurement method, trigger volume, determinants of activation, relation to effectiveness) + Fig. 11 invocation patterns

Measurement: in the RQ2 with-skills setting all skills are available but only their metadata (name and description) is exposed in the initial context as lightweight discovery signals; a skill's full instruction body loads only on explicit agent invocation via tool call, and a skill counts as activated only when its full content is explicitly read (e.g., loading SKILL.md).

Trigger volume: activation varies from none to all 40 audits; at most 27 of 83 available skills are invoked; total reads range 0–119; only Codex/GPT-5.5 is consistently high, all others sporadic or zero.

Determinants of activation: (i) same Codex CLI and identical skill exposure — GPT-5.5 triggers in all 40 audits whereas DeepSeek-V4-Pro triggers none, so instruction-following capability determines use; (ii) DeepSeek-V4-Pro across harnesses stays near zero, so harness choice has limited impact under a weaker model.

Relation to effectiveness: universal activation (Codex/GPT-5.5) coincides with the only large detection gains; sparse/no activation coincides with negligible or negative improvements, suggesting limited improvement in most settings comes from insufficient utilization rather than lack of skill utility.

> "Finding 9. Skill triggering is a primary bottleneck to its effectiveness: only one setup activates skills consistently across audits. Triggering is driven mainly by the model itself, while the agent harness has limited impact."

Invocation patterns (Fig. 11): trajectories normalized by fraction of elapsed tool calls share a six-stage backbone — instruction reading → directory exploration → scoped README inspection → code analysis → grep/trace/testing → report generation. Activation position: Codex/GPT-5.5, OpenCode/DeepSeek-V4-Pro, and Antigravity/Gemini-3.5-Flash load early (pre-analysis, before intensive code inspection); OpenCode/GLM-5.1 triggers only after substantial code exploration (delayed). Invocation pattern: single mode (one primary workflow skill throughout, e.g., Antigravity/Gemini-3.5-Flash and OpenCode/DeepSeek-V4-Pro) vs. chained mode (multiple skills across stages adapted to task context, e.g., Codex/GPT-5.5 and OpenCode/GLM-5.1); representative chained example from the 2024-03-taiko audit is "blockchain-auditor → bridges → erc20 → precision-math → proxies".

## C. Trajectory impact setup (beginning)
**Covers:** Section C. Trajectory Impact of Skill Invocation (opening representation definition)

Because skill invocation is implemented through tool calls, each execution trajectory is represented as an ordered timeline of tool-call events extracted from the structured session trace, preserving action order to localize skill activation and analyze subsequent tool-call sequences.
