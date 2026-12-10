> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Critical Analysis: QDA: Closed-Loop LLM Quantization Design with Agents

## Claims vs. evidence

- Claim: best recipe differs per model and precision, so per-pair search is required. Supported by concrete crossovers: ParoQuant best on Qwen3.5-9B but GPTQ on R1-Llama at W4A16; AWQ beats GPTQ at 4-bit but loses at 3-bit on the same model.
- Claim: full evaluation of one reasoning checkpoint costs tens of GPU-hours. Quantified: 23 GPU-hours on R1-Llama-8B, 60–86 on Qwen models for ~10k long answers; cutting problems/samples makes estimates too noisy.
- Claim: KL proxy scores in minutes and reflects the served model. Evidence: 350–990x cheaper than full eval; orders 82% of 44 baseline pairs as accuracy does vs 73% for layer-wise error; catches the GPTQ-vs-AWQ inversion (+5.1 points) that layer-wise error misses.
- Claim: consistent accuracy gains at fixed 64 GPU-hours/search. Reported: +0.9/+1.4/+2.2 points average over strongest public recipe at W4A16/W4A8/W3A16 across four models; 98.3% of FP8 on 320B GLM-5.3-Flash NVFP4 vs 96.9% NVIDIA, 96.3% Red Hat AI.
- Caveat inside the evidence: on Qwen3.6-35B-A3B alone (Table 4), QDA is 79.0 vs 77.7 public at W4A16 but 77.5 vs 77.4 at W4A8 and 75.7 vs 75.9 at W3A16 — the headline averages hide near-ties on that model.
- Claim: no inference overhead. Credible: checkpoints keep GPTQ/AWQ format and vLLM kernels (or standard NVFP4), decode 1.30–1.75x faster than ParoQuant's online rotation, with 4% shorter answers and 1.7 points fewer length-limit hits.
- Claim: gains come from search flow plus infrastructure, not the agent alone. Ablations support it: same agent with ModelOpt loses 0.5–1.3 points and falls below best public at W4A8/W3A16; without library+scheduler the agent writes 3.1k vs 1.1k lines, never tries rotation, wastes 6.6% vs 3.1% GPU-hours.
- Cost evidence is unusually transparent: 6.5 hours on 16 GB300s plus $69 of agent tokens for the 320B NVFP4 search; GPUs busy 72%, KL starts in median 5 s.
- Note on scope: all KL numbers compare against the same BF16 teacher traces, so gains measure fidelity to the teacher, not absolute task improvement beyond it.

## Genuinely new vs. repackaged

- Genuinely new: the closed loop itself — agent plus minutes-scale whole-model KL on hidden traces plus long-generation checks for loops and cut-offs, with the agent demonstrably acting on the second signal (30% KL gain yet 12/191 truncations led to scale distillation on 1,200 self-written long answers).
- Genuinely new: in-engine evaluator design — hooking vLLM prompt log-probs, reducing full-vocabulary distributions to Equation (6) terms in place, caching the BF16 top-128 once so only the candidate runs.
- Genuinely new as engineering: harness that isolates the evaluator (sandbox with no GPU/network, read-only evaluator, frozen checkpoint copies, KL-only outputs, pre-scan of every readable file) while co-scheduling scores and builds on shared GPUs.
- Genuinely new: composable 21-method library that derives layer wiring from the model itself instead of hand-extended per-architecture tables (0.42 vs 16 GPU-hours for one GPTQ MoE build; GLM-5.3-Flash needed no per-method changes).
- Repackaged: every quantization primitive — GPTQ, AWQ scaling, Hadamard rotations, channel permutation, AutoRound/GSQ learned rounding, clipping searches, scale distillation, self-generated calibration data — is public prior work, recombined rather than invented.
- Repackaged with a twist: agent-written training of BF16-resident parameters (norm gains, DeltaNet gates/convolutions) and agent diagnoses (Adam epsilon fix, zero-gradient scale fix, FP8-scale step-size refusal) are clever applications of standard tuning and debugging, not new methods.

## Weaknesses and blind spots

