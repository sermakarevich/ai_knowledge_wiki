> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Skills prevent common implementation pitfalls: manufacturing-fjsp-optimization
**In one sentence:** Curated Skills prevent naive constraint-ignoring and domain-knowledge failures, exemplified by manufacturing-fjsp-optimization rising from 0% to 55.6% pass rate (+55.6 pp) via encoded constraint propagation, objective formulation, and OR-Tools configuration.
## Key points
- Manufacturing flexible job-shop scheduling (FJSP) requires constraint-aware optimization with machine downtime windows; without Skills agents produced naive schedules ignoring maintenance constraints at 0% pass rate, with Skills 55.6% pass rate (+55.6 pp).
- The FJSP Skill outlined the constraint propagation approach, objective function formulation, and OR-Tools solver configuration that agents used to formulate and solve the problem in a subset of configurations.
- Qualitative failures persist without Skills: earthquake-plate-calculation passed 7/8 tests but computed 3,562 km vs expected 3,878 km (8.2% error, exceeding ±0.01 km tolerance) by using an incorrect plate boundary coordinate despite the correct Haversine formula.
- Incomplete and pipeline failures are common: shock-analysis-supply passed 6/9 tests but missed Penn World Tables employment/labor data, HP filter solver execution, and depreciation rate; gh-repo-analytics errored all 8 tests at fixture stage with "Missing /app/report.json".
- Specification and domain-knowledge violations occur: latex-formula-extraction produced 6 entries instead of 5 by including markdown headers, violating one-formula-per-line in `$$` delimiters; exceltable-in-ppt passed 6/8 but failed inverse-rate recomputation causing NaN propagation in embedded Excel dependencies.
- Skills bridge specific capability gaps: sales-pivot-analysis without Skills failed 10/23 tests with "list index out of range" on missing pivot objects, improving from 1.9% to 40.7% (+38.9 pp) with Office-specific programmatic pivot-table guidance.
- The 10 tasks with largest Skills impact average +67.0 percentage points improvement, ranging from +92.6 pp (llm-prefix-cache-replay, 1.9% to 94.4%) down to +55.6 pp (manufacturing-fjsp-optimization, 0.0% to 55.6%).
- Task-specific Skill invocation rates vary from 99.2% (Codex GPT-5.5, 259/261) to 46.4% (OpenHands Gemini 3.1 Flash Lite, 121/261), with resolution rates conditional on invocation detailed in Table 14.
---
## Manufacturing FJSP optimization pitfall
The flexible job-shop scheduling problem requires constraint-aware optimization with machine downtime windows. Without Skills, agents produced naive schedules ignoring maintenance constraints (0% pass rate). The curated Skill outlined the constraint propagation approach, objective function formulation, and OR-Tools solver configuration. With Skills, agents successfully formulated and solved the optimization problem in a subset of configurations (55.6% pass rate, +55.6 pp).
**Covers:** chunk lines 1–8

## J.2 Qualitative Failure Examples
Representative examples drawn from verifier test outputs across failed trajectories:
- **Quality Below Threshold: earthquake-plate-calculation.** Agent correctly identified target event, extracting latitude, longitude, magnitude, timestamp accurately (7/8 tests passed). Computed distance from nearest plate boundary was 3,562 km instead of expected 3,878 km — an 8.2% error exceeding the ±0.01 km tolerance. Applied correct Haversine formula but used incorrect plate boundary coordinate.
- **Incomplete Solution: shock-analysis-supply.** Structurally correct Excel workbook, 6 of 9 tests passed with sheet structures, formula templates, some data imports. Failed to: (1) populate employment/labor data from Penn World Tables (PWT), (2) execute HP filter optimization solver, (3) compute depreciation rate.
- **No Output Produced: gh-repo-analytics.** All 8 verifier tests errored at fixture stage with "Missing /app/report.json," meaning agent never created required output file; task requires local Gitea server interaction, cloning, analytics — multi-step pipeline where early-stage failure prevents downstream output.
- **Specification Violation: latex-formula-extraction.** Extracted LaTeX formulas from PDF but included markdown headers alongside formulas, producing 6 entries instead of required 5; specification required one formula per line wrapped in `$$` delimiters.
- **Domain Knowledge Gap: exceltable-in-ppt.** Correctly updated primary exchange rate cell in PowerPoint-embedded Excel table (6/8 tests passed) but failed to recompute inverse rates and dependent cells, producing NaN propagation; misunderstanding of Excel formula dependency cascade in embedded workbooks.
- **Skills transforming outcomes: sales-pivot-analysis.** Without Skills, Codex populated source data correctly but could not create Excel pivot tables (10/23 tests failed with "list index out of range" on missing pivot objects). With Skills, Skills provided Office-specific guidance for programmatic pivot table creation not discoverable independently. Latest aggregate improves from 1.9% to 40.7% (+38.9 pp).
**Covers:** chunk lines 9–49 (Section J.2)

