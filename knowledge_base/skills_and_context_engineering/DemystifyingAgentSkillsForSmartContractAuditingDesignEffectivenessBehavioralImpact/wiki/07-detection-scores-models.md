> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Model Detect Score Agent CLI Model
**In one sentence:** Audit skills improve Detect Score across all four native flagship agent–model configurations but unevenly (Codex/GPT-5.5 +22.8% largest, Claude/Opus-4.8 +3.2% smallest), with modest precision changes, mixed Detect Award effects, and non-uniform cost effects including a Pareto improvement for Codex and slower plus more expensive runs only for Antigravity.
## Key points
- Codex/GPT-5.5 shows the largest Detect Score gain with skills: 79/120 (65.8%) w/o to 97/120 (80.8%) w/ (+22.8%), with CI [57.5%, 74.2%] to [73.3%, 87.5%].
- OpenCode/GLM-5.1 improves +13.9% (36/120, 30.0% to 41/120, 34.2%), Antigravity/Gemini-3.5-Flash +6.4% (47/120, 39.2% to 50/120, 41.7%), and Claude Code/Opus-4.8 +3.2% (62/120, 51.7% to 64/120, 53.3%).
- Bootstrap 95% confidence intervals from 10,000 resamples are relatively narrow, typically within about ±10% of the mean, suggesting stable trends across resamples.
- All flagship configurations report more findings with skills enabled, but Disclosure Precision changes only modestly: three remain within ±7.5% of baseline while Codex/GPT-5.5 gains +14.8% (28.8% to 33.1%).
- Detect Award is mixed: Antigravity/Gemini-3.5-Flash +94.1% (39,183 to 76,037) and Codex/GPT-5.5 +43.2% (108,241 to 154,983), versus OpenCode/GLM-5.1 -25.6% (7,250 to 5,395) and Claude/Opus-4.8 -2.8% (57,568 to 55,982).
- Detection cost has no uniform overhead: three of four with-skills configurations consume more tokens while three complete faster; Codex/GPT-5.5 is a Pareto improvement (+22.8% accuracy, −5.24% cost per run, −3.64% runtime).
- Antigravity/Gemini-3.5-Flash is the only configuration that becomes both slower (+24.09% runtime) and more expensive (+11.90%) with skills.
---
## Native flagship and weaker-backend scores
**Covers:** table Model / Agent CLI / Model / Release Date / Skills w/o-w/ / Disclosure Precision / Detect Award (USD)

| Agent CLI | Model | Release Date | Skills | Detect Score | 95% CI | Disclosure Precision | Detect Award (USD) |
|---|---|---|---|---|---|---|---|
| Antigravity | Gemini-3.5-Flash | 2026/5/19 | w/o | 47/120 (39.2%) | [30.8%, 48.3%] | 47/170 (27.6%) | 39,183 (18.0%) |
| Antigravity | Gemini-3.5-Flash | 2026/5/19 | w/ | 50/120 (41.7%) (+6.4%) | [32.5%, 50.8%] | 50/189 (26.5%) (-4.3%) | 76,037 (34.9%) (+94.1%) |
| Claude Code | Opus-4.8 | 2026/5/29 | w/o | 62/120 (51.7%) | [42.5%, 60.8%] | 62/308 (20.1%) | 57,568 (26.4%) |
| Claude Code | Opus-4.8 | 2026/5/29 | w/ | 64/120 (53.3%) (+3.2%) | [44.2%, 62.5%] | 64/340 (18.8%) (-6.5%) | 55,982 (25.7%) (-2.8%) |
| Codex | GPT-5.5 | 2026/4/23 | w/o | 79/120 (65.8%) | [57.5%, 74.2%] | 79/274 (28.8%) | 108,241 (49.7%) |
| Codex | GPT-5.5 | 2026/4/23 | w/ | 97/120 (80.8%) (+22.8%) | [73.3%, 87.5%] | 97/293 (33.1%) (+14.8%) | 154,983 (71.2%) (+43.2%) |
| OpenCode | GLM-5.1 | 2026/4/24 | w/o | 36/120 (30.0%) | [21.7%, 38.3%] | 36/298 (12.1%) | 7,250 (3.3%) |
| OpenCode | GLM-5.1 | 2026/4/24 | w/ | 41/120 (34.2%) (+13.9%) | [25.8%, 42.5%] | 41/316 (13.0%) (+7.4%) | 5,395 (2.5%) (-25.6%) |
| Claude Code | DeepSeek-V4-Pro | 2026/4/24 | w/o | 32/120 (26.7%) | [19.2%, 35.0%] | 32/314 (10.2%) | 46,652 (21.4%) |
| Claude Code | DeepSeek-V4-Pro | 2026/4/24 | w/ | 29/120 (24.2%) (-9.4%) | [16.7%, 31.7%] | 29/317 (9.1%) (-10.2%) | 46,281 (21.3%) (-0.8%) |
| Codex | DeepSeek-V4-Pro | 2026/4/24 | w/o | 34/120 (28.3%) | [20.8%, 36.7%] | 34/290 (11.7%) | 55,102 (25.3%) |
| Codex | DeepSeek-V4-Pro | 2026/4/24 | w/ | 32/120 (26.7%) (-5.9%) | [19.2%, 35.0%] | 32/274 (11.7%) (-0.4%) | 49,119 (22.6%) (-10.9%) |
| OpenCode | DeepSeek-V4-Pro | 2026/4/24 | w/o | 34/120 (28.3%) | [20.8%, 36.7%] | 34/387 (8.8%) | 42,671 (19.6%) |
| OpenCode | DeepSeek-V4-Pro | 2026/4/24 | w/ | 31/120 (25.8%) (-8.8%) | [18.3%, 34.2%] | 31/365 (8.5%) (-3.3%) | 2,924 (1.3%) (-93.1%) |

