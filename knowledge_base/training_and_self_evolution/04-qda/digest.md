> [[index|Wiki]] | [[summary|Summary]]

# QDA: Closed-Loop LLM Quantization Design with Agents — Digest

## 1. [[wiki/01-introduction|Introduction: QDA closes the loop on PTQ recipe design]]

**In one sentence:** Post-training quantization recipes must be redesigned per model and precision, so QDA uses an LLM agent that iteratively builds and evaluates candidates — scored in minutes by KL divergence and built from a compatible PTQ library — to beat the strongest public recipe at low search cost.

- Post-training quantization (PTQ) is the standard way to serve LLMs at low cost, but the best recipe differs across models and precisions, forcing slow and often sub-optimal expert redesign for each new model.
- An LLM agent can take over recipe design by refining the recipe over rounds of building and evaluating, so more rounds give better recipes — but direct evaluation is costly: one quantized reasoning model takes tens of GPU-hours.
- QDA scores each candidate in minutes by its output KL divergence from the original model on reasoning traces the agent never sees, and checks promising ones with long generations to catch failures such as repetition loops.
- QDA provides a library of public PTQ methods that are compatible with one another and with new model architectures, avoiding hand-porting each method from different codebases to a new architecture.
- Across four reasoning models, QDA improves accuracy over the strongest public recipe by 0.9, 1.4 and 2.2 percentage points on average at W4A16, W4A8 and W3A16, using 64 GPU-hours per search.
- On the 320B-parameter MoE model GLM-5.3-Flash at NVFP4 W4A4, QDA recovers 98.3% of the FP8 model's accuracy, against 96.9% for the best vendor checkpoint.
- Every QDA checkpoint runs on existing serving kernels with no inference overhead; the authors will release the library, the evaluator and the harness.

## 2. [[wiki/02-background-ptq-methods|Background: PTQ Methods for Quantized LLM Serving]]

**In one sentence:** Quantized serving maps weights and activations to low-bit codes behind fixed kernels, and PTQ recipes combine four choices — transformation, rounding, scales/tuning, and calibration data — to minimize per-layer output error.

- Quantization maps a value group x to b-bit codes with scale s and zero point z per Equation (1); symmetric formats use signed codes without z, and NVFP4 rounds to 4-bit floats instead of integers.
- Notation WxAy means x-bit weights and y-bit activations; the chunk cites Table 1 as listing the four formats but gives no table body.
- A quantized linear layer computes Y ≈ Q(X)Q(W)ᵀ, with Q(W) stored in the checkpoint and Q(X), if any, computed on the fly.
- Kernels differ by operand: W4A16/W3A16 dequantize weights to BF16 in registers (saves memory traffic, not arithmetic); W4A8 also quantizes activations per token to FP8, the only type vLLM's W4A8 kernel takes; NVFP4 W4A4 uses 4-bit floats with one scale per 16 values multiplied directly by Blackwell tensor cores.
- Each kernel fixes the precision of the scales (e.g. FP8 at W4A8), which a quantizer must match exactly.
- PTQ quantizes a trained model without retraining on small calibration texts, minimizing per-layer output error ‖XWᵀ − XQ(W)ᵀ‖ per Equation (3); a recipe chooses transformation, rounding method, scales/tuning, and calibration data.
- Combining steps in sequence (e.g. rotation followed by GPTQ) is often more accurate than any single method, but steps treating the same error overlap so the best combination cannot be predicted from each method alone.

## 3. [[wiki/03-motivation-recipe-varies-and-cost|Motivation: recipe varies, evaluation and build are costly]]

**In one sentence:** The best quantization recipe found for one model and precision does not carry over so each new pair needs its own search, but searching is hard because reliably evaluating one reasoning-model checkpoint takes tens of GPU-hours and building candidates on new architectures is slow and often unsupported.

