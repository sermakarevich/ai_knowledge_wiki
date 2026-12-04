---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: QDA: Closed-Loop LLM Quantization Design with Agents

### Q1. What problem does QDA solve and what are its two fixes?

> [!tip]- Answer
> Post-training quantization recipes must be redesigned per model and precision, which is slow expert work, so QDA lets an LLM agent iteratively build and score candidates within 64 GPU-hours per search. It scores each candidate in minutes by whole-model KL divergence from the original model on unseen reasoning traces plus long-generation checks for loops and cut-offs. It builds candidates from a library of public PTQ methods made compatible with each other and with new architectures, with every checkpoint running on existing serving kernels at no inference overhead. See [[wiki/01-introduction|Introduction: QDA closes the loop on PTQ recipe design]].

### Q2. What are the four recipe choices in PTQ and how is per-layer error defined?

> [!tip]- Answer
> A PTQ recipe chooses a transformation, a rounding method, the scales and their tuning, and the calibration data, and most methods work one linear layer at a time. They minimize the per-layer output error min over Q(W) of ‖XWᵀ − XQ(W)ᵀ‖ on calibration inputs X per Equation (3). Transformations such as SmoothQuant, AWQ scaling, Hadamard rotation, or ParoQuant reshape outliers, while GPTQ rounds column by column with Hessian correction and learned rounders like AutoRound or GSQ learn rounding by gradient descent. See [[wiki/02-background-ptq-methods|Background: PTQ Methods for Quantized LLM Serving]].

### Q3. Why do reasoning models make evaluating a quantization candidate so expensive?

> [!tip]- Answer
> Reasoning models are graded on the final answer after chains of thought running to tens of thousands of tokens, where one different token can change the rest of the reasoning and the answer. A reliable estimate averages many samples per problem, especially since AIME holds only tens of problems, so one full evaluation generates about ten thousand long answers. That costs 23 GPU-hours on DeepSeek-R1-Distill-Llama-8B and 60–86 GPU-hours on the Qwen models, and cutting problems or samples makes the estimate too noisy. See [[wiki/03-motivation-recipe-varies-and-cost|Motivation: recipe varies, evaluation and build are costly]].

### Q4. Why is building a candidate costly without QDA's library?

> [!tip]- Answer
> Most PTQ methods ship as research code for their papers' model families, and toolkits such as llm-compressor, AutoRound, and ModelOpt only run reimplemented methods with hand-extended per-architecture tables, taking three weeks after Qwen3-Next's release to support calibration on it. Builds are also slow: one GPTQ build of the 256-expert Qwen3.6-35B-A3B takes about 16 GPU-hours with llm-compressor 0.13, a quarter of the 64 GPU-hour search budget, versus 0.42 GPU-hours with the authors' library. Without the library the agent writes about 3k lines of quantization code per search and still ends with a less accurate checkpoint. See [[wiki/03-motivation-recipe-varies-and-cost|Motivation: recipe varies, evaluation and build are costly]].

### Q5. Why does QDA use whole-model KL instead of layer-wise error?

> [!tip]- Answer
> Layer-wise error looks at one layer at a time and cannot see errors that build up across layers, so on Qwen3.5-9B at W4A16 it prefers GPTQ over AWQ although AWQ's accuracy is 5.1 points higher. QDA instead compares whole-model next-token distributions between the original and quantized checkpoints, and the evaluator computes them on the checkpoint as vLLM serves it so kernel-only errors such as W4A8 FP8 scales are included. Over 44 pairs of public baselines and simple recipes at three precisions, KL orders 82% of pairs as accuracy does, against 73% for layer-wise error. See [[wiki/04-qda-search-loop-and-setup|Figure 3 — The QDA loop]].

### Q6. How is the KL score defined and made cheap to store?

> [!tip]- Answer
> The evaluator feeds fixed reference traces written by the original model for math, science, code, and writing and planning prompts into the checkpoint and averages per-token KL over all generated positions per Equation (5). Storing the full original distribution at every position would take 0.21–0.56 TB, so it keeps only the top k = 128 tokens per position plus one bucket for the rest per Equation (6). By Proposition 1 the estimate never exceeds the full KL and equals it when pM/px is constant outside the kept set, and in practice it ran 0–0.4% below full KL on nine checkpoints scored both ways. See [[wiki/04-qda-search-loop-and-setup|Figure 3 — The QDA loop]].

### Q7. How do tie thresholds and long-generation checks guard the search?

> [!tip]- Answer
> Two checkpoints are marked tied when their KLs differ by less than σ, the 0.5–1.6% relative standard deviation from rebuilding one recipe on another calibration subset, so the agent does not chase noise. Because only the answer after thinking is graded, the agent also has a promising candidate write full answers to hard self-chosen non-benchmark problems and counts wrong, looping, or cut-off answers. These late-appearing failures show up only when a checkpoint generates complete answers itself, so the check complements the fast KL score. See [[wiki/04-qda-search-loop-and-setup|Figure 3 — The QDA loop]].

