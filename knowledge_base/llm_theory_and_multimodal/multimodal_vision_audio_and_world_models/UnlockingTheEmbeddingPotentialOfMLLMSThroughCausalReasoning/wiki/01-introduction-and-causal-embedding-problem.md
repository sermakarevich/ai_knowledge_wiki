> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Introduction and the Causal Embedding Problem
**In one sentence:** Causal-R1 proposes measuring each reasoning step's causal effect on the final embedding's alignment with the correct target, then pruning low-utility steps and redistributing GRPO updates to influential tokens, which on MMEB-V2 adds 0.9 aggregate points over uniform-credit GRPO while cutting encoding time by 16.1% relative to standard SFT.

## Key points
- Reasoning-enhanced multimodal embedding adds chain-of-thought (CoT) before encoding, but, in the paper's words, "the semantic plausibility of a reasoning step does not guarantee incremental discriminative utility, leaving critical deductions difficult to distinguish from redundant elaboration without intervention."
- The diagnosis is a shortcut problem: in prior models such as UME-R1, embedding tokens may attend predominantly to the original input and relatively little to CoT tokens, so the model can reproduce the surface form of reasoning without a genuine causal link between reasoning and representation.
- The paper defines useful reasoning causally: hold the input, reasoning prefix, and evaluation conditions fixed, intervene on intermediate steps, resample subsequent trajectories, and estimate each step's incremental contribution through the expected change in final discriminative utility.
- Stage 1, step-level attention masking, measures how masking a step changes positive alignment and uses that signal to prune low-utility reasoning; constrained local rewriting and full-chain re-encoding then build concise supervision with controlled utility loss.
- Stage 2 perturbs the final embedding (Gaussian perturbations in Figure 1) and backtraces the positive-alignment signal by gradient to estimate token-level sensitivity, redistributing sequence-level advantages during GRPO while preserving the global optimization direction from retrieval rewards.
- On MMEB-V2, causal-driven GRPO improves the aggregate score by 0.9 points over uniform-credit GRPO, and causal CoT compression gives a final model that reduces encoding time by 16.1% relative to standard SFT; experiments are reported on MMEB-V2 and MRMR, with no MRMR number stated in this chunk.
- The three stated contributions are Causal-Driven CoT Compression, Causal-Credit GRPO, and joint quality–efficiency gains on MMEB-V2.

---
## Abstract: the Causal-R1 proposal

The paper is titled "Unlocking the Embedding Potential of MLLMs through Causal Reasoning" (authors: Hang Cheng, Xinmeng Zuo, Mingzhou Jiang, Zhongjiang He, Tieliang Gong, Long Zeng, Jiang Liu, and Hao Sun; dated Dec. 15, 2026 in the chunk).

The abstract states the problem in two parts. First, trajectory-level supervision reinforces reasoning steps collectively, so "reasoning selection and token-level updates [are] weakly aligned with representation utility." Second, without intervention, critical deductions cannot be separated from redundant elaboration.

Causal-R1 is presented as "a causal-intervention-guided framework that connects CoT refinement with fine-grained credit assignment":

1. **Step-level attention masking** measures changes in positive alignment to guide pruning of low-utility reasoning. Constrained local rewriting and full-chain re-encoding construct concise supervision with controlled utility loss.
2. **Embedding perturbation plus backtracing** perturbs the final embedding and backtraces the positive-alignment signal to estimate token-level sensitivity. These dependence-based attribution scores redistribute sequence-level advantages, preserving the optimization direction provided by retrieval rewards while adjusting update strength according to token importance.

## Figure 1: Causal-guided reasoning optimization

Figure 1 is the paper's overview diagram. Its caption reads, in part: "(a) Step-level attention masking probes reasoning–representation dependence and guides the removal of redundant steps under a target-alignment constraint. (b) Gaussian perturbations of the final embedding and gradient backtracing estimate token-level sensitivity to redistribute sequence-level advantages during GRPO. (c, d) An illustrative comparison shows how our method removes redundant restatements and assigns token-specific update strengths, directing reasoning and optimization toward representation utility. Dis_emb and Gen_emb denote direct and reasoning-conditioned embeddings, respectively. Similarity values are illustrative."

![Figure 1, part 1: causal-guided reasoning optimization](images/source-p1-1.png)

![Figure 1, part 2: causal-guided reasoning optimization](images/source-p1-2.png)

![Figure 1, part 3: causal-guided reasoning optimization](images/source-p1-3.png)

Two cautions from the caption itself: the similarity values in the illustrative comparison are illustrative, not measured results; and `Dis_emb` means the direct embedding while `Gen_emb` means the reasoning-conditioned embedding.

## 1 Introduction

### From dual encoders to MLLM embeddings

