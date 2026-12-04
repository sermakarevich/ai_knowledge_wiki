---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: Introducing Beam: Reflection’s 501B open-weight model — Reflection

### Q1. What is Beam's architecture and size, and where does it stand against GLM 5.2, Qwen 3.8-Max and Kimi K3?

> [!tip]- Answer
> Beam is a sparse Mixture-of-Experts model with 501B total and 23B active parameters, pretrained on 23.8T tokens. It is competitive with GLM 5.2, approaches Qwen 3.8-Max on coding and agentic tasks, and trails Kimi K3 on raw capability. Its edge is efficiency: comparable reasoning scores to GLM-5.2 at 3–4× less inference compute. See [[wiki/01-model-capability|Model Capability]].

### Q2. How large was Beam's RL run, and what problem does asynchronous training create that new algorithms had to solve?

> [!tip]- Answer
> The run used 10.5K GB300 GPUs for 4 weeks, with over 100M rollouts, 256K max context, about 1.3 billion sandboxes and one million environments, with no plateau. In async RL, long rollouts contain tokens from older checkpoints, so data goes stale. New algorithms and reduced train/inference mismatch kept training stable even with data a day old (107 weight versions behind). See [[wiki/01-model-capability|Model Capability]].

### Q3. How did Beam learn to reason efficiently, and how does a user control it?

> [!tip]- Answer
> A controllable length penalty rewarded successful solutions and discouraged unnecessary tokens. Early on, scores rose while completion lengths fell; later, lengths grew again as agentic skills improved. Users set the trade-off with a reasoning effort parameter: lower means shorter responses, higher allows longer reasoning. See [[wiki/01-model-capability|Model Capability]].

### Q4. How did Reflection curate its pool of nearly one million RL environments, and what happened when quality was compromised?

> [!tip]- Answer
> Curation was a loop: synthesize or source environments, filter heavily for difficulty and quality (not underspecified, guessable, hackable, broken or noisy), then test through RL and use what it reveals to re-source. Compromises in quality caused capability plateaus. Systematic quality improvements kept gains going until the run ended with no saturation. See [[wiki/02-scaling-reinforcement-learning-environments|Scaling RL environments]].

### Q5. Name key numbers showing the RL infrastructure was fast and resilient.

> [!tip]- Answer
> It sustained 110K concurrent rollouts and up to 170K concurrent sandboxes, with 90% of new sandboxes ready in under 10 seconds. New weights reached the inference fleet in a median of about 12 s (hierarchical distribution cut cross-rack traffic 75%). 71 inference incidents were absorbed with only 0.02% of serving GPU-minutes lost. See [[wiki/02-scaling-reinforcement-learning-environments|Scaling RL environments]].

### Q6. What made Beam's MoE pretraining stable, and what was midtraining for?

> [!tip]- Answer
> Auxiliary-loss-free load balancing with cosine-decayed expert-bias updates gave near-uniform expert use (busiest expert 1.04× average). SandwichNorm, attention gating and FP32 residual accumulation bounded residual stream norms across all 52 layers. Midtraining built a prior for RL and extended effective context to 1M tokens using code repositories, long-horizon tasks and long documents. See [[wiki/02-scaling-reinforcement-learning-environments|Scaling RL environments]].

### Q7. How was Beam's safety and alignment trained, and what are the three tiers of principles?

> [!tip]- Answer
> A separate safety-and-alignment teacher was trained from the pretrained checkpoint and merged with the large-scale RL teacher via multi-teacher on-policy distillation (MOPD). The tiers are: rules not to break (safety policies, AI identity), qualities to satisfy consistently (use context, accurate claims, acknowledge uncertainty), and a default style (direct, thorough, efficient, proactive). Safety used deliberative alignment and adversarial rounds of data generation. See [[wiki/03-safety-and-alignment|Safety and Alignment]].

### Q8. Evaluation: You run an enterprise coding-agent platform. Based on this announcement, would you adopt Beam now, and what would you check first?

> [!tip]- Answer
> Trial it, don't commit yet. The efficiency claim (3–4× less compute than GLM-5.2) is attractive, but it is an approximate FLOPs estimate excluding prefill and serving overhead, and Beam trails Kimi K3 and others on many benchmarks. Weights, technical report, model card and safety evals were still only promised for later in the month under Apache 2.0, so verify them and benchmark on your own tasks first. See [[wiki/01-model-capability|Model Capability]] and [[wiki/03-safety-and-alignment|Safety and Alignment]].
