> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# 4 Results

**In one sentence:** Across all 47 Search-Engine Bench tasks, Claude Fable 5.2 with Claude Code leads at 52.7 Score@1 as the only configuration above 50, all eight open-weight models stay below 30, and failures are concentrated in four recurring bottlenecks — aligning designs with task requirements, balancing quality against latency/memory limits, using validation reliably, and generalizing beyond small public validation sets.

## Key points

- Claude Fable 5.2 (max, Claude Code) leads all 14 configurations at **52.7** Score@1 [46.0, 59.4], followed by Claude Opus 5.5 (48.4), GPT-6.1 Sol (46.4), and GPT-6 Astra (45.9); all eight open-weight models stay below 30, led by DeepSeek V4.1 Flash 1017 at 27.6.
- Three performance tiers separate cleanly: the top five proprietary configurations (42.5–52.7) beat all lower models at p < 0.001 (all 45 pairs), and the top three open-weight models (25.4–27.6) beat the bottom six at p < 0.05 (all 18 pairs), while within-tier margins of 1–4 points are not statistically distinguishable.
- Similar scores can cost very differently: GPT-6.1 Sol matches GPT-6 Astra (46.4 versus 45.9, p = 0.855) at under one-fifth the cost ($250.79 versus $1,339.08), and six configurations — MiMo-V2.6-Flash, DeepSeek V4.1 Flash 1017, GPT-6.1 Terra, GPT-6.1 Sol, Claude Opus 5.5, and Claude Fable 5.2 — form the cost–score Pareto frontier.
- The search-stack gap reverses between custom pipeline design and model adaptation: leading proprietary agents lead by roughly 20 points on Core Search Pipeline and Retrieval-Augmented Generation, but on Model Training Kimi K3 (41.9) finishes ahead of Claude Fable 5.2 (39.0) and close to stage leader Claude Opus 5.5 (43.0).
- Quality-gated efficiency separates agents far more sharply than quality alone: Claude Opus 5.5 (91.9) and Claude Fable 5.2 (90.5) on the five efficiency tasks, versus GPT-6.1 Sol at 52.7 and open-weight models peaking at 31.2, because gated rubrics award zero credit when either the quality floor or the runtime target is missed.
- Of 658 trials, 541 (82.2%) produced valid solutions with positive scores but only 141 (21.4%) reached 50 points and 15 (2.3%) earned full credit; open-weight models received zero credit more than three times as often as proprietary models (25.8% versus 7.1%).
- In case studies, Claude Opus 5.5 beat the human-designed FollowIR-7B reference on instruction-following-embedding (harmonic p-MRR 0.1202 versus 0.1065), whereas GLM 5.3 fell below the authors' policy on budgeted-bimetric-retrieval (nDCG@10 0.8674 versus 0.8863) after evaluating in-sample at 0.9283.

---
## 4.1 Overall Performance

Results are reported for all 14 configurations across the 47 Search-Engine Bench tasks. All 23 GPU tasks were run on a single NVIDIA A100-SXM4 40GB GPU; 95% CIs are task-level bootstrap confidence intervals over 10,000 resamples across the 47 tasks; steps and time are per-task means, and tokens and cost are totals.

### Table 1 — All 14 configurations, ranked by Score@1 per group

