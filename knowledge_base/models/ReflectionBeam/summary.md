# Introducing Beam: Reflection’s 501B open-weight model — Reflection

**Article:** [Introducing Beam: Reflection’s 501B open-weight model — Reflection](https://reflection.ai/blog/introducing-beam) — Reflection AI blog, date not stated in the extracted text (weights promised "later this month")

## Human Readable TL;DR

Beam is a giant "team of specialists" AI model: it has 501 billion parameters in total, but for each word it writes it only wakes up about 23 billion of them, like a hospital where only the relevant doctors come to your bed. Reflection trained it like an athlete who first reads everything (23.8 trillion tokens of text and code), then practises on about a million different exercises in four weeks of very large-scale training, so it scores close to the best open models while spending three to four times less compute to think. A separate "conscience" model was trained on safety and manners and then merged into the main model. The weights are promised under a permissive Apache 2.0 license this month, but today only a small group can try it.

## TL;DR

Beam is Reflection's first open-weight model: a sparse Mixture-of-Experts with 501B total and 23B active parameters, pretrained on 23.8T tokens and then trained with reinforcement learning (RL) on over 100 million rollouts, about one million environments and about 1.3 billion sandboxes, using 10.5K NVIDIA GB300 GPUs for four weeks. It is competitive with GLM 5.2 and approaches Qwen 3.8-Max on coding and agentic benchmarks, trails Kimi K3 on raw capability, and matches GLM-5.2 on reasoning with 3–4× less inference compute. Key enablers are curated environments, a fully asynchronous RL platform, stable MoE pretraining, a controllable length penalty and a safety teacher merged via multi-teacher on-policy distillation (MOPD). Weights, a technical report and a model card are promised this month (Apache 2.0), and Beam is described as the first model in a series.

---

## Problem & Motivation

The post positions Beam as an attempt to move the Western open-weight frontier forward. The authors argue that frontier open models such as Kimi K3 remain ahead on raw capability, and that very large models (2T+ parameters like Qwen 3.8-Max) are expensive to serve. Beam's pitch is "more intelligence per token": a model that is cheap to run for enterprise coding and agentic work, where long multi-step tasks make inference cost the bottleneck. A second motivation is that frontier-scale RL needs a large volume of difficult, high-quality tasks and infrastructure that stays stable when rollouts are long and data goes stale, which few open labs have built. Finally, an open model needs a credible safety story, so the post also covers how alignment was trained and evaluated.

## Main Original Ideas

1. **Efficiency-first sparse MoE.** The 501B-total, 23B-active design aims at reasoning scores comparable to GLM-5.2 at 3–4× less inference compute. The post estimates compute as roughly 2 × active parameters × mean generated tokens per attempt, and states that this excludes prefill, attention and serving overhead, so it is an approximation and not measured cost.

2. **A curated pool of nearly one million RL environments.** Environments come mostly from synthetic pipelines plus vendor and open-source data and are refined in a loop: source, filter for difficulty and quality (not underspecified, guessable, hackable or broken), test through RL, then re-source. The authors say that quality compromises caused plateaus, while systematic quality work kept gains going with no sign of saturation.

3. **Fully asynchronous RL at scale.** Each token is tagged with the model version that produced it, so the algorithm can account for staleness. New algorithms plus reduced train/inference numerical mismatch keep learning stable on data more than a day old, 107 weight versions behind the current policy. The platform averaged 110K concurrent rollouts, with weights reaching the inference fleet in a median of about 12 seconds.

4. **Controllable length penalty and a reasoning-effort dial.** Early in RL the model learned to solve tasks with fewer tokens, and later, as agentic skills grew, it learned to spend more tokens usefully. Users can choose lower or higher reasoning effort.

5. **Reward integrity and observability.** Per-token records allow training/inference consistency checks every step, and independent judges re-screen passing solutions for verifier exploits.

6. **Stable MoE recipe and RL-oriented midtraining.** Cosine decay of expert-bias updates on top of auxiliary-loss-free balancing, sequence-level balancing, SandwichNorm, attention gating and FP32 residual accumulation gave near-uniform expert load and bounded residual norms. Midtraining was designed as a prior for RL and extended effective context to 1M tokens.

7. **Two teachers merged by MOPD, with forecastable alignment RL.** A safety and alignment teacher, trained separately from the pretrained checkpoint, was merged with the large-scale RL teacher through multi-teacher on-policy distillation. Forecasting RL reward from the pre-RL checkpoint (r = 0.79) beat a Best-of-N ceiling (r = 0.46). Safety used deliberative alignment with adversarially built data and RL scenarios including a simulated adversary against a tool-using model.

## Key Findings

On coding and agentic benchmarks Beam scores 80.9 on SWE-Bench Verified, 65.5 on SWE-Bench Pro v1, 80.1 on Terminal Bench v2.1, 44.4 on DeepSWE v1.1 and 78.7 on MCP Atlas. These sit near GLM 5.2 and below the strongest models: Kimi K3 scores 88.3 on Terminal Bench and 68.0 on DeepSWE, and DeepSeek V4.1 Flash scores 74.2 on DeepSWE. On reasoning it gets 97.8 on AIME 2026, 36.2 on HLE without tools and 90.5 on GPQA Diamond, a little under GLM 5.2 (99.2, 40.5, 91.2). On browsing with context management it reaches 77.4 on BrowseComp and 80.1 on DeepSearchQA, well below Kimi K3 (91.2, 95.0). Several table cells are marked not reported, and one row (tau3 banking) was ambiguous in the extracted text. Efficiency is the headline: comparable reasoning to GLM-5.2 with 3–4× less inference compute, and a larger gap against 2T+ models.

Training results: scores kept improving with no plateau across 100M+ rollouts (80M for the reasoning expert, compared with 30M for Inkling and 753K for MiMo). RL also transferred to untrained skills: browsing improved without browsing tasks, and Beam learned on its own to query other LLMs and use OCR APIs. In a land/water test on a 16,200-point grid it scored 95.5%, between Opus 5 (92.5%) and Fable 5 (97.8%). In a Text2SQL demo it wrote a notebook that raised a small Gemma-4 model's held-out accuracy by 66.5%.

Infrastructure and pretraining: up to 170K concurrent sandboxes and over one billion sandbox requests, with 90% ready in under 10 seconds. Hierarchical weight distribution cut cross-rack traffic by 75% and made adoption 2.2× faster. 71 inference incidents cost only 0.02% of serving GPU-minutes. Pretraining took under four weeks on 6,144 GB300 GPUs, with nine semi-automatic rewinds, goodput up to 92.3% and no large irrecoverable loss spikes. The busiest expert carried 1.04× the average load, and residual norms stayed bounded across 52 layers. About 95% of raw Internet tokens were removed in curation, and the authors say conventional methods would have missed about 1.8T high-quality tokens. The recipe scaled predictably across four orders of magnitude of compute.

## Suggestions & Future Directions

The post says Beam is in final red-teaming and evaluation. Later this month Reflection plans to release the weights under Apache 2.0, a technical report, a model card and the full stack for running, evaluating and fine-tuning, with distribution partners and integrations with open-source libraries and harnesses. Safety evaluation results will go into the technical report, and the internal safety evals will be open-sourced as a shared, inspectable standard. Beam is called the first model in a series, and the next models are already training, aiming to bring the open frontier closer to the frontier of intelligence. Until release, access is limited to a select group, with a waitlist. All numbers here are self-reported by Reflection and not independently verified, so the promised report and weights are what will allow checking.

## Authors & Institutions

Reflection AI (company blog post, Reflection team). No individual authors are named in the extracted text. Other models' scores were taken from Artificial Analysis and DataCurve. Hardware: NVIDIA GB300 GPUs. The post cites DeepSeek-AI et al. (2024) for auxiliary-loss-free load balancing and Guan et al. (2024) for deliberative alignment.
