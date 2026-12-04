[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Table 10 consolidates the latest aggregate results
**In one sentence:** Table 10 consolidates the latest aggregate results across 18 model–harness configurations showing curated Skills improve performance by +16.6 pp on average (25.5% normalized gain), with OpenHands + GPT-5.5 highest at 67.3% and complete 261/261 coverage per condition.
## Key points
- Table 10 covers 18 model–harness configurations scored on a fixed 87 × 3 trial frame per condition, consistent with task-macro scoring, with n reporting public coverage.
- Curated Skills improve performance by +16.6 pp on average (range +4.1 to +25.7 pp), corresponding to a normalized gain of 25.5%.
- OpenHands + GPT-5.5 achieves the highest absolute with-Skills pass rate at 67.3% (No Skills 51.5%, ∆ +15.8 pp, g 32.6%).
- OpenHands + GLM 5.1 shows the largest absolute improvement (+25.7 pp, 32.7% → 58.4%), while Gemini CLI + Gemini 3.1 Pro has the highest normalized gain (38.7%, 36.0% → 60.8%).
- The current public snapshot is complete for all 18 configurations at 261/261 files per condition (4,698/4,698 mean).
- Figure 14 breaks the same aggregate down by model family in the time–performance plane (mean agent wall-clock per task): every family improves with curated Skills, none at a material time cost.
- The auxiliary failure-mode snapshot (Tables 11–12) uses a healthy-first diagnostic selection over the full 9,396-slot frame, with pooled outcome distributions ordered by solved rate.
---
## Table 10: Comprehensive latest results
**Covers:** Table 10 aggregate across 18 model–harness configurations

Scores are computed on the fixed 87 × 3 trial frame per condition, consistent with the task-macro scoring used in the main text; the n column reports current public coverage. Pass rates use a fixed 87 × 3 denominator per condition; ∆ is curated-Skills improvement and g is normalized gain. Models are ordered by with-Skills pass rate; n reports selected no-Skills / curated-Skills result files.

| Harness | Model | No Sk. | With Sk. | ∆ (pp) | g (%) | n |
|---|---|---:|---:|---:|---:|---|
| OpenHands | GPT-5.5 | 51.5 | 67.3 | +15.8 | 32.6 | 261/261 |
| Codex | GPT-5.5 | 46.8 | 66.5 | +19.7 | 37.0 | 261/261 |
| Claude Code | Opus 4.7 | 43.0 | 61.2 | +18.2 | 31.9 | 261/261 |
| Gemini CLI | Gemini 3.1 Pro | 36.0 | 60.8 | +24.8 | 38.7 | 261/261 |
| OpenHands | GLM 5.1 | 32.7 | 58.4 | +25.7 | 38.1 | 261/261 |
| OpenHands | Claude Opus 4.8 | 45.7 | 54.1 | +8.4 | 15.5 | 261/261 |
| OpenHands | Kimi K2.6 | 33.4 | 54.0 | +20.6 | 31.0 | 261/261 |
| OpenHands | Claude Opus 4.7 | 42.1 | 53.1 | +11.1 | 19.1 | 261/261 |
| OpenHands | MiniMax M3 | 29.7 | 53.0 | +23.3 | 33.2 | 261/261 |
| OpenHands | Gemini 3.1 Pro | 33.8 | 52.8 | +19.0 | 28.7 | 261/261 |
| OpenHands | DeepSeek V4 Pro | 26.9 | 50.1 | +23.2 | 31.8 | 261/261 |
| OpenHands | Gemini 3.5 Flash | 41.1 | 48.2 | +7.1 | 12.1 | 261/261 |
| OpenHands | Claude Sonnet 4.6 | 33.5 | 47.2 | +13.6 | 20.5 | 261/261 |
| OpenHands | DeepSeek V4 Flash | 27.5 | 44.7 | +17.2 | 23.7 | 261/261 |
| OpenHands | Grok 4.3 | 22.8 | 41.7 | +18.8 | 24.4 | 261/261 |
| OpenHands | GPT-5.4 Mini | 29.9 | 41.4 | +11.5 | 16.4 | 261/261 |
| OpenHands | MiniMax M2.7 | 18.1 | 34.9 | +16.8 | 20.5 | 261/261 |
| OpenHands | Gemini 3.1 Flash Lite | 16.0 | 20.1 | +4.1 | 4.9 | 261/261 |
| Mean |  | 33.9 | 50.5 | +16.6 | 25.5 | 4698/4698 |

## Key observations
**Covers:** Key observations below Table 10

- "Curated Skills improve performance by +16.6 pp on average (range: +4.1 to +25.7 pp), corresponding to a normalized gain of 25.5%."
- "OpenHands + GPT-5.5 achieves the highest absolute pass rate (67.3%) with Skills."
- "OpenHands + GLM 5.1 shows the largest absolute improvement (+25.7 pp), while Gemini CLI + Gemini 3.1 Pro has the highest normalized gain (38.7%)."
- "The current public snapshot is complete for all 18 model–harness configurations."

## Figure 14: Per-family time–performance shift
**Covers:** Figure 14 time–performance plane

Figure 14 breaks the same aggregate down by model family in the time–performance plane (mean agent wall-clock per task; measurement details in Appendix L.4): "every family improves with curated Skills, none at a material time cost." Caption: "Per-family shift from no Skills (hollow) to curated Skills (solid) in the time–performance plane; gray shows the remaining fleet." Axes: Resolution Rate (%) vs Mean agent wall-clock per task (minutes, log scale).

## Auxiliary Failure-Mode Snapshot (I.1)
**Covers:** Appendix I.1, Tables 11–12

Table 11: Failure mode distribution by condition in the latest healthy-first diagnostic selection. Fail Rate uses the fixed 4,698-slot condition denominator; mode shares are percentages of that condition's selected non-solved trials. The selected public coverage spans the full 9,396-slot frame.

| Condition | Fail Rate | Timeout | Execution | Coherence | Verification |
|---|---:|---:|---:|---:|---:|
| No Skills | 66.1% | 1.9% | 0.0% | 7.9% | 90.3% |
| With Skills | 49.5% | 3.1% | 0.0% | 9.1% | 87.8% |

Table 12: Outcome distribution by configuration (both Skills conditions pooled; % of each configuration's selected trials). Ordered by solved rate.

| Harness | Model | Solved | Partial | Attempted | Runtime err. |
|---|---|---:|---:|---:|---:|
| OpenHands | GPT-5.5 | 55.2% | 6.5% | 38.3% | 0.0% |
| Codex | GPT-5.5 | 52.9% | 5.6% | 41.6% | 0.0% |
| Claude Code | Opus 4.7 | 49.0% | 5.4% | 45.6% | 0.0% |
| Gemini CLI | Gemini 3.1 Pro | 48.1% | 0.6% | 51.3% | 0.0% |
| OpenHands | Claude Opus 4.8 | 47.3% | 4.2% | 48.5% | 0.0% |
| OpenHands | Claude Opus 4.7 | 43.9% | 5.7% | 50.4% | 0.0% |
| OpenHands | Gemini 3.1 Pro | 42.9% | 0.8% | 56.3% | 0.0% |
| OpenHands | Gemini 3.5 Flash | 41.6% | 5.6% | 52.9% | 0.0% |
| OpenHands | GLM 5.1 | 41.4% | 6.1% | 52.5% | 0.0% |
| OpenHands | Kimi K2.6 | 40.6% | 5.6% | 51.9% | 1.9% |
| OpenHands | MiniMax M3 | 38.9% | 5.4% | 55.7% | 0.0% |
| OpenHands | Claude Sonnet 4.6 | 38.3% | 4.2% | 47.7% | 9.8% |
| OpenHands | DeepSeek V4 Pro | 35.4% | 6.5% | 56.7% | 1.3% |
| OpenHands | GPT-5.4 Mini | 33.0% | 5.7% | 61.3% | 0.0% |
| OpenHands | DeepSeek V4 Flash | 32.8% | 6.7% | 60.0% | 0.6% |
| OpenHands | Grok 4.3 | 30.1% | 5.7% | 64.2% | 0.0% |
| OpenHands | MiniMax M2.7 | 23.9% | 5.6% | 69.2% | 1.3% |
| OpenHands | Gemini 3.1 Flash Lite | 15.9% | 5.6% | 78.5% | 0.0% |

## Task-Level Case Studies (J / J.1 success cases)
**Covers:** Appendix J intro and J.1 success case studies

"The following task-level audits use verifier-scored pass/fail outcomes to illustrate how curated Skills change agent behavior. They are qualitative supplements to the aggregate pass-rate tables above." Representative examples where curated Skills transformed outcomes from failure to success:

- "Skills bridge domain-specific API gaps: sales-pivot-analysis. Without Skills, evaluated agents rarely solved this task, which requires creating Excel pivot tables programmatically from population and income data. Agents consistently loaded the data correctly but failed at pivot table creation — Codex attempted manual DataFrame reshaping instead of using openpyxl's pivot table API, producing structurally incorrect output (10/23 tests failed with 'list index out of range' on missing pivot objects). With Skills providing step-by-step guidance for the openpyxl pivot table workflow, average pass rate rises from 1.9% to 40.7% (+38.9 pp)."
- "Skills provide critical data processing pipelines: flood-risk-analysis. This task requires identifying flood-risk stations from USGS streamflow data using return period estimation. Without Skills, agents attempted ad-hoc statistical approaches — e.g., simple threshold-based detection or incorrect distribution fitting — achieving only 1.9% pass rate. The curated Skill specified the Log-Pearson Type III distribution, the standard USGS methodology for flood frequency analysis, including the exact scipy function calls and parameter interpretation. With Skills, pass rate rose to 68.5% (+66.7 pp), with many configurations correctly applying the USGS-standard methodology."
- "Skills encode regulatory knowledge: sec-financial-report. Analyzing hedge fund activities from SEC 13F filings requires understanding specific regulatory formats, CIK lookup procedures, and filing comparison methodology. Without Skills, no model could complete the task (0% pass rate) — agents either failed to locate the correct filings or misinterpreted the tabular data format." The curated Skill documented the SEC EDGAR API endpoints, 13F-HR filing structure, and cross-quarter comparison methodology. "With Skills, pass rate reached 68.5% (+68.5 pp)."