- Narrow model set: four reasoning models (three Qwen hybrids plus one Llama distill) plus a single NVFP4 showcase; no non-reasoning models, no 70B+ dense FP baselines, no non-Qwen MoE at the main precisions.
- Proxy is better, not reliable: 82% pairwise ordering still misorders nearly 1 in 5 pairs; tie threshold sigma of 0.5–1.6% from rebuild variance is sensible but leaves small KL deltas uninterpretable.
- Long-generation check is heuristic: agent-chosen hard problems, counting wrong plus looping plus cut-off answers "weighed together" with no stated weights; only the post-thinking answer is graded, so thinking-quality drift is invisible.
- Agent edge over classical search is thin at easy precision: greedy/ASHA come within 0.1 points at W4A16; the 0.2–1.2 point agent advantage appears only at W4A8/W3A16 where variance is higher.
- Fixed-recipe test undercuts the "search is required" moral only partially: the distilled fixed recipe matches public best at W4A16 yet trails QDA by 2.2 and 5.0 points at W4A8/W3A16 on Qwen3.5-9B — but it is derived from QDA's own winners, so it is not an independent baseline.
- Contamination control rests on 20-gram matching plus allow-lists and container scans (all searches passed, one hit stops the search) — standard but brittle against paraphrased leaks, and self-generated data scored by the BF16 model risks distilling the teacher's quirks.
- Reproducibility is promised, not present: library, evaluator, and harness are "will release" at write time; without them the 64-GPU-hour, two-node GH200 setup plus vLLM version pinning is hard to replicate.
- Missing ablations: top-k choice (k=128), reference-trace domain mix, and per-domain KL weighting get no sensitivity study; the 0–0.4% top-k shortfall is measured on only nine checkpoints.

## Applicability

- Direct use is serving-efficiency work: any team shipping reasoning LLMs at W4A16/W4A8/W3A16/NVFP4 and paying per-token or per-GPU-hour can reuse the recipe-search pattern; the "no kernel change" constraint makes wins deployable without serving-stack forks.
- Transferable pattern: cheap whole-output divergence proxy on hidden traces plus rare expensive end-to-end checks plus sandboxed scheduler is a template for any costly agentic optimization loop, not just quantization.
- Limits: needs frontier-agent quality, a frozen hidden eval set, and spare GPU capacity for dozens of candidates; overkill for one-shot or sub-billion-parameter deployments.
- **Relevance to my work**
  - AI/ML engineering: adopt the proxy-plus-spot-check evaluation discipline for compression and distillation experiments; replicate the frozen-checkpoint, KL-only-output scoring to stop leakage when tuning on self-generated data.
  - Agentic systems: reuse the four-command harness shape (`build`, `score`, `schedule`, `submit`), priority queue with fast-lane scoring, and supervisor-logged sandbox as a reference design for safe multi-hour agent runs on shared GPUs.
  - Elisity data platform: no direct quantization need, but the contamination protocol (allow-list plus 20-gram removal plus full-container scan with positive controls) and the "switch lines on KL ties, reread failed logs" search hygiene transfer to agent pipelines over sensitive network data.

## What this changes

- Shifts PTQ recipe design from expert hand-craft (ModelOpt's 28 hand-written recipes) to budgeted agent search: 90+ new large models a year make per-release hand-tuning unsustainable, and QDA shows 64 GPU-hours can beat it.
- Reframes the proxy question: whole-model KL on hidden traces plus generation-behavior checks beats layer-wise error and small-benchmark shortcuts for reasoning models, where one token can reroute a whole chain of thought.
- Lowers the architecture-porting tax: deriving wiring from the model instead of per-method tables turned a three-week llm-compressor lag and 16-hour builds into same-day, sub-hour builds.
- Confirms there is no universal recipe: biggest-KL-drop step varies (rotation 5, distillation 4, self-data 2, FP8 scale search 1 across 12 searches), and each practice helps only where its error source dominates — so search, not a new fixed recipe, is the product.

## Verdict

- Strengths are real and measured: consistent gains, deployable checkpoints, honest ablations, and a contamination story stronger than most agent papers.
- Costs are real too: narrow model coverage, a proxy that still misorders pairs, heuristic long-answer grading, and unreleased infrastructure behind a multi-node GPU budget.
- For a team that serves reasoning models or runs expensive agent optimizations, the harness and evaluator ideas are worth copying now; full QDA adoption should wait for the code release and one independent replication.
- Next step if trialling: reproduce one W4A16 search on an open reasoning model with the released harness, tracking KL-vs-accuracy ordering on a held-out suite before spending NVFP4-scale budget.
- **trial**
