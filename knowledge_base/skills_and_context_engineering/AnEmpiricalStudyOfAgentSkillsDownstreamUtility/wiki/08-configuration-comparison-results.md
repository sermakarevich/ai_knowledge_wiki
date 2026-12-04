[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Utility Differences among Skills Targeting the Same Capability (RQ2)
**In one sentence:** Relevance-ranked first-choice skills often underperform lower-ranked alternatives, but reranking by atomic-operation support raises first-choice pass rates by 4.35–5.80 percentage points across all three configurations.
## Key points
- Among 69 comparison groups (23 tasks × 3 configurations), 27 (39.13%) have different pass rates across the five marketplace candidates M1–M5.
- Under Qwen + OpenCode, marketplace candidates M1, M3, and M4 have lower overall pass rates than No-Skill (17.39%), only M2 (20.29%) exceeds it, and M5 (17.39%) ties it.
- In 16 of 69 comparison groups (23.19%), the first-choice candidate M1 has a lower pass rate than at least one lower-ranked candidate.
- Aggregated by rank, the highest-performing marketplace groups are M3 for GPT + Codex (43.48%), M4 for DeepSeek + OpenClaw (42.03%), and M2 for Qwen + OpenCode (20.29%) — never M1.
- The lab-unit-harmonization example shows M1 (medical-unit-converter) matches the topic but requires known source/target units, leaving unit identification, incomplete-record removal, notation normalization, and physiological-range checks to the agent.
- Reranking by atomic-operation support (MR1) improves over M1 by 4.35 pp under GPT + Codex (42.03% to 46.38%), 4.35 pp under DeepSeek + OpenClaw (40.58% to 44.93%), and 5.80 pp under Qwen + OpenCode (14.49% to 20.29%).
- Under Qwen + OpenCode, reranking turns the first choice from a loss relative to No-Skill (14.49% vs 17.39%) into a gain (20.29% vs 17.39%) with candidate set, skill content, and execution records unchanged.
---
## Benchmark pass rates by configuration
**Covers:** benchmark tables — No-Skill / Skill / M1–M5 and M1 / MR1 gain

| Configuration | No-Skill | Skill | M1 | M2 | M3 | M4 | M5 |
|---|---|---|---|---|---|---|---|
| GPT + Codex | 36.23 | 49.28 | 42.03 | 40.58 | 43.48 | 37.68 | 37.68 |
| DeepSeek + OpenClaw | 28.99 | 44.93 | 40.58 | 39.13 | 37.68 | 42.03 | 36.23 |
| Qwen + OpenCode | 17.39 | 18.84 | 14.49 | 20.29 | 14.49 | 15.94 | 17.39 |

| Configuration | No-Skill | Skill | M1 | MR1 | Gain (pp) |
|---|---|---|---|---|---|
| GPT + Codex | 36.23 | 49.28 | 42.03 | 46.38 | +4.35 |
| DeepSeek + OpenClaw | 28.99 | 44.93 | 40.58 | 44.93 | +4.35 |
| Qwen + OpenCode | 17.39 | 18.84 | 14.49 | 20.29 | +5.80 |

## 4.2 RQ2: Utility Differences among Skills Targeting the Same Capability
**Covers:** Section 4.2 framing

The chunk states the analysis first compares utility of alternative skills for the same task, then examines whether operation support improves candidate selection, and finally relates skill content and observed execution to authoring practices associated with utility differences.

## 4.2.1 Utility Differences among Alternative Skills
**Covers:** Section 4.2.1 — relevance vs downstream utility

Relevant skills for the same task do not provide equivalent downstream utility. Among the 69 comparison groups formed by 23 tasks and three configurations, 27 (39.13%) have different pass rates across the five marketplace candidates. Under Qwen + OpenCode, M1, M3, and M4 have lower overall pass rates than No-Skill, only M2 exceeds it, and M5 ties it. The chunk concludes: "Relevance to a task does not guarantee an improvement in task performance."

Higher relevance also need not translate into larger gains: in 16 of the 69 comparison groups (23.19%), M1 has a lower pass rate than at least one lower-ranked candidate. When aggregated by rank, the highest-performing marketplace groups are M3 (GPT + Codex), M4 (DeepSeek + OpenClaw), and M2 (Qwen + OpenCode). The chunk concludes that overall relevance ranking misses utility differences of this kind, leaving more useful candidates below the first choice.

> "Finding 2a: Relevance ranking overlooks Skills with higher downstream utility. Highly ranked candidates can match the task topic while leaving operations for the agent to implement."

The lab-unit-harmonization example: "A candidate can match the task topic while leaving key operations for the agent to supply. The original first choice for lab-unit-harmonization, M1 (medical-unit-converter), provides medical unit conversion, but its interface requires known source and target units. The task also requires removing incomplete records, normalizing scientific notation and decimal formats, and using physiological ranges to identify values requiring conversion. Using M1 still leaves the agent to implement unit identification and additional cleaning steps, and operational gaps of this kind are not fully reflected in the overall relevance ranking. Candidate selection also needs to distinguish the support provided from the steps the agent must supply."

## 4.2.2 Utility Gains from Atomic-operation Reranking
**Covers:** Section 4.2.2 — MR1 reranking results

Reranking by atomic operation support improves the overall utility of the first-choice skills in all three configurations. MR1, the first choice after reranking, improves pass rates over the original first choice M1 by 4.35, 4.35, and 5.80 percentage points under GPT + Codex, DeepSeek + OpenClaw, and Qwen + OpenCode, respectively. Under Qwen + OpenCode, the first-choice pass rate rises from 14.49% to 20.29%, turning a loss relative to No-Skill into a gain. The candidate set, skill content, and execution records remain unchanged. The chunk concludes: "This support information complements overall relevance judgments in identifying Skills with higher downstream utility."

**Covers:** benchmark-skill vs no-skill pass-rate comparison across configurations; RQ2 utility differences among same-capability skills and atomic-operation reranking gains (chunk pp. 8)