- A recipe found for one model and precision does not carry over, so each new model–precision pair needs its own search.
- Earlier recipe searches could score each candidate in minutes via small validation sets or short benchmarks needing only a few generated tokens per question.
- Reasoning models break that assumption: they are graded on the final answer after a chain of thought often running to tens of thousands of tokens, where one different token can change the rest of the reasoning and the answer.
- A reliable estimate averages many samples per problem — especially since AIME holds only tens of problems — so a full evaluation of one checkpoint generates about ten thousand long answers.
- That full evaluation takes 23 GPU-hours on DeepSeek-R1-Distill-Llama-8B and 60–86 GPU-hours on the Qwen models; using fewer problems or samples makes the estimate too noisy, and scoring every candidate on the test sets would overfit them.
- A search therefore needs a proxy metric that takes minutes yet reflects the whole served model.
- Building a candidate is costly because most PTQ methods ship as research code for their papers' model families, and toolkits (llm-compressor, AutoRound, ModelOpt) only run reimplemented methods with hand-extended per-architecture tables — e.g. llm-compressor took three weeks after Qwen3-Next's release to support calibration on it.
- Builds can also be too slow for search: one GPTQ build of the 256-expert Qwen3.6-35B-A3B with llm-compressor 0.13 takes about 16 GPU-hours, a quarter of the 64 GPU-hours given per search, versus 0.42 GPU-hours with the authors' library; without the library the agent writes about 3k lines of quantization code per search and still ends with a less accurate checkpoint.

## 4. [[wiki/04-qda-search-loop-and-setup|Figure 3 — The QDA loop]]

**In one sentence:** Every quantization candidate gets a fast KL score within minutes, a few promising ones also get a long-generation check, and the agent combines both signals to decide what to change next.

- One QDA round has four steps, numbered (1)–(4) to match § 4; Figure 3(a) shows them and Figure 3(b) shows the KL of every checkpoint in one search relative to the public GPTQ checkpoint.
- The search tracks the lowest KL so far as a line; a blue label marks a long-generation check and black labels mark two changes the agent made (§ 4.3).
- QDA uses whole-model KL between the original and quantized next-token distributions instead of layer-wise error, because layer-wise error looks at one layer at a time and cannot see errors that build up across layers.
- On Qwen3.5-9B at W4A16, layer-wise error prefers GPTQ over AWQ although AWQ's accuracy ("A") is 5.1 points higher; on 44 pairs of public baselines and simple recipes at three precisions, KL orders 82% of pairs as accuracy does, against 73% for layer-wise error.
- The evaluator computes distributions on the quantized checkpoint as vLLM serves it, so the KL also includes serving-kernel errors such as the FP8 scales of the W4A8 kernel (§ 3.1).
- KL is averaged per-token over fixed reference traces the original model wrote for math, science, code, and writing/planning prompts that do not overlap the test benchmarks (Equation 5).
- The KL estimate keeps only the top k = 128 original-model tokens per position plus one bucket for the rest (Equation 6); it never exceeds the full KL, equals it when pM(v)/px(v) is the same for every token outside Kt, and was 0–0.4% below full KL on nine checkpoints scored both ways.
- Two checkpoints are marked tied when their KLs differ by less than σ (0.5–1.6% relative standard deviation from rebuilding one recipe on another calibration subset); only the answer after thinking is graded, so in step (4) the agent has a candidate write full answers to hard self-chosen non-benchmark problems and counts wrong, looping, or cut-off answers.

## 5. [[wiki/05-kl-scoring-and-generation-checks|KL scoring and long-generation checks]]

**In one sentence:** The agent uses KL to decide what to change — a 30% KL gain that still truncated 12 of 191 long answers led it to add scale distillation on 1,200 long self-generated answers and beat the best public recipe by 1.3 points — inside a QDA system of library, in-engine evaluator, and harness reached via four commands.

- On Qwen3.6-35B-A3B at W4A16, calibrating GPTQ on self-generated data lowered the KL by 30% (Figure 3(b)).
- The same checkpoint cut off 12 of 191 answers at the length limit in a long-generation check, against 3 for the original model.
- Most truncated answers were code answers that looped on debugging steps.
- The agent said "the truncation count is the signal I watch" and, one minute after grading the check, began generating 600 hard prompts for long answers.
- It kept calibration on the original model's traces and added scale distillation on 1,200 of the quantized model's own long answers, and its final checkpoint beats the best public recipe by 1.3 points.
- A search must build and score dozens of checkpoints within its budget, safely and without human intervention (Figure 4).
- QDA enables this with three components: a composable library, an evaluator inside the serving engine, and a harness that runs the search.
- The agent reaches the three components through four commands: `qda` to build a recipe, `kl` to score a checkpoint, `qsched` for any other GPU job, and `handin` to submit final checkpoints; every GPU job, including its own code, goes through the harness so one scheduler shares the search's GPUs and keeps to its budget (§ 5.3).

## 6. [[wiki/06-system-library-evaluator-harness|Reducing Inside the Engine: The Evaluator and Harness]]

**In one sentence:** QDA's evaluator hooks vLLM's prompt log-probabilities inside workers and reduces distributions to Equation (6) terms in place so a score is 350–990× cheaper than a full evaluation, while the harness isolates the evaluator from the agent and schedules scores and builds on shared GPUs with 72% busy time.

