> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Appendix
**In one sentence:** The Appendix documents contributors, the shared notation and evaluation platform, metric definitions and statistical rules, and the detailed Tool Search, memory, benchmark-cohort, and task-suite setups behind Sections 2–8.
## Key points
- All experiments run on one internal evaluation platform with versioned task stores, Linux/Windows/macOS container/VM sandbox images, and frozen verifiers that never overwrite historical verdicts.
- Archive replay validates verifiers: one replay across 1,687 trajectories changed two verdicts; fast inner-loop TUI builds on small diagnostic slices are decoupled from full-suite multi-platform runs across hundreds of concurrent sandboxes.
- Statistical reporting uses 95% task-cluster bootstrap percentiles (Efron, 1979) with pre-specified non-inferiority margins of ε = 0.05 (5 pt; −3 pt on the Tool Search threshold suite), never reconstructed post hoc.
- Tool Search evaluations used an M4 checkpoint (1M window, Anthropic-compatible API, direct tool calls, web search disabled) in MCP-Atlas sandboxes, with 2,439 M4 sessions finished and 2,295 judged sessions receiving valid first-attempt verdicts.
- Memory and skill setups are explicitly bounded: 61 real skills (17 built-in, 44 user) plus 25–2,000 synthetic skills, and an 8-conversation (144-question) BEAM 1M-tier subset after auditing ~20% of reference rubrics.
- OSWorld 2.1 scheduled 108 × 2 runs (191/25 completed/failed original vs. 204/12 optimized, yielding 175 usage-complete pairs; 64.56M → 31.45M tokens/run, −51%, 95% CI [−57.9, −43.7]%); WebArena Verified scheduled all 210 hard-subset tasks, passing 170 vs. 174 tasks (+1.9 pp, 95% CI [−2.4, 6.7]).
- Held-out splits confirm generalization: WebArena 118 disjoint-template tasks and OSWorld 84 held-out tasks (24 diagnostic tasks informed iteration) show substantial request/token reductions with no statistically significant score drop.
---
## A. Contributors
**Covers:** Appendix A

The contributors, listed in alphabetical order, are: Bowen Mao, Canyu Cai, Chenhao Zhang, Chunfu Zhou, Dian Li, Dongyang Lian, Fanjing Luo, Guang Zheng, Hanyu Wang, Haotian Long, Hezijian Xiao, Honglin Wang, Hongyan Li, Jiachen Yu, Jiahao Zheng, Jue Dong, Junjie Yan, Kewei Li, Li Xiong, Lirui Wang, Minlong Zhou, Peng Yu, Qihua Han, Qiyue Sun, Shijie Xie, Shuangyuan Wang, Sijie Tong, Tao He, Wenhui Gu, Xiaojie Wu, Xiaoyu Que, Xihao Song, Yan Zhang, Yixuan Diao, Yonghong Duan, Yuan He, Yuan Li, Yuping Guo, Yuting Tao, Zhen Wang, Zhixuan Li, Zijie Han.

## B. Experimental Setup
**Covers:** Appendix B, B.1–B.5 (Sections 2–8 notation; Section 6.1 platform and metrics; Sections 3.2–3.6 cohorts)

Table 17 summarizes the notation shared across Sections 2–8:

| Symbol | Meaning |
|---|---|
| s = (m, h), (m, h) | Single model m or multi-model policy m inside harness h (h0: reference harness) |
| x ∈ X, q(x; s), a(x; s), w(x) | Task in suite, normalized score in [0, 1], binary acceptance in {0, 1}, and task weight (w ≡ 1 here) |
| W(s), Ck(s), ηk(s) | Accepted work Σ w(x)a(x; s), total resource-k cost (incl. shared csh,k), and efficiency W/Ck |
| Ntot, N, Lj, κj, oj | Suite-total and per-run model requests; total input, cached input, and output tokens j of request |
| τ, Ccost | Suite-total single-model weighted tokens (Eq. 3) and multi-model price-weighted cost (Eq. 4) |
| nAread,i, Awrite,i, Arecap, A | On-task reading/writing minutes, between-task recap minutes (with nint interventions, sw switches), and total attention, Eqs. (6), (10) |
| γ, Y, E, Ehr, Gatt | On-task share 1 − Arecap/A, on-task return, attention efficiency γY (tasks/min), hourly 60·E (tasks/h), and gain ratio, Eq. (7) |
| Bc, Mc, Δc,i, Λc | Same-unit capability build cost, upkeep, per-reuse saving, and dimensionless leverage |
| Q(s), ε | Suite quality score and pre-specified non-inferiority margin (ε = 0.05 default) |

### B.1 Evaluation system (Section 6.1)

> "All experiments run on one internal evaluation platform holding versioned task stores, container/VM sandbox images (Linux, Windows, macOS), and frozen verifiers."

