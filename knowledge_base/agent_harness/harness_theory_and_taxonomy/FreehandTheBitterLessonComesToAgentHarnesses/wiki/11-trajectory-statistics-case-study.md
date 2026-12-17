[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# F Extended Trajectory Statistics and Case Study Summary
**In one sentence:** Models rarely edit `transcript.json` on short trajectories but actively self-manage context on long ones, and paired audits show harness affordances anchoring action spaces, loss of control via timeouts/templates, and heavy prompts shifting refusals as the three recurring failure mechanisms.
## Key points
- On short-horizon AutomationBench (~14 turns), both GPT-6-astra and Claude Opus 5.5 leave the transcript untouched on 97.8–99.8% of tasks (0.2% / 2.2% edited).
- On long Terminal-Bench Science trajectories (63–110 turns), models actively edit 59–64% of episodes, concentrating edits after sub-experiments or build verifications to replace bulky stdout logs with concise findings.
- On GUI OSWorld 2.1 (~60 turns), editing rises to 78–92% (28–30 edits per edited task) because models use the same `transcript.json` interface to attach cropped screenshots and prune stale images.
- Tool affordances anchor models in restricted spaces: 20+ desktop GUI tools steer models into pixel-coordinate clicking across hundreds of screenshots even when terminal access is available, while `bash` enables batched `pyautogui` scripts with cropped checks, cutting cost to as low as 1/48.
- On ALE `sec_10k_financial_parsing`, OpenCode's `read` attaches a 78-page PDF (9.09M input tokens, $13.09) while Freehand converts all 100 filings via `pdftotext` and greps snippets (1.16M tokens, $2.66).
- Minimalism without returning control backfires: `mini-swe-agent`'s hardcoded 30 s bash timeout interrupts 38 of 63 TB4 tasks (60%) and inflates 5-round mean cost on `ctr-optimization` 10x over Freehand ($42.60 vs. $4.27).
- Lengthy first-party prompts induce deterministic Turn-1 false-positive refusals on benign structural biology `zdock` (0/3 native Codex vs. 3/3 Freehand; 10/10 refusals in Freehand (+Codex Prompt) vs. 10/10 passes in Freehand) and user over-reliance on `ff5_public_reconstruction` (0/3 halts vs. 3/3 autonomous reconstruction).
---
## Context-editing activation across domains
**Covers:** Appendix F, context-editing activation across domains and Table 9

Table 9 details how GPT-6-astra and Claude Opus 5.5 use `transcript.json` editing across all five benchmarks. On short horizons (AutomationBench, ~14 turns), where trajectories remain compact, both models leave the transcript untouched on 97.8–99.8% of tasks. As trajectories lengthen to 63–110 turns on Terminal-Bench Science, models actively edit 59–64% of episodes, concentrating edits immediately after completing a sub-experiment or build verification so bulky stdout logs are replaced with concise findings. On GUI OSWorld 2.1 (~60 turns), editing rises to 78–92% (28–30 edits per edited task) because models use the same `transcript.json` interface both to attach cropped screenshots for visual inspection and to prune stale images.

**Table 9** Context self-management statistics in **Freehand** across all five benchmarks (measured over one complete evaluation round per setting). On OSWorld 2.1, `transcript.json` edits include both attaching cropped screenshots for visual inspection and pruning stale images.

| Benchmark | Model | Tasks (N) | Mean turns | Tasks edited | Edits (all) | Edits (if edited) |
|---|---|---|---|---|---|---|
| AutomationBench | GPT-6-astra / Opus 5.5 | 600 / 600 | 15.9 / 10.6 | 0.2% / 2.2% | < 0.01 / 0.02 | 1.00 / 1.00 |
| Agents' Last Exam | Claude Opus 5.5 | 105 | 20.7 | 6.7% | 0.47 | 7.00 |
| Agents' Last Exam | GPT-6-astra | 105 | 19.9 | 23.8% | 0.54 | 2.28 |
| Terminal-Bench 4 | Claude Opus 5.5 | 63 | 54.0 | 28.6% | 0.37 | 1.28 |
| Terminal-Bench 4 | GPT-6-astra | 63 | 30.1 | 39.7% | 0.97 | 2.44 |
| TB-Science | Claude Opus 5.5 | 70 | 110.4 | 58.6% | 8.16 | 13.93 |
| TB-Science | GPT-6-astra | 70 | 62.9 | 64.3% | 5.03 | 7.82 |
| OSWorld 2.1 (GUI) | Claude Opus 5.5 | 108 | 60.3 | 77.8% | 22.97 | 29.54 |
| OSWorld 2.1 (GUI) | GPT-6-astra | 108 | 59.2 | 91.7% | 25.49 | 27.81 |

## Summary of qualitative failure mechanisms
**Covers:** Appendix F, summary of qualitative failure mechanisms across the three Section 5.4 case studies

Across the three representative case studies in Section 5.4, paired trajectory audits point to a common pattern:

1. Tool affordances anchor models within restricted action and observation spaces (OSWorld 2.1 Tasks 029, 038, 065; ALE `sec_10k_financial_parsing`): Mounting 20+ specialized desktop GUI tools steers models into pixel-coordinate clicking across hundreds of full-screen screenshots even when terminal access is available, whereas `bash` encourages programmatic browser inspection or batched `pyautogui` scripts paired with cropped region-of-interest visual checks (cutting cost to as low as 1/48 while turning multi-hundred-turn failures into 1.00 passes).

Likewise, OpenCode's `read` tool attaches an entire 78-page PDF into context on `sec_10k_financial_parsing` (9.09M input tokens, $13.09), whereas Freehand converts all 100 filings via `pdftotext` and inspects targeted snippets via `grep` / `sed` (1.16M tokens, $2.66); on Terminal-Bench 4 `html-js-filter`, dedicated `Write` / `Edit` tools similarly anchor Claude Code into 84 line-patch turns around `BeautifulSoup` (0/5 pass) vs. Freehand's byte-preserving HTML5 state machine (5/5 pass).

2. Returning control vs. mere simplicity (Terminal-Bench 4 & TB-Science): Minimalism without handing over control backfires: `mini-swe-agent`'s hardcoded 30 s bash timeout interrupts 38 of 63 TB4 tasks (60%) and inflates 5-round mean cost on `ctr-optimization` 10x over Freehand ($42.60 vs. $4.27; 35.6M vs. 1.25M input tokens; peak $71.45), while its six-step task template induces premature termination before full verification or post-fix regressions on `kv-live-surgery` (2/5 vs. Freehand 5/5). Early-returning interactive terminals (`Codex` `write_stdin`) and fixed 120 s cutoffs (`Claude` `Code`) trigger analogous polling blowups on `ctr-optimization` ($59.49) and `ambient-rna-correction` (0.00 in the representative run and 1/3 across 3 rounds at $7.99 and $12.16 mean cost vs. Freehand 3/3 at $4.82 and $8.06).

3. Heavy harness prompts shift refusal boundaries and user dependency (ALE `zdock`, `ff5_public_reconstruction`): Lengthy first-party prompts induce deterministic Turn-1 false-positive refusals on routine benign structural biology (`zdock`: 0/3 in native Codex vs. 3/3 in Freehand, confirmed by 10/10 Turn-1 refusals in Freehand (+Codex Prompt) vs. 10/10 passes in Freehand) and instill over-reliance on the user when a paper URL returns HTTP 403 despite all required data being publicly available (`ff5_public_reconstruction`: 0/3 halts in Codex vs. 3/3 autonomous reconstruction from primary public filings in Freehand).
