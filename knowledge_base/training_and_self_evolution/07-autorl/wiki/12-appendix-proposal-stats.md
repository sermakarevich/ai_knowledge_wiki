[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Appendix: Proposal Categories, Interventions, Failures, and Data Adaptation
**In one sentence:** AutoRL proposed far more changes than the general agent (131 vs 21 total, covering 8 vs 5 categories), mostly around answer parsing and reference repair, while its LongCat and Qwen runs used staged grader/KL/entropy interventions, recovered from 11 failures by checkpoint resumption plus targeted repairs, and reshaped the coding-agent task pool across epochs.
## Key points
- AutoRL made 131 initial proposals covering 8 categories versus 21 proposals covering 5 categories for the general agent, with counts including proposed changes that were not executed.
- The largest AutoRL proposal counts were answer parsing (54), reference repair (36), and reward verification (15), where the general agent had 0, 1, and 0 respectively.
- Optimization proposals favored AutoRL 12 to 7, reward shaping 5 to 0, and data and sampling 5 to 2, while systems favored the general agent 7 to 1 and gradient design 4 to 3.
- Six selected LongCat reasoning interventions repaired the training grader (steps 3, 6, 10, 38) and adjusted KL regularization (steps 22, 27), with the model continuing training through all six without restarting.
- Around the Qwen3-4B plateau, controls stayed unchanged through step 100, then answer-option binding was repaired (step 101), entropy was raised stepwise (steps 108–153), a looping penalty and reference repairs were applied, with the step-129 entropy change preceding the first above-plateau evaluation at step 135.
- The 352.5-hour LongCat coding-agent campaign had 11 failures (mostly NaN plus dtype mismatch, worker exit, and communication issues) recovered by checkpoint resumption with targeted repairs, with recovery latency spanning error timestamp to re-entry into the learning loop.
- The coding-agent task pool changed from 700+ tasks initially to 656 in epoch 2, 453 in epoch 3, 456 in epoch 4 (restoring 58 and removing 55), with a final executed selection of 271 tasks and no new training objective.
---
## Table 8: Initial proposal categories
**Covers:** Table 8: Initial proposal categories over the recorded research histories

Categories describe the target mechanism; counts include proposed changes that were not executed.

| Category | General Agent | AutoRL |
|---|---|---|
| Optimization | 7 | 12 |
| Gradient design | 4 | 3 |
| Reward shaping | 0 | 5 |
| Answer parsing | 0 | 54 |
| Reward verification | 0 | 15 |
| Reference repair | 1 | 36 |
| Data and sampling | 2 | 5 |
| Systems | 7 | 1 |
| Total | 21 | 131 |
| Categories covered | 5 | 8 |

## Intervention, recovery, and failure case studies
**Covers:** A.6 Intervention, Recovery, and Failure Case Studies; Tables 9–11

Repairing the LongCat reasoning recipe — "Table 9 lists the six selected HOT interventions in Figure 3. Four repair the training grader and two adjust KL regularization. The model continues training through all six without restarting."

Table 9: Selected LongCat reasoning interventions. "Steps indicate runtime activation. All grader changes apply to TRAIN; the evaluation grader remains fixed."

| Step | Applied change |
|---|---|
| 3 | Repair multiple-choice option mapping and multipart-answer extraction. |
| 6 | Split compound references and compare multivalue answers as multisets. |
| 10 | Improve LaTeX and array parsing and normalize degree notation. |
| 22 | Introduce KL regularization with coefficient 0.001. |
| 27 | Increase the KL coefficient to 0.01. |
| 38 | Normalize whitespace and handle units for numeric-only references. |

Developing improvements during the Qwen plateau — "Controls remain unchanged through step 100. The first intervention repairs answer-option binding after resuming checkpoint 100, followed by entropy, looping-penalty, and reference updates. The entropy change at step 129 precedes the first evaluation above the plateau maximum at step 135; the two-reference repair takes effect at step 136."

Table 10: Selected Qwen3-4B interventions around the plateau. "COLD changes resume from the immediately preceding checkpoint shown in the text; HOT changes retain the running state."

| Step | Mode | Applied change |
|---|---|---|
| 101 | COLD | Repair TRAIN answer-option binding after checkpoint 100. |
| 108 | HOT | Set the entropy coefficient to 0.001. |
| 111 | HOT | Apply an auxiliary reward of −0.02 to already incorrect responses satisfying a strict looping criterion. |
| 121 | HOT | Increase the entropy coefficient to 0.002. |
| 129 | HOT | Increase the entropy coefficient to 0.003. |
| 136 | COLD | Repair two TRAIN references after checkpoint 135. |
| 153 | HOT | Increase the entropy coefficient to 0.004. |
| 171 | HOT | Refine TRAIN answer-option binding using a verified finite-orbit proof certificate. |

Eleven failures and their recovery paths — "Table 11 matches the 11 failures in the 352.5-hour LongCat coding-agent campaign to checkpoint-loading receipts. Crash steps denote the last completed update, or the parent checkpoint if none completed, rather than the internal update index raising the exception. Recovery latency spans the error timestamp to re-entry into the learning loop, including intermediate restart attempts."

"Recovery from the 11 failures combines checkpoint resumption with targeted repairs, including repeated attempts for some failures. F3 resumes checkpoint 18 in a replacement job. F5 resumes checkpoint 22 after tightening log-ratio clipping from [−13, 5] to [−5, 3] and setting the ratio spike limit to 5. F6 lowers the learning rate and its minimum from 5 × 10−6 to 2 × 10−6 and enables FP32 accumulation during MoE unpermutation and FP32 residuals. The residual change causes F7's dtype mismatch and is withdrawn, retaining the other controls before resuming checkpoint 22. F9 recovers from checkpoint 42."

Table 11: Failure and recovery log for LongCat coding-agent training. "Times are UTC+8 in 2026. The arrow gives completed step → restored checkpoint. Latency ends at the resumption shown in the figure."

| ID | Failure time | Symptom | Step | Minutes | Recovery path |
|---|---|---|---|---|---|
| F1 | 09-24 21:05 | NaN | 9→8 | 38.9 | Checkpoint restart |
| F2 | 09-26 12:12 | NaN | 18 → 17 | 39.1 | Checkpoint restart |
| F3 | 09-27 00:14 | NaN | 19 → 18 | 59.1 | Agent: new job |
| F4 | 09-27 06:10 | NaN | 18 → 18 | 36.6 | Checkpoint restart |
| F5 | 09-28 07:11 | NaN | 22 → 22 | 295.1 | Agent: ratio protection |
| F6 | 09-28 18:18 | NaN | 23 → 22 | 106.5 | Agent: LR/precision |
| F7 | 09-29 00:15 | Dtype mismatch | 22 → 22 | 101.2 | Agent: revert residual |
| F8 | 10-01 15:51 | Worker exit | 37 → 36 | 40.6 | Checkpoint restart |
| F9 | 10-02 18:37 | NaN | 43 → 42 | 46.4 | Checkpoint restart |
| F10 | 10-06 14:42 | Communication | 65 → 65 | 38.1 | Checkpoint restart |
| F11 | 10-08 02:55 | Communication | 77 → 76 | 37.1 | Checkpoint restart |

## Data adaptation during continued training
**Covers:** Data adaptation during continued training paragraph

"The coding-agent task pool changes from an initial pool of 700+ tasks to 656 in epoch 2 and 453 in epoch 3. Epoch 4 restores 58 previously removed tasks and removes 55 others, producing 456 tasks. Selection therefore revisits the full pool rather than only pruning the preceding subset. The final executed selection contains 271 tasks. These changes adjust the composition of the supplied data without introducing a new training objective."
**Covers:** Table 8 through data-adaptation paragraph (chunk 12-table-8-initial-proposal-categories-over, pp. 22–23)