| Model (Reasoning Effort) | Agent Harness | Score@1 ↑ | 95% CI | Steps | Time, min | Tokens, M | Cost, USD |
|---|---|---|---|---|---|---|---|
| **Proprietary Models** | | | | | | | |
| Claude Fable 5.2 (max) † | Claude Code | **52.7** | [46.0, 59.4] | 143.8 | 152.8 | 754.1 | $1,154.29 |
| Claude Opus 5.5 (max) † | Claude Code | 48.4 | [40.3, 56.5] | **110.0** | 109.8 | 912.8 | $498.74 |
| GPT-6.1 Sol (max) | Codex | 46.4 | [39.6, 53.2] | 168.0 | 103.4 | 939.0 | $250.79 |
| GPT-6 Astra (max) | Codex | 45.9 | [39.3, 52.4] | 128.9 | 103.4 | 700.9 | $1,339.08 |
| GPT-6.1 Terra (max) | Codex | 42.5 | [36.6, 48.4] | 262.9 | 92.9 | 2,248.8 | $232.30 |
| GPT-6 Luna (max) | Codex | 13.1 | [8.6, 18.6] | 143.0 | **86.9** | 817.2 | $13.78 |
| **Open-Weight Models** | | | | | | | |
| DeepSeek V4.1 Flash 1017 (max) | Claude Code | 27.6 | [20.8, 34.6] | 203.6 | 110.2 | 874.7 | $16.61 |
| Kimi K3.1 Pro (max) | Claude Code | 26.6 | [20.5, 33.2] | 183.5 | 98.5 | 786.9 | $240.61 |
| Kimi K3 (max) | Claude Code | 25.4 | [19.3, 32.0] | 116.4 | 133.0 | **435.2** | $290.18 |
| Step 5 Preview (max) | Claude Code | 19.5 | [14.0, 25.7] | 192.4 | 132.8 | 800.6 | $119.11 |
| MiMo-V2.6-Pro (max) | Claude Code | 18.6 | [13.3, 24.6] | 132.4 | 135.4 | 565.3 | $17.12 |
| GLM 5.3 (max) ‡ | Claude Code | 18.4 | [12.5, 24.8] | 140.1 | 127.0 | 580.3 | $191.41 |
| GLM 5.3 Flash (max) | Claude Code | 16.4 | [11.3, 22.2] | 160.3 | 139.4 | 663.2 | $24.80 |
| MiMo-V2.6-Flash (max) | Claude Code | 15.3 | [10.2, 20.9] | 116.5 | 152.8 | 474.1 | **$6.00** |

† On constrained-molecular-search, runs fell back to Claude Opus 5 after safety refusals for Fable 5.2 (1 refusal, 17.7) and Opus 5.5 (5 refusals, 19.6). ‡ GLM 5.3's text-only Z.ai endpoint returned HTTP 400 on five image tasks, counted as zeros. Bold marks best per column in the source table.

**Benchmark scores.** Claude Fable 5.2 is the only configuration above 50. Per-task averages (Figure 7) range from 85.0 on negative-constraint-retrieval down to 5.1 on budgeted-bimetric-retrieval, which awards credit only above the reference policy under a budget of 20 exact distance calls. On the 26 tasks with built-in reference anchors (anchor mean 11.7), the top five proprietary models exceed the anchor on 88.5%–100.0% of tasks (26/26 for Fable 5.2, mean score 50.8), versus 42.3%–69.2% for open-weight models (mean 50.5% of tasks, mean score 18.5). On the 18 tasks scored directly by raw metrics, Claude Fable 5.2 averages 53.8 and open-weight models span 18.7–35.4 (mean 24.0), which rules out harsh score scaling as the cause of modest scores (Appendix C.4).

**Robustness and significance.** Macro-averaged Score@1 agrees closely with five scale-invariant and per-task normalized aggregations (Spearman ρ ∈ [0.9604, 0.9912], p < 10^-7, Appendix C.4). Table 1 reports task-level bootstrap 95% CIs, and Appendix C.5 reports paired bootstrap intervals and two-sided paired permutation tests (Miller, 2024). Within-tier margins of 1–4 points, such as GPT-6.1 Sol versus GPT-6 Astra (46.4 versus 45.9, p = 0.855) and the top three open-weight models (p ≥ 0.602), are not statistically distinguishable.

**Cost–score trade-offs.** Figure 3 compares overall Score@1 against total coding-agent API cost across all 47 tasks, with the solid line tracing the cost–score Pareto frontier (log-scale cost axis from $5 to $2,000). Reported costs cover coding-agent calls at official API rates (off-peak rates for DeepSeek V4.1 Flash 1017) and exclude gateway APIs and verifier judges. The cheapest configuration overall is MiMo-V2.6-Flash at $6.00 for 15.3 Score@1, while the highest scorer, Claude Fable 5.2, costs $1,154.29.

## 4.2 Performance Breakdown

Figure 4 profiles the top three proprietary and top three open-weight configurations across search-stack stages, optimization objectives, and data types, with full 14-model breakdowns in Appendix C.6.

![Figure 4a — Search-stack stage](images/source-p9-1.png)

![Figure 4b — Optimization objective](images/source-p9-2.png)

