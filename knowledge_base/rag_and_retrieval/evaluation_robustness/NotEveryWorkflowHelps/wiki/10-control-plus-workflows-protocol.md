> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Control + Five Workflows Protocol
**In one sentence:** Three independently constructed control-plus-five-workflows pipelines obtain stable macro F1 (mean 0.511 ± 0.004) with zero exact workflow-specification agreement but higher functional routing agreement, each beating the bare protocol by at least 8.0 F1 points and CW-GRPO.
## Key points
- Table 15 compares three independently constructed pipelines on 3,000 fixed held-out probe states: P1 macro F1 0.508, F13 0.528, coverage 75.7%; P2 0.515, 0.537, 68.7%; P3 0.510, 0.529, 80.3%; mean 0.511 ± 0.004, 0.531 ± 0.005, 74.9 ± 5.8%.
- Exact workflow agreement requiring identical serialized guidance and action constraints is 0/5 for both P2 and P3 versus P1, while role agreement is 4/5 and 3/5 and routing agreement over functional action labels is 0.82 and 0.74 (mean 0.780).
- The chunk states verbatim: "Low exact-specification agreement does not imply equally low functional agreement: role and routing agreement are reported separately. Stable macro F1 supports performance repeatability, not a unique rule set or identical per-question decisions."
- The complete but unmaterialized Cartesian grid would contain 6,000 × 6 × 4 = 144,000 question–workflow–seed combinations; growing materializes one uniformly assigned workflow plus matched control per question (32,000 continuations) and certification materializes the frozen leaf candidate plus matched control (16,000 continuations).
- A separate 320-question diagnostic study materializes 7,680 continuations at 3.0 GPU-hours, excluded from the primary 27.8 GPU-hour total; a redraw reuses a continuation only when all settings are identical, and holding P1 gains fixed with ten redrawn 4,000/2,000 splits yields F13 = 0.527 ± 0.004 and routing agreement 0.92 ± 0.05.
- Query repair, multi-hop completion, and denoising certify in all three pipelines; contradiction resolution certifies in two and confirmation in one; target-side discovery differs in admission at R2, R4 and workflow choice at R7, R8.
- The annotated diagnostic audit (D-hop n=312, D-noise n=289) shows opposite class-average repair effects with contrasts 0.390 and 0.318, while evidence coordinates reach deficiency AUC 0.861 versus 0.601 for executor-derived u, and 47.2% five-way workflow-choice accuracy versus 28.1% for internal signals and a 24.7% majority baseline.
---
## Continuation accounting and verification design
**Covers:** chunk 10, P1/P2/P3 continuation fragment and primary verification grid (pp. 29–30)

Chunk fragment (garbled layout, preserved):

> "_P_ 1: control + five workflows 30,000 0 _P_ 2: control + five workflows 25,000 5,000 bare control from _P_ 1"
> "_P_ 3: control + five workflows 25,000 5,000 bare control from _P_ 1"
> "Total 80,000 10,000 90,000 continuations"

The primary verification design uses one deployment decoding policy and spans all 6,000 questions, five workflows plus one shared control, and four matched continuation seeds.

The complete but unmaterialized Cartesian grid would contain 6,000 × 6 × 4 = 144,000 possible question–workflow–seed combinations. The primary run does not execute this full grid. Growing materializes one uniformly assigned workflow and its matched control per question (32,000 continuations), while certification materializes the frozen leaf candidate and its matched control (16,000 continuations).

The separate 320-question diagnostic study below is not used to fit the tree; it materializes 7,680 continuations and consumes 3.0 GPU-hours, which are excluded from the primary 27.8 GPU-hour total. A redraw reuses a previously computed continuation only when all settings specified above are identical.

## Table 15: Three independently constructed pipelines
**Covers:** chunk 10, Table 15 with caption and performance/agreement rows

Table caption verbatim:

