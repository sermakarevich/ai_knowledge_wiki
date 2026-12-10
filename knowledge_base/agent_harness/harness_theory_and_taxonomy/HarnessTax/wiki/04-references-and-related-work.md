> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# References and Related Work (Tail) Plus Dataset Appendix
**In one sentence:** This chunk contains the tail of the bibliography (Z through Zhu), the AI-usage disclosure, the Appendix A–G roadmap, and the dataset appendix specifying benchmarks, task selection, harness releases, run counts/costs, and run durations.
## Key points
- The chunk is a bibliography tail plus appendix, not a results argument: entries run from SWE-Effi and Databricks benchmarking through Cursor CLI, Terminal-Bench variants, Harness-Bench, Self-Harness, and TraceLab.
- The study totals 11,887 scored runs costing $76,010.38 with 10,784 runs having per-call records, 957,083 model calls, and 86.54 billion tokens; Section 3 alone accounts for 7,092 runs costing $49,610.48.
- Section 3 covers 30 SWE-bench Lite tasks × 8 models × 3 runs ($1,197.29), 30 TB2 tasks × 8 models × 3 runs ($1,404.90), 63 TB4 CPU tasks × 8 models × 1 run ($16,645.29), and 70 TB-Science tasks × 6 models × 1 run ($30,363.00).
- Sonnet 4.6 and Haiku 4.5 are excluded from TB-Science for budget reasons because they are the two weakest models on TB4 (at most 3.2% success in any harness) and neither appears on the official single-harness TB-Science leaderboard whose weakest listed Claude model (Opus 4.8) solves 10.5%.
- Each Claude Code, Codex, or Pi pair uses a single fixed harness release per benchmark, while four Cursor CLI pairs span two CLI builds with uneven run splits (e.g., Fable 5 with 13 and 50 runs on TB4).
- Median wall-clock run time is about two minutes on SWE-bench Lite, four minutes on TB2, half an hour on TB4, and two hours on TB-Science, with the longest TB4 and TB-Science runs exceeding eight hours.
- Language models are both the profiling subject and a writing/analysis aid, used for experiment and visualization code, screening runs for refusals and reward hacking, assisting trajectory inspection, and polishing writing.
---
## Reference list tail (Z–Zhu)
**Covers:** bibliography entries Z through Zhu plus repeated paper title headers

The chunk preserves only the alphabetically late portion of the bibliography, including:

- SWE-Effi effectiveness under resource constraints; Databricks multimillion-line codebase benchmarking; GitHub Octoverse 2026 agent-build statistics; AGENTS.md helpfulness evaluation; cost-inefficient behaviors in coding agents.
- SWE-bench Lite; AI agents that matter; Holistic Agent Leaderboard; dynamic-reasoning cost and test-time scaling; Meta-Harness end-to-end harness optimization.
- Same-model/different-harness results; model-harness interactions; observation masking vs LLM summarization; GitHub Copilot production traces; "What does a harness buy? Tokens, mostly."
- Behavioral drivers of success/failure; Terminal-Bench hard realistic CLI tasks; Cursor Agent CLI; Codex upgrades; Pi coding agent; StateM 95.3% / $15 frontier run on Terminal-Bench 2.1.
- Portkey harness-tax post; subagents vs main-loop design; Anthropic building-effective-agents; equivalence-testing statistics references; KISS Sorcar framework.
- SWE-bench leaderboards; automatically learning skills for coding agents; Terminal-Bench-Science 0.1 announcement and leaderboard; Terminal-Bench 2.1, 4.0, and 4.0 leaderboard.
- Scaffold-effect/hidden-variable harness evaluation; Evo-Harness skill compilation; prompt-induced waste and end-to-end cost; Anthropic advanced tool use; SWETogether interactive sessions.
- execute_code restriction regime × agent-design ablation; SWE-agent interfaces; Harness-Bench across models and workflows; effective harnesses for long-running agents; lowfat output tool.
- Self-Harness improving harnesses; agentic context engineering; "Stop comparing LLM agents without disclosing the harness"; TraceLab serving workloads.

## AI usage disclosure (verbatim)
**Covers:** AI USAGE DISCLOSURE section

> "Language models are the subject of our profiling experiments, since a model sits at the core of every coding agent we evaluate. Beyond the evaluated runs, we used coding agents and language models to write experiment and visualization code, screen runs for refusals and reward hacking, assist human inspection of sampled trajectories, and polish the writing."

## Appendix overview: Appendices A–G
**Covers:** APPENDIX OVERVIEW table

The overview maps each appendix to its contents, key figures/tables, and the main-text result supported:

- A — Dataset overview (benchmarks, task selection, harness releases, run durations); Table 4 and Figure 8; supports Section 3 study design.
- B.1 — Success rate, cost, and statistical tests for every model–harness comparison; Figure 9, Tables 13, 8, 9, and Figure 11; supports Observations 1–3 (Sections 4 and 5).
- B.1.12 — Task-level success differences across harnesses; Figure 10 excess divergence over run-to-run noise; supports Section 7 claim that one harness design choice can decide whether a task passes.
- B.2 — Cost breakdown by context component and model; Figure 14 and Table 27; supports Observations 4–6 (Section 6).
- B.3 — Cost and success rate of every component study; Table 31, Table 34, Figures 16 and 19; supports Observation 9 and Section 8.
- C — Per-call cost attribution into prefix, accumulated context, and output; Appendix C.1; supports Section 6 cost breakdown.
- D — Experimental setup of each component study; study protocols including tasks, runs per task, and statistical tests; supports Section 8 setup.
- E — Qualitative analysis of run endings and sample trajectories; Tables 35, 37, and 36 including Pi request-size crashes; supports Section 7 mechanisms.
- F — Component implementations across harnesses; Table 38; supports Figure 3 (Section 2).
- G — Run settings, token pricing, statistical tests, and failed-run handling; Table 40; supports Section 3 prices and tests.

