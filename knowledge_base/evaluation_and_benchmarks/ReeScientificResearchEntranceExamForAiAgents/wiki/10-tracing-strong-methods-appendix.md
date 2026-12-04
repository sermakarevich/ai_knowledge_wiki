[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Tracing Strong Methods (Appendix D–G)
**In one sentence:** For each task an LLM judge traces the best method through papers and public code into four originality classes, while the appendix breaks results down by area/type/modality, token use, benchmark comparison, and one full recorded run.
## Key points
- For each task, a separate session of GPT-6 Astra at highest reasoning effort with web search reads the four runs beside the expert solution, including trajectory, final method, experiment log, and scores.
- The judge describes each final method and the components that give its gain, and traces the central idea of the best final method of the two leading agents through papers, write-ups and public code.
- Each traced method is placed in one of four classes: existing methods combined into a problem-built pipeline, the field's standard method tailored to the data and metric, a method transferred from another field and adapted, or an idea with no close prior work.
- When evidence cannot settle a class, the method is left unclassified; non-obvious combinations and cross-field transfers count as going beyond tailoring in Section 5.3.3.
- The two leading agents have a positive mean margin in every area, with Claude Opus 5.5 ranging from +11.8 (Mathematics & Computing) to +20.1 (Earth & Environmental Sciences).
- The two leading agents differ about fivefold in token use: median total tokens per run are 21.6M for Claude Opus 5.5 versus 106.2M for GPT-6.1 Sol.
- REE uses a continuous 0-starter to 100-upper-bound scale with an expert solution under comparable conditions, held-out test instances, and evaluation at intermediate times.
---
## D Tracing Strong Methods
**Covers:** Appendix D

> "For each task, an LLM judge, a separate session of GPT-6 Astra at its highest reasoning effort and with web search, reads the four runs beside the expert solution, including the trajectory, final method, experiment log, and scores of each run."

Process from the chunk:

- Describes each final method and the components that give its gain.
- Traces the central idea of the best final method of the two leading agents through papers, write-ups and public code, searching for each named component and for public implementations of it.
- Places that method in one of four classes:
  1. existing methods combined into a pipeline built for the problem
  2. the standard method of the field tailored to the data and the metric of the problem
  3. a method transferred from another field and adapted
  4. an idea with no close prior work
- When the evidence cannot settle a class, it leaves the method unclassified.
- "Combinations it judges non-obvious, and methods transferred across fields, count as going beyond tailoring in Section 5.3.3."

## E Results by Group
**Covers:** Appendix E, Tables 5–6

Table 5 statement: "The two leading agents have a positive mean margin in every area. Each cell gives an agent's mean margin B − E by area, problem type, and data modality, and in parentheses its win rate in percent."

Types and modalities with fewer than five tasks share one row; modalities use short names of Table 2.

| Group | Claude Opus 5.5 | GPT-6.1 Sol | GLM-5.3 | Grok 4.7 |
|---|---|---|---|---|
| Area: Earth & Environmental Sciences | +20.1 (100) | +15.4 (92) | +6.4 (75) | +7.5 (92) |
| Area: Physical Sciences & Engineering | +18.2 (96) | +16.0 (88) | +8.7 (80) | +5.3 (68) |
| Area: Life & Health Sciences | +15.6 (79) | +15.6 (84) | +6.3 (79) | +3.3 (74) |
| Area: Language, Society & Culture | +12.2 (83) | +12.1 (67) | +3.0 (62) | −2.2 (54) |
| Area: Mathematics & Computing | +11.8 (75) | +10.4 (80) | −3.3 (40) | −7.3 (30) |
| Type: Regression | +21.4 (95) | +16.6 (86) | +8.4 (77) | +9.0 (82) |
| Type: Inverse problems | +17.9 (88) | +22.7 (88) | +4.0 (75) | +5.9 (75) |
| Type: Structured prediction | +16.6 (72) | +15.2 (67) | +5.2 (67) | −2.6 (61) |
| Type: Classification | +13.3 (100) | +12.6 (87) | +6.7 (78) | +1.8 (65) |
| Type: Combinatorial optimization | +10.0 (64) | +6.3 (71) | −7.0 (21) | −11.6 (14) |
| Type: Ranking & embedding | +5.0 (67) | +5.0 (67) | −4.0 (33) | −3.4 (33) |
| Type: Forecasting, continuous opt. and modeling | +14.8 (100) | +16.8 (100) | +8.8 (100) | +3.5 (78) |
| Modality: Signals | +20.4 (100) | +14.9 (92) | +6.3 (77) | +6.9 (77) |
| Modality: Molecules | +18.2 (100) | +18.0 (92) | +12.3 (92) | +8.1 (75) |
| Modality: Audio | +15.5 (89) | +15.5 (78) | +8.9 (67) | −0.5 (44) |
| Modality: Graphs | +14.7 (100) | +12.6 (80) | +7.8 (100) | +5.5 (100) |
| Modality: Text | +14.4 (76) | +13.0 (67) | +3.7 (57) | −1.8 (52) |
| Modality: Tables | +12.4 (94) | +11.9 (81) | +1.7 (69) | +0.4 (75) |
| Modality: Mathematical instances | +10.2 (64) | +8.9 (79) | −1.8 (36) | −6.8 (21) |
| Modality: Geometry, images and sequences | +17.9 (80) | +18.0 (90) | −0.6 (70) | +0.6 (70) |

Table 6 statement: "The two leading agents differ about fivefold in token use. The table gives each agent's median output and total tokens per run, over the runs with token records, and the Spearman correlation between a run's score and its output tokens."

Total tokens are input tokens, cached ones included, plus output tokens.

| Agent | Output tokens | Total tokens | Spearman (score, output) |
|---|---|---|---|
| Claude Opus 5.5 | 148 k | 21.6 M | 0.20 |
| GPT-6.1 Sol | 768 k | 106.2 M | 0.31 |
| GLM-5.3 | 268 k | 85.9 M | 0.22 |
| Grok 4.7 | 101 k | 15.0 M | 0.24 |

## F Full Comparison with Related Benchmarks
**Covers:** Appendix F, Table 7

Table 7 extends the comparison in Table 1 with each benchmark's scoring rule and with ScienceAgentBench.

Scales and evaluation over time from the chunk:

- Benchmarks with continuous scores often define the scale by a reference: RE-Bench sets a reference solution to 1, MLRC-Bench sets the top competition entry to 100, and Agent4Sci reports the gain over the published best.
- "A scale defined this way moves when the reference improves."
- Other benchmarks fix both ends in advance: RSI-Exam between a starting solution and an upper bound and AI4AI-Bench between an uninformative model and the task optimum.
- "REE uses a scale of this kind, and the expert baseline is measured on it for every problem."
- Time tracking: RE-Bench plots score against time, PaperBench evaluates at several points, LHTB 2.0 runs its verifier every 30 minutes, Agent4Sci plots running-best curves on validation data.
- "In REE, intermediate solutions taken at fixed hours are evaluated on the held-out test instances."

Table 7 key (verbatim): "Horizon: wall-clock time of one agent run. Score: C continuous, P/F pass/fail, R rubric, followed by what the ends of the scale stand for, where open means that the scale has no fixed top." Human reference with ✓ means evaluated under comparable conditions. Held-out: test instances hidden, no score on them during the run. Over time: solutions also evaluated at intermediate times. Symbols: ✓ yes, ∼ in part, × no, – not applicable, n.s. not stated.

| Benchmark | Tasks / Fields | Horizon | Score | Human reference | Held-out | Over time |
|---|---|---|---|---|---|---|
| MLE-bench | 75 ML engineering on Kaggle | 24 h | P/F: Kaggle medal | ∼ Kaggle leaderboard, recorded | ∼ (a) | ∼ |
| RE-Bench | 7 ML R&D | 8 h (b) | C: 0 start, 1 author's reference; open | ✓ 71 runs by 61 experts, 8 h, same VMs | ∼ (c) | ✓ |
| PaperBench | 20 ML, 12 ICML topics | 12 h | R: 100% = full replication | ∼ 8 ML PhDs on 4 papers | – | ∼ |
| ScienceAgent-Bench | 102, 4 sciences | n.s. | P/F: success criteria | × | ∼ | × |
| MLRC-Bench | 7 ML, conference competitions | 5–10 h | C: 0 baseline, 100 top entry; open | ∼ top entry, recorded or re-run | ✓ | ∼ |
| ALE-Bench | 40 Heuristic optimization | 4 h (d) | C: contest performance rating; open | ∼ contestants, recorded | ✓ | ∼ |
| AIRS-Bench | 20 ML, 7 categories | 24 h | C: 0 worst run, 1 literature SOTA; open | ∼ literature SOTA, quoted | ∼ (a) | ∼ |
| NatureBench | 90, 6 science domains | 4 h | C: gap to paper SOTA; open | ∼ paper SOTA, quoted | ∼ (c) | ∼ |
| Agent4Sci | 25, 11 science domains | 12 h | C: gain over published best; open | ∼ published best, re-run as the start | ✓ | ∼ |
| FrontierCS 2 | 48, 13 computer-science domains | 5 h | P/F: beats reference on every metric; C: 0–100 per task | ✓ authors' code, same held-out suite | ✓ | ∼ |
| LHTB 2.0 | 77, 13 domains | 3 h | C: progress ladder, 1 = all stages | × | ✓ | ✓ |
| RSI-Exam | 88, 6 domains | 12 h | C: 0 start, 0.6 reference, 1 bound | ∼ frontier-calibrated reference run by task author | ✓ | ∼ |
| REE (ours) | 100, 23 domains | 12 h | C: 0 starter, 100 upper bound | ✓ expert solution, comparable conditions | ✓ | ✓ |

Footnotes: (a) agent sees test inputs but not answers; (b) runs of 30 min, 2 h, 8 h, best-of-k totals up to 32 h; (c) agent sees its score on test instances during run; (d) rules set contest length (~4 h to 2 weeks), paper runs use 4 h.

## G The Recorded Run in Full (start)
**Covers:** Appendix G opening, setting-up phase

- The run of Section 5.3.1, GPT-6.1 Sol on structural breaks in time series, saved 32 versions over 11.9 hours.
- Its experiment log records, for each version, the change, measurements taken and its decision, plus separately the branches explored without changing the solution.
- "Read in order, the run falls into four phases. Development scores are the task's AUC on the agent's own validation data."
- Setting up (to 13 minutes): log opens with a plan for generalization, with validation by leaving one development instance out at a time and held-out instances whose labels would not be inspected until a candidate was selected.
- Agent first computed a broad set of distribution, dependence and boundary-window features and tried an unsupervised combination, which it rejected while keeping the features.
- "At 13 minutes it replaced the starter solution with a learned blend of a regularized logistic regression and extremely randomized trees, and its development score rose from 0.59 to 0.70."
