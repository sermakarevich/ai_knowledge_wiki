> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# References and Training Appendices
**In one sentence:** This chunk completes the reference list and gives the exact security-benchmark Tables 6–7, the training schedules and joint mixture in Appendix A, the failure-mode data construction in Appendix B, and the opening of the evaluation details in Appendix C for jina-decision-v1.
## Key points
- On the security benchmark (v1, most reliable sources), jina-decision-v1 bf16 scores Task 82.3, Capability 79.1, AIDR core 94.2, Guardrails 94.6, Policy refusal 74.3, and Security reasoning 68.3 — above the best external Task scores of 74.4 (pplx-decider-v1.3) among open models and 72.3 (Gemini Decision 1) among proprietary models.
- The NVFP4 and MXFP8 quantizations of jina-decision-v1 nearly match bf16: both score Task 82.2 and Capability 79.0–79.1, with AIDR core 94.1–94.2 and Guardrails 94.5.
- Gemini Decision 1 and GPT-6 Luna are scored on answered rows only, because Gemini declined 0.2% of rows and GPT-6 Luna declined 0.4%; declined rows are excluded from their scores.
- Training starts from a marker-alignment run scheduled for 25,000 steps, with the general stage starting from step 7,000 of that run; the general stage runs 25,000 steps with cosine scheduling over five cycles and 1,000 warmup steps, and the final joint run uses cosine decay with 50 warmup steps.
- LoRA dropout is 0.05 in the attention and MLP arms and zero in the experts arm, because the fused expert tensors do not support adapter dropout.
- The general-plus-arts checkpoint averages two trios starting from the general merge — one continued for 8,000 steps with additional tools, knowledge, and reasoning data, the other trained for 4,000 steps on 75% arts / 25% general — at weights 0.75 and 0.25, and the joint stage (428 sources, approximately 640,000 draws per arm) starts from that average.
- The joint mixture is dominated by Security (33.6% of draws), Failure-mode data (21.3%), and General rehearsal (19.4%), followed by Chord (9.4%), Math and code (6.6%), Security-targeted additions (5.4%), and Poetry (4.4%).
- The initial filtered failure-mode build has 100,763 rows, but its 9,970 reasoning cases are excluded from the joint mixture because the options alone can reveal the target; overlap is checked by hashing decoded, whitespace-collapsed, lowercased state values with SHA-256.
---
## References (fragment at chunk start)

