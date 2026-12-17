# **Unlocking the Embedding Potential of MLLMs through** **Causal Reasoning**

## **Unlocking the Embedding Potential of MLLMs through** **Causal Reasoning**

**Hang Cheng** [1] _[,]_ [2] _[,][†]_, **Xinmeng Zuo** [1] _[,]_ [3] _[,][†]_, **Mingzhou Jiang** [2] _[,][†]_, **Zhongjiang He** [1], **Tieliang Gong** [3], **Long ZENG** [2], **Jiang**
**Liu** [1] _[,]_ [3] _[,][∗]_, **Hao Sun** [1] _[,][∗]_

1Xingchen AGI Lab, China Telecom Artificial Intelligence Technology (Beijing) Co., Ltd, 2Tsinghua
University, [3] Xi’an Jiaotong University

Reasoning-enhanced multimodal embedding introduces chain-of-thought (CoT) into multimodal encoding
to improve embedding quality. However, the semantic plausibility of a reasoning step does not guarantee
incremental discriminative utility, leaving critical deductions difficult to distinguish from redundant elaboration without intervention. Moreover, trajectory-level supervision reinforces these steps collectively, leaving
reasoning selection and token-level updates weakly aligned with representation utility. We propose Causal-R1,
a causal-intervention-guided framework that connects CoT refinement with fine-grained credit assignment.
First, step-level attention masking measures changes in positive alignment to guide the pruning of low-utility
reasoning. Constrained local rewriting and full-chain re-encoding construct concise supervision with controlled
utility loss. Second, we perturb the final embedding and backtrace the positive-alignment signal to estimate
token-level sensitivity. These dependence-based attribution scores redistribute sequence-level advantages,
preserving the optimization direction provided by retrieval rewards while adjusting update strength according
to token importance. Experiments on MMEB-V2 and MRMR show improved representation quality with
shorter reasoning and lower inference latency.

**Date:** Dec. 15, 2026

![](../images/source-p1-1.png)

![](../images/source-p1-2.png)

![](../images/source-p1-3.png)

|The|image|Col3|shows|Col5|
|---|---|---|---|---|
|girl|…..|feeding|feeding|an|
|orange|orange|tabby|tabby|cat|

|he|image|Col3|show|
|---|---|---|---|
|girl|…..f|eeding a|eeding a|
|range|range|tabby ca|tabby ca|

**Figure1** **Causal-guidedreasoningoptimizationformultimodalembeddings.** **(a)** Step-level attention masking probes reasoning–
representation dependence and guides the removal of redundant steps under a target-alignment constraint. **(b)** Gaussian
perturbations of the final embedding and gradient backtracing estimate token-level sensitivity to redistribute sequencelevel advantages during GRPO. **(c, d)** An illustrative comparison shows how our method removes redundant restatements
and assigns token-specific update strengths, directing reasoning and optimization toward representation utility. Dis_emb
and Gen_emb denote direct and reasoning-conditioned embeddings, respectively. Similarity values are illustrative.

∗ **Corresponding** **Authors**

  - **Equal** **Contribution**

**1**

**Unlocking the Embedding Potential of MLLMs through Causal Reasoning**

##### **1 Introduction**

Unified representation learning aims to map heterogeneous inputs, including text and images, into a shared
semantic space, providing a general interface for cross-modal retrieval and knowledge access (Radford et al.,
2021; Girdhar et al., 2023; Lin et al., 2025). Early approaches, exemplified by CLIP’s dual-encoder architecture
and vision–language pretraining frameworks such as BLIP, primarily learn cross-modal representations through
image–text alignment (Radford et al., 2021; Li et al., 2022). However, conventional encoding paradigms remain
limited in compositional semantic modeling and task adaptation when processing instruction-conditioned
composite inputs, visual documents with spatial layouts, and videos with temporal structure (Jiang et al.,
2025; Faysse et al., 2024; Meng et al., 2025; Cui et al., 2025).

Recently, embedding methods built on multimodal large language models (MLLMs) have emerged as a
prominent direction in unified representation learning (Jiang et al., 2024; Lin et al., 2025). VLM2Vec (Jiang
et al., 2025), GME (Zhang et al., 2025), and subsequent extensions (Meng et al., 2025; Li et al., 2026) leverage
the instruction-following, compositional understanding, and cross-modal semantic modeling capabilities of a
shared backbone to encode text, images, videos, and documents into a unified dense representation space,
marking a shift from modality-specific encoding toward unified multimodal representation learning.

Most existing MLLM-based embedding methods retain a discriminative encoding paradigm, treating the
backbone as a static feature extractor and constructing representations directly from input hidden states (Jiang
et al., 2024, 2025; Zhang et al., 2025). Generative embedding methods, exemplified by UME-R1 (Lan et al.,
2026), introduce chain-of-thought (CoT) into encoding, performing semantic decomposition and explicit
reasoning before extracting the final embedding (Cui et al., 2025; Jiang et al., 2026a). This extends embedding
learning from static feature encoding to reasoning-driven representation construction (Lan et al., 2026; Hao
et al., 2026). However, recent studies (Cui et al., 2025; Wu et al., 2026b; Zhang et al., 2026a) identify potential
optimization conflicts between contrastive learning and autoregressive generation: jointly optimizing these
objectives can weaken the discriminative capacity of generative embeddings.

