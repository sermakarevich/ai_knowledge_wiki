> [[index|Wiki]] | [[summary|Summary]]

# Introducing Beam: Reflection’s 501B open-weight model — Reflection — Digest

## 1. [[wiki/01-model-capability|Model Capability]]

**In one sentence:** Beam is Reflection's first open-weight model (501B-parameter sparse MoE, 23B active) that pairs competitive coding and agentic scores with much lower inference compute, thanks to 23.8T tokens of pretraining and a very large, stable, asynchronous RL run.

### Key points
- Beam is a sparse Mixture-of-Experts model with 501B total and 23B active parameters, built for coding, reasoning and agentic workloads.
- It was pretrained on 23.8 trillion curated tokens from the web and proprietary licensed datasets, matching or beating similar-sized open base models.
- The RL run generated over 100 million rollouts on 10.5K NVIDIA GB300 GPUs over 4 weeks, with 256K max context, about 1.3 billion sandboxes and one million environments; scores kept improving with no plateau.
- Beam is competitive with GLM 5.2, approaches Qwen 3.8-Max on coding/agentic tasks, and trails Kimi K3 on raw capability; its edge is efficiency, with reasoning scores comparable to GLM-5.2 at 3–4× less inference compute.
- New algorithms keep fully asynchronous RL stable even with data a day old (107 weight versions behind the current policy).
- A controllable length penalty taught the model to reason with fewer tokens first, then to spend more tokens usefully; users set this with a reasoning effort parameter.
- RL transferred to untrained skills: browsing improved without browsing tasks in the mix, and Beam learned to query other LLMs and use OCR APIs.
- Weights, technical report and model card are promised later in the month; Beam is in final red-teaming and evaluation, with early-access sign-up open.

## 2. [[wiki/02-scaling-reinforcement-learning-environments|Scaling reinforcement learning environments]]

**In one sentence:** Beam's frontier-scale RL rested on a curated pool of nearly one million environments, a fully asynchronous infrastructure sustaining 110K concurrent rollouts, and a pretraining and midtraining stack (23.8T tokens, 6,144 GB300 GPUs, under four weeks, 1M context) built to give RL a stable, capable starting point.

### Key points
- Reflection built a pool of nearly one million RL environments, mostly from synthetic data pipelines, plus proprietary vendor and open-source data, curated in a loop: source, filter for difficulty and quality, test through RL, then re-source.
- Compromises in task quality caused capability plateaus; systematic quality improvements kept gains going, and the run ended with no sign of saturation.
- The RL platform is fully asynchronous and sustained an average of 110K concurrent rollouts and up to 170K concurrent sandboxes, with over one billion sandbox creation requests and 90% of new sandboxes ready in under 10 seconds.
- New weights reached the inference fleet in a median of about 12 seconds; hierarchical distribution cut cross-rack traffic by 75% and made adoption 2.2× faster. 71 inference incidents were absorbed without stopping training, losing only 0.02% of serving GPU-minutes.
- Reward integrity was protected by per-token records for training/inference consistency checks and independent judges re-screening passing solutions for verifier exploits.
- Pretraining used 23.8T tokens on 6,144 NVIDIA GB300 NVL72 GPUs in under four weeks, with nine semi-automatic rewinds and goodput up to 92.3%.
- The MoE recipe gave near-uniform expert utilization (busiest expert 1.04× average load) and bounded residual stream norms across all 52 layers, stable through pretraining, RL and alignment.
- Midtraining was designed as a prior for RL and extended effective context to 1M tokens using code repositories, long-horizon tasks and long-form documents.

## 3. [[wiki/03-safety-and-alignment|Safety and Alignment]]

**In one sentence:** Reflection trained a separate safety-and-alignment teacher, merged it with a large-scale RL teacher through multi-teacher on-policy distillation, organized Beam's principles into three tiers, and plans to release the weights under Apache 2.0 this month.

### Key points
- A second model was trained from the pretrained checkpoint with a separate SFT and RL pipeline on data targeting the principles Beam should follow.
- The two teachers (a large-scale RL teacher and a dedicated safety and alignment teacher) were merged via multi-teacher on-policy distillation (MOPD).
- Principles come in three tiers: rules not to break, qualities to satisfy consistently, and a default interaction style.
- Alignment RL environments often used non-verifiable rewards judged by a generative reward model, yet still shaped behavior predictably.
- Forecasting RL gains from the pre-RL checkpoint beat the Best-of-N ceiling alone: r = 0.79 versus r = 0.46. This let the team iterate on rubrics and reward design and squash hallucinations and excessive formatting.
- Safety training used deliberative alignment (Guan et al., 2024) to put the safety policy into the model's reasoning. The dataset was built adversarially over rounds: train a model, generate prompts that elicit harmful or over-refusing behavior, fold successful attacks back into the next SFT mixture.
- Safety RL used single-turn, multi-turn, jailbreak, and agentic scenarios with a simulated adversary pressuring a tool-using model, to cut over-refusals and harmful compliance at once.
- Safety evaluation results will appear in the model technical report, and the internal safety evals will be open-sourced. Weights will be released under Apache 2.0 this month.

## The argument in five moves

1. Reflection announces Beam, a 501B sparse MoE (23B active) open-weight model that is competitive with larger open models on coding and agentic tasks and wins on inference efficiency.
2. That result comes from an unusually large RL run (100M+ rollouts, 10.5K GB300 GPUs), made stable by new algorithms for fully asynchronous training on stale data.
3. RL also taught efficient reasoning via a length penalty and a reasoning-effort dial, and skills such as browsing generalized beyond the training mix.
4. The RL scale depends on infrastructure: nearly one million curated environments, 110K concurrent rollouts, fast weight sync, failure resilience and reward-integrity checks.
5. Underneath sits a deliberately built foundation: 23.8T tokens of curated data, balanced MoE optimization and a 1M-context midtraining prior for RL.
6. Safety is handled by a separate alignment teacher merged via MOPD, with three-tier principles, forecastable RL on non-verifiable rewards, and adversarial deliberative-alignment training.
7. Reflection closes by promising Apache 2.0 weights, a technical report and open safety evals this month, positioning Beam as the first in a series.