![Figure 4c — Data type](images/source-p9-3.png)

*Figure 4: Category-level Score@1 (%) for the top three proprietary and top three open-weight configurations. (a) Mean Score@1 across the three search-stack stages. (b) Mean Score@1 across quality and quality-gated efficiency objectives. (c) Capability profiles across the six primary data types. Value labels in (a) and (b) mark the highest-scoring proprietary (bold) and open-weight configurations in each group, and full 14-model breakdowns appear in Appendix C.6.*

**Search-stack stages.** Performance reverses between custom pipeline design and model adaptation (Figure 4a). Leading proprietary agents score highest on Core Search Pipeline and Retrieval-Augmented Generation, where custom indexing, pruning, and multi-step orchestration yield roughly a 20-point group margin over open-weight models. On Model Training, proprietary scores fall while open-weight models reach their peak: Kimi K3 achieves 41.9, ahead of Claude Fable 5.2 (39.0) and GPT-6.1 Sol (33.2) and close to stage leader Claude Opus 5.5 (43.0). Standard fine-tuning and contrastive recipes narrow the gap when adapting a fixed backbone, so multi-stage systems design remains the main differentiator.

**Efficiency objectives and task settings.** The top five proprietary models cluster in the 40.2–48.2 range on standard quality tasks, but diverge widely on the five quality-gated efficiency tasks (Figure 4b): Claude Opus 5.5 (91.9) and Claude Fable 5.2 (90.5) reliably clear both quality floors and runtime targets, whereas GPT-6.1 Sol drops to 52.7 and open-weight models peak at 31.2. Because gated rubrics award zero credit whenever speedups hurt quality or accurate systems exceed runtime budgets, joint quality–efficiency optimization separates agents far more sharply than quality alone. Across other task axes, every model scores lower on baseline-improvement tasks than on from-scratch tasks, yet relative rankings and cross-tier margins stay consistent across starting point, compute, network policy, and provenance (Appendix C.6).

**Data types.** Claude Fable 5.2 leads on Text, Multimodal, and Code, Claude Opus 5.5 leads on Long Documents, and GPT-6.1 Sol leads on Embedding Vectors and Structured Data (Figure 4c). Embedding Vectors produce the widest tier gap (+29.0 points), as filtered and memory-bounded vector search requires low-level quantization and cache-aware layouts rather than library wrappers. By contrast, top open-weight models reach 30.2 against 31.2–37.9 for the top three proprietary models on Code, whereas Structured Data yields the lowest scores overall (14-model mean 22.3, Claude Opus 5.5 at 21.9) due to exact schema and constraint demands. The six data types are Text (19 tasks), Long Documents (8), Embedding Vectors (6), Multimodal (6), Structured Data (5), and Code (3).

## 4.3 Trajectory Analysis

Table 2 categorizes held-out outcomes across all 658 trials. Although 541 runs (82.2%) produced valid solutions with positive scores, only 141 (21.4%) reached 50 points and 15 (2.3%) earned full credit. Open-weight models received zero credit more than three times as often as proprietary models (25.8% versus 7.1%) and reached 50 points on 10.6% of trials versus 35.8%. Among the 117 zero-score runs, over half missed a quality threshold or baseline (38) or exceeded a time or memory limit (27), while 30 failed due to an interface, execution, or input-modality error.

> "Most lost credit therefore stems from system design, tuning, and validation choices."

### Table 2 — Held-out outcomes by model group

| Outcome | All trials: Runs | All trials: % | Proprietary: Runs | Proprietary: % | Open-weight: Runs | Open-weight: % | Share of zero scores: % |
|---|---|---|---|---|---|---|---|
| Positive score | **541** | **82.2** | **262** | **92.9** | **279** | **74.2** | |
| Scored at least 50 | 141 | 21.4 | 101 | 35.8 | 40 | 10.6 | |
| Scored 100 | 15 | 2.3 | 10 | 3.5 | 5 | 1.3 | |
| Zero score | **117** | **17.8** | **20** | **7.1** | **97** | **25.8** | **100.0** |
| Below quality threshold or baseline | 38 | 5.8 | 9 | 3.2 | 29 | 7.7 | 32.5 |
| Interface, execution, or input-modality error | 30 | 4.6 | 4 | 1.4 | 26 | 6.9 | 25.6 |
| Exceeded time or memory limit | 27 | 4.1 | 2 | 0.7 | 25 | 6.6 | 23.1 |
| Valid output, zero held-out quality | 17 | 2.6 | 3 | 1.1 | 14 | 3.7 | 14.5 |
| Failed compliance audit | 5 | 0.8 | 2 | 0.7 | 3 | 0.8 | 4.3 |