- The evaluator hooks vLLM's prompt log-probabilities inside its workers and reduces each full-vocabulary distribution to the terms of Equation (6) in place, so only running sums leave the engine.
- A KL score runs only the checkpoint on the final evaluation's kernels and is 350–990× cheaper than a full evaluation (App. C).
- The harness keeps reference traces and test benchmarks out of the agent's reach because the agent could otherwise lower KL without improving the model, for example by calibrating on the reference traces themselves (Lin et al., 2024b).
- The agent works in a sandbox with no GPU and no network except the model API, with a supervisor outside it checking and logging every tool call (App. E).
- The evaluator runs outside the sandbox from a read-only copy of its code; each scoring job reads a frozen copy of the checkpoint and returns nothing but KL values: overall KL, KL per domain, and KL on human-written text.
- Every file the agent can read is scanned for test items beforehand so no test problem can reach the agent through calibration data or prompts (App. C).
- Scheduling uses one priority queue holding the GPUs for the whole budget; KL scores go ahead of queued builds without stopping running ones, start a median of 5 s after the agent asks over 12 searches, and keep GPUs busy 72% of the time.

## 7. [[wiki/07-evaluation-results|Evaluation Results: A Strong Agent Alone Is Not Enough]]

**In one sentence:** QDA's gains come from its search flow and infrastructure rather than the agent alone, beating the same agent with ModelOpt by 0.5–1.3 points and recovering 98.3% of FP8 accuracy on GLM-5.3-Flash at NVFP4 with no inference overhead.

- The same agent given NVIDIA's ModelOpt and its recipe-search skill (instead of QDA's library, evaluator and scheduler) is 0.5–1.3 points less accurate than QDA on Qwen3.6-35B-A3B with the same 64 GPU-hours, and even falls below the best public recipe at W4A8 and W3A16.
- On GLM-5.3-Flash at NVFP4, QDA recovers 98.3% of FP8 accuracy on average, against 96.9% (NVIDIA) and 96.3% (Red Hat AI), and is most accurate on every benchmark except GPQA-Diamond (0.1 points below Red Hat AI).
- QDA's 320B NVFP4 checkpoint quantizes more modules so it is the smallest at 183.6 GiB (against 190.4 and 184.3 GiB); the single search from the FP8 release took about 6.5 hours on 16 GB300 GPUs and $69 of agent tokens.
- QDA adds no inference overhead since checkpoints keep the GPTQ/AWQ format and vLLM kernel (or standard NVFP4), while ParoQuant's online rotation needs adapted kernels — so QDA decodes 1.30–1.75× faster at W4A16, with answers 4% shorter and 1.7 points fewer hitting the length limit.
- Replacing the agent with greedy search or ASHA on the same library loses 0.2–1.2 points at W4A8 and W3A16 (within 0.1 points at W4A16); replacing library+scheduler with public tools and a plain GPU queue loses 0.2–0.5 points with higher variance (std 0.2–0.4 vs 0.1–0.2).
- Without QDA's infrastructure the agent writes 3.1k vs 1.1k lines of code, rebuilds parts such as FP8-aware GPTQ, never tries a rotation, launches 50% more jobs and loses twice the GPU-hours to failed/cancelled jobs (6.6% vs 3.1%).
- A fixed recipe distilled from five final recipes (GPTQ on 640 self-generated answers + two rounds of scale distillation) matches/beats the best public recipe at W4A16 but stays below QDA everywhere, and trails QDA by 2.2 points (W4A8) and 5.0 points (W3A16) on Qwen3.5-9B.

## 8. [[wiki/08-ablations-and-analysis|Ablations and Analysis of Design Choices]]

**In one sentence:** No single quantization practice wins everywhere — each step helps only where its error source dominates, so the biggest KL reduction comes from different steps across searches and every final recipe relies on agent-built data and code.

- Self-generated data (Williams et al., 2025) lowers the KL of Qwen3.6-35B-A3B by 30% but raises it on R1-Llama, while scale distillation on default calibration text helps R1-Llama and not Qwen3.6-35B-A3B.
- AWQ's scaling cuts the KL of Qwen3.5-9B by a third but adds almost nothing after a Hadamard rotation, which treats the same outlier channels.
- The chunk's stated plausible reason is that each practice fixes one source of error and helps only where that source dominates.
- Across whole recipes, the step that lowered the KL most differs: a rotation in five searches, distillation in four, self-generated data in two, and an FP8 scale search in one (Figure 5(b)).
- Every final recipe calibrates or distills on self-generated data for prompts the agent chose, and 10 of the 12 train on answers that the quantized model itself wrote.
- Five recipes also keep code the agent wrote for training or merging, including distillation that trains parameters the format leaves in BF16 (e.g. normalization gains and the gate and convolution parameters of Gated DeltaNet), with none adding inference cost.
- In five of the ten, the agent added this training right after a generation check found loops or cut-off answers (§ 4.3).

