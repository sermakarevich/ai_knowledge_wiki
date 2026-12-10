> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Frequency-Matched Counterfactual Analysis (Table 26)
**In one sentence:** A frequency-matched control that preserves region-conditioned operation and trace-length distributions but removes learned workflow structure improves over the bare protocol yet still trails the full method by 4.8 F1 and 5.0 utility points at 3.43% higher cost, supporting a collective contribution of workflow structure.
## Key points
- Table 26 averages the same three fixed execution streams on the same test questions: Bare action protocol 0.4477 F1 / 0.7740 cost / 0.3703 utility, Frequency-matched control 0.4826 / 0.6152 / 0.4211, Full method 0.5307 / 0.5941 / 0.4713, with utility U = F1 − 0.1·C.
- The counterfactual preserves the region-conditioned marginal operation and trace-length distributions estimated from held-out validation traces; learned workflow structure is removed.
- The full method retains advantages of 4.8 F1 and 5.0 utility points over the frequency-matched control while reducing mean cost from 0.6152 to 0.5941 (3.43%).
- Higher F1 and utility together with lower cost for the full method hold in all three seeds (Table 27).
- Across the three runs the bare-protocol cost mean is 0.7740 with sample SD 0.0023; every row uses the same 3,000 question IDs, parser, token limits, timeout, retry policy, and treatment of failed or truncated requests.
- Under matched paired-gain supervision, the compact state router reaches 52.8 F1 versus 51.0 for Context-Tree and 51.6 for Context-MLP, with paired gains of 1.8 points (95% CI [1.02, 2.53]) and 1.2 points ([0.47, 1.97]).
- Normalized cost is 0.589 for the full router versus 0.625 and 0.618 for the two context-augmented controls, reductions of 5.8% and 4.7%, with paired utility gains of 0.0216 ([0.0128, 0.0301]) and 0.0149 ([0.0071, 0.0227]).
---
## Table 26: frequency-matched counterfactual
**Covers:** Table 26 (three-run average) and accounting notes

All three rows average the same three fixed execution streams on the same test questions. Each run first macro-averages NQ, HotpotQA, and 2WikiMultiHopQA equally; the table then averages those run scores. Utility uses λ = 0.1. Main-table reference results retain the primary run.

| Method | F1 ↑ | C ↓ | U = F1 − 0.1·C ↑ |
|---|---|---|---|
| Bare action protocol | 0.4477 | 0.7740 | 0.3703 |
| Frequency-matched control | 0.4826 | 0.6152 | 0.4211 |
| **Full method** | **0.5307** | **0.5941** | **0.4713** |

The counterfactual preserves the region-conditioned marginal operation and trace-length distributions estimated from held-out validation traces; learned workflow structure is removed.

The chunk states the control moves F1 to 0.4826 and utility from 0.3703 to 0.4211, while:

> "The full method retains advantages of 4.8 F1 and 5.0 utility points while reducing mean cost from 0.6152 to 0.5941 (3.43%). Higher F1 and utility, together with lower cost, hold in all three seeds (Table 27). This supports the contribution of workflow structure collectively."

Accounting:

- Bare-protocol cost mean across the three runs is 0.7740 with sample SD 0.0023.
- Every row uses the same 3,000 question IDs, parser, token limits, timeout, retry policy, and treatment of failed or truncated requests.
- The question-level cost ledger stores generated-token count, retrieval count, terminal status, and retry count before any run mean is formed; failed attempts are charged through the recorded stopping point rather than dropped.

## Table 27: frequency-matched counterfactual by seed
**Covers:** Table 27 (per-seed breakdown)

Each row macro-averages the same 1,000 test questions per dataset across NQ, HotpotQA, and 2WikiMultiHopQA. Utility is U = F1 − 0.1·C. Utility and the three-seed means appear in Table 26. Utilities are calculated before rounding the displayed F1 and cost.