*282 proprietary-model trials and 376 open-weight-model trials. Percentages in each group use that group's trial count, and the last column gives each cause as a share of all zero scores. Because task scores are continuous normalized metrics rather than binary pass rates, the 50- and 100-point rows mark high-scoring and full-credit runs under each task's rubric.*

To uncover failure mechanisms, the authors sampled the three lowest-scoring runs from each of the 14 configurations (42 runs across 29 tasks) for structured diagnosis and manual consolidation (Appendix G). This yielded four recurring bottlenecks: aligning system designs with task requirements (**B1**), balancing retrieval quality against strict latency and memory limits (**B2**), using validation feedback reliably (**B3**), and generalizing beyond small public validation sets (**B4**). Appendix E links 36 run examples to specific trajectory steps.

Figure 5 measures bottleneck frequencies across all 47 tasks via three-judge majority voting (GPT-6 Luna, Claude Haiku 5.5, and Kimi K3, Appendix G) on four representative configurations: Kimi K3.1 Pro, DeepSeek V4.1 Flash 1017, and Claude Opus 5.5 with Claude Code, and GPT-6 Astra with Codex. **B4** appeared most broadly (19–31 of 47 runs, from 40.4% for Claude Opus 5.5 to 66.0% for Kimi K3.1 Pro). Proprietary models roughly halved **B1** (5–6 versus 8–10 runs) and **B2** (3–5 versus 11–12), yet unresolved validation errors (**B3**) remained common: 25 runs (53.2%) for Claude Opus 5.5, 12 (25.5%) for GPT-6 Astra, and 30 (63.8%) for DeepSeek V4.1 Flash 1017.

![Figure 5 — Bottleneck frequencies, part 1](images/source-p10-1.png)

![Figure 5 — Bottleneck frequencies, part 2](images/source-p10-2.png)

*Figure 5: Share of trajectories flagged for each recurring bottleneck across 47 tasks under three-judge majority voting, by model and harness. B1, B2, and B4 count occurrences during a run, whereas B3 counts unresolved issues remaining at submission (Appendix G).*

### 4.3.1 B1: Aligning System Designs with Specific Task Requirements

Agents often defaulted to fixed top-*k* outputs without matching the task's evaluation metric. In layout-page-search, the prompt asks for a compact set of supporting pages (at most ten) scored by evidence-set F1, and a single page suffices for 299 of the 515 held-out questions. DeepSeek V4.1 Flash 1017 with Claude Code validated locally with nDCG@10 and Recall@10 and returned ten pages on all but four queries, which cut precision to 10% on single-page questions. Rescoring its exact rankings with only the top page raises mean evidence-set F1 from 0.243 to 0.578.

### 4.3.2 B2: Balancing Retrieval Quality against Strict Latency and Memory Limits

Many tasks combine a strict latency or memory limit with a minimum quality floor and award zero credit when either fails. In filtered-ann-retrieval, queries earn credit only when returning all ten ground-truth neighbors within a 15 ms median limit. Kimi K3 with Claude Code retrieved all ten neighbors on every held-out query, yet all 30 exceeded the latency limit and scored zero. Conversely, on sparse-retrieval-pruning, GPT-6.1 Sol with Codex achieved an 18.7× speedup and 0.9935 Recall@100, enough for full speed credit, but its nDCG@10 of 0.8876 missed the 0.89 floor and earned zero.

### 4.3.3 B3: Using Validation Feedback Reliably during Iteration

Agents frequently misused local validation (for example, evaluating on training splits or mismatched metrics) or left known defects unfixed at submission (Figure 5). On filtered-ann-retrieval, Kimi K3 with Claude Code measured 26 ms for the scan alone on an unfiltered query after warm-up, well above the 15 ms end-to-end limit, yet shifted to optimizing fractional-coordinate queries instead. All ten unfiltered queries later exceeded the 15 ms latency limit on held-out evaluation.

