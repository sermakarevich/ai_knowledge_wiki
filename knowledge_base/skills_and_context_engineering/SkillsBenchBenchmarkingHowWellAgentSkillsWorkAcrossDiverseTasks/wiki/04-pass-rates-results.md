> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Table 2 Pass Rates: No-Skills vs Curated-Skills
**In one sentence:** Across 18 model–harness configurations on the 87-task set, curated Skills raise the mean pass rate from 33.9% to 50.5% (+16.6 pp, 25.5% normalized gain), with every configuration improving but the size of the gain depending on harness and domain.
## Key points
- Mean pass rate rises from 33.9% without Skills to 50.5% with curated Skills, an absolute gain of +16.6 pp and a macro-averaged normalized gain of 25.5%.
- All 18 configurations improve with curated Skills, ranging from +4.1 pp (Gemini 3.1 Flash Lite: 16.0% → 20.1%) to +25.7 pp (GLM 5.1: 32.7% → 58.4%).
- The top curated-Skills pass rates are OpenHands + GPT-5.5 at 67.3% (+15.8 pp, g 32.6%) and Codex + GPT-5.5 at 66.5% (+19.7 pp, g 37.0%).
- Harness choice changes how the same model uses Skills: GPT-5.5 reaches 67.3% in OpenHands vs 66.5% in Codex; Gemini 3.1 Pro reaches 60.8% in Gemini CLI vs 52.8% in OpenHands; Claude Opus 4.7 reaches 61.2% in Claude Code vs 53.1% in OpenHands.
- Skill discovery is usually not the bottleneck: high task-specific Skill Invocation Rate does not guarantee high resolution, so remaining failures often occur after task-Skill access.
- Self-generated Skills underperform curated ones on the same three dedicated-harness configurations (−8.1 pp on Claude Code + Opus 4.7, −11.3 pp on Codex + GPT-5.5, −11.5 pp on Gemini CLI + Gemini 3.1 Pro) while curated Skills add +18.2 to +24.8 pp there.
- Domain gains vary widely: Natural Science +28.8 pp (42.0% → 70.8%, N=14) benefits most while Mathematics & OR +9.7 pp (45.7% → 55.4%, N=8) benefits least, with all eight domains showing a positive aggregate delta.
---
## Table 2: pass rates, absolute and normalized gains
**Covers:** Table 2 caption and 18-configuration results, 87 × 3 trial frame

> "Table 2: Pass rates (%), absolute gain (∆, pp), and normalized gain (g, %) across the latest 87-task no-Skills vs. curated-Skills aggregate. ∆ and g are computed at full precision; configurations are ordered by Curated-Skills pass rate. The Mean-row g macro-averages per-configuration normalized gains rather than recomputing g from the mean pass rates. Each pass cell uses the fixed 87 × 3 trial frame; per-cell public coverage is reported in Appendix I. Differences from rounded Pass cells may differ by ±0.1 pp."

| Harness | Model | No Sk. Pass | Curated Skills Pass | ∆ (pp) | g (%) |
|---|---|---|---|---|---|
| OpenHands | GPT-5.5 | 51.5 | 67.3 | +15.8 | 32.6 |
| Codex | GPT-5.5 | 46.8 | 66.5 | +19.7 | 37.0 |
| Claude Code | Opus 4.7 | 43.0 | 61.2 | +18.2 | 31.9 |
| Gemini CLI | Gemini 3.1 Pro | 36.0 | 60.8 | +24.8 | 38.7 |
| OpenHands | GLM 5.1 | 32.7 | 58.4 | +25.7 | 38.1 |
| OpenHands | Claude Opus 4.8 | 45.7 | 54.1 | +8.4 | 15.5 |
| OpenHands | Kimi K2.6 | 33.4 | 54.0 | +20.6 | 31.0 |
| OpenHands | Claude Opus 4.7 | 42.1 | 53.1 | +11.1 | 19.1 |
| OpenHands | MiniMax M3 | 29.7 | 53.0 | +23.3 | 33.2 |
| OpenHands | Gemini 3.1 Pro | 33.8 | 52.8 | +19.0 | 28.7 |
| OpenHands | DeepSeek V4 Pro | 26.9 | 50.1 | +23.2 | 31.8 |
| OpenHands | Gemini 3.5 Flash | 41.1 | 48.2 | +7.1 | 12.1 |
| OpenHands | Claude Sonnet 4.6 | 33.5 | 47.2 | +13.6 | 20.5 |
| OpenHands | DeepSeek V4 Flash | 27.5 | 44.7 | +17.2 | 23.7 |
| OpenHands | Grok 4.3 | 22.8 | 41.7 | +18.8 | 24.4 |
| OpenHands | GPT-5.4 Mini | 29.9 | 41.4 | +11.5 | 16.4 |
| OpenHands | MiniMax M2.7 | 18.1 | 34.9 | +16.8 | 20.5 |
| OpenHands | Gemini 3.1 Flash Lite | 16.0 | 20.1 | +4.1 | 4.9 |
| Mean | | 33.9 | 50.5 | +16.6 | 25.5 |

