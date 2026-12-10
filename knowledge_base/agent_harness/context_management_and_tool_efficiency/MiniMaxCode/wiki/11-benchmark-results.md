[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Benchmark: whole-system evaluation and cross-harness results
**In one sentence:** MiniMax Code evaluates harness changes with a two-speed loop (fast diagnostic slice, then full and held-out suites under frozen verifiers) and shows frontier-level quality at substantially lower token cost, including 57.59% on a 230-task harness comparison with 57.1% fewer raw tokens than Claude Code.
## Key points
- Two-speed iteration pairs a lightweight TUI build sharing the core runtime with a small human-reviewed diagnostic slice, promoting only converged mechanisms to full and disjoint held-out suites under versioned/frozen verifiers.
- Quality `Q` averages normalized verifier scores over all scheduled runs with execution failures scored zero, paired with raw tokens, requests, and retries per accepted run; an optimization must improve quality without raising resources or cut resources within a pre-specified margin `ε`.
- Twelve public suites on an M4 checkpoint range from 92.13 on Terminal-Bench 2.1 and 88.33 on GDPval to 35.98 on Terminal-Bench 4.0 CPU and 15.24 on Terminal-Bench-Science 0.1.
- The 79-task general-work suite scores 79.22 overall with 23.72M raw tokens per run, 6.28M `τ` per run, and 98.1% cache-hit rate; spreadsheets (52 tasks) account for 71.6% of weighted cost.
- File-edit kernel fixes raised pass rate from 0.925 to 0.978 across 93 tasks, and truncation-recovery guidance raised retrieval accuracy from 0.706 to 0.754.
- Context-bounding mechanisms persist across M3.1-Flash, DeepSeek-V4.1-Flash-1017, and M4 (162-tool deferral `G_tok` 2.02 / 1.85 / 1.87), while argument repair is absorbed (3.15%→0.46% on M3.1-Flash vs ~0.4%–0.5% floor on newer models) and window freezing is model-independent (0%→100% byte-identical prefixes, −95.9% uncached input).
- On the 230-task eight-harness comparison, top-six scores span only 1.31 points (58.18% vs. 56.87%) while tokens vary nearly threefold (17.35M to 48.23M per task); MiniMax Code at 57.59% has paired bootstrap intervals spanning zero against every top-tier peer and no harness scores higher with fewer raw or weighted tokens.
---
## 6.1 Evaluation principles: two-speed loop and decision rules
**Covers:** Section 6.1 (Figure 25)

Frontier benchmarks use high-difficulty, long-horizon tasks whose full execution consumes billions of tokens and multi-hour sandbox runs, making full-suite reruns impractical for multi-round trial and error, so the same efficiency discipline is applied to harness development through a two-speed loop:

- **Fast inner iteration:** curate a small human-reviewed high-value diagnostic slice targeting core failure modes; package a lightweight TUI build sharing the core runtime, prompt assembly, and tool layer for fast container-sandbox runs; diagnose and refine by auditing trajectories and token ledgers and fixing tool contract, prompt, or runtime. Heavier desktop VM builds are reserved for GUI-specific paths.
- **Full-suite validation:** evaluate the promoted build on versioned benchmarks and disjoint held-out splits with frozen verifiers across isolated container/VM pools; verify generalized score `Q` and token/request savings.
- **Verifier calibration:** replay archived trajectories and inspect changed verdicts; publish a new verifier version to the task store without overwriting earlier results.

> "Only after a mechanism converges on this diagnostic slice do we promote the build to full benchmarks and disjoint held-out splits against versioned verifiers (Appendix B.1); across browser, desktop, and tool-use suites, general fixes refined on small reviewed slices consistently translate into suite-wide score and token-efficiency gains (Sections 3 and 6.2–6.5)."

When PTC is active, verifiers inspect executed tool operations inside `run_code` rather than top-level tool names alone. Each release also gates desktop and CLI responsiveness — startup, idle CPU/RSS, long-history scrolling, streaming latency, and multi-hour soak stability — across 50 client scenarios:

> "so runtime regressions never ship behind unchanged task scores."

Decision rule:

> "Quality averages normalized verifier scores over all scheduled runs (execution failures scored zero), paired with raw tokens, requests, and retries per accepted run (Eq. (18); Appendix B.2)."

> "an optimization must either improve quality without raising resources or cut resources within a pre-specified margin [ε]; comparisons lacking a pre-registered margin report paired bootstrap intervals without claiming a formal optimization verdict."

## 6.2 Public benchmarks on an M4 checkpoint
**Covers:** Section 6.2 (Table 12)

Table 12 summarizes end-to-end scores across twelve public suites spanning software engineering, web research, professional knowledge work, and GUI use:

| Benchmark | Evaluation scope | Score (0–100) |
|---|---|---:|
| *Software engineering and terminal execution* | | |
| DeepSWE (Datacurve, 2026) | 113 × 4 | 68.14 |
| ProgramBench (Yang et al., 2026) | 200 × 1 | 74.81 |
| Terminal-Bench 2.1 (Merrill et al., 2026) | 89 × 5 | 92.13 |
| Terminal-Bench 4.0 CPU (Marten, 2026) | 63 × 3 | 35.98 |
| Terminal-Bench-Science 0.1 (Terminal-Bench-Science Team, 2026) | 70 × 3 | 15.24 |
| *Web research and professional work* | | |
| BrowseComp (Wei et al., 2025) | 1266 × 1 | 87.44 |
| DRACO (Zhong et al., 2026) | 100 × 1 | 69.36 |
| GDPval (Patwardhan et al., 2026) | 220 × 1 | 88.33 |
| APEX-Agents (Vidgen et al., 2026) | 480 × 1 | 48.33 |
| AutomationBench (Shepard and Salimans, 2026) | 600 × 1 | 46.17 |
| *Computer and browser use* | | |
| OSWorld 2.1 (Xie et al., 2024; Yuan et al., 2026) | 108 × 2 | 69.21 |
| WebArena Verified (El Hattami et al., 2025; Zhou et al., 2024) | 210 × 1 (hard subset) | 82.86 |

Scope notes from the chunk:

- Software engineering, BrowseComp, DRACO, and GDPval run MiniMax Code `0.8.0` on one M4 checkpoint at max reasoning effort.
- WebArena Verified reports the programs-on arm of Table 7.
- APEX-Agents, AutomationBench, and OSWorld 2.1 use suite-specific configurations.
- The suite spans established benchmarks alongside recent unsaturated CLI and scientific-workflow suites (Terminal-Bench 4.0 CPU and Terminal-Bench-Science 0.1) to anchor frontier capability across difficulty regimes.
- Because task horizons, scoring rules, and suite-specific harnesses differ across rows, cross-row token totals are not pooled here; paired resource ledgers are reported in Sections 3–4 and 6.3–6.5.
- Table 12 uses tasks × repeats with execution failures scored zero; BrowseComp and DRACO use an M4 judge.

## 6.3 Self-built efficiency benchmark: 79-task general-work suite
**Covers:** Section 6.3 (Table 13, Table 19 kernel regressions)

A 79-task internal general-work regression suite spans software construction, debugging, data analysis, and business/scientific/legal document production, with three capabilities and at least one non-obvious failure mode per task (protocol in Appendix C.1). Each task averages equally weighted binary rubric checks fixed before execution and gates releases at `ε` = 5 pt paired-bootstrap non-inferiority.

| Artifact type (tasks) | Score (%) | Raw tokens per run (M) | `τ` per run (M) | Cache-hit rate | Share of suite |
|---|---:|---:|---:|---:|---:|
| Spreadsheet (52) | 77.51 | 26.53 | 6.90 | 98.2% | 71.6% |
| Document (20) | 80.76 | 15.14 | 4.16 | 97.9% | 17.1% |
| Workspace (4) | 92.45 | 32.60 | 9.06 | 97.7% | 7.5% |
| Web page or slides (3) | 80.96 | 22.04 | 6.16 | 97.1% | 3.8% |
| Whole suite (79) | 79.22 | 23.72 | 6.28 | 98.1% | 100% |

Table 13 run notes: M4 checkpoint at max reasoning effort; three runs/task, 237 scheduled runs; five execution failures scored zero; resources over 232 usage-complete runs at `α_c` = 0.2, `α_-` = 4. Spreadsheets account for 52 of 79 tasks and 71.6% of total weighted cost, with a suite-wide cache-hit rate of 98.1%.

Targeted kernel regressions on M4 (Table 19), addressing general edit and truncation failure modes found on small human-reviewed diagnostic traces:

- Cumulative file-edit kernel improvements raised pass rate from 0.925 to 0.978 across 93 tasks.
- Result-handling with truncation-recovery guidance raised retrieval accuracy from 0.706 to 0.754.

## 6.4 Harness gains across model generations and families
**Covers:** Section 6.4 (Table 14)

A harness mechanism tuned on one model may persist, shrink, or be absorbed on a stronger or third-party model (Eq. (2)). Table 14 compares five token-layer mechanisms across M3.1-Flash, DeepSeek-V4.1-Flash-1017, and an M4 checkpoint (historical M3.1-Flash build notes and `0.8.0` cross-family protocols in Appendices B.3 and E.1).

Table 14 components and measures: Tool Search deferral (§3.2), argument repair (§3.2), window freeze (§3.2), compact browser observations (§3.6), and compact observations + programs (§3.6); measures are `G_tok` on the 162-tool main suite, `G_raw` on WA60, call-error rate without → with repair, byte-identical prefix after tool change, and Δ uncached input (`G_tok` uses weighted cost, Eq. (3); `G_raw` uses unit-weight raw tokens, Eq. (18)).

The three regimes of Eq. (2):

1. **Context-bounding mechanisms persist.** In MiniMax Code `0.8.0`, 162-tool deferral yields `G_tok` = 2.02 on M3.1-Flash (95% CI [1.58, 2.57]; pass rate 87.8% → 94.9%, +7.1 pt [+1.0, +14.5]; input tokens −36.6%, weighted cost −46.6%) and `G_tok` = 1.85 on DeepSeek-V4.1-Flash-1017 ([1.48, 2.30]; pass rate 83.0% → 91.0%, +8.0 pt [+2.0, +15.0]; input tokens −42.9%, weighted cost −40.7%), matching 1.87 on M4. On WA60 in `0.8.0` — where single-step baselines already defer the browser schema via Tool Search — compact observations on DeepSeek-V4.1-Flash-1017 yield `G_raw` = 1.38 (95% CI [1.17, 1.64]; 96/120 vs. 100/120 passes, raw tokens 0.694×, requests 0.998×; weighted `G_tok` = 1.38) and adding browser programs yields `G_raw` = 2.37 ([1.94, 2.89]; 101/120 passes, raw tokens 0.427×, requests 0.622×; weighted `G_tok` = 2.10), tracking the M4-to-M3.1-Flash raw ratios (0.98 and 0.92).
2. **Model-error shims get absorbed.** Lossless argument repair cut call errors nearly sevenfold on M3.1-Flash (3.15% → 0.46%), whereas both DeepSeek-V4.1-Flash-1017 (0.45% → 0.51%, 33/7,324 vs. 40/7,858 calls; pass rate −0.9 pt [−4.7, +2.7]) and M4 (0.41% → 0.31%) already sit near a 0.4%–0.5% floor.
3. **Pure runtime invariants are model-independent.** Compaction-window freezing yields 0% → 100% byte-identical prefixes across 54 changed-tool pairs and −95.9% ([−96.3, −95.3]) uncached input at +0.0 pt pass-rate change on DeepSeek-V4.1-Flash-1017, identical to M4.

## 6.5 Comparison with other harnesses: 230-task benchmark
**Covers:** Section 6.5 (Table 15, Figure 26)

Because many public benchmarks test standalone model intelligence rather than joint model-and-harness capability, 230 tasks heavily exercising the harness are curated from public suites across software engineering, terminal and collaborative workflows, computer and artifact use, cybersecurity, deep web search, tool-assisted reasoning, and multimodal understanding (the *230-task benchmark*). MiniMax Code is compared against seven external harnesses — Claude Code (Anthropic, 2026a), oh-my-pi (omp) (Stencil Labs, 2026), OpenCode (OpenCode contributors, 2026), Codex (OpenAI, 2026), DeepSeek Harness (DeepSeek-AI, 2026), standalone pi (Zechner, 2026), and Hermes Agent (Nous Research, 2026) — on the 230-task benchmark using one M4 checkpoint and frozen verifiers, each under its native default configuration (Appendix D.2; Table 15 and Figure 26).

| Harness | Version | Score (%) | Raw candidate tokens Total (B) | Per task (M) | Weighted cost `τ` per task (M) |
|---|---|---:|---:|---:|---:|
| claude-code | 2.1.280 | 58.18 | 11.092 | 48.23 | 11.16 |
| omp | 18.2.7 | 57.64 | 5.478 | 23.82 | 6.14 |
| minimax-code | 0.8.0 | 57.59 | 4.755 | 20.68 | 5.01 |
| opencode | 1.18.32 | 56.96 | 5.911 | 25.70 | 6.04 |
| codex | 0.153.4 | 56.90 | 4.901 | 21.31 | 5.03 |
| deepseek-harness | 0.2.0-rc.2 | 56.87 | 5.522 | 24.01 | 6.03 |
| pi | 0.80.7 | 54.19 | 3.991 | 17.35 | 4.21 |
| hermes | 0.18.2 | 53.89 | 5.433 | 23.62 | 5.62 |

Table 15 notes: single snapshot; execution failures scored zero and one trailing in-flight task each in `minimax-code` and `pi` excluded from Score at capture (229/230); per-task token columns divide total M4 gateway uncached input, cache reads, and output by all 230 assigned tasks; `τ` uses `α_c` = 0.2, `α_-` = 4.

Headline comparison:

> "Scores among the top six harnesses span just 1.31 points (58.18% vs. 56.87%), whereas candidate tokens vary nearly threefold (17.35M to 48.23M per task)."

MiniMax Code scores 57.59%, with paired task-cluster 95% bootstrap intervals spanning zero against every top-tier peer:

- Δ`Q` = −0.59 pt [−3.65, +2.46] vs. Claude Code
- −0.05 pt [−3.93, +3.76] vs. oh-my-pi
- +0.62 pt [−3.27, +4.56] vs. OpenCode
- +0.69 pt [−3.39, +4.73] vs. Codex
- +0.71 pt [−3.26, +4.63] vs. DeepSeek Harness

Raw-token savings for MiniMax Code: 57.1% fewer raw candidate tokens than Claude Code, 19.6% fewer than OpenCode, 13.9% fewer than DeepSeek Harness, 13.2% fewer than oh-my-pi, 12.5% fewer than Hermes, and 3.0% fewer than Codex. Standalone pi uses 16.1% fewer raw tokens (16.0% lower `τ`) but trails by 3.40 pt ([−0.45, +7.46]; +3.70 pt [−0.22, +7.60] vs. Hermes), so:

> "no harness scores higher with fewer raw or weighted candidate tokens than MiniMax Code."

Cache composition: gateway cache reads account for 94.5% (oh-my-pi) to 97.7% (Claude Code) of candidate tokens across all eight harnesses (96.4% in MiniMax Code: 4.582B cache reads, 152.73M uncached input, and 20.75M output, `τ` ≈ 1.15B or 5.01M/task). Weighted cost preserves the advantage:

- 55.1% cut vs. Claude Code (5.01M vs. 11.16M/task)
- 18.5% vs. oh-my-pi (6.14M)
- 17.0% vs. OpenCode (6.04M)
- 16.9% vs. DeepSeek Harness (6.03M)
- 10.8% vs. Hermes (5.62M)
- 0.4% vs. Codex (5.03M)

Figure 26 plots score versus candidate tokens per assigned task with the dashed line connecting observed non-dominated points; its MiniMax Code vs. Claude Code callout reads: Tokens 4.755B vs. 11.092B (57.13% fewer); Score 57.59% vs. 58.18% (0.59 pt lower).

Caveat and whole-system cost: because Claude Code, MiniMax Code, DeepSeek Harness, Hermes, OpenCode, and Codex route subagents to the M4 checkpoint while role-routed harnesses omit non-M4 auxiliary calls from candidate totals, MiniMax Code's token advantage against role-routed setups is conservative. Combined with Section 4.4, whole-system cost per accepted task (`C_cost` / `W`) drops through two multiplicative levers: MiniMax Code cuts single-model token volume on M4, and M4 + Flash pairing cuts per-token price across delegated execution.
