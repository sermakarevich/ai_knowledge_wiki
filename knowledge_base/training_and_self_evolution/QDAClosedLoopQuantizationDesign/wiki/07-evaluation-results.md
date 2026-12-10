[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Evaluation Results: A Strong Agent Alone Is Not Enough
**In one sentence:** QDA's gains come from its search flow and infrastructure rather than the agent alone, beating the same agent with ModelOpt by 0.5–1.3 points and recovering 98.3% of FP8 accuracy on GLM-5.3-Flash at NVFP4 with no inference overhead.
## Key points
- The same agent given NVIDIA's ModelOpt and its recipe-search skill (instead of QDA's library, evaluator and scheduler) is 0.5–1.3 points less accurate than QDA on Qwen3.6-35B-A3B with the same 64 GPU-hours, and even falls below the best public recipe at W4A8 and W3A16.
- On GLM-5.3-Flash at NVFP4, QDA recovers 98.3% of FP8 accuracy on average, against 96.9% (NVIDIA) and 96.3% (Red Hat AI), and is most accurate on every benchmark except GPQA-Diamond (0.1 points below Red Hat AI).
- QDA's 320B NVFP4 checkpoint quantizes more modules so it is the smallest at 183.6 GiB (against 190.4 and 184.3 GiB); the single search from the FP8 release took about 6.5 hours on 16 GB300 GPUs and $69 of agent tokens.
- QDA adds no inference overhead since checkpoints keep the GPTQ/AWQ format and vLLM kernel (or standard NVFP4), while ParoQuant's online rotation needs adapted kernels — so QDA decodes 1.30–1.75× faster at W4A16, with answers 4% shorter and 1.7 points fewer hitting the length limit.
- Replacing the agent with greedy search or ASHA on the same library loses 0.2–1.2 points at W4A8 and W3A16 (within 0.1 points at W4A16); replacing library+scheduler with public tools and a plain GPU queue loses 0.2–0.5 points with higher variance (std 0.2–0.4 vs 0.1–0.2).
- Without QDA's infrastructure the agent writes 3.1k vs 1.1k lines of code, rebuilds parts such as FP8-aware GPTQ, never tries a rotation, launches 50% more jobs and loses twice the GPU-hours to failed/cancelled jobs (6.6% vs 3.1%).
- A fixed recipe distilled from five final recipes (GPTQ on 640 self-generated answers + two rounds of scale distillation) matches/beats the best public recipe at W4A16 but stays below QDA everywhere, and trails QDA by 2.2 points (W4A8) and 5.0 points (W3A16) on Qwen3.5-9B.
---
## A strong agent alone is not enough
**Covers:** chunk 07, Table 4 comparison (Qwen3.6-35B-A3B, 64 GPU-hours)

> "A strong agent alone is not enough. We give the same agent NVIDIA's ModelOpt and its recipe-search skill (NVIDIA, 2026b) instead of our library, evaluator and scheduler (App. E). Although it selects candidates on the test benchmarks themselves, it is 0.5–1.3 points less accurate than QDA and even falls below the best public recipe at W4A8 and W3A16 (Table 4). The gain of QDA comes from its search flow and infrastructure, not the agent alone."

Table 4. QDA beats the same agent with ModelOpt's workflow and tools by 0.5–1.3 points on Qwen3.6-35B-A3B, with the same 64 GPU-hours. Four-category mean accuracy (%).

| Prec. | Best public | Agent + ModelOpt | QDA |
|---|---|---|---|
| W4A16 | 77.7 | 78.5 | 79.0 |
| W4A8 | 77.4 | 76.2 | 77.5 |
| W3A16 | 75.9 | 74.5 | 75.7 |

## Scaling to a 320B model and NVFP4 (Table 3)
**Covers:** chunk 07, Table 3 (GLM-5.3-Flash at NVFP4)

> "NVIDIA (2026a) and Red Hat AI (2026) have each released an NVFP4 checkpoint of GLM-5.3-Flash (Z.ai, 2026). QDA recovers 98.3% of the FP8 accuracy on average, against 96.9% and 96.3% for the two releases (Table 3), and it is the most accurate of the three on every benchmark except GPQA-Diamond, where it is 0.1 points below Red Hat AI."

Table 3. GLM-5.3-Flash at NVFP4. QDA recovers 98.3% of the FP8 accuracy on average, against 96.9% and 96.3% for the NVFP4 releases of NVIDIA and Red Hat AI. Parentheses give the number of problems and samples per problem.

| Benchmark | FP8 | NVIDIA | Red Hat AI | QDA |
|---|---|---|---|---|
| Math (93, ×16) | 84.8 | 80.9 | 78.8 | 83.3 |
| GPQA-D (198, ×12) | 86.1 | 83.3 | 84.0 | 83.9 |
| LCB v6 (454, ×4) | 71.3 | 69.3 | 69.2 | 70.4 |
| SuperGPQA (9k, ×1) | 68.7 | 67.8 | 67.4 | 67.9 |
| Avg | 77.7 | 75.3 | 74.8 | 76.4 |
| % of FP8 | 100 | 96.9 | 96.3 | 98.3 |

Additional facts from chunk:
- QDA "quantizes more modules than either release, so its checkpoint is the smallest, at 183.6 GiB against 190.4 and 184.3 GiB."
- "We run one search on this 288-expert model from its FP8 release, with the same agent, library and evaluator as the main searches and no public recipe. It takes about 6.5 hours on 16 GB300 GPUs and $69 of agent tokens."
- "All three NVFP4 checkpoints are evaluated with the same engine, GPUs and sampling settings (App. B)."