- Decision Index Contributors. *Decision index: Public evaluation kit.* [decision-index, 2026.](https://github.com/apolinario/decision-index) Text edition 0.3. [https://github.com/apolinario/decision-index](https://github.com/apolinario/decision-index)
- Gemma Team. *Gemma 4 technical report*, 2026. [https://arxiv.org/abs/2607.02770](https://arxiv.org/abs/2607.02770)
- Google. *Gemini Decision 1*, 2026. Model ID gemini-decision-1. [https://aistudio.google.com/docs/models/gemini-decision-1](https://aistudio.google.com/docs/models/gemini-decision-1)

## Table 6: Security benchmark overall and by capability

> "Security benchmark overall and by capability, v1 on the most reliable sources. Task is the 14-task score reported as SI. Capability is the unweighted mean of guardrails, policy refusal, and security reasoning. AIDR core is the mean of the six families in Table 7. Guardrails averages every agentic-guardrail task, including those six families. Our rows are jina-decision-v1 and its quantizations, all after the global temperature fit. Bold marks the best value per column; underline marks the best external system. The shaded row is jina-decision-v1."

| System | Task | Capability | AIDR core | Guardrails | Policy refusal | Security reasoning |
|---|---:|---:|---:|---:|---:|---:|
| **jina-decision-v1 bf16** | **82.3** | **79.1** | **94.2** | **94.6** | 74.3 | **68.3** |
| NVFP4 | 82.2 | 79.0 | 94.1 | 94.5 | **74.6** | 67.9 |
| MXFP8 | 82.2 | **79.1** | **94.2** | 94.5 | 74.5 | 68.1 |
| **Open models** | | | | | | |
| pplx-decider-v1.3 | 74.4 | 72.5 | 86.6 | 87.8 | 73.7 | 56.1 |
| Strands Decider v2 | 72.4 | 70.4 | 81.2 | 83.0 | 69.2 | 58.9 |
| Clef | 70.2 | 67.5 | 84.0 | 85.5 | 67.2 | 49.9 |
| **Proprietary models** | | | | | | |
| Jev 1.14 | 70.1 | 68.8 | 79.9 | 81.9 | 71.4 | 53.0 |
| Microsoft-Decision-1.1 | 70.6 | 68.4 | 79.8 | 81.9 | 67.1 | 56.3 |
| Gemini Decision 1 [a] | 72.3 | 68.8 | 84.4 | 85.2 | 63.4 | 57.7 |
| GPT-6 Luna [a] | 67.6 | 63.8 | 81.7 | 82.9 | 58.9 | 49.7 |

[a] "Scored on answered rows only: Gemini declined 0.2% of rows and GPT-6 Luna 0.4%; declined rows are excluded from the score."

## Table 7: AIDR core families

> "AIDR core families on the most reliable sources (v1). Each row is one family. Bold marks the best value per family; underline marks the best external system. The shaded column is jina-decision-v1 in bf16. pplx is pplx-decider-v1.3, Strands is Strands Decider v2, and MS is Microsoft-Decision-1.1. Instruction override has no data in this view and is not shown."

The table's columns are Family; jina-decision-v1 bf16, NVFP4, MXFP8; open models pplx, Strands, Clef; and proprietary models Jev, MS, Gemini [a], Luna [a], with the same answered-rows-only footnote as Table 6. The per-family values are carried by the figure rather than the extracted text:

![Table 7: AIDR core families on the most reliable sources (v1)](images/source-p8-1.png)

## References (continued)

- Hayou, S., Ghosh, N., and Yu, B. *LoRA+: Efficient low rank adaptation of large models.* In *International Conference on Machine Learning*, 2024.
- Hu, E. J., Shen, Y., Wallis, P., Allen-Zhu, Z., Li, Y., Wang, S., Wang, L., and Chen, W. *LoRA: Low-rank adaptation of large language models.* In *International Conference on Learning Representations*, 2022.
- Ilharco, G., Ribeiro, M. T., Wortsman, M., Gururangan, S., Schmidt, L., Hajishirzi, H., and Farhadi, A. *Editing models with task arithmetic.* In *International Conference on Learning Representations*, 2023.
- Li, Y. *JevTuner.* [https://github.com/liushiliushi/JevTuner](https://github.com/liushiliushi/JevTuner), 2026. Software.
- Li, Y., Xiong, M., Wu, J., and Hooi, B. *ConfTuner: Training large language models to express their confidence verbally.* In *Advances in Neural Information Processing Systems*, volume 38, pp. 59517–59546, 2025. [https://arxiv.org/abs/2508.18847](https://arxiv.org/abs/2508.18847)
- Liu, X., Zhang, H., Luo, A., Chen, H., Liu, X., and He, B. *Decision 1.0: Towards open decision foundation models*, 2026. [https://arxiv.org/abs/2611.18629](https://arxiv.org/abs/2611.18629)
- Microsoft. *Microsoft-Decision-1.1*, 2026. Microsoft Foundry model. [https://learn.microsoft.com/en-us/azure/foundry/foundry-models/how-to/use-foundry-models-microsoft-decision](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/how-to/use-foundry-models-microsoft-decision)
- OpenAI. *Decisions API*, 2026. [https://developers.openai.com/api/docs/guides/decisions](https://developers.openai.com/api/docs/guides/decisions) "The only supported model ID is gpt-6-luna."
- Perplexity Research. *Perplexity Decider v1.3: Training, eval, and use cases.* Perplexity technical blog, 2026. Model ID pplx-decider-v1.3. Weights: [https://huggingface.co/perplexity-ai/pplx-decider-v1.3](https://huggingface.co/perplexity-ai/pplx-decider-v1.3)
- Stoica, G., Ramesh, P., Ecsedi, B., Choshen, L., and Hoffman, J. *Model merging with SVD to tie the KnOTS*, 2024. [https://arxiv.org/abs/2410.19735](https://arxiv.org/abs/2410.19735)
- Strands Agents. *Strands Decider v2 26B-A4B.* Hugging Face model card, 2026. [https://huggingface.co/StrandsAgents/strands-decider-26B-A4B-gemma4-v2-2611](https://huggingface.co/StrandsAgents/strands-decider-26B-A4B-gemma4-v2-2611)
- TypeSafe. *Jev 1.14*, 2026. [https://docs.typesafe.ai/models](https://docs.typesafe.ai/models) Model ID jev-1.14.0.
- Wang, Y., Gu, Y., Zhang, Y., Zhou, Q., Yan, Z., Xie, C., Wang, X., Yuan, J., and Yang, H. *Model merging scaling laws in large language models.* In *International Conference on Machine Learning*, 2026. [https://arxiv.org/abs/2509.24244](https://arxiv.org/abs/2509.24244)
- Wortsman, M., Ilharco, G., Gadre, S. Y., Roelofs, R., Gontijo-Lopes, R., Morcos, A. S., Namkoong, H., Farhadi, A., Carmon, Y., Kornblith, S., and Schmidt, L. *Model soups: Averaging weights of multiple fine-tuned models improves accuracy without increasing inference time.* In *International Conference on Machine Learning*, 2022.
- Yadav, P., Tam, D., Choshen, L., Raffel, C., and Bansal, M. *TIES-merging: Resolving interference when merging models.* In *Advances in Neural Information Processing Systems*, 2023. [https://arxiv.org/abs/2306.01708](https://arxiv.org/abs/2306.01708)
- Yadav, P., Vu, T., Lai, J., Chronopoulou, A., Faruqui, M., Bansal, M., and Munkhdalai, T. *What matters for model merging at scale?*, 2024. [https://arxiv.org/abs/2410.03617](https://arxiv.org/abs/2410.03617)

## A. Training Recipe

Table 8 gives the main schedules. Marker alignment is one run, scheduled for 25,000 steps; the general stage starts from step 7,000 of that run. The general stage uses cosine scheduling with five cycles and 1,000 warmup steps. The final joint run uses cosine decay with 50 warmup steps. LoRA dropout is 0.05 in the attention and MLP arms and zero in the experts arm because the fused expert tensors do not support adapter dropout.

The general-plus-arts checkpoint averages two trios that both start from the general merge. One continues for 8,000 steps with additional tools, knowledge, and reasoning data. The other trains for 4,000 steps on a mixture that is 75% arts and 25% general. Those two merges are averaged at weights 0.75 and 0.25, and the joint stage starts from that average. The joint recipe has 428 sources and approximately 640,000 draws per arm (Table 9). We sum the assigned sampling weights for sources that appear in more than one group. When a source is exhausted, its sampling rate is multiplied by 0.85.

_Table 8._ Main training schedules. Batch is the effective number of examples per optimizer step and length is the token cap. The three joint arms use the indicated base learning rates.

| Stage | Steps | Batch | Length | LR |
|---|---:|---:|---:|---:|
| Alignment | 25k † | 128 | 4,096 | 5 × 10^-5 |
| General | 25k | 128 | 4,096 | 5 × 10^-5 |
| Joint (attn., MLP) | 5k | 128 | 8,192 | 5 × 10^-5 |
| Joint (experts) | 5k | 128 | 8,192 | 2 × 10^-5 |

† "Scheduled steps, not the checkpoint selection step."

_Table 9._ Joint training mixture. Shares are approximate fractions of draws, not of unique examples.

| Data group | Share |
|---|---:|
| Security | 33.6% |
| Failure-mode data | 21.3% |
| General rehearsal | 19.4% |
| Chord | 9.4% |
| Math and code | 6.6% |
| Security-targeted additions | 5.4% |
| Poetry | 4.4% |

## B. Failure-Mode Data Construction

The initial filtered build contains 100,763 rows: 70,484 aspect–sentiment contrasts, 1,691 refusal cases, 5,424 home-appliance states, 13,194 misleading-evidence cases, and 9,970 reasoning cases. We exclude the reasoning subset from the joint mixture because the options alone can reveal the target. For category contrasts we use source training reviews, pairing supported labels with hard negatives from the same category. The home-appliance states are produced by the same program that builds that benchmark, using new household and device identifiers.

The overlap check decodes serialized state values before hashing them. It keeps strings unchanged at decoding, serializes structured values as compact JSON, collapses whitespace, lowercases, and computes SHA-256. It rejects exact normalized state matches to the suite and rechecks the written subsets. Distinct questions about the same state can remain; duplicates and examples with conflicting labels for the same state and question are dropped. Prompts and generation mechanisms may still be shared with evaluation.

Later rounds add model-generated candidates with the same decision format. Candidates must parse, pass the state-overlap check, and be unique under the normalization above. Later misleading-evidence additions retain original source examples that the training model missed, with their labels unchanged.

## C. Evaluation Details

**Decision Index.** The evaluation kit is pinned to commit [f8552a13](https://github.com/apolinario/decision-index/tree/f8552a13b643d39f61185f5951bb5fed16bedf51) in the repository. The headline first takes a weighted mean within each area (designated benchmarks have weight 1.2; others have 1.0), then a weighted mean across knowledge, language, retrieval, tools, and arts with weights 25.85%, 25.85%, 20.02%, 18.28%, and 10%, respectively, rounded here. For a benchmark with coverage-adjusted raw score *a* and chance *c* < 1, the skill is (*a* − *c*) / (1 − *c*) clipped to [0, 1]. Loss-based benchmarks use the reference-specific normalization of the kit.

**Security benchmark.** Variants that share inputs form one dataset family, so they do not each receive the weight of an independent family. For choice and binary questions, competence is chance-corrected accuracy; the binary competence scorer treats probabilities between 0.2 and 0.8 as indeterminate, whereas side accuracy assigns a label at 0.5. For ordinal questions, competence is 100(1 − *e*/*e*_uniform), where *e* is the mean absolute error, measured in fractions of the scale width, and *e*_uniform is the corresponding error from uniform guesses. The task average in Table 1 gives equal weight to each task.

**Covers:** References (opening fragment through page 8 continuation), Tables 6–7 (security benchmark and AIDR core families), Appendix A. Training Recipe (Tables 8–9), Appendix B. Failure-Mode Data Construction, and Appendix C. Evaluation Details — Decision Index and Security benchmark, up to the Table 1 task-average note.
