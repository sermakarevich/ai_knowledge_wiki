[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# B. LOrE Midtraining Data Pipeline
**In one sentence:** The appendix describes a three-stage synthetic pipeline that proposes/selects up to 5→3 exploration directions per round, executes them, and then retrospectively synthesizes orchestration CoTs without copying the proposers' reasoning, plus collection statistics over 4,481 trajectories.
## Key points
- Sources problems from TCSTraining and FineProofs, both proof-based and rubric-graded, to build `LOrE` harness trajectories for supervised fine-tuning containing orchestration, execution, and final-answer reasoning.
- Separates direction generation/selection from orchestration-CoT synthesis so demonstrations do not directly copy the direction proposer's reasoning, which may exhibit the undesirable orchestration behaviors from Section 3.3.
- Stage 1 generates up to five candidate directions per round (GPT-5.6-luna `xhigh`, GPT-5.6-Sol `medium`, or DeepSeek-V4-Flash-0731 `high`) and retains directions but not their CoTs, then GPT-5.6-luna (`xhigh`) screens overlap, ranks by expected utility, and accepts up to three non-redundant directions.
- Stage 2 independently executes each selected direction with DeepSeek-V4-Flash-0731 (`high`) and executor instruction `ℐμ`, retains the full execution CoT plus a DeepSeek summary appended to the exploration context, then assesses completion with ground-truth answer in context (default eight ordinary rounds plus three guided-continuation rounds with reference-answer feedback).
- Retains trajectories only on an accepted final answer meeting a normalized rubric-score threshold (0.75 by default) plus the required termination check, and observes substantial reuse (rather than from-scratch rederivation) of accumulated findings in final-answer CoTs.
- Stage 3 synthesizes orchestration reasoning per round from only contemporaneous context plus candidate directions and accept/reject reasons — never the original proposal CoTs or later outcomes — keeping only text after DeepSeek's closing `</think>` tag and filtering out traces that do problem-solving instead of orchestration (GPT-5.6-Luna judge).
- Collection diagnostics: 88,036 candidates over 21,609 rounds (4.07/round) with 59,417 selected (67.5%); 47.8% of rounds use the full five-proposal budget and 80.8% select the maximum three; selection falls from 75.5% in round three to ~59% in rounds nine–eleven.
- Trajectories are bimodally shallow-or-deep (median three rounds; 54.6% stop after three rounds; 20.5% reach eleven rounds); the completion judge stops 78.2% early (97.6% FineProof vs 65.5% TCSBench-Training), so depth is confounded with difficulty and lower scores on long trajectories reflect harder problems, not harm from exploration.
---
## Dataset
**Covers:** Appendix B, Dataset

Problems are sourced from TCSTraining (see Appendix A) and from FineProofs [2]. The chunk states:

> "Both data sources consist of proof-based, rubric-graded problems."

## Overview of the three-stage pipeline
**Covers:** Appendix B, Overview

The pipeline constructs **`LOrE`** harness trajectories for supervised fine-tuning:

> "Each trajectory contains orchestration, execution, and final-answer reasoning."

Its design goal is to:

> "demonstrate effective exploration while reducing the undesirable orchestration behaviors identified in Section 3.3."

Mechanism for this: it separates "direction generation and selection from the synthesis of orchestration CoTs, allowing us to construct demonstrations without directly copying the direction proposer's reasoning."

| Stage | Function |
|---|---|
| Stage 1 | Propose and select directions |
| Stage 2 | Execute directions and assess completion; on insufficient evidence, return to Stage 1 with updated context |
| Stage 3 | Once an accepted final answer exists, synthesize orchestration reasoning for the preceding rounds |

## Stage 1: Propose and select directions
**Covers:** Appendix B, Stage 1 (1a–1b)

**1a. Candidate generation.** Given the problem and accumulated exploration context, generate up to five candidate directions using GPT-5.6-luna (`xhigh`), GPT-5.6-Sol (`medium`), or DeepSeek-V4-Flash-0731 (`high`), "balancing generation cost, diversity, and quality," prompted to propose directions "likely to advance the current reasoning." The pipeline retains "the proposed directions but not the CoTs used to generate them, which may exhibit undesirable orchestration behaviors and are not always accessible for the GPT models."

**1b. Screening and ranking.** GPT-5.6-luna (`xhigh`) assesses candidates "for substantial overlap with previously explored directions and with one another," then "ranks non-redundant candidates by their expected utility given the current context." It accepts "up to three of the highest-ranked non-redundant directions and reject[s] the remainder, retaining the rejection reasons."

> "Selection does not require that a direction ultimately succeed: an unsuccessful investigation may still provide useful information."

> "If no candidate is judged suitable, we terminate collection and discard the problem."

## Stage 2: Execute directions and assess completion
**Covers:** Appendix B, Stage 2 (2a–2b)

**2a. Execution and context accumulation.** Each selected direction is independently executed using DeepSeek-V4-Flash-0731 (`high`) and the executor instruction *ℐμ*. For the execution training target, "we retain the full execution CoT." DeepSeek then summarizes each execution, "describing the main reasoning steps and key findings," and "[t]hese summaries and their corresponding directions are appended to the accumulated exploration context."

**2b. Completion assessment and final-answer generation.** DeepSeek receives the accumulated context and the ground-truth answer and is asked "whether the answer has been established and all major claims have been verified." If insufficient, the loop returns to Stage 1 with updated context. Rounds structure:

- Ordinary phase: default eight rounds.
- Guided continuation phase: default three further rounds, which "uses reference-answer feedback to focus subsequent exploration."
- Bounded extensions are permitted "when termination is deferred, so eleven rounds is not a universal hard cap."

A final answer is generated conditioned on accumulated findings and evaluated against the grading rubric. Retention requires a normalized score threshold (0.75 by default) "together with the required termination check."

The pipeline additionally checks "whether the final-answer CoT uses the accumulated findings or rederives the solution from scratch; we generally observe substantial reuse of the accumulated context." Accepted trajectories retain execution reports and final-answer targets and proceed to Stage 3.

## Stage 3: Synthesize orchestration reasoning
**Covers:** Appendix B, Stage 3 (3a–3b)

Once an accepted final answer exists, orchestration CoTs are synthesized for the preceding rounds. For each round, DeepSeek receives "only the context available at that point, the candidate directions, and their selection or rejection judgments and reasons" — explicitly "[n]either the original CoT used to propose the directions nor outcomes from subsequent rounds."

**3a. Assessment of accumulated findings.** DeepSeek writes a fragment assessing "what previous investigations have established, what remains uncertain, and which questions warrant further work."

**3b. Deliberation over candidate directions.** DeepSeek generates "successive reasoning fragments that consider individual candidates, assess their value, and explain why they should be pursued or set aside," covering both accepted and rejected directions to demonstrate "how to select useful investigations and reject redundant or lower-priority alternatives." Only "the explicitly generated text after DeepSeek's closing `</think>` tag" is retained, not its underlying generation CoT. Fragments are concatenated "into a connected orchestration trace" with the selected directions appended. Traces "containing substantial problem-solving rather than orchestration reasoning" are filtered out (GPT-5.6-Luna judge); the rest are added to the dataset. Explicit termination examples are also synthesized: "given the final exploration context, the orchestrator explains why further investigation is unnecessary and stops without proposing another direction."

No figure is embedded: the eight image references in the chunk (`source-p32-1.png` through `source-p35-1.png`) reproduce abridged pipeline prompts whose prose content is already summarized above, so they carry no additional architecture or results information the text cannot convey.

## B.1. LOrE Midtraining Data Analysis
**Covers:** Appendix B.1

**Empirical behavior of the collection pipeline.** Over "the 4,481 deduplicated TCSBench Training and FineProof collection trajectories," Stage 1a generated "88,036 candidate directions across 21,609 exploration rounds, or 4.07 candidates per round on average," and Stage 1b "selected 59,417 directions (67.5%), showing that screening removes nearly one third of proposed work before the more expensive execution stage."

| Diagnostic | Value |
|---|---|
| Collection trajectories (deduplicated) | 4,481 |
| Candidate directions (Stage 1a) | 88,036 |
| Exploration rounds | 21,609 |
| Mean candidates per round | 4.07 |
| Selected directions (Stage 1b) | 59,417 (67.5%) |
| Rounds with five proposed directions | 47.8% |
| Rounds selecting the maximum of three | 80.8% |
| Selection rate, round three | 75.5% |
| Selection rate, rounds nine–eleven | ~59% |

The late-trajectory decline is read as "the accumulated exploration context making it progressively harder to identify additional directions that are both non-overlapping and high utility."

**Trajectory depth and training-example length.** The completed Stage 1–2 round count "is bimodal: the median is three rounds, 54.6% of trajectories stop after three rounds, and 20.5% reach eleven rounds."

Under "exact batched Qwen3.5 tokenization":

| Training-row type | Median | 90th percentile |
|---|---|---|
| Execution examples (longest) | 28.9k | 45.2k |
| Synthesized orchestration examples | 8.4k | 26.1k |
| Final-answer examples | 17.8k | 40.0k |

"In the 69,921-row assembly snapshot used for these length diagnostics, 70 rows exceed the 65,536-token training limit." The chunk cautions: "These diagnostics describe the collection and assembly snapshot, rather than the final augmented V5 corpus."

**Stopping behavior.** "The completion judge terminates 78.2% of trajectories before the budget is exhausted," varying "substantially by data source: 97.6% for FineProof and 65.5% for TCSBench-Training." Therefore "depth and compute are confounded with source and problem difficulty":

> "the lower final scores observed among the longest trajectories should be read as evidence that difficult problems continue for more rounds, not that additional exploration causes a reduction in answer quality."