### Q8. What did the Qwen3.6-35B-A3B example and the four agent commands show?

> [!tip]- Answer
> On Qwen3.6-35B-A3B at W4A16, calibrating GPTQ on self-generated data cut KL by 30%, yet the same checkpoint truncated 12 of 191 long answers at the length limit versus 3 for the original, mostly code answers looping on debugging steps. The agent noted the truncation count as its signal and, one minute later, began generating 600 hard prompts, keeping original-trace calibration while adding scale distillation on 1,200 of the quantized model's own long answers to beat the best public recipe by 1.3 points. The agent reaches the system through four commands: qda to build, kl to score, qsched for other GPU jobs, and handin to submit, with every GPU job going through the harness scheduler. See [[wiki/05-kl-scoring-and-generation-checks|KL scoring and long-generation checks]].

### Q9. How does QDA keep evaluation honest and GPUs busy?

> [!tip]- Answer
> The harness keeps reference traces and test benchmarks out of the agent's reach because the agent could otherwise lower KL without improving the model, for example by calibrating on the reference traces themselves. The agent works in a sandbox with no GPU and no network except the model API under a supervising checker, while the evaluator runs outside from a read-only copy and returns only overall, per-domain, and human-text KL values from a frozen checkpoint copy. Scheduling holds the GPUs for the whole budget in one priority queue where KL scores jump ahead of queued builds, starting a median 5 s after request and keeping GPUs busy 72% of the time. See [[wiki/06-system-library-evaluator-harness|Reducing Inside the Engine: The Evaluator and Harness]].

### Q10. What do the ModelOpt-agent and 320B NVFP4 results show?

> [!tip]- Answer
> The same agent given NVIDIA's ModelOpt and its recipe-search skill instead of QDA's library, evaluator, and scheduler is 0.5–1.3 points less accurate than QDA on Qwen3.6-35B-A3B at equal 64 GPU-hours, even falling below the best public recipe at W4A8 and W3A16. On GLM-5.3-Flash at NVFP4, QDA recovers 98.3% of FP8 accuracy on average against 96.9% for NVIDIA and 96.3% for Red Hat AI, leading on every benchmark except GPQA-Diamond where it trails Red Hat AI by 0.1 points. QDA's checkpoint quantizes more modules so it is the smallest at 183.6 GiB, from a single 6.5-hour search on 16 GB300 GPUs costing $69 in agent tokens. See [[wiki/07-evaluation-results|Evaluation Results: A Strong Agent Alone Is Not Enough]].

### Q11. What do the ablations and fixed-recipe test show about the agent and infrastructure?

> [!tip]- Answer
> Replacing the agent with greedy search or ASHA on the same library loses 0.2–1.2 points at W4A8 and W3A16 while matching within 0.1 points at W4A16, and replacing the library plus scheduler with public tools and a plain queue loses 0.2–0.5 points with doubled variance. Without the infrastructure the agent writes 3.1k versus 1.1k lines of code, never tries a rotation, launches 50% more jobs, and loses twice the GPU-hours to failed or cancelled jobs. A fixed recipe distilled from five final recipes matches or beats the best public recipe at W4A16 but trails QDA everywhere, including 2.2 and 5.0 points behind on Qwen3.5-9B at W4A8 and W3A16. See [[wiki/07-evaluation-results|Evaluation Results: A Strong Agent Alone Is Not Enough]].

### Q12. Why does no single quantization practice dominate, and what does the agent build itself?

> [!tip]- Answer
> Each practice fixes one error source and helps only where that source dominates: self-generated data cuts Qwen3.6-35B-A3B KL by 30% but raises it on R1-Llama, while AWQ scaling cuts Qwen3.5-9B KL by a third yet adds almost nothing after a Hadamard rotation that treats the same outliers. Across the 12 final recipes the largest KL drop comes from rotation in five searches, distillation in four, self-generated data in two, and FP8 scale search in one. Every final recipe calibrates or distills on agent-chosen self-generated prompts, 10 of 12 train on the quantized model's own answers, and five keep agent-written training or merging code for BF16-resident parameters such as normalization gains. See [[wiki/08-ablations-and-analysis|Ablations and Analysis of Design Choices]].

### Q13. What does the first bibliography block cover?

> [!tip]- Answer
> This block lists only cited works with no methods, results, or argument beyond publication details, opening with Cover and Thomas Elements of Information Theory. It covers quantization and compression works including QuaRot, SpQR, OPTQ/GPTQ, MARLIN, EfficientQAT, and GSQ, plus NVIDIA's NVFP4 blog and the LLMC toolkit paper. It also cites agent, kernel, and evaluation works such as Kevin, K-Search, AIRA2, Glia, AMC, MLE-bench, the ladder, sparse logit sampling, DeepSeek-V3, DeepSeek-R1, and the Epoch AI model data page. See [[wiki/09-references-part-1|References, Part 1]].