## J.3 Tasks With Largest Skills Impact
Tasks require domain-specific procedural knowledge (e.g., cache behavior, intrusion detection, financial reporting schemas, scientific data processing pipelines, optimization, artifact conversion) well-suited to Skill documents. Average improvement for top-10 tasks is +67.0 percentage points. Table 13 uses latest fixed three-trial denominator (With Skills − No Skills):

| Task | No Skills | With Skills | ∆ |
|---|---|---|---|
| llm-prefix-cache-replay | 1.9% | 94.4% | +92.6 pp |
| dapt-intrusion-detection | 0.0% | 81.5% | +81.5 pp |
| sec-financial-report | 0.0% | 68.5% | +68.5 pp |
| flood-risk-analysis | 1.9% | 68.5% | +66.7 pp |
| protein-expression-analysis | 11.1% | 77.8% | +66.7 pp |
| earthquake-plate-calculation | 3.7% | 68.5% | +64.8 pp |
| software-dependency-audit | 1.9% | 61.1% | +59.3 pp |
| threejs-structure-parser | 0.0% | 59.3% | +59.3 pp |
| lake-warming-attribution | 5.6% | 61.1% | +55.6 pp |
| manufacturing-fjsp-optimization | 0.0% | 55.6% | +55.6 pp |

**Covers:** chunk lines 51–73 (Section J.3, Table 13)

## K Skill Invocation Rate
Counts include only task-specific Skills shipped under each task's environment/skills; harness-bundled Skills treated as part of harness. Table 14 counts require a task-bundled Skill:

| Harness | Model | Skill Invocation Rate | Invoked | Resolution Rate | Resolution \| Invoked |
|---|---|---|---|---|---|
| Codex | GPT-5.5 | 99.2% | 259/261 | 66.5% | 66.2% |
| OpenHands | GPT-5.5 | 92.0% | 240/261 | 67.3% | 68.4% |
| Gemini CLI | Gemini 3.1 Pro | 90.4% | 236/261 | 60.8% | 63.0% |
| OpenHands | Claude Sonnet 4.6 | 88.9% | 232/261 | 47.2% | 49.2% |
| OpenHands | Grok 4.3 | 84.7% | 221/261 | 41.7% | 46.1% |
| OpenHands | Claude Opus 4.8 | 83.9% | 219/261 | 54.1% | 54.5% |
| OpenHands | GLM 5.1 | 76.2% | 199/261 | 58.4% | 61.7% |
| OpenHands | Claude Opus 4.7 | 74.3% | 194/261 | 53.1% | 54.7% |
| OpenHands | MiniMax M2.7 | 70.5% | 184/261 | 34.9% | 40.9% |
| OpenHands | DeepSeek V4 Pro | 69.3% | 181/261 | 50.1% | 56.8% |
| OpenHands | MiniMax M3 | 68.6% | 177/258 | 53.0% | 54.6% |
| Claude Code | Opus 4.7 | 68.2% | 178/261 | 61.2% | 63.9% |
| OpenHands | DeepSeek V4 Flash | 64.4% | 168/261 | 44.7% | 49.8% |
| OpenHands | GPT-5.4 Mini | 62.5% | 163/261 | 41.4% | 45.6% |
| OpenHands | Kimi K2.6 | 57.9% | 151/261 | 54.0% | 57.3% |
| OpenHands | Gemini 3.5 Flash | 55.9% | 146/261 | 48.2% | 51.0% |
| OpenHands | Gemini 3.1 Pro | 54.0% | 141/261 | 52.8% | 68.7% |
| OpenHands | Gemini 3.1 Flash Lite | 46.4% | 121/261 | 20.1% | 29.8% |