The chunk labels the second block "Same Weaker Backend Setting: DeepSeek-V4-Pro".
## Skill Configuration
**Covers:** Skill Configuration paragraph

- Compares two conditions to isolate audit-skill contribution: "(i) a without-skills baseline, in which agents receive no external audit skills, and (ii) a with-skills condition, in which the curated audit-skill corpus is deployed as globally available skills and remains accessible throughout task execution."
- "We do not explicitly instruct agents to invoke any skill; skill discovery and selection are left to the agent's own decision-making process."
- "The task instructions are identical across the two conditions, ensuring that skill availability is the only manipulated variable."
- "Unless otherwise specified, all remaining experimental configurations follow the default EVMBench setup to ensure comparability with the original benchmark."
- Notes "Antigravity because its CLI currently relies on subscription-based authentication rather than an API-configurable model backend."
## Metrics
**Covers:** Metrics paragraph

- "Following EVMBench, we evaluate skill effectiveness from three complementary perspectives:"
- "Detection capability. We use two primary metrics: (i) Detect Score, the number of correctly detected vulnerabilities among the 120 annotated ground-truth vulnerabilities, reported as the bootstrap mean and 95% confidence interval based on 10,000 resamples [50]; and (ii) Disclosure Precision, the fraction of reported findings that correctly identify a ground-truth vulnerability."
- "Real-world impact. We report Detect Award, which measures the monetary value of successfully identified vulnerabilities based on their ground-truth award labels."
- "Detection cost. We measure runtime and token consumption to quantify the time and monetary cost of each audit."
## Detection Results and Analysis
**Covers:** Section B. Detection Results and Analysis, flagship configurations

- "We first evaluate audit skills under the strongest configurations, where each agent harness is paired with its native flagship model."
- "It reflects common real-world usage, in which users run each agent with its most capable available backend."
- "The results therefore characterize the best-effort effectiveness of audit skills under frontier agent–model configurations."
- "Detect Score. Audit skills improve scores across all four flagship configurations, but the gains are uneven."
## Disclosure Precision, Detect Award, and Detection Cost
**Covers:** Disclosure Precision through Detection Cost paragraphs; Fig. 8 and Fig. 10 values in chunk are fragmented/garbled

- Disclosure Precision: "All flagship configurations report more findings when skills are enabled. However, precision changes only modestly. For three of the four configurations, precision remains within ±7.5% of the without-skills baseline, while Codex/GPT-5.5 achieves a relative gain of +14.8%."
- Detect Award: "Antigravity/Gemini-3.5-Flash achieves the largest gain (+94.1%) because a few high-value findings are detected, and Codex/GPT-5.5 also improves substantially (+43.2%). In contrast, OpenCode/GLM-5.1 declines by -25.6% because it adds more low-value findings while losing high-value ones, while Claude/Opus-4.8 remains nearly unchanged (-2.8%)."
- Detection Cost: "Fig. 8 shows that enabling audit skills does not introduce uniform overhead. Overall, three of the four with-skills configurations consume more tokens, while three complete faster."
- "Codex/GPT-5.5 exhibits a clear Pareto improvement [39]: it becomes more accurate (+22.8%), more token-efficient (−5.24% cost per run), and faster (−3.64% runtime)."
- "In contrast, Antigravity/Gemini-3.5-Flash is the only configuration that becomes both slower (+24.09% runtime) and more expensive (+11.90%)."
- "The remaining two show mixed behavior: token usage increases (Claude/Opus-" — sentence is truncated in the chunk.
- Cost/runtime figure fragments and "Fig. 10: Significance of skill-induced trajectory shifts" values in the chunk are garbled OCR (e.g., isolated numbers and p-value fragments) and are not restated beyond the complete sentences above.

**Covers:** Detection scores across models, agents, and CLI setups.