In prior models such as UME-R1 (Lan et al., 2026), embedding tokens may attend predominantly to the
original input and relatively little to CoT tokens, suggesting potential shortcut behavior: the model may
reproduce the surface form of reasoning without establishing a genuine causal relationship between reasoning
and the learned representation (Lanham et al., 2023). Linguistic coherence and logical plausibility do not
imply a causal contribution to representation discriminability (Turpin et al., 2023; Lanham et al., 2023; Jiang
et al., 2026b). Moreover, forcing reasoning on simple inputs can introduce semantic interference, turning
additional computation into overthinking and discriminative degradation (Zhang et al., 2026a; Wu et al.,
2026b).

This further exposes a lack of fine-grained causal credit assignment. Supervision dominated by terminal
contrastive objectives and ranking rewards evaluates trajectory-level utility, making it difficult to distinguish
useful contributions, semantic redundancy, and harmful interference. Since the original input, pretrained
priors, and intermediate reasoning jointly determine the final embedding, successful retrieval establishes
neither the necessity of CoT nor the utility of every step. Redundant deductions and unsupported semantic
completion may be reinforced alongside effective reasoning, converting reasoning budget into semantic drift
rather than discriminative gain and degrading representations under overthinking.

We therefore advocate grounding CoT optimization in testable, fine-grained causal utility. Holding the

input, reasoning prefix, and evaluation conditions fixed, we intervene on intermediate steps and resample
subsequent trajectories, estimating each step’s incremental contribution relative to alternative content through
the expected change in final discriminative utility. This perspective operationalizes reasoning effectiveness
through utility comparisons before and after intervention, enabling process supervision to identify reasoning
decisions that affect representation quality and distinguish useful deductions, ineffective repetition, and
harmful expansion. Through this causal credit assignment, we aim to learn input-grounded, nonredundant
CoT that consistently provides discriminative increments, allowing reasoning computation to serve unified
representation optimization more effectively.

Furthermore, we anchor attribution in the final embedding’s alignment with positive targets, using output
perturbations and gradient backtracing to estimate token-level representation sensitivity and redistribute
sequence-level advantages. This mechanism preserves the global optimization direction provided by retrieval

**2**

**Unlocking the Embedding Potential of MLLMs through Causal Reasoning**

rewards while adjusting update strength according to each token’s local influence on the representation,
directly connecting representation evaluation with process optimization.

We evaluate Causal-R1 on MMEB-V2 and MRMR. On MMEB-V2, causal-driven GRPO improves the

aggregate score by 0 _._ 9 points over uniform-credit GRPO. Causal CoT compression provides concise supervision
for efficient inference, with the final model reducing encoding time by 16 _._ 1% relative to standard SFT. Our
contributions are as follows:

  - **Causal-Driven CoT Compression.** We introduce pruning and local rewriting guided by step-masking
effects, constructing concise supervision.

  - **Causal-Credit GRPO.** We combine embedding perturbations with gradient attribution to redistribute
sequence advantages, converting trajectory-level retrieval feedback into representation-grounded token
credit.

  - **Joint Quality–Efficiency Gains.** Experiments on MMEB-V2 show improved representation quality together
with reduced encoding latency.

##### **2 Related Works**

**Multimodal** **Embedding** **Models.** Visual–semantic learning evolved from label transfer and hard-negative
ranking (Frome et al., 2013; Faghri et al., 2017) to CLIP and ALIGN’s scalable contrastive dual encoders for
transfer and zero-shot recognition (Radford et al., 2021; Jia et al., 2021), further refined through locked-image
tuning, sigmoid objectives, data curation, and training recipes (Zhai et al., 2021, 2023; Xu et al., 2023; Sun
et al., 2023). BLIP and CoCa combine alignment and generative supervision (Li et al., 2022; Yu et al.,
2022), while ImageBind and LanguageBind extend modality coverage (Girdhar et al., 2023; Zhu et al., 2023).
MLLM-based E5-V, VLM2Vec, and GME support instruction-conditioned encoding (Jiang et al., 2024, 2025;
Zhang et al., 2025); MM-Embed mitigates modality bias through hard-negative mining (Lin et al., 2025);
and UniME variants add teacher distillation and multimodal-judge supervision (Gu et al., 2025a,b). ColPali
and jina-embeddings-v4 explore multi-vector embeddings (Faysse et al., 2024; Günther et al., 2025), while
VLM2Vec-V2 and Qwen3-VL-Embedding support videos and visual documents (Meng et al., 2025; Li et al.,
2026). These advances strengthen multimodal alignment, laying the foundation for reasoning-enhanced
embeddings.

**Reasoning-Enhanced Multimodal Embeddings.** UME-R1 and Think Then Embed explore CoT-conditioned
representation learning by unifying reasoning and encoding within a shared model and decoupling them
across separate models, respectively (Lan et al., 2026; Cui et al., 2025). Embed-RL promotes evidencetraceable reasoning (Jiang et al., 2026a); ELVA refines ranking rewards with negative hierarchies and similarity
margins (Liu et al., 2026); and MOON3.0 strengthens fine-grained representations for product retrieval (Wu
et al., 2026a). MMEmb-R1, TWN, and TRACE adaptively allocate computation by selectively invoking or
bypassing CoT (Wang et al., 2026; Zhang et al., 2026a; Hao et al., 2026). RIME combines retrieval-friendly
rewriting with cross-mode alignment (Wu et al., 2026b), while PLUME and LaME explore continuous
latent reasoning, respectively (He et al., 2026; Wu et al., 2026c). These advances enhance reasoning over
heterogeneous multimodal inputs, enabling embeddings to capture complex semantic relationships.