**Covers:** chunk lines 75–100 (Section K, Table 14)

## L Token, Cost, and Time Efficiency
Reports token usage, per-trial cost, and agent wall-clock time for latest 18-configuration aggregate, computed from selected public result.json files (HF main + PR#11 fixed at a26b2100, across v0.1 and v1.1 submissions) over same healthy-first three-trial selection as main tables. Each trial records token counts and agent-execution timing; where provider is priced through LiteLLM runtime it also records per-trial cost in USD. Averages over selected trials with recorded usage or cost; cells with fewer than 20 usable trials suppressed.

### L.1 Token Usage and Cost by Configuration
Mean total tokens per trial (prompt + completion, as recorded by harness) and mean LiteLLM cost per trial, separately for no-Skills and curated-Skills conditions. Tok = mean total tokens per trial (thousands); $ = mean LiteLLM-computed cost per trial. "–" marks fewer than 20 usable trials or provider not priced through LiteLLM runtime. Claude Code counts are session-JSONL-derived and approximate.

| Harness | Model | No Skills Tok (K) | No Skills $ | Curated Skills Tok (K) | Curated Skills $ |
|---|---|---|---|---|---|
| OpenHands | GPT-5.5 | 1,197 | 1.73 | 1,267 | 1.67 |
| Gemini CLI | Gemini 3.1 Pro | 1,165 | – | 1,932 | – |
| OpenHands | GLM 5.1 | 2,371 | – | 2,117 | – |
| Codex | GPT-5.5 | 3,222 | 3.08 | 3,227 | 2.99 |
| Claude Code | Opus 4.7† | 4,332 | 5.21 | 6,425 | 6.74 |
| OpenHands | Claude Opus 4.7 | 1,771 | 10.99 | 1,094 | 6.37 |
| OpenHands | Claude Opus 4.8 | 2,914 | 22.70 | 2,432 | 14.02 |
| OpenHands | Gemini 3.1 Pro | 1,818 | 0.84 | 4,018 | 1.88 |
| OpenHands | MiniMax M3 | 4,718 | – | 4,404 | – |
| OpenHands | Gemini 3.5 Flash | 2,827 | 1.24 | 2,675 | 1.18 |
| OpenHands | Kimi K2.6 | 2,157 | – | 2,103 | – |
| OpenHands | DeepSeek V4 Pro | 1,832 | – | 1,687 | – |
| OpenHands | Claude Sonnet 4.6 | 1,834 | 12.34 | 2,874 | 10.15 |
| OpenHands | Grok 4.3 | 489 | – | 579 | – |
| OpenHands | DeepSeek V4 Flash | 1,923 | – | 2,449 | – |
| OpenHands | MiniMax M2.7 | 1,517 | – | 2,969 | – |
| OpenHands | GPT-5.4 Mini | 1,282 | 0.25 | 1,393 | 0.30 |
| OpenHands | Gemini 3.1 Flash Lite | 3,186 | 0.15 | 4,828 | 0.22 |

† Claude Code token counts are derived from session JSONL logs and are approximate (effective input includes cache-creation and cache-read tokens).

### L.2 Outcome and Runtime Diagnostics (truncated in chunk)
Chunk ends mid-table: "Table 16: Trial-level outcome distribution in the latest 18-configuration aggregate (N = 9,396 selected public trials), overall and by Skills condition. Attempted = a verifier-scored trial with reward 0; Runtime err. = no scored result (agent/harness/verifier error), counted as reward 0 in the main aggregate." followed by header row "Condition / n / Solved / Partial / Attempted / Runtime err." with no data rows present in chunk.
**Covers:** chunk lines 102–156 (Section L, Tables 15–16, Table 16 truncated)

**Covers:** chunk lines 1–156 (Sections FJSP pitfall + J.2 + J.3 Tables 13 + K Table 14 + L Tables 15–16 truncated)
