> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Raven-Design Visual Results, Raven-Oncall Automation, and Skill Retrieval

**In one sentence:** Raven-Design wins all six visual-benchmark settings by small but consistent margins and composes other specialists' work into complete deliverables, Raven-Oncall beats Claude Code on long-running AI4AI and AI4S jobs at lower cost, and curated skill retrieval (SkillCorpus) improves all twelve harness-backbone-benchmark cells, with larger gains under Raven than OpenClaw.

## Key points
- Raven-Design scores highest in all six benchmark-backbone settings (SVG, Dashboard, GDPval × GPT-5.6 Luna and Claude Opus 5), beating the strongest alternative (Hermes Agent in four settings, Claude Code in two) by 0.3 to 2.8 points; the largest gap to one baseline is 15.5 points over Claude Code on Dashboard with GPT-5.6 Luna.
- In seven showcase case studies (four decks, two posters, one website), Raven planned a task graph ending in a Raven-Design node; the Raven-Design node took 2:58 to 64:50, and each deck cost about US$0.80.
- On AI4AI (nanochat pretraining, 5 GPU-hour budget, start 1.108 BPB), Raven-Oncall with Claude Opus 5 reaches 1.038 BPB in 4.90 h versus Claude Code's 1.053 in 4.99 h; with DeepSeek-V4.1-Flash it reaches 1.037 in 3.74 h at 0.97 USD.
- On the 17-task AI4S benchmark, Raven-Oncall with Claude Opus 5 solves 14 (82.35%) versus 11 (64.71%) for Claude Code, with average runtime 85 vs 113 min, tokens 6.123M vs 16.328M, cost 5.10 vs 13.60 USD.
- Raven-Oncall uses campaigns (persistent records with target, measurements, permitted actions, budget), sleeps without model calls, and closes only through a report gate that rejects reports without a baseline or with claims contradicted by recorded state.
- SkillCorpus skill retrieval improves all twelve cell-benchmark comparisons; pooled gains are +7.5 ± 2.3 (SkillsBench), +1.51 ± 0.49 (GDPval), +2.79 ± 0.70 (QwenClawBench), z = 3.2, 3.1, 4.0.
- Raven gains more than OpenClaw from identical skill selections on SkillsBench (6.5 and 13.4 vs 4.2 and 5.8 points) and QwenClawBench (3.9 and 4.4 vs 1.5 and 1.3), because it completes an execute–verify–fix loop.
- Ablations and coverage: off-the-shelf retriever/reranker drops Pass@1 from 22.6% to 13.8%, raw crawl (~821,000 skill files) to 14.9% (baseline 9.2%); SkillsBench gain rises from 2.2 to 6.2 to 25.1 points as skill coverage increases.

---

## 7.5 (end) Visual Artifact Setup and Results
The opening fragment says entries provide product-level reference scores, with unspecified models and evaluation on all 238 tasks; the results "support the effectiveness of structuring slide generation around explicit layouts and artifact-level evaluation."

Evaluation also includes SVG generation and data-visualization dashboard tasks from ArtifactsBench [76], while GDPval [50] contributes spreadsheets, reports, and slide decks. An internal grader renders each deliverable, replays interactions where needed, and scores the checklist or rubric from 0 to 100. Scores use GPT-5.6 Luna as judge and are not comparable with official leaderboards.

### Figure 19 scores (Raven-Design / Hermes Agent / Claude Code, as read from the figure)
| Task | GPT-5.6 Luna | Claude Opus 5 |
|---|---|---|
| Dashboard | 69.1, 68.4, 53.6 | 66.3, 64.4, 62.8 |
| SVG | 77.2, 76.9, 72.7 | 86.2, 83.0, 83.4 |
| GDPval | 87.6, 87.3, 83.7 | 91.9, 89.1, 89.2 |

The order of values within each group follows the figure's legend (Raven-Design, Hermes Agent, Claude Code); this is consistent with the stated 15.5-point gap (69.1 − 53.6).

"Although the margins over the strongest alternative are modest, their consistency across task types and both backbones supports the broader utility of Raven-Design's visual workflow."

## Case Studies (Figure 20, Table 5)
Seven runs from the Raven repository showcase (docs/showcase.md): four decks, two posters, one interactive website. No human preference ratings.

| Case | Deliverable | Task graph | Design time (min:s) |
|---|---|---|---|
| (a) Song dynasty | Deck (Chinese) | 3R → R → D | 18:45 |
| (b) Greek polychromy | Deck (English) | 3R → R → D | 55:34 |
| (c) Pop music | Deck (English) | 3R → R → D | 47:03 |
| (d) Abstract art | Deck (English) | 3R → R → D | 64:50 |
| (e) Orchestration frameworks | Comparison board | 2R → D | 6:57 |
| (f) Light pollution | Poster series | [(3R → C) ∥ D] → D | 2:58, 13:57 |
| (g) GPS trilateration | Interactive website | [(2C → O) ∥ D] → D | 3:03, 17:03 |

R, C, O, D = Raven-Research, -Code, -Oncall, -Design; ∥ = concurrent branches.

- **Decks:** three Raven-Research nodes study aspects in parallel, a fourth synthesizes, Raven-Design builds the deck. Styles differ: ink-wash photography with red seal block (Song), split white-marble/painted cover (Greek polychromy), pop-art illustrations, flat geometric tiles. Interior slides keep a consistent palette and title position. Text states 19 to 65 minutes per deck and about US$0.80 each.
- **Comparison board:** built from two research reports; 24 cells (six frameworks × four dimensions) under a three-color key.
- **Light-pollution posters:** a Raven-Code node computes data-panel figures from three research reports; a separate Raven-Design node makes the key visual; a final Design node composes the key visual and four derived formats (2:3 street poster, data panel, 1:1 social square, 21:9 banner). Both posters print their sources.
- **GPS website:** two Raven-Code nodes write the computation and an independent counterpart, Raven-Oncall cross-checks, Raven-Design builds a page where the reader drags satellites and changes receiver clock drift. The page labels its Earth backdrop illustrative and geometry exact.