> "Table 15: **Three** **independently** **constructed** **pipelines.** Macro F1 covers five general-domain benchmarks; F13 covers NQ, HotpotQA, and 2WikiMultiHopQA. Agreements compare with _P_ 1 on 3,000 fixed held-out probe states. Routing compares functional action labels across different partitions; role agreement is post-hoc, and exact workflow agreement requires identical serialized guidance and action constraints. Each performance row uses its own pipeline; role labels never determine trace reuse. Performance summaries include all three pipelines; agreement summaries average the independent _P_ 2 and _P_ 3 comparisons against _P_ 1."

| Pipeline | Macro F1 | F13 | Cov. | Role agr. | Exact wf. agr. | Routing agr. |
|---|---:|---:|---:|---:|---:|---:|
| P1 (primary run) | 0.508 | 0.528 | 75.7% | 5/5 | 5/5 | 1.00 |
| P2 | 0.515 | 0.537 | 68.7% | 4/5 | 0/5 | 0.82 |
| P3 | 0.510 | 0.529 | 80.3% | 3/5 | 0/5 | 0.74 |
| Mean ± std. | 0.511 ± 0.004 | 0.531 ± 0.005 | 74.9 ± 5.8% | 3.5/5 | 0/5 | 0.780 |

Interpretation verbatim:

> "Low exact-specification agreement does not imply equally low functional agreement: role and routing agreement are reported separately. Stable macro F1 supports performance repeatability, not a unique rule set or identical per-question decisions. Each reconstructed pipeline therefore uses its own independent certification."

Certification pattern: query repair, multi-hop completion, and denoising certify in all three pipelines; contradiction resolution certifies in two, and confirmation in one. Target-side discovery differs in admission at R2, R4 and in workflow choice at R7, R8 (Appendix C.8.3).

Holding P1 gains fixed and redrawing the 4,000/2,000 split ten times yields F13 = 0.527 ± 0.004 and routing agreement 0.92 ± 0.05, less variation than reconstruction.

Performance claim: on the three-benchmark suite, every pipeline exceeds the bare protocol by at least 8.0 F1 points. All three obtain higher five-benchmark macro F1 than CW-GRPO's 0.497 under the shared evaluation setting. Mean macro F1 across independently constructed pipelines is 0.511 ± 0.004. The paired-bootstrap comparison with CW-GRPO uses the fixed P1 map and yields a 95% CI of [0.73, 2.41] F1 points (Table 16).

## C.1 Statistical significance and run-to-run variability
**Covers:** chunk 10, Appendix C and C.1 method plus Table 16

Three runs use fixed execution streams with fixed partitions, retrieval indices, evaluation questions, and budgets. For REMEDY-RAG, the first run's library and region map remain fixed, so these runs measure execution variability. The RL variant also repeats optimization. Appendix B.3 separately repeats the complete pipeline and evaluation-bank construction.

For statistical comparisons, the chunk states: average each question's score over seeds, resample paired questions 10,000 times using identical indices for both methods, and recompute each benchmark's F1 before taking the five-benchmark macro-average. Table 16 reports percentile 95% confidence intervals and Holm-adjusted two-sided p-values within panel (c). CW-GRPO comparisons use matched per-question runs.

Table caption verbatim:

> "Table 16: **Run-to-run variability and paired statistical tests.** **(a)** General-domain macro scores are unweighted means over NQ, HotpotQA, 2WikiMultiHopQA, TriviaQA, and MuSiQue. **(b)** Direct-transfer results compare REMEDY-RAG with IRCoT on OTT-QA and MedHop, and with the corresponding bare protocol for cross-executor transfer. **(c)** Differences and intervals are in F1 points; positive values favor REMEDY-RAG. Means and sample SDs use displayed run scores; differences, CIs, and _p_ -values use seed-averaged per-question scores. Main tables report Run 1."

(a) General-domain run variability:

| Method | Metric | Run 1 | Run 2 | Run 3 | Mean ± std. |
|---|---|---:|---:|---:|---:|
| SeaKR | F1 | 0.4023 | 0.4056 | 0.3999 | 0.4026 ± 0.0029 |
| SeaKR | EM | 0.3622 | 0.3666 | 0.3584 | 0.3624 ± 0.0041 |
| HiPRAG | F1 | 0.4941 | 0.4920 | 0.4982 | 0.4948 ± 0.0032 |
| HiPRAG | EM | 0.4476 | 0.4444 | 0.4506 | 0.4475 ± 0.0031 |
| CW-GRPO | F1 | 0.4970 | 0.4870 | 0.4989 | 0.4943 ± 0.0064 |
| CW-GRPO | EM | 0.4490 | 0.4358 | 0.4514 | 0.4454 ± 0.0084 |

(b) Direct-transfer run variability (token-level F1):

| Target | Control | Run 1 | Run 2 | Run 3 | Mean ± std. |
|---|---|---:|---:|---:|---:|
| OTT-QA | IRCoT | 0.2813 | 0.2754 | 0.2862 | 0.2810 ± 0.0054 |
| OTT-QA | REMEDY-RAG (transferred map) | 0.4158 | 0.4071 | 0.4115 | 0.4115 ± 0.0044 |
| MedHop | IRCoT | 0.2422 | 0.2506 | 0.2368 | 0.2432 ± 0.0070 |
| MedHop | REMEDY-RAG (transferred map) | 0.3513 | 0.3581 | 0.3627 | 0.3574 ± 0.0057 |
| Qwen3-32B | Bare protocol | 0.5122 | 0.5094 | 0.5179 | 0.5132 ± 0.0043 |
| Qwen3-32B | REMEDY-RAG (map from 8B) | 0.5738 | 0.5806 | 0.5712 | 0.5752 ± 0.0049 |
| GPT-5.4 | Bare protocol | 0.5478 | 0.5521 | 0.5587 | 0.5529 ± 0.0055 |
| GPT-5.4 | REMEDY-RAG (map from 8B) | 0.6012 | 0.5944 | 0.6065 | 0.6007 ± 0.0061 |

(c) Paired-bootstrap significance tests:

| Comparison | Evaluation | ∆F1 | 95% CI | Holm-adjusted p |
|---|---|---:|---|---|
| REMEDY-RAG vs. SeaKR | General Macro | +10.73 | [9.84, 11.61] | < 0.001 |
| REMEDY-RAG vs. HiPRAG | General Macro | +1.51 | [0.66, 2.38] | < 0.001 |
| REMEDY-RAG+RL vs. HiPRAG | General Macro | +3.24 | [2.39, 4.08] | < 0.001 |
| REMEDY-RAG vs. CW-GRPO | General Macro | +1.56 | [0.73, 2.41] | < 0.001 |
| REMEDY-RAG+RL vs. CW-GRPO | General Macro | +3.28 | [2.46, 4.11] | < 0.001 |
| REMEDY-RAG vs. IRCoT | OTT-QA | +13.05 | [10.23, 15.92] | < 0.001 |
| REMEDY-RAG vs. IRCoT | MedHop | +11.42 | [8.32, 14.63] | < 0.001 |
| REMEDY-RAG (map from 8B) vs. bare protocol | Qwen3-32B | +6.20 | [5.28, 7.15] | < 0.001 |
| REMEDY-RAG (map from 8B) vs. bare protocol | GPT-5.4 | +4.78 | [3.92, 5.66] | < 0.001 |

![Figure referenced in chunk alongside Table 16](images/source-p31-1.png)

No other `../images/*.png` link is present in this chunk, so no other figure is embedded.

## C.2.1 Matched diagnostic audit and annotation
**Covers:** chunk 10, Appendix C.2–C.2.1 and Table 17

All diagnostic arms branch from the same x0 = (q, D0). Single-operation comparisons change only the forced next action under a fixed registry and measure ∆(a|e) = E[Ya − Y∅|e]. Here Ya = U(τ[a]) and Y∅ = U(τ[∅]) denote final trajectory utilities after forcing the next operation a and under the matched bare continuation, respectively. Workflow comparisons measure G(w|e) = E[U(τ[w]) − U(τ[∅])|e]: executor, retriever, evidence, budget, and seeds are matched, while guidance and the exposed registry change jointly.