Unified representation learning maps heterogeneous inputs such as text and images into a shared semantic space for cross-modal retrieval and knowledge access. Early approaches — CLIP's dual-encoder architecture and vision–language pretraining frameworks such as BLIP — learned cross-modal representations mainly through image–text alignment, but remain limited in compositional semantic modeling and task adaptation for instruction-conditioned composite inputs, visual documents with spatial layouts, and videos with temporal structure.

MLLM-based embedding methods (VLM2Vec, GME, and subsequent extensions) then use a shared multimodal backbone's instruction-following and cross-modal modeling to encode text, images, videos, and documents into one dense representation space. Most such methods still treat the backbone as a static feature extractor. Generative embedding methods exemplified by UME-R1 instead insert CoT into encoding — semantic decomposition and explicit reasoning before extracting the final embedding — shifting from static feature encoding to reasoning-driven representation construction.

### The shortcut problem: plausible CoT without causal contribution

The introduction identifies an optimization conflict: jointly optimizing contrastive learning and autoregressive generation can weaken the discriminative capacity of generative embeddings. In UME-R1, embedding tokens may attend mainly to the original input and little to CoT tokens, suggesting shortcut behavior. The paper stresses:

> "Linguistic coherence and logical plausibility do not imply a causal contribution to representation discriminability"

Forcing reasoning on simple inputs can also introduce semantic interference, turning extra computation into overthinking and discriminative degradation. Because supervision is dominated by terminal contrastive objectives and ranking rewards, it evaluates whole-trajectory utility and cannot distinguish useful contributions, semantic redundancy, and harmful interference. Since the original input, pretrained priors, and intermediate reasoning jointly determine the final embedding, successful retrieval proves neither that CoT was necessary nor that every step was useful; redundant deductions and unsupported semantic completion may be reinforced alongside effective reasoning.

### A causal definition of reasoning utility

The proposed remedy is to ground CoT optimization in "testable, fine-grained causal utility": intervene on intermediate steps with input, reasoning prefix, and evaluation conditions fixed, resample subsequent trajectories, and compare final discriminative utility before and after intervention. This is meant to distinguish useful deductions, ineffective repetition, and harmful expansion, and to produce input-grounded, nonredundant CoT that consistently provides discriminative increments.

Attribution is anchored in the final embedding's alignment with positive targets: output perturbations and gradient backtracing estimate token-level representation sensitivity and redistribute sequence-level advantages, preserving the global direction from retrieval rewards while adjusting per-token update strength.

### Reported results in the introduction

| Claim in chunk | Exact figure stated |
|---|---|
| Causal-driven GRPO vs. uniform-credit GRPO on MMEB-V2 | Aggregate score improves by 0.9 points |
| Final model encoding time vs. standard SFT | Reduced by 16.1% |
| Benchmarks Causal-R1 is evaluated on | MMEB-V2 and MRMR (no MRMR number given in this chunk) |

The introduction lists three contributions:

- **Causal-Driven CoT Compression.** Pruning and local rewriting guided by step-masking effects, constructing concise supervision.
- **Causal-Credit GRPO.** Embedding perturbations combined with gradient attribution to redistribute sequence advantages, converting trajectory-level retrieval feedback into representation-grounded token credit.
- **Joint Quality–Efficiency Gains.** On MMEB-V2, improved representation quality together with reduced encoding latency.

## 2 Related Works (start of section, as far as this chunk goes)

**Multimodal Embedding Models.** The chunk traces visual–semantic learning from label transfer and hard-negative ranking, through CLIP and ALIGN's scalable contrastive dual encoders, locked-image tuning, sigmoid objectives, and data curation, to BLIP and CoCa (alignment plus generative supervision), ImageBind and LanguageBind (wider modality coverage), and MLLM-based E5-V, VLM2Vec, and GME (instruction-conditioned encoding). It also names MM-Embed (hard-negative mining against modality bias), UniME variants (teacher distillation and multimodal-judge supervision), ColPali and jina-embeddings-v4 (multi-vector embeddings), and VLM2Vec-V2 and Qwen3-VL-Embedding (videos and visual documents).

**Reasoning-Enhanced Multimodal Embeddings.** The chunk names UME-R1 and Think Then Embed (CoT-conditioned representation learning, unified vs. decoupled), Embed-RL (evidence-traceable reasoning), ELVA (ranking rewards with negative hierarchies and similarity margins), MOON3.0 (fine-grained product retrieval), MMEmb-R1, TWN, and TRACE (adaptive allocation of computation by invoking or bypassing CoT), RIME (retrieval-friendly rewriting with cross-mode alignment), and PLUME and LaME (continuous latent reasoning).

**Covers:** Title, author block, and abstract; Figure 1 and its caption; Section 1 Introduction; and the opening of Section 2 Related Works ("Multimodal Embedding Models" and "Reasoning-Enhanced Multimodal Embeddings"), as present in chunk 01.