## 7.6 Raven-Oncall: Unattended Run-and-Watch Automation
Manages long-running jobs (training runs, solver cases, parameter sweeps). Each job is a campaign. The agent submits one round at a time and registers a wake-up with the proactivity scheduler, then waits without model calls; a model-free monitor wakes it early if the round finishes or diverges. Tools enforce constraints: every wait/terminate/resubmit decision must cite a recent measurement, compute requests are clamped to remaining budget, and capacity is allocated across campaigns.

### AI4AI setup
Autoresearch [29], derived from nanochat [28]; ~50M-parameter GPT; 300 s per training run; 5 GPU-hours on two A800 80GB GPUs; metric validation BPB averaged over seeds; starting script 1.108 BPB; one campaign per system; Claude Code got a separately written task statement with the same budget.

| System | Final BPB | Runtime (h) | Tokens (M) | Cost (USD) |
|---|---|---|---|---|
| Claude Code, Claude Opus 5 | 1.053 | 4.99 | 13.35 | 50.00 |
| Raven-Oncall, Claude Opus 5 | 1.038 | 4.90 | 9.38 | 39.40 |
| Raven-Oncall, DeepSeek-V4.1-Flash | 1.037 | 3.74 | 3.79 | 0.97 |

Reductions from 1.108 are 0.070 (Raven-Oncall) and 0.055 (Claude Code).

### AI4S benchmark
Internal set of 17 automatic scientific research tasks (structural mechanics, CFD, molecular simulation, numerical computation, LLM batch inference, embedding training, retrieval tuning, platform monitoring). Success judged manually against withheld reference values.

| System | Success rate | Runtime (min) | Tokens (M) | Cost (USD) |
|---|---|---|---|---|
| Claude Code, Claude Opus 5 | 64.71% (11/17) | 113 | 16.328 | 13.60 |
| Raven-Oncall, Claude Opus 5 | 82.35% (14/17) | 85 | 6.123 | 5.10 |
| Raven-Oncall, DeepSeek-V4-Flash | 41.18% (7/17) | 69 | 1.038 | 0.10 |

## 7.7 Skill Retrieval and Reuse
Setup: 407 tasks from SkillsBench [35] (87 tasks, eight domains, deterministic verifiers; Pass@1), GDPval [50] (220 tasks, LLM judge), QwenClawBench [53] (100 tasks, automated checks plus LLM judge). Raven and OpenClaw [57] are each paired with Qwen3.5-27B and Qwen3.5-397B-A17B; each cell runs a no-skill baseline and SkillCorpus, where a reference stack recalls and reranks candidates and an LLM selector injects at most two full skill bodies. Both harnesses get identical precomputed selections; three-run averages.

### Figure 23 (no-skill → SkillCorpus)
| Cell | SkillsBench | GDPval | QwenClawBench |
|---|---|---|---|
| Raven × Qwen3.5-27B | 10.0 → 16.5 | 82.6 → 83.8 | 66.9 → 70.8 |
| Raven × Qwen3.5-397B-A17B | 9.2 → 22.6 | 84.0 → 85.2 | 68.8 → 73.2 |
| OpenClaw × Qwen3.5-27B | 8.8 → 13.0 | 81.2 → 83.1 | 65.2 → 66.7 |
| OpenClaw × Qwen3.5-397B-A17B | 11.1 → 16.9 | 82.2 → 84.0 | 65.7 → 67.0 |

- **Consistent gains:** pooled +7.5 ± 2.3, +1.51 ± 0.49, +2.79 ± 0.70 (z 3.2, 3.1, 4.0). A single-run check with Claude Opus 4.7 in OpenClaw raises SkillsBench Pass@1 from 39.1% to 47.1%.
- **Larger gains with Raven:** with Qwen3.5-397B-A17B Raven hits 22.6%; one run resolves 19 failing tasks with 2 regressions (exact McNemar p < 0.001). Traces: OpenClaw often stops after reasoning, leaves scripts unexecuted, or skips the verifier; Raven completes an execute–verify–fix loop.
- **GDPval caveat:** all four cells improve 1.2 to 1.9 points with per-task reward SD of 20 to 27, not statistically distinguishable from zero individually.
- **Ablations (Raven, Qwen3.5-397B-A17B, SkillsBench):** off-the-shelf Qwen3 embedding/reranking: 22.6% → 13.8%; raw crawl of ~821,000 skill files: 14.9%; no-skill baseline 9.2%. As a standalone retriever on 75 core tasks, the fine-tuned stack matches SkillRouter [81] on Easy (Hit@1 0.760) and exceeds it on Hard (0.760 vs 0.720).
- **Skill coverage:** using the top reranker score as proxy, mean SkillsBench gain is 2.2 points (26 tasks below 0.45), 6.2 (40 tasks 0.45–0.75), 25.1 (17 tasks ≥ 0.75). Per-task Pearson r = 0.31 to 0.40; partial correlations after controlling for baseline 0.34 to 0.40. Mathematics (4 tasks) and Finance & Economics (9 tasks) show near-zero gains on Raven with Qwen3.5-397B-A17B.

**Covers:** end of Section 7.5 (Raven-Design visual evaluation and case studies, Figures 19–20, Table 5), Section 7.6 (Raven-Oncall, Figures 21–22), Section 7.7 (Skill Retrieval and Reuse, Figure 23), pages ~51–56, up to the start of Section 8 Related Work.
