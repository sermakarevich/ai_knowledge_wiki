> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Introduction and Motivation
**In one sentence:** Model Carving learns a Transformer's weights and its topology in a single training run by gating every sublayer so the training loss itself removes components whose contribution is worth less than their compute, freeing a smaller, heterogeneous, faster network from inside the larger one.
## Key points
- Classic Transformers fix architecture before training (same attention and MLP sublayers at every layer, in the same order) and only optimize weights, which the chunk calls a convention rather than a principled design choice.
- The brain motivates the work: it overproduces synapses during development, then prunes those whose metabolic cost outweighs their functional utility, so the computing architecture is shaped by its own use during training.
- Uniform repetition is expressive-poor: reordering sublayers alone can improve perplexity (Press et al., 2020), whole trained LLM layers can be removed with modest degradation (Gromov et al., 2025; Men et al., 2024), and state-of-the-art models already hand-break uniformity (Gemma 3 interleaving local/global attention; Jamba interleaving attention and state-space layers).
- Model Carving collapses architecture search and weight training into one optimization: each sublayer writes to the residual stream through a learned scalar gate, and every sublayer in the graph carries a "pressure" equal to the loss its compute would buy if spent as extra training tokens.
- A sublayer is kept only if its contribution to the loss is worth its compute: when it contributes less than its pressure, its gate shrinks to zero and it is removed from the computation graph; gates and weights are optimized jointly on the same objective, same data, same run.
- At equal training compute, carved models (standard 140M–2.7B and looped 140M–1.3B) reach validation losses that full-depth models would need up to 1.7x the compute to reach, while using up to 34% fewer inference FLOPs per token and decoding up to 1.6x faster (1.61x at each model's largest batch).
- Carved models outperform size-matched models from pruning/retraining or distillation, and the advantage grows with scale and carries to few-shot and generative downstream tasks, supporting the claim that small edge models should be carved during training, not compressed afterwards.
---
## Abstract: the thesis
**Covers:** Title, authors, arXiv:2611.27962v1 [cs.LG] 20 Nov 2026, abstract paragraph.

Model Carving (Kaden Zheng, Harvard; Pratyusha Sharma, NYU; project page https://kadenzheng.com/model-carving/) "learns both a Transformer's weights and its architecture in a single run" by "applying learnable, scalar gates to each sublayer" so "the training loss" can "remove the model's own components during training — freeing a smaller heterogeneous network inside."

Reported headline results (evaluated by pre-training standard Transformers 140M to 2.7B and looped Transformers 140M to 1.3B):

- At equal training compute, carved models reach lower validation loss than dense models trained with up to 1.7x more compute.
- Carved models also beat size-matched pruning/distillation products.
- Removed sublayers no longer run, so carved models cost up to 34% fewer FLOPs per token and decode up to 1.6x faster "without cost in quality."
- The advantage "both grows with scale and carries over to downstream tasks such as few-shot evaluation and generation."

Verbatim closing claim of the abstract:

> "Our results show that architecture, like weights, should be learned and not fixed in advance, and that inside every large transformer is a smaller, faster, stronger one waiting to be carved out."

## 1. Introduction: from adaptive computation to structural plasticity
**Covers:** Section 1 (paper p. 1), up to the Figure 1 reference.

The chunk frames a "long-standing north star" of brain-like adaptivity and contrasts two kinds of plasticity: adaptive computation (input-dependent inference via routing, Mixture-of-Experts, early-exiting) versus structural plasticity, the brain's overproduction-then-pruning of synapses (cited as Huttenlocher, 1979; Chechik et al., 1998; Bullmore & Sporns, 2012), where "the architecture that performs the computation is shaped in part by its own use during training-time."

Neural networks, by contrast, keep architecture and training separate: "a classic Transformer (Vaswani et al., 2017) executes a homogeneous set of attention and MLP matrices at every layer, in the same fixed order." Where structure is learned at all, it is "usually learned outside of training through neural architecture search (NAS)" — early RL/evolutionary methods training thousands of candidates (Zoph & Le, 2017; Real et al., 2019; So et al., 2019), or weight-sharing supernets with separate architecture parameters on held-out data (Liu et al., 2019a) — still "a second optimization problem … run alongside, rather than within, the optimization of the model's weights."

Model Carving's answer, as stated in the introduction: take an overparameterized network and let gates "allow the training loss to remove its own components — freeing a smaller, heterogeneous network from inside"; "each sublayer writes to the residual stream through a learned, scalar gate, and every sublayer that stays in the graph carries a pressure," constructed "online as the loss that that sublayer's compute would buy if spent as extra training tokens"; "when a sublayer contributes less to the loss than its pressure, its gate shrinks to zero and is subsequently removed from the computation graph"; therefore, "by construction, a sublayer is kept only if its contribution to the loss is worth its compute."

The introduction's claimed evaluation scope: standard Transformers 140M–2.7B and looped Transformers 140M–1.3B, compared at equal training compute against the "full-depth" starting models and "shallower-depth" models built at the carved models' inference cost. Claimed outcomes in this chunk: loss that full-depth models would need up to 1.7x compute to reach; matched-or-better downstream performance; outscoring public models trained with several times the compute at up to 34% fewer inference FLOPs/token; up to 1.61x faster decoding at each model's largest batch; a widening gap with scale ("compute-optimal carved model reaches a lower loss than full-depth models in both families"); and a lead over pruning (Han et al., 2015) and distillation (Hinton et al., 2015) that is "robust to weight quantization."

## 2. Model Carving overview and gating setup (partial — chunk truncates mid-figure)
**Covers:** Section 2 opening ("Model Carving" four parts) and start of Section 2.1, including the truncated Figure 1 caption fragment (Overparameterized start / Carving during training / Carved end of training; layers L and 3 with MLP/ATTN blocks; "train weights and gates"; "carve out as gates close").

The chunk states the central insight as: "we can simultaneously train the weights of a model and allow it to learn its own architecture by leveraging gates. Given a specified training FLOPs budget, we incentivize the model to remove the components whose contribution to the loss is less than their compute cost by shrinking their gates to zero."

The four parts, all within one run:

1. Initialize an overparameterized, gated Transformer defining what can be removed (Section 2.1).
2. Define a training objective placing a pressure on each sublayer for its compute (Section 2.2).
3. Estimate that pressure online from the run's own learning curve (Section 2.3).
4. Apply the pressure to the gates, driving sub-threshold sublayers' gates to zero, after which the trainer removes them from the computation graph (Section 2.4).

Section 2.1's biology analogy: "synaptic pruning gradually eliminates weak synapses as the brain matures. Likewise, we start Model Carving from an overparameterized Transformer that defines what can be removed, in which every sublayer is present and additional residual connections join each pair of distinct layers." The visible text continues: "Model Carving then removes the sublayers that do not earn their compute during training, while each connection grows or shrinks through its learned coefficient." The chunk ends mid-sentence/mid-figure at that point, so gate equations, pressure formula, and all later sections are not in this chunk.