## Finding 3: harness mediates realized benefit
**Covers:** Finding 3

> "Finding 3: Harness choice materially changes how the same model uses Skills."

- GPT-5.5 reaches 67.3% with Skills in OpenHands and 66.5% in Codex; Gemini 3.1 Pro reaches 60.8% in Gemini CLI but 52.8% in OpenHands; Claude Opus 4.7 reaches 61.2% in Claude Code and 53.1% in OpenHands.
- "Skills are therefore not merely extra context: the harness's discovery, prompting, execution, and tool-use loop mediate realized benefit."
- Appendix I reports the per-configuration public-trial counts.

## Finding 4 and Figure 5: invocation vs resolution
**Covers:** Figure 5 caption and Finding 4

> "Figure 5: Task-specific Skill Invocation Rate alongside resolution rates. Left axis: stacked resolution-rate bars (no-Skills baseline plus curated-Skills lift). Right axis: adjacent hatched Skill Invocation Rate bars. Open/filled circles mark 95% CIs for no-Skills/with-Skills resolution rates; black diamonds mark invocation-rate CIs."

> "Finding 4: Skill discovery is usually not the bottleneck."

- Figure 5 separates harness-bundled Skills, treated as part of the harness, from task-specific Skills shipped with each benchmark task.
- A curated-Skills trial counts when its trajectory reads or invokes a Skill under that task's environment/skills.
- "High Skill Invocation Rate does not guarantee high resolution, so the remaining failures often occur after task-Skill access. Exact counts are in Appendix K."

## Self-generated Skills do not substitute for curated ones
**Covers:** self-generated condition on three dedicated-harness configurations

- On the three dedicated-harness configurations an additional self-generated condition is evaluated: the agent first authors skill packs with Anthropic's skill-creator, then solves each task with only those packs (Appendix D.6).
- Self-generated Skills land below the no-Skills baseline on all three configurations (−8.1 pp on Claude Code + Opus 4.7, −11.3 pp on Codex + GPT-5.5, −11.5 pp on Gemini CLI + Gemini 3.1 Pro), while curated Skills add +18.2 to +24.8 pp on the same configurations.
- "A trajectory audit attributes the deficit to generated packs the solver never discovers, creator-side authoring that displaces solver work, and confidently wrong pack content when the skills are used (Appendix D.6.1)."

## Table 3 and Finding 5: domain-level heterogeneity
**Covers:** Table 3 caption and Finding 5 (Section 5.1.2)

> "Table 3: Skills efficacy (%) by domain across the latest 87-task benchmark set. N is the number of tasks per domain. Pass rates use a fixed three-trial denominator within each (condition, config, task), then macro-average across tasks and 18 model–harness configurations; all domains show positive aggregate delta."

| Domain | N | No Skills | With Skills | ∆abs |
|---|---|---|---|---|
| Natural Science | 14 | 42.0% | 70.8% | +28.8 |
| Media & Content Production | 5 | 23.3% | 47.4% | +24.1 |
| Cybersecurity | 7 | 29.5% | 48.4% | +18.9 |
| Industrial & Physical Systems | 14 | 23.9% | 39.6% | +15.7 |
| Finance & Economics | 9 | 19.1% | 33.3% | +14.2 |
| Office & White Collar | 14 | 40.5% | 53.0% | +12.6 |
| Software Engineering | 16 | 37.6% | 49.2% | +11.6 |
| Mathematics & OR | 8 | 45.7% | 55.4% | +9.7 |

> "Finding 5: Skills benefit varies widely across domains."

- "Domains requiring specialized procedural knowledge underrepresented in model pretraining (e.g., scientific signal processing, security analysis, and multimedia transformation workflows) improve most, whereas domains with stronger pretraining and tooling coverage benefit less from external procedural guidance."