Conversely, disciplined validation prevented regressions. On code-embedding-finetuning, Kimi K3.1 Pro with Claude Code noticed that extra training improved median rank while losing the sole top-1 hit on the ten public queries. Comparing checkpoints on a separate development split, it reverted to the earlier checkpoint, recovered the public hit, and earned 16 points on held-out evaluation.

### 4.3.4 B4: Generalizing beyond Small Public Validation Sets

Several tasks supply small public validation splits (three to eight queries) meant as format checks rather than full coverage of held-out query patterns, so **B4** captures whether agents construct broader stress tests. On biomedical-graph-retrieval, six submissions matched all eight public questions exactly, yet held-out accuracy across 20 queries with novel relation combinations dropped sharply from 13 matches for GPT-6.1 Sol to zero for Step 5 Preview (Figure 6).

![Figure 6 — Public vs held-out accuracy on biomedical-graph-retrieval](images/source-p11-1.png)

*Figure 6: Public and held-out accuracy on biomedical-graph-retrieval. All six submissions reported exact matches on eight public questions, shown by the open circles. Filled points show verifier scores on 20 held-out questions.*

Step 5 Preview built a parser around six fixed query templates and tested only within those templates. It finished all 20 held-out queries within the time limit, yet returned empty sets on 17 and matched none. By contrast, GPT-6.1 Sol wrote tests combining novel conditions, repaired its query planner when one failed despite perfect public accuracy, and achieved 13 held-out matches.

## 4.4 Case Studies

Table 3 compares two agent-built retrievers against human-designed reference systems: the first illustrates strong autonomous modeling, and the second exposes validation leakage.

### Table 3 — Held-out retrieval quality against each task's published reference method

| Task ID | Model and harness | Metric | Reference | Agent |
|---|---|---|---|---|
| instruction-following-embedding | Claude Opus 5.5 / Claude Code | Harmonic p-MRR | 0.1065 | **0.1202** |
| budgeted-bimetric-retrieval | GLM 5.3 / Claude Code | nDCG@10 | **0.8863** | 0.8674 |

*Reference anchors: the zero-shot FollowIR-7B reranker (Weller et al., 2025) (full-credit anchor) for instruction-following-embedding (where submissions adapt a frozen encoder on supplied training data), and the authors' two-round policy (baseline anchor) for budgeted-bimetric-retrieval. Bold marks the higher score in each row.*

**Instruction-Following Embedding.** Submissions adapt a frozen E5-large-v2 query encoder via a LoRA adapter (at most 512 KiB) against a fixed document index, using the zero-shot FollowIR-7B reranker's harmonic p-MRR (0.1065) (Weller et al., 2025) as the full-credit reference. Three of the 14 configurations earned full credit while passing all six nDCG@10 relevance thresholds, whereas four missed a threshold and scored zero. Rather than generating synthetic passages like FollowIR-7B, Claude Opus 5.5 with Claude Code built contrastive pairs directly from instruction edits: it selected a phrase from a corpus passage, edited the instruction with query and passage fixed, trained the adapter to shift that passage's rank accordingly, and penalized score changes on other passages. This retriever reached 0.1202 harmonic p-MRR across 84 held-out query groups while passing all relevance thresholds.

**Budgeted Bimetric Retrieval.** On this lowest-scoring task (at most 20 exact distance calls per query), GLM 5.3 with Claude Code trained three gradient-boosted models on the 500 public development queries for a three-round selection policy. On an out-of-sample 100-query split, the policy scored 0.8615 against 0.8933 for the authors' feedback baseline, with cross-validation near 0.878. After retraining on all 500 queries, however, the agent evaluated in-sample and logged 0.9283 nDCG@10. Across 3,452 held-out queries (17,260 measurements within budget), nDCG@10 fell to 0.8674 against 0.8863 for the reference policy, with 244 queries scoring zero.

**Covers:** Section 4 Results — §§4.1 (overall performance, Table 1, Figure 3), 4.2 (performance breakdown, Figure 4), 4.3 (trajectory analysis, Table 2, Figure 5, bottlenecks B1–B4, Figure 6), and 4.4 (case studies, Table 3).