- The platform "decouples fast inner-loop runs — executing lightweight TUI builds on small curated diagnostic slices in container sandboxes — from full-suite and multi-platform evaluations scheduled across hundreds of concurrent sandboxes on identical task images after environment readiness checks."
- "Revised verifiers never overwrite historical verdicts and are validated by archive replay (one replay across 1,687 trajectories changed two verdicts)."

### B.2 Metrics, statistics, and reporting (Section 6.1)

For run i ∈ P with normalized score qi(h) ∈ [0, 1], binary acceptance zi(h) ∈ {0, 1} (zi = 1[qi = 1] on partial-credit suites), raw tokens τraw,i(h), requests Ni(h), and retries ri(h), Eq. (18) defines Q(h), RPS(h), RtPS(h), and TPS(h) from sums over i of qi, zi, Ni, ri, and τraw,i.

Key reporting rules verbatim from the chunk:

- "At w ≡ 1, the unit-weight raw-token gain is Graw = ηraw(h1)/ηraw(h0) = TPS(h0)/TPS(h1) (αu = αc = α− = 1), whereas Gtok in Eq. (2) uses weighted cost τ from Eq. (3)."
- "Quality averages all scheduled runs (execution failures scored zero); resource means cover runs with complete usage across compared arms (judge and simulated-user calls excluded)."
- "Confidence intervals use 95% task-cluster bootstrap percentiles (Efron, 1979)."
- "Pre-specified non-inferiority margins are ε = 0.05 (5 pt; −3 pt on the Tool Search threshold suite) and are never reconstructed post hoc."

### B.3 Tool Search evaluation (Section 3.2)

- M4 checkpoint: 1M window, Anthropic-compatible API, direct tool calls, web search disabled, in MCP-Atlas sandboxes; all M4 arms executed concurrently and graded by an M4 rubric judge (claims scored 1/0.5/0, pass at ≥ 0.5; exact file match on the freeze suite).
- Argument repair and window freeze pair the shipped build against builds immediately preceding each feature; other arms toggle configuration only (inline cap 10 [9] vs. deferred cap 1).
- Weighted cost uses αu = 1, αc = 0.2, α− = 4 over 10,000 task-bootstrap replicates.
- Main suite after exclusions: "Excluding two main-suite tasks with unobtainable sandbox Bitcoin prices leaves 40 tasks (200 pairs across five epochs; 36 full 162-tool tasks and 4 medium-pool tasks); all 2,439 M4 sessions finished and all 2,295 judged sessions received valid first-attempt verdicts."
- Table 14 cross-family arms: "eight cross-family arms (2,094 scheduled sessions, 2,089 terminal: 207 and 209 of 210 on M3.1-Flash deferral [196 pairs], all 210 in both arms on DeepSeek-V4.1-Flash-1017 deferral [200 pairs], 554 and 555 of 555 on DeepSeek-V4.1-Flash-1017 argument repair [554 pairs], and all 72 in both arms on DeepSeek-V4.1-Flash-1017 window freeze [54 changed-tool and 18 unchanged-tool pairs]; 1,945/1,945 valid M4-judge verdicts) ran in MiniMax Code `0.8.0` at 1M context on M3.1-Flash and DeepSeek-V4.1-Flash-1017 (high effort, 128k output cap); earlier M3.1-Flash threshold/repair/freeze figures come from 512k-window development rounds."

### B.4 Skill-catalog replay and BEAM memory setup (Sections 3.4–3.5)

- Skill-catalog replay "runs the production local configuration builder and window hooks against a stub provider across 61 real skills (17 built-in, 44 user; 512k window, three turns per mutation) and 25–2,000 synthetic skills (128k and 1M windows), counting four ASCII characters per estimated token."
- Memory sweep "uses M3.1-Flash on 8 conversations (144 questions) from BEAM's 1M tier (Tavakoli et al., 2025) after auditing ∼20% of reference rubrics; scripted assistant replays bound cache-hit rates from above, retrieval tools are toggled during post-replay probing in coordinator arms, and shadow-billed main-request costs cover 3 conversations excluding background compaction and idle memory-extraction calls (Section 3.5)."

### B.5 Benchmark cohorts and historical rounds

Computer-use and browser-use cohorts:

- "OSWorld 2.1 schedules 108 × 2 runs on an M4 checkpoint (800-step cap, 16 h timeout): completed/failed runs are 191/25 (original) vs. 204/12 (optimized), yielding 175 usage-complete final-trajectory pairs across 93 tasks (64.56M → 31.45M tokens/run, −51%, 95% CI [−57.9, −43.7]%, 20,000 task-bootstrap draws)."
- "WebArena Verified schedules all 210 hard-subset tasks with complete final ledgers in both arms, passing 170 vs. 174 tasks (+1.9 pp, 95% CI [−2.4, 6.7])."