### Q14. What does the second bibliography block cover?

> [!tip]- Answer
> This block is references only from the Guo et al. author list through the start of the OpenAI et al. author list, stating no method, result, or claim. It cites reasoning-evaluation works including the COLM sober-look paper and LiveCodeBench, agent and systems works including AI agents that matter, AlphaEvolve, PagedAttention, and the MLSys hyperparameter-tuning system. It also cites quantization studies such as QServe, SpinQuant, AWQ, DuQuant, ParoQuant, AMQ, PV-Tuning, and three reasoning-quantization papers on hurt reasoning, token inflation, and thinking longer, plus artifacts like the llama.cpp KL tool, ModelOpt, GLM-5.3-Flash-NVFP4, and the ModelOpt quant-recipe-search skill. See [[wiki/10-references-part-2|References part 2 (Guo through OpenAI author block)]].

### Q15. What does the third bibliography block cover?

> [!tip]- Answer
> This block holds only bibliography entries on model cards, quantization methods, agent and benchmark papers, and systems tooling. Cited models include the gpt-oss cards, Qwen3.5-9B, and both GLM-5.3-Flash NVFP4 releases, while quantization entries span OmniQuant, QuIP#, QTIP, SmoothQuant, Atom, HAQ, APQ, and LeapQuant. It also lists format, determinism, agent, and evaluation works such as microscaling formats, EvoPress, KernelBench, GPQA, ImpossiBench, plus LLM Compressor and its Qwen3Next PR #1889. See [[wiki/11-references-part-3|References, Part 3]].

### Q16. How are baselines and the main evaluation protocol fixed?

> [!tip]- Answer
> GPTQ uses llm-compressor GPTQModifier presets with asymmetric weights at W4A16, AWQ uses AWQModifier defaults plus round-to-nearest, and every Table 2 row within one model and precision quantizes the same modules at the same bit width, with INT4 g=64 head and embeddings at W3A16. ParoQuant and GSQ use released checkpoints or official code with small MoE and attention patches, while QuaRot+GPTQ fuses offline rotations and runs the default W4A8 GPTQ recipe. The main suite fixes 63 math, 198 GPQA-Diamond, 454 LiveCodeBench v6, 300 IFBench, and 541 IFEval items with set samples per problem, vLLM 0.27.1 serving, seed 17+j, strict-then-lenient extraction, and sandboxed code execution. See [[wiki/12-appendix-setup-and-benchmarks|Appendix: Baselines and Evaluation Protocol]].

### Q17. How is calibration data composed and kept leak-free?

> [!tip]- Answer
> Baselines calibrate on 2,048 texts totalling 0.91–0.96M tokens, with 1,536 from llm-compressor's default mix and 512 from UltraChat, and no 20-gram of these texts occurs in any test benchmark. The agent may build data only from allow-listed public datasets from which every row holding a test item is removed by 20-gram matching before the search. Every file the agent's container can read is then scanned against the test items with one positive control per benchmark, a single hit stops the search, and every search in the paper passed with no hit. See [[wiki/13-appendix-calibration-data|Calibration data: the baselines are calibrated]].

### Q18. What does the task-statement appendix fix for the agent run?

> [!tip]- Answer
> The library holds 21 methods grouped by the four recipe decisions, with value-head Hadamard rotation supporting only full attention while channel permutation, residual rotation, and most solvers support all three architectures, and GPTAQ plus the MoEQuant router-weighted Hessian split dense versus MoE coverage. The Qwen3.6-35B-A3B W4A16 greedy and ASHA space starts from BF16 plus public AWQ and GPTQ checkpoints with transform, solver, and distillation-refinement grids, and the abridged task statement fixes the best-checkpoint goal, two nodes of four GH200s, INT4 g=128 asymmetric Marlin format, hidden reference traces, kl and handin commands, and a ranked-list submission rule. See [[wiki/14-appendix-task-statement|Appendix: Agent Task Statement, Method Library and Search Space (Tables 8–10)]].

### Q19. Evaluation: Your team must quantize a new reasoning model at a tight precision — should you run a per-pair agent search like QDA or reuse a fixed recipe, and what must you verify first?

> [!tip]- Answer
> Run a per-pair agent search, because the fixed pattern from five QDA recipes matched the best public recipe at W4A16 yet trailed QDA by 2.2 points at W4A8 and 5.0 points at W3A16 on Qwen3.5-9B, showing recipes do not transfer. Insist on QDA's two guardrails: fast whole-model KL scoring on hidden traces plus long-generation checks for loops and cut-offs, and a leak-free harness with hidden references, sandboxed agent, and frozen-checkpoint scoring. First verify you can afford the search budget, that your kernels and library support the new architecture, and that calibration data passes 20-gram decontamination with a container scan. See [[wiki/08-ablations-and-analysis|Ablations and Analysis of Design Choices]].
