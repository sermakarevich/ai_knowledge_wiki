# Wiki Plan — How Do AI Agents Waste Your Money?

Source: https://arxiv.org/html/2611.07238 (pdf → Paper)
Run dir: /Users/sergii/.local/share/agentic_factory/distill/distill-waste-20261110

| # | Chunk slug | Planned wiki page | Covers |
|---|------------|-------------------|--------|
| 1 | 01-how-do-ai-agents-waste-your | 01-introduction-cost-vs-waste.md | Covers abstract, intro, cost-vs-waste distinction and framework overview (Fig. 1). |
| 2 | 02-2-such-waste-spans-within-reasoning | 02-unified-tracking-and-judge.md | Covers unified trajectory tracing via proxy and LLM-as-a-Judge span identification with token recounting. |
| 3 | 03-detour-refers-to-exploratory-work-that | 03-waste-taxonomy-four-patterns.md | Covers four waste patterns (Restate, Duplicate-Fetch, Padding, Detour) and strict-waste vs detour split. |
| 4 | 04-as-shown-in-table-3-pruning | 04-validation-by-intervention.md | Covers intervention validation: span removal, task-outcome preservation and next-action shift (Tables 1–3). |
| 5 | 05-figure-6-comparing-waste-ratio-across | 05-waste-across-models-and-tasks.md | Covers cross-model/benchmark waste ratios (~18%), solved-vs-failed split and detour dominance (Figs. 3–6). |
| 6 | 06-100-100-100-100-100-waste | 06-trajectory-length-and-waste-dynamics.md | Covers context-length vs waste and waste evolution over run position (Figs. 7–8). |
| 7 | 07-an-agent-harness-is-the-software | 07-harness-design-and-setup.md | Covers harness definition and five-harness comparison setup (OpenCode, OpenClaw, OpenHands, Hermes, Kimi CLI). |
| 8 | 08-0-opencode-kimicli-openclaw-hermes-openhands | 08-harness-comparison-results.md | Covers harness-driven waste differences under fixed model and task. |
| 9 | 09-85-84-84-33-80-78 | 09-reasoning-effort-performance-tradeoff.md | Covers reasoning-effort sweep: success rates vs waste levels and when extra reasoning stops paying off. |
| 10 | 10-our-study-has-several-limitations-first | 10-limitations-and-related-work.md | Covers study limitations, threats to validity and related work positioning. |
| 11 | 11-increasing-reasoning-effort-can-change-the | 11-reasoning-effort-behavior-effects.md | Covers how increasing reasoning effort changes agent behavior and waste composition. |
| 12 | 12-reasoning-effort-also-impacts-how-wasteful | 12-reasoning-effort-wastefulness-and-takeaways.md | Covers reasoning-effort impact on wastefulness plus conclusions and optimization takeaways. |