| Run | Method | F1 ↑ | C ↓ | U ↑ |
|---|---|---|---|---|
| 1 | Bare action protocol | 0.4481 | 0.7740 | 0.3707 |
| 1 | Frequency-matched control | 0.4840 | 0.6090 | 0.4231 |
| 1 | Full method | 0.5284 | 0.5890 | 0.4695 |
| 2 | Bare action protocol | 0.4437 | 0.7718 | 0.3665 |
| 2 | Frequency-matched control | 0.4790 | 0.6143 | 0.4176 |
| 2 | Full method | 0.5315 | 0.5925 | 0.4722 |
| 3 | Bare action protocol | 0.4513 | 0.7763 | 0.3737 |
| 3 | Frequency-matched control | 0.4849 | 0.6225 | 0.4226 |
| 3 | Full method | 0.5322 | 0.6008 | 0.4721 |

## Context-augmented routing under matched supervision (C.5.6)
**Covers:** C.5.6 inputs, training, independent admission, evaluation protocol, results, Table 28

**Inputs and scope.** The comparison evaluates the P1 state router against Context-Tree and Context-MLP. Both controls receive z = [h(q, D0); e0], where e0 = (SNR, Cov, Con, Conf). The frozen 184M encoder and its original 2,000-question discovery-stage distillation are reused. The final hidden states are mean-pooled over non-padding, non-special tokens in the coverage sequence and three contradiction-pair sequences, then the four vectors are concatenated. Sequence order is coverage, (1, 2), (1, 3), (2, 3); tokenization, passage order, and truncation match the original extractor. Both controls augment e0 with frozen-encoder representations of the same truncated inputs.

**Training.** The five workflows, frozen Qwen3-8B executor, utility, and 4,000 growing questions are shared. Each question has four paired continuations for one uniformly assigned workflow wi and the bare, full-registry control. Their mean utility difference is the observed target gi. Context-Tree uses z with the original fitting objective and split procedure, maximum depth three, and minimum leaf size 120. Context-MLP has one 128-unit GELU hidden layer, dropout 0.1, and five linear outputs, minimizing mean squared error between f(zi) and gi over the observed workflow arm only. Settings given: AdamW, learning rate 10^−3, weight decay 10^−2, batch size 128, fixed initialization stream, at most 200 epochs. Five-fold validation within growing is stratified by dataset and assigned workflow. Training-fold statistics standardize features with standard-deviation floor 10^−6; all continuations of a question remain together. Architecture and optimization settings are fixed before validation. The epoch minimizing pooled out-of-fold observed-arm squared error is selected, with earlier epochs preferred in ties; then refit on all growing questions. No additional development, certification, or test outcomes enter fitting. The proposed action maximizes predicted gain, with no intervention assigned zero gain; ties favor no intervention, then a fixed workflow order.

**Independent admission.** Both controls are frozen before evaluation on a new 2,000-question certification set (1,000 NQ and 1,000 HotpotQA). This set is shared by the two controls and disjoint from all previously used construction, development, RL, and evaluation sets. It provides the same certification sample budget as the original P1 protocol; P1 and its original decisions remain unchanged. Context-Tree certifies its own provisional leaf assignments. Context-MLP certifies its frozen proposal groups Aw = {X : w(X) = w}. Each nonempty proposal is paired with the bare control using four matched continuations per arm, temperature 0.2, top-p = 0.95, and the original execution limits. Groups with fewer than 120 paired questions return no intervention. For supported groups, 2,000 dataset-stratified, question-level studentized max-t bootstrap resamples yield one-sided simultaneous 95% lower bounds. Each controller uses its own group family and critical value; only groups with positive bounds retain their proposed workflows. Certification does not refit the controller or change its proposed workflow. Bounds concern group-average utility gains. The MLP has at most five proposal groups; a depth-three tree has at most eight leaves.