## Efficiency: no inference overhead
**Covers:** chunk 07, efficiency paragraph + Table 7 reference

- "QDA adds no inference overhead, since every checkpoint keeps the format and vLLM kernel of GPTQ and AWQ at its precision, or the standard NVFP4 format on GLM-5.3-Flash."
- "In contrast, ParoQuant adds an online rotation that needs an adapted kernel for each format and engine, so QDA decodes 1.30–1.75× faster at W4A16 (Table 7)."
- "Moreover, QDA's answers are 4% shorter than the strongest public recipe's over the 12 pairs, and 1.7 points fewer hit the length limit."

Note: the chunk also contains a fragmented cross-precision paragraph (Qwen3.5-9B default GPTQ/AWQ losing 17–18 points to BF16; QuaRot+GPTQ recovering 9.9; FP8-aware GPTQ recovering 5.3; QDA recipe 5.2 points above QuaRot+GPTQ) whose table/figure context is cut off in this chunk, so exact precision/benchmark scope is not stated here.

## Ablation study (Table 5)
**Covers:** chunk 07, Section 6.3 + Table 5a/5b

> "Table 5 replaces one component of QDA at a time on Qwen3.6-35B-A3B, where builds cost the most."

Table 5. Ablation and a fixed recipe. (a) Replacing the agent with a predefined search algorithm (greedy search, ASHA) or replacing the library and scheduler with public tools and a plain GPU queue (w/o infra.), on Qwen3.6-35B-A3B with the same 64 GPU-hours, KL score and submission rule. QDA and w/o infra. are means of three searches. (b) A fixed recipe that came out of QDA's searches: the pattern that five final recipes follow, applied with fixed settings and no search. It calibrates GPTQ on 640 answers that the original model wrote and then runs two rounds of scale distillation. Four-category mean accuracy (%).

(a) Ablation on Qwen3.6-35B-A3B:

| Prec. | BF16 | Greedy | ASHA | w/o infra. | QDA |
|---|---|---|---|---|---|
| W4A16 | 79.8 | 78.9 | 78.9 | 78.8 | 79.0 |
| W4A8 | 79.8 | 76.5 | 76.3 | 77.0 | 77.5 |
| W3A16 | 79.8 | 75.0 | 75.5 | 75.5 | 75.7 |

(b) Fixed recipe:

| Model | Prec. | Best public | Fixed recipe | QDA |
|---|---|---|---|---|
| Qwen3.5 | W4A16 | 71.8 | 71.8 | 72.1 |
| Qwen3.6 | W4A16 | 77.7 | 78.6 | 79.0 |
| Qwen3.8 | W4A16 | 78.3 | 78.4 | 79.8 |
| R1-Llama | W4A16 | 43.3 | 43.7 | 44.1 |
| Qwen3.5 | W4A8 | 67.1 | 70.1 | 72.3 |
| Qwen3.5 | W3A16 | 65.2 | 61.8 | 66.8 |

Replacing the agent:
- "To test whether the agent matters, we replace it with two search algorithms, greedy search and ASHA (Li et al., 2020), that search the same library (App. E). QDA beats both by 0.2–1.2 points at W4A8 and W3A16, and they come within 0.1 points at W4A16."

Replacing the infrastructure:
- "To test our library and harness, we give the agent public libraries and a plain GPU queue, and it writes the rest of the code itself (App. E)."
- "Over three searches, QDA is 0.2–0.5 points more accurate on average and varies less (standard deviation 0.1–0.2 against 0.2–0.4 points)."
- "Without the library, the agent rebuilds parts of it, such as an FP8-aware GPTQ, and writes three times as much code (3.1k against 1.1k lines on average). It never tries a rotation, the step behind QDA's largest gap at W4A8."
- "It launches 50% more jobs and loses twice the GPU-hours to failed or cancelled ones (6.6% against 3.1%)."

A fixed recipe:
- "Five of QDA's 12 final recipes follow the same pattern: GPTQ calibrated on self-generated data, then scale distillation."
- "This pattern was found by QDA's searches, so the fixed recipe is not an independent baseline."
- "At W4A16, it matches or beats the best public recipe on all four models, yet stays below QDA on each. On Qwen3.5-9B, it is 2.2 and 5.0 points below QDA at W4A8 and W3A16, so even this fixed recipe does not carry over."

## What the searches found (start)
**Covers:** chunk 07, Section 6.4 opening + Figure 5 caption

- "The 12 final recipes differ in every stage (Figure 6), and the search logs show two reasons."
- "No published practice helps every model and precision. As Figure 5(a) shows, each of four published practices that the searches tried lowered the KL on one model and not on another."
- Figure 5 caption: "What the searches found. No published practice helps every model, and the step that lowers the KL most differs from search to search. (a) Change in KL at W4A16 when one published practice is added to a recipe, measured between two checkpoints of the same search whose recipes differ only in that practice. Lower is better. Each practice lowers the KL on one model but not on another. (b) The step with the largest KL drop in each of the 12 final recipes. Bold notes mark problems that the agent diagnosed itself."
- Remainder of Section 6.4 (beyond "At W4A16, calibrating on self-generated") is cut off in this chunk and not covered here.
**Covers:** chunk 07-a-strong-agent-alone-is-not (Tables 3–5, Figure 5 caption, Sections 6.3–6.4 opening); planned page 07-evaluation-results.md
