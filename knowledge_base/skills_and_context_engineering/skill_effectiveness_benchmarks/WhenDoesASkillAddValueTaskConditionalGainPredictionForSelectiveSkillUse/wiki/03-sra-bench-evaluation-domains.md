[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# SRA-Bench Evaluation Domains and Protocol
**In one sentence:** Four SRA-Bench domains plus SpreadsheetBench are evaluated under three fixed agent stacks with paired with/without-skill executions, and a unified leave-one-task-out k=6 same-family signed-gain predictor (SkillDelta) is tested for gain-sign ranking (RQ1) and selective-use decision value (RQ2).
## Key points
- Task/skill inventory is ToolQA (1,430 tasks / 14 skills), MedCalc-Bench (1,100 / 55), BigCodeBench (1,136 / 139), LogicBench (760 / 19), and SpreadsheetBench (399 / 1 external skill source).
- Three fixed target-agent stacks — Qwen-Turbo, GLM-5.3-Flash, DeepSeek-V4-Flash — each run every task with and without its skill at temperature zero with frozen artifacts and benchmark-provided evaluators.
- Skill-enabled condition uses the supplied skill for ToolQA and LogicBench, a calculator skill for MedCalc-Bench, all gold skills for BigCodeBench, and an externally optimized spreadsheet skill with a pinned evaluation harness.
- Execution repeats: Qwen-Turbo and GLM-5.3-Flash use one paired execution per task except LogicBench (three-repeat means); DeepSeek-V4-Flash uses three-repeat means on all five benchmarks; profiles and token ledgers are frozen per stack and never pooled.
- SkillDelta prediction averages signed gains from up to k=6 same-family neighbors with nonnegative cosine weights on shared question-only text-embedding-3-small vectors (1,536 dims, L2-normalized), enabling the skill only when score is strictly positive.
- RQ1 gain-sign AUROC: paired evidence improves over the no-outcome reference on 12 of 15 stack–benchmark panels and over the with-skill-only reference on 12, exceeding both on 10; SkillDelta continuous scores exceed binary self-judge scores on all 15 panels.
- RQ2 decision value: SkillDelta improves success over Always-off and saves tokens versus Always-on on all 15 panels (mean 63.12% vs 64.04% Always-on, 20.8% mean token savings, range 3.0–49.4%), with 14 task-bootstrap intervals excluding zero and +4.3% mean success over rate-matched random activation (0.61% within-group + 3.72% between-group).
- Direct self-judgment enables the skill on over 91% of tasks in 14 of 15 panels (exception DeepSeek-V4-Flash SpreadsheetBench at 44.4%) and increases total tokens by 2.6–98.2% relative to Always-on including its routing call.
---
## Task and skill inventory (Table 1)
| Benchmark | Tasks | Skills |
|---|---|---|
| ToolQA | 1,430 | 14 |
| MedCalc-Bench | 1,100 | 55 |
| BigCodeBench | 1,136 | 139 |
| LogicBench | 760 | 19 |
| SpreadsheetBench | 399 | 1‡ |

> "‡ External skill source, not from the SRA-Bench skill corpus."

**Covers:** Table 1: Task and skill inventory

## Agent stacks and paired execution
- Stacks: Qwen-Turbo, GLM-5.3-Flash, and DeepSeek-V4-Flash.
- Each task executed with and without its supplied skill, using temperature zero, frozen artifacts, and benchmark-provided evaluators.
- Skill-enabled mapping: supplied skill for ToolQA and LogicBench; calculator skill for MedCalc-Bench; all gold skills for BigCodeBench; externally optimized spreadsheet skill with pinned harness for SpreadsheetBench.
- Repeats: main Qwen-Turbo and GLM-5.3-Flash results use one paired execution per task except LogicBench (three-repeat means); DeepSeek-V4-Flash uses three-repeat means on all five benchmarks.
- RQ3 uses repeated-execution panels to study support-gain precision.
- Execution profiles and token ledgers frozen separately per stack; outcomes never pooled across stacks.

**Covers:** Section 4.1/4.2 setup text (p. 5)

## Within-inventory leave-one-task-out evaluation
- Retrospective leave-one-task-out: both outcomes of each target excluded from its support.
- Shared representation: question-only text-embedding-3-small vectors (1,536 dimensions), L2-normalized before cosine similarity, for all three agents.
- Rule on every benchmark: average signed gains from up to k = 6 same-family neighbors with nonnegative cosine weights; enable skill when score strictly positive; if fewer than six neighbors, use all available; empty support yields score zero and Skip skill.
- "Family" denotes recorded task group: supplied-skill families, BigCodeBench focal groups, or SpreadsheetBench task types.
- Prospective panels test new targets under historical frozen settings: after fixing each action, take recorded success and execution tokens from skill-enabled condition if action is use, otherwise from no-skill condition, reconstructing policy outcomes without additional executions.
- Direct self-judgment: target agent gets question plus same skill text as skill-enabled condition, without historical outcomes or support statistics; one shared prompt requests binary use/no-use; fixed parser accepts unique decision label and maps ambiguous or empty responses to no-use.
- Outcome-free relevance gate: task–skill TF–IDF cosine similarity with median threshold fixed before outcomes are read.
- With-skill-only predictor averages skill-enabled outcomes over same neighbors and weights, isolating value of paired gains; TF–IDF kNN and family-mean controls receive same paired support as SkillDelta.
- Evidence-scaling diagnostics (RQ3): vary support-pool size, neighborhood size, or retained execution repetitions and measure gain MAE against fixed empirical targets; repetition sweep holds neighborhoods fixed.

**Covers:** Section 4.2 Within-inventory leave-one-task-out evaluation

## RQ1: Skill-gain structure and prediction
- Motivation: "Both helpful and harmful outcomes occur under the same supplied skill" and this variation, hidden by skill-level averages, motivates predicting task-level gains.
- Metric: AUROC for positive (Db > 0) versus nonpositive observed gains on held-out tasks.
- Figure 2 compares paired history against relevance, self-judge, and with-skill-only scores; paired and with-skill-only use identical target-excluded, same-family k = 6 neighborhoods and weights; dashed lines denote chance.
- Outcome: "Across the 15 stack–benchmark panels in Figure 2, paired evidence improves AUROC over the no-outcome reference on 12 panels and over the with-skill-only reference on 12; it exceeds both on 10."
- Consistency: "The gains are most consistent on ToolQA and MedCalc-Bench."
- Contrast: "BigCodeBench provides the clearest contrast: on all three stacks, its outcome-free lexical score ranks gains better than the paired predictor."
- With-skill-only exceeds paired on Qwen-Turbo BigCodeBench and SpreadsheetBench, and on DeepSeek-V4-Flash ToolQA.
- Self-judge behavior: "Direct self-judgment enables the skill on over 91% of tasks in 14 of 15 panels; DeepSeek-V4-Flash SpreadsheetBench is the exception at 44.4%."
- "Its policy is therefore usually close to Always-on and offers little gain-sign discrimination."
- "SkillDelta's continuous scores exceed the binary self-judge scores in AUROC on all 15 panels."

**Covers:** Section 4.3.1 RQ1 (Figure 2)

## RQ2: Decision value of gain prediction (Table 2)
Table 2: Task success and token change under the unified protocol (Off / On success %, Self-judge / SkillDelta success %, Self-judge / SkillDelta token savings % vs Always-on):

| Model | Benchmark | Off | On | Self-judge | SkillDelta | Self-judge tok. | SkillDelta tok. |
|---|---|---|---|---|---|---|---|
| Qwen-Turbo | ToolQA | 28.6 | 44.7 | 44.5 | 44.5 | -5.3 | 10.4 |
| Qwen-Turbo | MedCalc-Bench | 43.2 | 71.7 | 70.5 | 70.6 | -65.8 | 14.8 |
| Qwen-Turbo | BigCodeBench | 43.7 | 51.4 | 51.4 | 47.4 | -98.2 | 49.4 |
| Qwen-Turbo | LogicBench | 75.5 | 87.2 | 87.4 | 85.2 | -78.7 | 29.1 |
| Qwen-Turbo | SpreadsheetBench | 15.5 | 19.8 | 18.3 | 17.8 | -72.3 | 36.2 |
| GLM-5.3-Flash | ToolQA | 38.7 | 45.0 | 45.1 | 47.8 | -2.6 | 23.8 |
| GLM-5.3-Flash | MedCalc-Bench | 78.4 | 83.3 | 83.3 | 88.3 | -27.8 | 41.1 |
| GLM-5.3-Flash | BigCodeBench | 52.0 | 63.3 | 63.2 | 59.8 | -65.4 | 25.4 |
| GLM-5.3-Flash | LogicBench | 69.2 | 85.1 | 84.3 | 83.9 | -91.0 | 8.2 |
| GLM-5.3-Flash | SpreadsheetBench | 46.1 | 73.4 | 68.4 | 72.4 | -26.0 | 4.8 |
| DeepSeek-V4-Flash | ToolQA | 25.5 | 38.3 | 37.9 | 37.9 | -5.8 | 3.0 |
| DeepSeek-V4-Flash | MedCalc-Bench | 74.3 | 89.4 | 88.8 | 90.1 | -66.1 | 12.4 |
| DeepSeek-V4-Flash | BigCodeBench | 49.3 | 61.5 | 61.5 | 57.7 | -85.3 | 26.5 |
| DeepSeek-V4-Flash | LogicBench | 74.4 | 85.1 | 84.0 | 83.6 | -85.6 | 19.5 |
| DeepSeek-V4-Flash | SpreadsheetBench | 46.5 | 61.4 | 49.4 | 59.9 | -28.5 | 8.0 |

Notes from chunk: "Token savings are relative to Always-on. SkillDelta uses target-excluded, same-family cosine-weighted k = 6 signed-gain scores and threshold zero. Its execution costs exclude history collection and encoding; self-judge includes its routing call."
- At zero-threshold operating points, SkillDelta improves observed success over Always-off and saves tokens relative to Always-on on all 15 panels; 14 task-bootstrap intervals for success gain exclude zero.
- At same expected skill-use rate, SkillDelta achieves higher success than random activation in all 15 panels, average absolute gain 4.3%; matching each recorded task group's use rate separates this into 0.61% from within-group selection and 3.72% from between-group allocation.
- "The larger allocation term reflects directing the same expected number of skill uses toward groups with higher average observed gains."
- Finer task selection clearest on ToolQA: three-agent mean 4.41%, all three conditional intervals exclude zero; elsewhere within-group intervals include zero except negative interval on Qwen-Turbo BigCodeBench.
- Cost trade-off: across 15 equally weighted panels, mean success 63.12% versus 64.04% for Always-on, with 20.8% mean token savings (range 3.0–49.4%); success below Always-on in 12 of 15 panels.
- "Direct self-judgment increases total tokens by 2.6–98.2% relative to Always-on, including its routing call."
- Figure 3 varies eta for ToolQA, MedCalc-Bench, and LogicBench; higher thresholds reduce skill use with benchmark- and agent-dependent success–cost trade-offs; default stars reproduce Table 2.
- Ridge controls use fixed grouped splits for all three agents; Dual Ridge adds incremental-token head to gain regression; matched-rule single Ridge uses same validation search without cost term; cost prediction saves more tokens on several panels, sometimes at lower test success.

**Covers:** Section 4.3.2 RQ2 (Table 2, Figures 6–7, Figure 3, Table 6)