Two annotators independently label 800 post-retrieval traces by the deficiency blocking the answer; pre-adjudication Cohen's κ = 0.79. The two-class analysis retains agreed traces with one dominant deficiency: D-hop (n = 312) resolves an intermediate relation but omits the requested relation, whereas D-noise (n = 289) contains answer-bearing evidence outranked by same-pattern passages about another entity. Other, multiple, or disputed deficiencies are excluded.

These post-hoc labels are unavailable to the deployed router and executor and are not pointwise optimal-workflow labels. The classes favor opposite repairs on average: acquiring a missing relation helps D-hop, while suppressing retrieved distractors helps D-noise. Applying both still incurs cost and intervention risk where a repair is unnecessary. Class means allow local effect reversals within either class.

Table caption verbatim:

> "Table 17: **Opposite class-average repair effects in the annotated diagnostic audit.** Values are class-conditional mean paired utilities relative to the matched no-intervention control. The reported contrast is a difference of class means, not a lower bound on the loss at every state."

| Deficiency class | n | Targeted retrieval | Denoising | Mean contrast |
|---|---:|---:|---:|---:|
| D-hop | 312 | +0.186 | −0.204 | 0.390 |
| D-noise | 289 | −0.147 | +0.171 | 0.318 |

## C.2.2 Executor-derived signal and capacity audit
**Covers:** chunk 10, Appendix C.2.2, Table 18, and five-way workflow-choice readout

The executor-derived vector u contains answer confidence, predictive entropy over eight sampled answers, verbalized confidence, sufficiency self-report, and a hidden-state eigenscore. It is compared with the evidence coordinates (SNR, Cov, Con), reserving Conf for closed-book parametric confidence. All probes use the same question-level out-of-fold evaluation splits. The baseline comparisons match the probe family for deficiency and correctness prediction.

The ordering reverses between the two targets: u better predicts correctness, whereas evidence features better discriminate the annotated deficiencies. For Qwen3-8B, gradient boosting on the same u reaches deficiency AUC 0.612, an increase of 0.011 over the baseline readout. A three-layer head additionally given final-layer hidden states reaches 0.620, an increase of 0.019. Qwen3-32B reaches correctness AUC 0.768 but deficiency AUC 0.617. Direct self-report reaches 41.3% three-way accuracy versus a 39.0% majority baseline, with κ = 0.09 against the human audit. These results concern the tested readouts; task-directed encoder teachers are specified in Appendix A.1.

Table caption verbatim:

> "Table 18: **What** **executor-** **and** **evidence-derived** **signals** **make** **readable.** Values are baselinereadout, question-level out-of-fold AUCs and correspond to Figure 2."

| Readout | Deficiency AUC ↑ | Correctness AUC ↑ |
|---|---:|---:|
| Executor-derived u, Qwen3-8B | 0.601 | 0.746 |
| Evidence state (SNR, Cov, Con) | 0.861 | 0.665 |
| Frozen encoder on (q, D0) | 0.812 | 0.627 |
| Executor-derived u, Qwen3-32B | 0.617 | 0.768 |

**Five-way workflow-choice readout.** For questions evaluated under all five candidates, the candidate with the largest measured paired gain supplies an empirical proxy for the theoretical optimal-workflow label. Internal signals reach 28.1% accuracy versus a 24.7% majority baseline; the evidence coordinates reach 47.2%. Adding Conf changes deficiency discrimination only marginally: its role is whether to intervene rather than which evidence deficiency is present.

This readout uses a separate 320-question held-out diagnostic bank, not the 4,000-question tree-growing fold. It contains 40 question-disjoint examples from each of the eight leaves and evaluates all five candidates plus one shared bare control at temperature 0.2 and top-p = 0.95, with four matched continuation seeds. The resulting 7,680 full continuations consume 3.0 GPU-hours and are excluded from the primary adaptation total. Labels and probe predictions are constructed out of fold at the question level. Exact gain ties are resolved by lower mean cost and then by the fixed candidate order.
