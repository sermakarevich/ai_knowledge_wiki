[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# The Task-Score Term in Eq. (6)
**In one sentence:** The Eq. (6) objective combines mean grader credit with partial credit plus a validity reward, and is optimized by single-step and multistep RL whose sampling, execution, and training-curve settings are specified in Tables 7–8 and Figures 8–9.
## Key points
- The task-score term in Eq. (6) is "mean grader credit on the scoring set, including partial credit."
- Validity reward is `vi = 0.05 1[yi parses] + 0.10 1[h′i ≠ ⊥] + 0.15 ρrun(h′i)`, where `ρrun` is "the fraction of scoring trials that complete."
- "With unit task-score weight, a harness that completes every trial but answers incorrectly earns 0.30", while "failed edits earn only accrued validity credit" and no-change responses are scored via the parent.
- Single-step RL samples G=8 candidates per context over 40 contexts per update, trains 1 epoch over 640 contexts (16 updates) at learning rate 1e-6 with temperature 0.6, and reports update 10 (update 16 = "later").
- Multistep RL on Reasoning Gym trains in "two offline phases, each with the immediate-reward update", refreshing revision states between them; phase 1 uses 9 updates on 62 parents, phase 2 uses 15 updates on 246 states.
- Training curves (Figure 8) show "one unsmoothed point per GRPO update", with large variance because "a batch may mix tasks from different families."
- On the 27 families with teacher results in the 28-family comparison, mean scores are "0.600 for Single-step RL and 0.567 for the teacher."
- Failed-edit accounting matters: on a 19-unseen-family evaluation "30 of the teacher's 152 proposals score zero, compared with 19 for Single-step RL", and excluding zeros "can reverse this comparison, so our main results include zeros."
---
## Reward definition
**Covers:** Eq. (6) task-score term, Eq. (8) validity reward

> "The task-score term in Eq. (6) is mean grader credit on the scoring set, including partial credit."

Validity reward (Eq. 8):

> "vi = 0.05 1[yi parses] + 0.10 1[h′i ≠ ⊥] + 0.15 ρrun (h′i), (8) where ρrun is the fraction of scoring trials that complete."

- "With unit task-score weight, a harness that completes every trial but answers incorrectly earns 0.30."
- "Failed edits earn only accrued validity credit."
- "We execute and score the parent for no-change responses."

## Single-step RL sampling and optimization (Table 7)
**Covers:** Appendix B.3, Table 7

> "We sample revisions asynchronously with vLLM, apply each edit, execute the harness with the frozen solver, and compute task and validity rewards. Each sampled batch receives one policy update with group-normalized advantages and a loss averaged over response tokens."

Table 7: Single-step RL settings. "Solver execution settings are shared between training and evaluation."

| Setting | Value |
|---|---|
| Initialization | SFT checkpoint |
| Candidates per context (G) | 8 |
| Contexts per update | 40 |
| Learning rate | 10−6 |
| Updates per sampled batch | 1 |
| Training duration | 1 epoch over 640 contexts, 16 updates |
| KL penalty / entropy bonus | None / none |
| Sampling temperature | 0.6 |
| Prompt / response budgets | 12,288 / 16,384 tokens |
| Reported checkpoint | Update 10 |
| Solver | Frozen Qwen3.5-4B, non-thinking |
| Solver temperature | 0.7 |
| Solver response allowance | Minimum configured budget of 32,768 tokens |
| Scoring instances per context | 25, with partial credit |
| Timeout per scoring trial | 300 seconds |

> "Single-step RL denotes the checkpoint selected at update 10; rows marked later use update 16."

## Multistep RL (Table 8)
**Covers:** Appendix B.4, Table 8

> "Multistep RL on Reasoning Gym trains in two offline phases, each with the immediate-reward update of Section 4.3, and refreshes the revision states between them (Table 8). Each revision receives the full response budget."

> "Each state's report comes from rescoring its harness on 25 canonical development questions and lists outcome counts and up to eight failing instances. The proposer receives the report, parent, task description, and revision instruction. All candidates share the context's scoring questions."

Table 8: Offline training on successive revision states.

| Stage | Procedure |
|---|---|
| Initialization | Start from the reported Single-step RL checkpoint (update 10). |
| First phase | Train for 9 updates on 62 stored parent harnesses with room for improvement. |
| State refresh | Advance each parent to its best sampled revision when it improves by at least 0.01, rescore all states on the same 25 development questions, and keep states at least 0.10 below their family's best score. |
| Second phase | Train for 15 updates on 246 states that pass the same filter, most drawn from earlier revision runs. The final checkpoint is reported as Multistep RL. |

- "The later-round-state experiment (Appendix C.3) trains on a fixed mixture of contexts from SFT revision runs."
- "Multistep RL and the later-round-state run share the inference protocol in Appendix B.1."
- "On HotpotQA, Multistep RL generates its training states online (Section 4.3)."

## Training curves and single-step results
**Covers:** Appendices B.5, C, C.1; Figures 8–9; Tables 9–11

> "Figure 8 shows reward and rollout outcomes for single-step RL, with one unsmoothed point per GRPO update."

Figure 8: "Mean reward with one standard error, task score, and the validity-reward baseline. The open circle marks the reported checkpoint" (panel a); "Rollout outcomes" including "Ran successfully", "Load error", "All trials failed", "Parse error", "Static rejection", "Patch error" (panel b). "The large variance comes from the prompt distribution, since a batch may mix tasks from different families."

> "Figure 9 groups single-step results by training exposure, and Table 9 reports every evaluated family, including those excluded from the main comparison. The mean score measures average proposal quality, the best-of-eight score measures performance with candidate selection, and the fixed tool-loop harness serves as a common baseline."

- "On the 27 families with teacher results in the 28-family comparison, mean scores are 0.600 for Single-step RL and 0.567 for the teacher."
- "Table 10 counts failed edits and zero-scoring harnesses over all attempted proposals, including unusable edits. An applied edit can receive no task credit, so a zero score alone does not establish that the code is invalid."
- "Table 11 compares retaining the parent score, assigning zero, and excluding failed edits on eleven format-varied families and nineteen unseen families, which differ from the main comparison sets. Single-step RL exceeds the teacher on unseen families under all three rules."
- "Excluding zero-scoring harnesses conditions the metric on success and can reverse this comparison, so our main results include zeros."
- "On this nineteen-family evaluation, 30 of the teacher's 152 proposals score zero, compared with 19 for Single-step RL."
