> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Scaling reinforcement learning environments

**In one sentence:** Beam's frontier-scale RL rested on a curated pool of nearly one million environments, a fully asynchronous infrastructure sustaining 110K concurrent rollouts, and a pretraining and midtraining stack (23.8T tokens, 6,144 GB300 GPUs, under four weeks, 1M context) built to give RL a stable, capable starting point.

## Key points
- Reflection built a pool of nearly one million RL environments, mostly from synthetic data pipelines, plus proprietary vendor and open-source data, curated in a loop: source, filter for difficulty and quality, test through RL, then re-source.
- Compromises in task quality caused capability plateaus; systematic quality improvements kept gains going, and the run ended with no sign of saturation.
- The RL platform is fully asynchronous and sustained an average of 110K concurrent rollouts and up to 170K concurrent sandboxes, with over one billion sandbox creation requests and 90% of new sandboxes ready in under 10 seconds.
- New weights reached the inference fleet in a median of about 12 seconds; hierarchical distribution cut cross-rack traffic by 75% and made adoption 2.2× faster. 71 inference incidents were absorbed without stopping training, losing only 0.02% of serving GPU-minutes.
- Reward integrity was protected by per-token records for training/inference consistency checks and independent judges re-screening passing solutions for verifier exploits.
- Pretraining used 23.8T tokens on 6,144 NVIDIA GB300 NVL72 GPUs in under four weeks, with nine semi-automatic rewinds and goodput up to 92.3%.
- The MoE recipe gave near-uniform expert utilization (busiest expert 1.04× average load) and bounded residual stream norms across all 52 layers, stable through pretraining, RL and alignment.
- Midtraining was designed as a prior for RL and extended effective context to 1M tokens using code repositories, long-horizon tasks and long-form documents.

---

## Scaling reinforcement learning environments
Frontier-scale RL "requires a large volume of difficult, high-quality tasks." The pool is nearly one million environments, built primarily through synthetic data pipelines, supplemented by proprietary vendor data and open-source sources.

Iterative curation, in three steps:
1. Synthesize or source environments across domains: software engineering, terminal use, competitive coding, STEM, web search, tool use, general knowledge work.
2. Filter heavily for difficulty (neither consistently solvable nor impossible for the model) and quality (not underspecified, misleading, guessable, hackable, broken or noisy).
3. Test the tasks through RL, which exposes further quality or difficulty issues and informs the next round of sourcing and filtering.

"Compromises in data quality led to capability plateaus and other training issues." Systematic quality gains sustained progress, and the run ended with no sign of saturation.

## Frontier RL infrastructure
An asynchronous platform lets rollout generation, tool execution, outcome evaluation and model updates run independently while coordinating experience and model updates. Average of 110K concurrent rollouts. Seven capabilities:

| Capability | Detail |
|---|---|
| Fully asynchronous execution | Agents generate rollouts while the trainer learns and publishes new versions; each token is tagged with the model version that produced it, so the algorithm can account for policy staleness |
| Flexible compute allocation | Inference-to-training GPU ratios from 3.9:1 to 5.4:1; trainer resized across five GPU mesh configurations in the same lineage without losing state |
| Fast model updates | Median about 12 s for new weights to reach the inference fleet; weights go across racks over RoCE, then locally over NVLink; cross-rack traffic down 75%, fleet-wide adoption 2.2× faster than every replica pulling directly |
| Resilience to inference failures | 71 incidents handled without terminating training; median recovery 8 minutes; lost capacity 0.02% of serving GPU-minutes |
| Environments at scale | Up to 170K concurrent sandboxes; over one billion sandbox creation requests; over 20 clusters, two clouds, four regions; 90% ready in under 10 s |
| Efficient trainer packing | Dynamic packing kept batches 99.99% full on average; per-GPU trainer throughput within 1.5% while mean rollout length grew almost 70% |
| Observability and reward integrity | Per-token records allow numerical consistency checks between training and inference every step; independent judges re-screen passing solutions for verifier exploits; replayable records make rewards and their use inspectable |

Together these allowed longer interactions and harder environments while keeping throughput, recovering from failures and checking the integrity of learning.

## Pretraining a Foundation for Reasoning
RL builds on a robust base model. The foundation was built for rich coding knowledge, innate agentic capabilities that RL can amplify, and stable MoE optimization. A series of iteratively bigger models verified the scaling recipe; this needed designed model tiers, in-house code and web validation sets, and aggressive decontamination. The final Beam Base matches its predicted performance and matches or outperforms accessible similar-sized open-source base models.

Figure 6: the recipe "scales predictably across four orders of magnitude in compute" and reaches Pareto-optimal loss–compute on decontaminated code and web validation data among comparable open base models.

### Stable and balanced MoE optimization
- Architecture: interleaved local and global attention, fine-grained routed experts, controlled residual stream, multiple forms of load balancing.
- Expert balance: builds on auxiliary-loss-free load balancing (DeepSeek-AI et al., 2024), adds cosine decay of expert-bias updates to reduce late routing perturbations; sequence-level balancing helps on data outside the pretraining distribution. Result: almost-perfect uniform utilization.
- Figure 7: busiest expert's load, averaged across MoE layers, is just 1.04× at pretraining completion.
- Residual stream: depth-based scaling counters activation growth; with SandwichNorm, elementwise attention gating and FP32 residual accumulation it controls activation growth and outliers. Stability persists through pretraining, RL and alignment.
- Figure 8: residual stream RMS stays bounded across all 52 layers with no sustained activation growth.

### Quality-centric data curation
- 23.8T tokens from the web, public sources and proprietary licensed datasets; training on almost all publicly accessible, unrestrictively-licensed code and code documentation.
- Own quality classifiers for web, code and STEM; fine-grained quality tiers; weighting toward stronger material.
- About 95% of raw Internet tokens eliminated via parsing, deduplication and curation; conventional techniques would have missed roughly 1.8T retained high-quality tokens, including 87% of curated web-code tokens.
- Code: per-language tuned filters, removal of low-quality autogenerated and unlearnable content, classifiers for corrupted content, rebalancing of overrepresented languages and file types.
- PDF pipeline: vision-language OCR model plus quality classifiers and artifact detectors, across thousands of GPUs over petabytes of technical data.
- Code and technical content repeated multiple times, requiring care with fuzzy deduplication, packing and overtraining.

### Frontier-grade pretraining infrastructure
- Under four weeks on 6,144 NVIDIA GB300 NVL72 GPUs, with nearly the whole stack built in-house: a topology-aware Kubernetes-based scheduler, a node lifecycle system with continuous health monitoring and alerts, and a silent data corruption (SDC) detection system with semi-autonomous rewinds and restarts.
- Nine semi-automatic rewinds, attributed to non-deterministic gradient norm spikes or suspected SDCs.
- Goodput (share of wall-clock time on training steps retained in the final model) reached 92.3% late in the run.
- Figure 9: no instabilities or large irrecoverable loss spikes.

### Building a strong prior for RL in Midtraining
- Midtraining targeted knowledge, reasoning and tool-use capabilities so Beam can learn from harder tasks.
- Multi-stage curation pipelines start from real-world examples, then transform, combine and extend them into data teaching specific capabilities, including long reasoning-rich documents.
- Effective context extended to 1M tokens using structured code repositories, long-horizon tasks and long-form documents.
- Result: RL starts from a stronger point, explores more complex solutions, handles longer interactions and learns from otherwise out-of-reach tasks.

**Covers:** "Scaling reinforcement learning environments" through "Building a strong prior for RL in Midtraining" (end of chunk 2/3).