PTC historical M3.1-Flash round (Table 18, matched-build, fixed harness build; scores over all 450 and 189 runs; resource means over 448 and 114 matched completed first-attempt runs, verifier excluded):

| Benchmark | Score (0–100) | Tokens/run (M) | Requests/run |
|---|---|---|---|
| Internal coding benchmark (150 tasks × 3) | 45.1 → 46.0 | 10.96 → 9.54 (−13%) | 104.3 → 92.6 (−11%) |
| GDPval (63 tasks × 3) | 70.5 → 69.2 | 12.55 → 8.18 (−35%) | 101.8 → 70.1 (−31%) |

## C. Evaluation Task Sets
**Covers:** Appendix C, C.1 (Table 19; Tool Search, perception holdout, 79-task protocol)

Table 19 indexes the task suites not detailed in Table 12:

| Task set | Size | Source | Used in |
|---|---|---|---|
| Internal coding benchmark | 150 tasks | Internal | §3.3 |
| GDPval | 63 / 8 / 25 / 220 tasks | Public (Patwardhan et al., 2026) | §3.3, §4.3, §4.4, §6.2 |
| BEAM (1M-tier subset) | 8 conv., 144 questions | Adapted BEAM (Tavakoli et al., 2025) | §3.5 |
| WA60 / WebArena Verified | 60 / 210 tasks | Public (El Hattami et al., 2025; Zhou et al., 2024) | §3.6, §6.2 |
| OSWorld 2.1 / diag. subset | 108 / 24 tasks | Public (Xie et al., 2024; Yuan et al., 2026) | §3.6, §6.2 |
| Eight-group attention suite | 24 tasks (16 bin. + 8 GDPval) | Public (BIRD Team, 2025; Chowdhury et al., 2024; Merrill et al., 2026; Opsahl-Ong et al., 2026; Patwardhan et al., 2026) | §4.3 |
| Product coordination suite | 59 tasks | Internal rubric | §4.4 |
| Coordinator–worker suite | 111 tasks | 9 suites (App. F.2) | §4.4 |
| File-edit / retrieval suites | 93 / internal tasks | Internal | §6.3 |
| 230-task benchmark | 230 tasks | Curated from public suites | §6.5 |

### C.1 Tool Search, perception holdout, and 79-task general-work suites

Tool Search suites:

- "The 42-task bilingual main suite spans seven groups over 32 MCP-Atlas servers (162 tools, ∼48k tokens incl. core tools); the 16-task threshold suite crosses seven nested pools (25k–44k tokens, ≤ 64 tools, 111 records × 5 epochs); the 24-record three-turn freeze suite mutates local stub servers between turns 2 and 3; and the 120-query offline retrieval set splits English and Chinese exact/keyword queries equally."

Perception development vs. held-out splits:

- "In WebArena Verified (210 tasks), 92 tasks share templates with WA60 and 118 use disjoint held-out templates; in OSWorld 2.1 (108 tasks), 24 diagnostic tasks informed iteration and 84 were held out from selection."
- "Table 20 confirms substantial request and token reductions on both held-out subsets with no statistically significant score drop."

Table 20 — optimized-over-reference request and token ratios (< 1 saves resources) with 95% task-cluster bootstrap intervals:

| Set | Tasks | Requests | Tokens | Score (difference) |
|---|---|---|---|---|
| Browser use, 210-task set (M3.1-Flash) — All tasks | 210 | 0.54 [0.51, 0.58] | 0.38 [0.34, 0.41] | 170 → 166 (−1.9 [−7.1, 3.3]) |
| Shared WA60 templates | 92 | 0.57 [0.52, 0.62] | 0.41 [0.36, 0.47] | 74 → 76 (+2.2 [−6.5, 10.9]) |
| Held-out templates | 118 | 0.53 [0.48, 0.58] | 0.35 [0.31, 0.41] | 96 → 90 (−5.1 [−11.0, 0.8]) |
| Computer use, OSWorld 2.1 (M4, tasks / runs) — All tasks | 101 (189) | 0.57 [0.51, 0.64] | 0.51 [0.44, 0.58] | 70.8 → 73.7 (+2.9 [−1.1, 7.3]) |
| Diagnostic set | 24 (45) | 0.46 [0.37, 0.56] | 0.36 [0.28, 0.47] | 77.4 → 81.7 (+4.2 [−6.4, 15.8]) |
| Held-out tasks | 77 (144) | 0.61 [0.53, 0.69] | 0.56 [0.47, 0.65] | 68.6 → 71.2 (+2.5 [−1.5, 7.0]) |

79-task general-work protocol:

- "Tasks span eleven workflow families and nine capability tags," with goals, inputs, deliverable contracts, and executable/rubric binary items locked prior to agent execution; evaluator-script faults are separated from agent execution failures.
- "The baseline snapshot in Table 13 was recorded in MiniMax Code `0.8.0` on the M4 checkpoint (max effort)."
