# Plan — QDA: Closed-Loop LLM Quantization Design with Agents

Source: https://arxiv.org/abs/2611.23388 (kind pdf)
Research dir: /Users/sergii/ai/knowledge/media/2026-11-29-nov-priority-papers/04-qda

| Chunk slug | Planned wiki page | Covers |
|---|---|---|
| 01-qda-c-losed-l-oop-llm | 01-introduction.md | Paper abstract, problem statement, and QDA overview |
| 02-2025-cao-et-al-2026-cheng | 02-background-ptq-methods.md | PTQ background: transforms, rounding, scales/tuning, calibration data |
| 03-found-for-one-model-and-precision | 03-motivation-recipe-varies-and-cost.md | Best recipe differs per model/precision; evaluation and build costs |
| 04-figure-3-the-qda-loop-every | 04-qda-search-loop-and-setup.md | QDA search loop, objective, and admissible-recipe setup |
| 05-with-the-kl-to-decide-what | 05-kl-scoring-and-generation-checks.md | KL proxy scoring, tie marking, and long-generation checks |
| 06-reducing-inside-the-engine-the-evaluator | 06-system-library-evaluator-harness.md | Composable library, in-engine evaluator, harness and scheduling |
| 07-a-strong-agent-alone-is-not | 07-evaluation-results.md | Main accuracy results across models and precisions |
| 08-data-williams-et-al-2025-lowers | 08-ablations-and-analysis.md | Ablations and analysis of design choices |
| 09-cover-t-m-and-thomas-j | 09-references-part-1.md | Bibliography entries, first block |
| 10-guo-d-yang-d-zhang-h | 10-references-part-2.md | Bibliography entries, second block |
| 11-m-cheung-e-clark-a-cook | 11-references-part-3.md | Bibliography entries, third block |
| 12-a-baselines-b-e-valuation-p | 12-appendix-setup-and-benchmarks.md | Appendix: baselines and evaluation protocol |
| 13-calibration-data-the-baselines-are-calibrated | 13-appendix-calibration-data.md | Appendix: calibration-data details |
| 14-table-10-the-task-statement-for | 14-appendix-task-statement.md | Appendix: agent task statement |
