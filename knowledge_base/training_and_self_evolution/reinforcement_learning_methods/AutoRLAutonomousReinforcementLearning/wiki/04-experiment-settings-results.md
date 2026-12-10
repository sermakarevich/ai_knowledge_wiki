> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Experiment Settings and Main Results
**In one sentence:** AutoRL's RL experiments on mathematical reasoning and agentic coding show that sustained automated supervision improves Qwen3-1.7B and Qwen3-4B across nine math, knowledge, and coding benchmarks, beating both static-recipe GRPO and a general Codex agent while transferring math-training gains to out-of-domain tasks.
## Key points
- Four settings are studied: Qwen3-1.7B and Qwen3-4B trained on DAPO-Math-17K (17,390 processed problems), and LongCat-Flash-Lite trained on private collections of 9,340 math problems plus 700+ repository-level software-engineering tasks, with coding-agent evaluation on SWE-related tasks.
- Supervisory backbones are gpt-6.1-sol for both Qwen experiments and glm-5.2 for both LongCat-Flash-Lite experiments; the general-agent baseline is native Codex with all built-in tools enabled, backed by the same gpt-6.1-sol as the Qwen AutoRL runs.
- Initial recipes: both Qwen models start from GRPO with learning rate 10^-6, 8 responses per prompt, up to 8,192 response tokens; LongCat reasoning uses the same learning rate and group size with a 131,072-token response limit; coding-agent training uses fully asynchronous updates, 16 trajectories per task, learning rate 5 x 10^-6, up to 400 turns within 262,144-token context; AutoRL adapts recipes while evaluation protocols stay fixed.
- Evaluation protocol is temperature 0.6 for Qwen (thinking mode disabled) and 1.0 for LongCat, sampling each question or task four times, reporting mean accuracy for reasoning/knowledge tasks and pass@1 for coding; for Qwen a training step is one rollout-and-training iteration and cumulative counts include steps repeated after checkpoint rollback.
- On Qwen3-4B AutoRL beats static-recipe GRPO on all nine benchmarks: AIME 2024 46.67% to 66.67% (+20.00%), AIME 2025 45.00% to 56.67% (+11.67%), HMMT 2025 20.00% to 31.67% (+11.67%), Beyond AIME 26.00% to 32.50% (+6.50%), IMO-AnswerBench 27.00% to 36.75% (+9.75%), plus MMLU-Pro +1.80% to 59.73%, GPQA-Diamond +2.52% to 47.22%, MBPP +1.70% to 65.25%, and LiveCodeBench v6 Hard +1.08% to 6.79%.
- On Qwen3-1.7B the same workflow is size-agnostic: AIME 2024 26.67% to 30.00% (+3.33%), AIME 2025 21.67% to 30.00% (+8.33%), Beyond AIME 11.00% to 12.50%, IMO-AnswerBench 8.63% to 14.63% (+6.00%), HMMT 2025 flat at 18.33%, while leading the static recipe on all four knowledge/coding benchmarks including MBPP 10.95% to 40.05% (+29.10%), MMLU-Pro 34.05% to 44.88% (+10.83%), and GPQA-Diamond 22.60% to 34.34% (+11.74%).
- Against the Codex general agent, AutoRL wins all nine benchmarks at 4B (e.g. AIME 2024 50.00% to 66.67%, IMO-AnswerBench 16.06% to 36.75%, MMLU-Pro gap +22.00%, MBPP gap +33.45%) and leads on seven of nine at 1.7B, trailing only on AIME 2024 (31.67% vs 30.00%, -1.67%) and IMO-AnswerBench (15.00% vs 14.63%, -0.37%).
- The flawed-recipe setup trains LongCat-Flash-Lite on math reasoning with a simple grader and no KL regularization with up to 131,072-token responses, following steps 0-64 with evaluation every two steps (33 measurements) over ~115.5 hours, where six HOT updates (grader choice/multipart, splitting/multi-value, LaTeX/degree notation, KL 0.001, KL 0.01, whitespace/unit normalization) lift AutoRL to a 73.16% peak raw accuracy as the static run deteriorates.
---
## 3 Experiments — overview
The chunk frames the experiments as testing whether AutoRL can automate training supervision and recipe improvement across mathematical reasoning and agentic coding: first comparing trained models across nine benchmarks at different scales, then studying recipe repair and plateau overcoming, and finally examining a two-week coding-agent run on recurring failures with learning progress preserved.
> "Together, the experiments show that AutoRL can carry out most tasks in ongoing RL supervision and research, such as recipe repair, plateau investigation, and failure recovery during training."
## 3.1 Settings
Models and datasets: Qwen3-1.7B and Qwen3-4B on DAPO-Math-17K (17,390 problems); LongCat-Flash-Lite on 9,340 private math problems for reasoning and 700+ repository-level software-engineering tasks for agentic coding; Qwen evaluation on AIME 2024/2025, HMMT 2025, Beyond AIME, IMO-AnswerBench (math), MMLU-Pro and GPQA-Diamond (general knowledge/reasoning), MBPP and LiveCodeBench v6 Hard (coding).
Supervisory agents use gpt-6.1-sol in both Qwen experiments and glm-5.2 in both LongCat-Flash-Lite experiments; the general-agent baseline uses native Codex with all built-in tools and features enabled on the same gpt-6.1-sol model as Qwen AutoRL; Section 4.2 additionally evaluates GLM-5.2 as supervisory backbone for Qwen3-4B.
Training recipes and evaluation as stated in Key points; AutoRL adapts initial recipes during training while keeping evaluation protocols fixed; additional details in Appendices A.1 and A.4.
## 3.2 Main Results
Comparison is AutoRL vs static-recipe GRPO and the general agent on Qwen3-1.7B and Qwen3-4B plus a baseline reference; math benchmarks measure training-domain gains while knowledge/coding assess transfer and generalization; Section 4.1 additionally compares trajectories over the same number of completed steps.
Table 1 — Mathematics benchmark results on Qwen3 models (%); parentheses show AutoRL vs GRPO (Static Recipe):
| Model | Method | AIME 24 | AIME 25 | HMMT 25 | Beyond AIME | IMO-AnswerBench |
|---|---|---|---|---|---|---|
| Qwen3-1.7B | Baseline | 15.00 | 13.33 | 5.00 | 4.50 | 10.25 |
| Qwen3-1.7B | GRPO (Static Recipe) | 26.67 | 21.67 | 18.33 | 11.00 | 8.63 |
| Qwen3-1.7B | General Agent | 31.67 | 18.33 | 11.67 | 12.00 | 15.00 |
| Qwen3-1.7B | AutoRL | 30.00 (+3.33) | 30.00 (+8.33) | 18.33 (0.00) | 12.50 (+1.50) | 14.63 (+6.00) |
| Qwen3-4B | Baseline | 25.00 | 23.33 | 11.67 | 10.5 | 18.44 |
| Qwen3-4B | GRPO (Static Recipe) | 46.67 | 45.00 | 20.00 | 26.00 | 27.00 |
| Qwen3-4B | General Agent | 50.00 | 43.33 | 26.67 | 25.00 | 16.06 |
| Qwen3-4B | AutoRL | 66.67 (+20.00) | 56.67 (+11.67) | 31.67 (+11.67) | 32.50 (+6.50) | 36.75 (+9.75) |
Table 2 — General-knowledge and coding results on Qwen3 models (%); parentheses show AutoRL vs GRPO (Static Recipe):
| Model | Method | MMLU-Pro | GPQA-Diamond | MBPP | LiveCodeBench v6 Hard |
|---|---|---|---|---|---|
| Qwen3-1.7B | Baseline | 38.85 | 28.79 | 33.20 | 1.57 |
| Qwen3-1.7B | GRPO (Static Recipe) | 34.05 | 22.60 | 10.95 | 1.50 |
| Qwen3-1.7B | General Agent | 25.55 | 32.20 | 32.00 | 1.07 |
| Qwen3-1.7B | AutoRL | 44.88 (+10.83) | 34.34 (+11.74) | 40.05 (+29.10) | 2.00 (+0.50) |
| Qwen3-4B | Baseline | 55.88 | 43.43 | 62.55 | 4.93 |
| Qwen3-4B | GRPO (Static Recipe) | 57.93 | 44.70 | 63.55 | 5.71 |
| Qwen3-4B | General Agent | 37.73 | 45.33 | 31.80 | 4.50 |
| Qwen3-4B | AutoRL | 59.73 (+1.80) | 47.22 (+2.52) | 65.25 (+1.70) | 6.79 (+1.08) |
The chunk states the math-recipe gains extend outside the training domain:
> "It can be observed that improving the mathematics training recipe benefits tasks outside the training domain in this experiment, suggesting that AutoRL achieves gains on a given task by improving the model's generalization ability rather than by overfitting to the task."
Size-agnostic claim:
> "These results show that the same supervisory workflow is size-agnostic and can improve both model sizes using feedback from their respective training runs."
General-agent comparison details: at 4B the gains reach 22.00% on MMLU-Pro and 33.45% on MBPP with improvements on GPQA-Diamond and LiveCodeBench as well; at 1.7B AutoRL improves AIME 2025 from 18.33% to 30.00%, HMMT 2025 from 11.67% to 18.33%, and Beyond AIME from 12.00% to 12.50%, while the general agent leads on AIME 2024 and IMO-AnswerBench by 1.67% and 0.37%.
## 3.3 Flawed Recipe Fixing — setup (Figure 3)
Setup only in this chunk: LongCat-Flash-Lite on mathematical reasoning with a simple grader and no KL regularization, up to 131,072 tokens; RL starts successfully with normal early performance but degrades later; AutoRL revises the recipe during training while the comparison run keeps it unchanged under the same evaluation protocol; steps 0-64, evaluation every two steps, 33 measurements per run, ~115.5 hours.
Figure 3 annotations (six representative HOT updates, no restart): Step 3 Grader — choice options + multipart answers; Step 6 Grader — reference splitting + multi-value matching; Step 10 Grader — LaTeX parsing + degree notation; Step 22 KL — loss-side KL coefficient = 0.001; Step 27 KL — loss-side KL coefficient = 0.01; Step 38 Grader — whitespace + unit normalization; light lines/markers are raw evaluations, dark curves are smooth average, dashed lines mark HOT updates, star marks highest raw accuracy (73.16%), upper axis is wall-clock time.
**Covers:** Sections 3 through 3.3 setup (experiment overview, Settings, Main Results Tables 1-2, and flawed-recipe Figure 3 setup)