**Empirical evaluation protocol and accounting.** After admission decisions are fixed, evaluation uses the same NQ, HotpotQA, and 2WikiMultiHopQA questions and fixed per-question seeds as Table 2. Missing selected-workflow or bare-control outcomes are executed; previously computed outcomes are reused only when all settings in Appendix B.3 match exactly. Test outcomes never enter training, controller selection, or certification. Both prespecified controls are evaluated using balanced utility U = F1 − 0.1·C. Empirical paired differences are Full REMEDY-RAG minus each control. Their percentile 95% CIs use 10,000 question-level resamples within each benchmark, with identical sampled indices for both methods, followed by equal-weight benchmark averaging. Those intervals condition on the fixed library, fitted controllers, and evaluation seed. For each benchmark, intervention coverage before and after certification is recorded, with group counts, support, and certification outcomes recorded separately. The two controls share 2,000 additional certification questions outside the primary 25,600-question pool. Four matched continuations per question provide 8,000 shared bare traces and 8,000 candidate traces for each controller. Fitting both controllers uses 0.2 GPU-hours and their additional evaluations use 6.3 GPU-hours, for 6.5 in total. These costs are excluded from the primary totals of 27.8 and 101.0 GPU-hours. Normalized C measures generation and retrieval work.

**Results.** Under matched paired-gain supervision, the compact state router reaches 52.8 F1, compared with 51.0 for Context-Tree and 51.6 for Context-MLP. The paired gains are 1.8 points (95% CI [1.02, 2.53]) and 1.2 points ([0.47, 1.97]), respectively. Normalized cost is 0.589, versus 0.625 and 0.618, corresponding to reductions of 5.8% and 4.7%. At λ = 0.1, the paired utility gains are 0.0216 (95% CI [0.0128, 0.0301]) and 0.0149 ([0.0071, 0.0227]), respectively.

> "Under the matched supervision budget, the compact state router outperforms both context-augmented controls in F1 and normalized cost."

Table 28: **Context-augmented routing under matched supervision.** Differences are Full REMEDY-RAG minus each control, with paired 95% bootstrap intervals in brackets.

| Controller | F1 ↑ | C ↓ | U ↑ | ΔF1 (95% CI) | ΔU (95% CI) |
|---|---|---|---|---|---|
| Context-Tree | 0.510 | 0.625 | 0.448 | 0.018 [0.010, 0.025] | 0.022 [0.013, 0.030] |
| Context-MLP | 0.516 | 0.618 | 0.454 | 0.012 [0.005, 0.020] | 0.015 [0.007, 0.023] |
| Full REMEDY-RAG | 0.528 | 0.589 | 0.469 | — | — |

## Held-out reliability audit setup (C.5.7 beginning)
**Covers:** C.5.7 N1 audit scope, query-level regression / lower-tail definitions, mutually exclusive splits (as present in chunk)

The independent reliability audit N1 compares certification rules under joint coverage and downside requirements. It uses 3,000 held-out benchmark questions — 1,000 each from NQ, HotpotQA, and 2WikiMultiHopQA — selected from the remaining official validation pools by the answer-independent rule in Appendix B.1. The audit preserves the naturally observed evidence-state proportions; it does not reweight states or generate question text. Workflow and no-intervention utilities come from the same paired execution protocol under matched decoding streams, and no final-test utility enters question selection or policy fitting.

Query-level regression and lower-tail metrics average matched streams within a question and then give every question equal weight. A regression is ΔF1_i(a) < 0; a severe regression is ΔF1_i(a) ≤ −0.25. Rates use all n final-test questions as denominator, including rejected or unsupported questions. A fallback executes ∅ in both arms and contributes exactly zero. With m = ⌈0.05n⌉ and ordered utility differences, lower-tail loss L_0.05(a) is defined by equation (15) in the source. All indicators and order statistics use unrounded question-level values. Bootstrap intervals resample question IDs and keep all streams and paired arms for a question together; continuation streams are never treated as independent test observations.

Within each dataset, the precommitted ordering assigns 200 questions to development, 400 to certification, and 400 to final testing, giving 600/1,200/1,200 splits that are question-disjoint after normalized-duplicate removal. Development selects thresholds and freezes provisional candidate assignments; certification computes simultaneous bounds for those frozen assignments; the final test is opened once for the reported coverage, utility, harmful-admission, and tail metrics.