## 9. [[wiki/09-references-part-1|References, Part 1]]

**In one sentence:** This chunk is the first block of the paper's bibliography, listing cited works on quantization, LLM compression, agents, kernels, and evaluation.

- The block opens with Cover, T. M. and Thomas, J. A., Elements of Information Theory, Wiley, 2nd edition, 2006.
- It lists quantization and compression works including QuaRot (NeurIPS 2024), SpQR (ICLR 2024), OPTQ/GPTQ (ICLR 2023, arXiv:2210.17323), MARLIN (PPoPP 2025), EfficientQAT (ACL 2025), and GSQ (NeurIPS 2026).
- It lists NVIDIA's NVFP4 efficient low-precision inference technical blog from June 2025 and the LLMC quantization toolkit paper (EMNLP Industry Track, 2024).
- It lists agent, kernel, and systems works including Kevin multi-turn RL for CUDA kernels (ICLR 2026), K-Search (arXiv:2602.19128, 2026), AIRA2 (NeurIPS 2026), Glia (CAIS 2026), and AMC (ECCV 2018).
- It lists evaluation and methods works including MLE-bench (ICLR 2025), "The ladder" (ICML 2015), sparse logit sampling for distillation (ACL 2025, pp. 18085–18108), and "Accuracy is not all you need" (NeurIPS 2024).
- It lists DeepSeek-V3 technical report (arXiv:2412.19437, 2024) and DeepSeek-R1 (Nature, 645:633–638, 2025), plus the Epoch AI "Data on AI models" page accessed 2026-10-26.
- The chunk contains only reference entries and carries no methods, results, numbers, or argument beyond citation details.

## 10. [[wiki/10-references-part-2|References part 2 (Guo through OpenAI author block)]]

**In one sentence:** This chunk is a bibliography block listing references cited by QDA, from the Guo et al. author list through the start of the OpenAI et al. author list, with venues, years, pages/DOIs, and URLs where given.