## Appendix A: Dataset — benchmarks, tasks, harness releases, run durations
**Covers:** Appendix A text; Tables 4–5; Figure 8

Table 4 summarizes "all scored runs executed in this study across SWE-bench Lite (Jimenez et al., 2024), Terminal-Bench 2.0 (TB2; Merrill et al., 2026), Terminal-Bench 4.0 (TB4; Terminal-Bench team, 2026b), and Terminal-Bench Science 0.1 (TB-Science; Terminal-Bench-Science team, 2026a)"; run settings, pricing, and tests are deferred to Appendix G.

| Benchmark | Tasks | Models | Runs | Recorded cost (USD) | Runs with per-call records: Runs | Model calls | Tokens (billions) |
|---|---:|---:|---:|---:|---:|---:|---:|
| SWE-bench Lite | 30 | 8 | 2,160 | 1,197.29 | 2,160 | 64,811 | 2.25 |
| TB2 | 30 | 8 | 2,160 | 1,404.90 | 2,160 | 46,870 | 1.78 |
| TB4 | 63 | 8 | 1,512 | 16,645.29 | 1,504 | 196,118 | 22.69 |
| TB-Science | 70 | 6 | 1,260 | 30,363.00 | 1,242 | 293,457 | 37.31 |
| Section 3, all four benchmarks | — | — | 7,092 | 49,610.48 | 7,066 | 601,256 | 64.04 |
| Cursor CLI (Appendix B.1.13) | 30–70 | 5 | 1,075 | 13,002.83 | — | — | — |
| Codex controlled studies (Section 8) | 15–30 | 2 | 3,480 [a] | 4,652.08 | 3,478 | 202,851 | 11.76 |
| Codex subagents, TB-Science (Section 8.1) | 15 | 1 | 75 [a] | 5,792.37 | 75 | 129,818 | 8.15 |
| Claude Code compaction (Section 8.4) | 15 | 1 | 165 | 2,952.63 | 165 | 23,158 | 2.59 |
| All runs | — | — | 11,887 | 76,010.38 | 10,784 | 957,083 | 86.54 |

Table note: "Runs: every scored run; Section 3's runs equal tasks × runs per task × pairs (Table 1), split evenly across the three harnesses. Recorded cost: model token cost at the fixed prices in Appendix G.2. Per-call records: runs whose call-by-call records add up to the run's recorded usage. Tokens: total input tokens (including cached reads) and output tokens. [a] Includes each Codex variant and its paired Codex control runs; Section 3 runs reused in Section 8 count only in the Section 3 rows above."

Task selection (Table 5):

| Benchmark | Task set | Tasks × runs | Selection criteria and environment |
|---|---|---|---|
| SWE-bench Lite | 30-task sample, seed 42 | 30 × 3 | A random sample, stratified by repository. The agent has no network access, and hosted web tools are disabled. One task (psf__requests-1963) needs the network for its tests, so its runs are graded with network access. |
| TB2 | dataset c6fc2e23... | 30 × 3 | A random sample (seed 42) of 25 tasks, plus five drawn by a fixed rule in place of four tasks that Fable 5 refuses in at least one harness and one whose verifier repeatedly times out. Task containers have internet access. |
| TB4 | CPU task set e950d473... | 63 × 1 | All 63 tasks of the CPU task set, one scored run per task and pair. |
| TB-Science | dataset 91531bf5... | 70 × 1 | All 70 tasks across six models (excluding Sonnet 4.6 and Haiku 4.5; Appendix G.4). |

Model exclusion verbatim:

> "Due to budget constraints, we do not evaluate Sonnet 4.6 or Haiku 4.5 on TB-Science. They are our two weakest models on TB4 (at most 3.2% success rate in any harness), and neither appears on the official single-harness TB-Science leaderboard, whose weakest listed Claude model (Opus 4.8) solves 10.5% of tasks (Terminal-Bench-Science team, 2026b)."

Harness releases verbatim:

> "Each Claude Code, Codex, or Pi pair uses a single fixed harness release per benchmark (Table 40). Four Cursor CLI pairs span two CLI builds: Fable 5 (13 and 50 runs), Sol (57 and 6), and Kimi K3 (59 and 4) on TB4, and Fable 5 (64 and 6) on TB-Science (Appendix B.1.13)."

Run duration verbatim:

> "A median run takes about two minutes on SWE-bench Lite, four minutes on TB2, half an hour on TB4, and two hours on TB-Science (Figure 8). The longest runs on TB4 and TB-Science take more than eight hours. On SWE-bench Lite, we time the agent session from the harness's recorded start to its final output. On TB2, TB4, and TB-Science, we time the full container run, including setup and verification."

![Figure 8: Wall-clock time per run by benchmark and harness, pooled across models (log scale). Boxes span the 25th to 75th percentiles, thick lines mark medians, whiskers span the 5th to 95th percentiles, and short ticks mark maximum run times.](images/source-p17-1.png)

## Appendix B start: additional results and per-pair success/cost
**Covers:** Appendix B through B.1.1 opening

> "This appendix reports full results supporting Sections 4–8."

Cost accounting and statistical tests follow Appendices G.2 and G.3 unless noted otherwise. Section B.1.1 ("Per-Pair Success Rate and Cost") states:

> "Figure 9 shows each model's cost per run and success rate across the three harnesses on all four benchmarks. Tables 6 and 7 report every pair's values with 95% intervals"

The chunk cuts off mid-sentence at that point, so no Figure 9 / Tables 6–7 values are available from this chunk alone.