- The block is references only: it states no method, result, or claim beyond publication details of cited works.
- It lists a Guo, D., Yang, D., Zhang, H., et al. entry with a long author list (no title/venue visible in this chunk).
- It cites reasoning-evaluation works: "A sober look at progress in language model reasoning: Pitfalls and paths to reproducibility" (COLM, 2025) and LiveCodeBench (2025).
- It cites agent/systems works: "AI agents that matter" (TMLR, 2025), AlphaEvolve (arXiv:2506.13131, 2025), PagedAttention (SOSP, 2023), and a massive-parallel hyperparameter-tuning system (MLSys, 2020).
- It cites quantization works including QServe (MLSys, 2025), SpinQuant (ICLR, 2025b), AWQ (MLSys, 2024b), DuQuant (NeurIPS, 2024a), ParoQuant (ICLR, 2026), AMQ (EMNLP 2025, pp. 35532–35550), PV-Tuning (NeurIPS, 2024), FP8 formats (arXiv:2209.05433, 2022), and accuracy-performance trade-offs in LLM quantization (ACL 2025, pp. 26872–26886).
- It cites reasoning-model quantization studies: "Quantization hurts reasoning? An empirical study on quantized reasoning models" (COLM, 2025a), "Quantization inflates reasoning: Token inflation as a hidden cost of low-bit reasoning models" (EMNLP 2026, pp. 46880–46894), and "Quantized reasoning models think they need to think longer, but they do not" (NeurIPS, 2026).
- It cites tool/model artifacts: llama.cpp perplexity KL-divergence tool (PR #5076, merged 2024-01-22), NVIDIA Model Optimizer (GitHub, 2024), GLM-5.3-Flash-NVFP4 (Hugging Face, 2026a), ModelOpt agent skills quant-recipe-search (GitHub, 2026b), Kimi Linear (arXiv:2510.26692, 2025), and an LLM-agent post-training recipe-optimization preprint (arXiv:2610.18572, 2026).

## 11. [[wiki/11-references-part-3|References, Part 3]]

**In one sentence:** This chunk is the third block of the QDA bibliography, listing model cards, quantization methods, agent/benchmark papers, and system works cited by the paper.

- The chunk contains only bibliography entries, with no methods, results, or argument beyond citation details.
- Cited model releases include `gpt-oss-120b & gpt-oss-20b model card (arXiv:2508.10925, 2025)`, `Qwen3.5-9B (Hugging Face, 2026)`, and `GLM-5.3-Flash-NVFP4 (Red Hat AI, Hugging Face, 2026)`.
- Cited quantization works include OmniQuant (ICLR, 2024), QuIP# (ICML, 2024a), QTIP (NeurIPS, 2024b), SmoothQuant (ICML, 2023), Atom (MLSys, 2024), HAQ (CVPR, 2019), APQ (CVPR, 2020), and LeapQuant (arXiv:2609.38166, 2026).
- Cited data-format and determinism works include Microscaling data formats (arXiv:2310.10537, 2023), Training transformers with 4-bit integers (NeurIPS, 2023), and Understanding and mitigating numerical sources of nondeterminism in LLM inference (NeurIPS, 2025).
- Cited agent, search, and evaluation works include EvoPress (ICML, 2025), KernelBench (ICML, 2025), GPQA (COLM, 2024), MLE-bench agents (NeurIPS, 2025), ImpossiBench (ICLR, 2026), and Large language models as optimizers (ICLR, 2024).
- Cited systems and tooling entries include LLM Compressor (Red Hat AI and vLLM Project, August 2024), LLM Compressor pull request #1889 merged 2025-10-01, OptiKIT (MLSys, 2026), FlashInfer-Bench (MLSys, 2026), and two 2026 blog posts on agent-optimized AI jobs and GLM-5.3-Flash.

## 12. [[wiki/12-appendix-setup-and-benchmarks|Appendix: Baselines and Evaluation Protocol]]

**In one sentence:** The appendix fixes baseline recipes (GPTQ, AWQ, ParoQuant, GSQ, QuaRot+GPTQ, FP8-aware GPTQ and the fixed QDA recipe) and a fully specified evaluation protocol across four models, quantized modules, sampling, serving, and scoring so every comparison quantizes the same modules under identical conditions.

- GPTQ uses llm-compressor `GPTQModifier` presets (symmetric, g = 128, damping 0.01, static activation order, min-max observer), except Table 2 reports the asymmetric variant at W4A16.
- AWQ uses `AWQModifier` defaults (duo scaling, grid of 20) plus round-to-nearest, asymmetric at W4A16 and symmetric at W3A16; W4A8 uses FP8 (E4M3) activations with dynamic per-token scales.
- Within one model and precision every Table 2 row quantizes the same modules at the same bit width, and at W3A16 the output head and token embeddings are INT4 with g = 64 in every row, as in GSQ's release.
- ParoQuant uses author-released checkpoints on vLLM 0.27.1 with the official rotation kernel, adding 176 lines for MoE support on Qwen3.6-35B-A3B; GSQ uses the released checkpoint on Qwen3.8-27B and official code/config elsewhere, needing six patches (~220 lines) on Qwen3.6-35B-A3B including porting the attention stage because its MoE path skipped attention layers.
- QuaRot+GPTQ fuses offline Hadamard rotations into BF16 weights then runs the unchanged default W4A8 GPTQ recipe (R1+R2 on DeepSeek-R1-Distill-Llama-8B; R1 only on Qwen models because the pre-attention-output gate and Gated DeltaNet layers make R2 inexact; online R3/R4 omitted because Table 1 formats do not allow extra inference operators).
- FP8-aware GPTQ built from scratch on default calibration data averages 62.5, 76.4, 76.7 and 42.7 (W4A8) on Qwen3.5-9B, Qwen3.6-35B-A3B, Qwen3.8-27B and DeepSeek-R1-Distill-Llama-8B; the fixed Table 5b recipe (the pattern five QDA searches found) runs GPTQ on 640 self-generated BF16 answers (2,048 samples of 2,048 tokens) then two rounds of 200 steps of scale distillation at 3e-4 and 1e-4 from scratch on every pair.
- Main suite is fully fixed: 63 math problems (AIME 2025 + HMMT Feb 2026, 32 samples each), 198 GPQA-Diamond questions (16 samples), 454 LiveCodeBench v6 problems (4 samples), 300 IFBench prompts (16 samples, prompt-level loose) and 541 IFEval prompts (16 samples, prompt-level strict), served by vLLM 0.27.1 with seed 17+j, strict-then-lenient answer extraction, sandboxed LiveCodeBench execution (8 s per case), and model-specific stop lengths (81,920 vs 32,768).

## 13. [[wiki/13-appendix-calibration-data|Calibration data: the baselines are calibrated]]

**In one sentence:** Baselines are calibrated on 2,048 texts (0.91–0.96M tokens, 1,536 from llm-compressor's default mix plus 512 from UltraChat) with 20-gram decontamination against all test benchmarks, and agent-built data plus a full container scan enforce the same no-leak guarantee.

- Baselines are calibrated on 2,048 texts totalling 0.91–0.96M tokens.
- The mix is 1,536 texts from llm-compressor's default mix and 512 texts from UltraChat.
- No 20-gram of the calibration texts occurs in any test benchmark.
- The agent may build its own calibration data only from allow-listed public datasets.
- From those datasets, every row holding a test item is removed by 20-gram matching before the search.
- Every file the agent's container can read is scanned against the test items, with one positive control per benchmark.
- A single hit stops the search; every search in the paper passed with no hit.

## 14. [[wiki/14-appendix-task-statement|Appendix: Agent Task Statement, Method Library and Search Space (Tables 8–10)]]

**In one sentence:** The appendix grounds the QDA agent run on Qwen3.6-35B-A3B at W4A16 with a 21-method composable library across three architectures, a greedy/ASHA search space of transforms, solvers and refinement, and an abridged task statement fixing the goal, resources, format, KL proxy, and submission rules.

- The library holds 21 methods grouped by §2.2 decisions (three clipping searches share one row), each marked for full-attention (DeepSeek-R1-Distill-Llama-8B), Gated DeltaNet hybrid (Qwen3.5-9B, Qwen3.8-27B), and hybrid MoE (Qwen3.6-35B-A3B).
- Value-head Hadamard rotation only supports full-attention (✓, –, –) because hybrid models lack a value path without an output gate; channel permutation and residual Hadamard rotation support all three architectures.
- GPTAQ is the only architecture-restricted solver besides MoE-specific code: full ✓, hybrid ✓, hybrid MoE "dense part" only; router-weighted expert Hessian (MoEQuant) is the reverse (–, –, ✓).
- The Table 9 search space on Qwen3.6-35B-A3B W4A16 starts from the BF16 model plus public AWQ and GPTQ checkpoints, then tries AWQ scale search, channel permutation, and residual-stream Hadamard rotation as transforms.
- Solvers enumerate RTN, GPTQ, GPTQ with router-weighted expert Hessians, AWQ-then-RTN, clip search with RTN, and AutoRound, each over clip grids (min-max, MSE, Hessian-weighted MSE, importance-weighted MSE); refinement is end-to-end scale tuning by distillation with codes and zero points frozen.
- The Table 10 task statement sets the goal as the best W4A16 checkpoint by the deadline, scored later equally on math, code, science and instruction following, with no measurable copy of that evaluation in the workspace.
- Agent resources are two nodes of four GH200s until cancellation, with long-generation checks up to 81,920 tokens, self-generated data scored by the BF16 model allowed, and a rule to switch recipe lines on KL ties and reread notes/failed logs every couple of hours.
- Format is fixed to INT4, g = 128, asymmetric on Marlin kernels with the same modules and bits as public checkpoints, forbidding other widths, per-module bits, foreign-checkpoint modules, and mixed symmetric/asymmetric modules; submission is a ranked list via `handin submit`, requiring queue-written jobs, or else the closest public checkpoint is evaluated.

## The argument in five moves

1. PTQ is the standard way to serve LLMs cheaply, but the best recipe differs per model and precision, forcing slow expert redesign for each new release.
2. Reasoning models make search hard because reliable evaluation takes tens of GPU-hours per checkpoint while candidate builds are slow and often unsupported on new architectures.
3. QDA closes the loop with an LLM agent that iteratively builds from a compatible 21-method library and scores each candidate in minutes by whole-model KL on unseen traces plus long-generation checks for loops and cut-offs.
4. A sandboxed harness with an in-engine evaluator keeps scoring honest (350–990x cheaper than full evaluation) and GPUs busy, letting dozens of candidates be tried safely within 64 GPU-hours.
5. The payoff is consistent gains over the strongest public recipe (+0.9/+1.4/+2.2 points at W4A16/W4A8/W3A16, 98.3% of FP8 at NVFP4) with no inference overhead, where ablations show no single practice wins everywhere so per-pair agent search is required.
