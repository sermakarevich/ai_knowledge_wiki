# Unlocking the Embedding Potential of MLLMs through Causal Reasoning
Source: https://arxiv.org/pdf/2612.24726
Kind: pdf
Fetched: 2026-12-17T09:15:37.809797+00:00
Tool: pdfparse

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


**Causal Reasoning in MLLMs.** CoT prompting, self-consistency, and structured search support explicit reasoning (Wei et al., 2022; Kojima et al., 2022; Wang et al., 2023b; Yao et al., 2023), while verifiable outcome rewards,
step supervision, and progress measured by changes in future answer success guide optimization (DeepSeek-AI
et al., 2025; Lightman et al., 2024; Wang et al., 2023a; Setlur et al., 2024). Fluent CoTs can nevertheless
obscure prediction mechanisms, motivating perturbation-based faithfulness analysis (Turpin et al., 2023;
Lanham et al., 2023). Causal methods mitigate knowledge bias through front-door adjustment (Wu et al.,
2024), complete or prune steps through necessity and sufficiency analysis (Yu et al., 2025b), and support
correction and credit assignment through localized interventions and intervention-validated information-flow
hubs, respectively (Yang et al., 2026; Dong et al., 2026). In MLLMs, visual inspection and perception-aware
policy optimization strengthen dependence on visual evidence (Wang et al., 2025a,b; Yu et al., 2026). Our
method extends intervention-guided analysis to multimodal embeddings, connecting CoT compression and
token credit assignment to reasoning’s influence on the final representation.


**3**

**Unlocking the Embedding Potential of MLLMs through Causal Reasoning**



![](../images/source-p4-1.png)



















![](../images/source-p4-2.png)



































**Figure 2** **Overview of our training framework.** (a) Joint SFT combines contrastive supervision of discriminative and
generative embeddings with autoregressive learning on refined CoT traces. (b) Causal-credit GRPO integrates format
and retrieval rewards with token-level credit assignment. We perturb the final generative embedding with Gaussian
noise and trace the positive-alignment signal back to reasoning tokens through gradient attribution. The resulting
weights redistribute sequence-level advantages, preserving their optimization direction while adjusting update strength
according to token sensitivity.

##### **3 Method**


**3.1** **Preliminaries and Overview**


**Preliminaries.** Given an instruction-conditioned multimodal input _x_, a shared backbone produces a direct
embedding _zθ_ _[D]_ [(] _[x]_ [)] [at] [<disc_emb>] [and] [a] [generative] [embedding] _[z]_ _θ_ _[G]_ [(] _[x, C]_ [)] [at] [<gen_emb>] [after] [a] [reasoning] [trace]

_C_ = ( _s_ 1 _, . . ., sT_ ). Both embeddings are _ℓ_ 2-normalized, and retrieval candidates are ranked by dot-product
similarity. For a query _q_ with annotated positive _d_ [+], we aim to improve representation quality through
reasoning while reducing redundant computation.


**Overview.** As illustrated in Figure 2, our framework connects supervision refinement and policy optimization
through two intervention-guided components. Step-level attention interventions prioritize edits to supervised
CoTs, while verification of the complete edited chain retains shorter traces with controlled alignment loss.
The refined traces then support joint SFT of direct embeddings, generative embeddings, and autoregressive
reasoning. During reinforcement learning, embedding perturbations and gradient attribution estimate token
sensitivity to guide credit assignment, while sequence advantages determine the update direction.


**3.2** **Causal-Driven CoT Compression**


We refine supervised reasoning traces by removing low-utility steps while bounding the loss in positive

alignment, as illustrated in Figure 3. Given a query _q_, its positive _d_ [+], and a CoT _C_, we define the refinement
utility as



_θ_ _[D]_ [(] _[x]_ [)] [at] [<disc_emb>] [and] [a] [generative] [embedding] _[z]_ _θ_ _[G]_



_θ_ _[G]_ [(] _[q, C]_ [)] _[⊤][z]_ _θ_ _[D]_



_U_ ( _C_ ) = _z_ _[G]_



_θ_ _[D]_ [(] _[d]_ [+][)] _[.]_ (1)



The backbone remains frozen throughout data refinement, and the positive embedding is computed once and
reused across all interventions and editing proposals.


**4**

**Unlocking the Embedding Potential of MLLMs through Causal Reasoning**










|Col1|Col2|Col3|Col4|Col5|
|---|---|---|---|---|
||||||
||||||
||||||
||||||









Rank



**Result**



**Figure 3** Causal-driven CoT compression pipeline.


**Interventional** **proposal** **prioritization.** We first estimate each step’s incremental contribution by blocking
attention from subsequent positions to that step across all language-model layers and attention heads:


∆ [mask] _t_ = _U_ ( _C_ ) _−_ _U_ ( _C_ ; mask( _st_ )) _._ (2)


The intervention preserves the input sequence and fixes the remaining reasoning text; consequently, ∆ [mask] _t_

measures the contribution of accessing _st_ conditional on the retained context. Negative scores identify steps
whose suppression improves positive alignment, whereas near-zero scores identify potential redundancy. We
therefore prioritize candidates in ascending order of ∆ [mask] _t_ . Crucially, deleting a step also changes sequence

length, positional encoding, and subsequent contextualization. The mask score thus guides proposal selection,
while the effect of each proposed edit is established through a separate forward pass.


**Deletion** **with** **constrained** **local** **rewriting.** For each selected step, we construct a proposal by deleting its
corresponding text span from the current CoT. Direct deletion is retained whenever the remaining reasoning is
coherent. When deletion disrupts anaphoric references, discourse transitions, or explicit dependencies between
retained steps, we use the frozen backbone as a constrained local editor to repair neighboring spans. The
editor receives the query, current CoT, and designated deletion, and is instructed to restore continuity through
minimal edits while preserving retained facts and step order. Proposals that introduce new factual claims,
restore deleted content, or require substantive reconstruction are rejected.


**Verification under cumulative edits.** After each deletion or local rewrite, we re-encode the complete candidate
CoT using the original SFT preprocessing, preserving query instructions, visual inputs, answer segments,
and embedding markers. We accept an edit only if it reduces the reasoning token count, satisfies format,
coherence, and editing constraints, and limits the positive-alignment loss relative to the original CoT to
_ε_, i.e., _U_ ( _C_ ) _≥_ _U_ ( _C_ ) _−_ _ε_ . Using the original utility as a fixed reference prevents small degradations from

[˜︁]
accumulating across accepted edits. We scan steps once in the order determined by their original mask scores,
applying each proposal to the currently accepted chain. Accepted edits update the chain, while rejected edits
leave it unchanged. Thus, mask scores guide proposal selection, whereas acceptance depends on re-encoding
the complete edited chain, accounting for interactions among edits.


**3.3** **Joint Optimization of Reasoning and Embedding**


We formulate supervised fine-tuning as the joint optimization of two complementary representation views and

an autoregressive reasoning objective. The pre-reasoning view captures instruction-conditioned semantics


**5**

**Unlocking the Embedding Potential of MLLMs through Causal Reasoning**


directly from the input, whereas the post-reasoning view incorporates the intermediate computation expressed
by the CoT. Supervising both views in the retrieval space anchors representation learning to discriminative
semantics while allowing reasoning-conditioned refinement.


Consider a mini-batch of paired inputs _B_ = _{_ ( _xi, yi, ci_ ) _}_ _[B]_ _i_ =1 [,] [where] _[x][i]_ [denotes] [an] [instruction-conditioned]

multimodal query, _yi_ its positive target, and _ci_ the reference reasoning trajectory. From the shared backbone,
we extract two normalized representations at the designated embedding positions:



**z** _[D]_



(︁



_θ_ [(] _[x][i]_ [)]



)︁



_i_ [= norm]



(︁



_f_ _[G]_



_θ_ [(] _[x][i][, c][i]_ [)]



)︁



_,_ (3)



_i_ [= norm]



_f_ _[D]_



_,_ **z** _[G]_



where _D_ and _G_ denote the pre- and post-reasoning readouts, respectively. Let **v** _j_ _[b]_ [be] [the] [normalized] [candidate]

representation used by branch _b_ _∈{D, G}_ . Each branch is independently supervised against the positive
target and in-batch negatives:



_j_ =1 [exp]




_[b]_ _i_ _[,]_ **[ v]** _i_ _[b]_



)︁



_⟨_ **z** _[b]_



(




_[b]_ con [=] _[ −]_ [1]



(︁



_L_ _[b]_



_B_



_B_
∑︂


_i_ =1



exp
log



∑ _B_



_i_ _[b][⟩][/τ]_

_[b]_ _i_ _[,]_ **[ v]** _j_ _[b]_



_j_ _[b][⟩][/τ]_



_,_ _b ∈{D, G},_ (4)
)



_⟨_ **z** _[b]_



where _τ_ is the temperature. The pre-reasoning objective establishes a direct discriminative anchor, while the
post-reasoning objective shapes the geometry of reasoning-conditioned representations through target–negative
separation. Together, they preserve retrieval supervision at both stages of semantic computation.


For a reference trajectory _ci_ = ( _ci,_ 1 _, . . ., ci,Ti_ ), we apply standard teacher-forced next-token prediction:



1
_L_ CoT = _−_ ∑ _B_

_i_ =1 _[T][i]_



_B_
∑︂


_i_ =1



_Ti_
∑︂


_t_ =1



log _pθ_ ( _ci,t_ _| xi, ci,<t_ ) _._ (5)



Only reasoning tokens contribute to this cross-entropy objective. This supervision transfers the semantic
decomposition and inferential structure of the reference trajectories, while the post-reasoning contrastive
objective evaluates their resulting representations in the retrieval space.


The complete SFT objective is




_[D]_ con [+] _[ λ][G][L][G]_



_L_ SFT = _λDL_ _[D]_




_[G]_ con [+] _[ λ]_ [CoT] _[L]_ [CoT] _[,]_ (6)



where the coefficients balance representation discrimination and reasoning imitation. All three objectives
jointly update the shared model parameters. This formulation couples linguistic supervision of intermediate
reasoning with geometric supervision of its representation readout, establishing complementary pathways for
direct semantic encoding and reasoning-conditioned retrieval.


**3.4** **Reinforcement Learning with Causal-Credit**


Successful retrieval does not establish that the generated reasoning contributes to the final representation: the
model may rely primarily on the original input while producing plausible but ineffective reasoning. Broadcasting
a terminal reward uniformly across tokens further reinforces useful evidence, redundant descriptions, and
semantic interference together. We therefore introduce intervention-guided credit assignment to connect
token-level policy updates with the dependence of embedding–positive alignment on the generated reasoning.


**Intervening on the reasoning outcome.** For each input, we sample _G_ responses and obtain their normalized
final embeddings. We retain the retrieval reward combining format validity, positive–negative separation, and
improvement over the direct-embedding gap, and normalize rewards within each group to obtain the sequence
advantage _Ai_ .


To probe the pathway from reasoning tokens to the embedding outcome, we perturb the final embedding
while keeping the generated trajectory and positive representations fixed:



_z_ ˜ _i_ = norm( _zi_ + _ϵi_ ) _,_ _ϵi_ _∼N_ (0 _, σ_ [2] _I/d_ ) _,_



(7)



_i_ _[⊤][d]_ [¯][+][)] _[ −]_ _[z]_ [˜] _i_ _[⊤]_



∆ _i_ = sg( _zi_ _[⊤]_



_i_ _[⊤]_ [sg( ¯] _[d]_ [+][)] _[,]_



**6**

**Unlocking the Embedding Potential of MLLMs through Causal Reasoning**


**Table 1** Comparison of baseline methods on MMEB-V2. Given the diversity of model backbones, we aggregate results
by model size. Models with 2B–3B parameters are categorized as small, while those with 4B–7B parameters are
categorized as medium. Methods using dual models or additional data are listed separately. _†_ indicates that for the
TTE model, we adopt the student variant to ensure a fair comparison without relying on a large external teacher model.
Metrics are abbreviated as follows: CLS (classification), QA (question answering), RET (retrieval), GD (grounding),
MRET (moment retrieval), VDR (ViDoRe), VR (VisRAG), and OOD (out-of-domain).


Image Video VisDoc
Model Backbone All
CLS QA RET GD Overall CLS QA RET MRET Overall VDRv1 VDRv2 VR OOD Overall


_Methods_ _with_ _Dual_ _Models_ _or_ _Additional_ _Data_



TTE _[†]_ _s_ Qwen3-VL-2B 67.9 66.6 70.2 84.1 70.1 47.3 49.1 34.4 33.2 32.1 77.5 53.2 83.2 41.1 68.8 63.1

RzenEmbed-v1 Qwen2-VL-2B 65.3 61.7 73.8 77.9 68.5 45.6 47.5 38.3 36.7 42.6 87.0 57.6 85.4 43.3 74.4 64.4
Embed-RL Qwen3-VL-2B 62.8 67.9 68.6 90.4 69.2 57.0 55.9 45.1 49.4 52.1 79.9 52.0 84.6 65.7 74.1 66.8
Embed-RL Qwen3-VL-4B 63.7 70.5 71.3 91.4 70.1 57.6 58.4 45.1 49.5 53.0 80.2 53.4 84.9 67.1 74.7 68.1
TTE _[†]_ _s_ Qwen2-VL-7B 69.7 72.4 74.0 90.6 74.2 49.1 60.6 36.4 37.2 46.8 84.1 62.7 91.9 47.6 76.4 68.6

RzenEmbed-v1 Qwen2-VL-7B 69.8 68.7 76.8 85.7 73.6 52.8 56.2 41.9 41.8 48.9 89.5 60.8 87.9 44.4 76.8 68.9


_Small-size_ _Models_


GME Qwen2-VL-2B 54.4 29.9 66.9 55.5 51.9 34.9 42.0 25.6 32.4 33.9 **86.1** 54.0 **82.5** 43.1 **72.7** 54.1
ColPali-V1.3 PaliGemma-3B 40.3 11.5 48.1 40.3 34.9 26.7 37.8 21.6 25.5 28.2 83.6 52.0 81.1 43.1 71.0 44.4
VLM2Vec Qwen2-VL-2B 58.7 49.3 65.0 72.9 59.7 33.4 30.5 20.6 33.0 29.0 49.8 13.5 51.8 33.5 41.6 47.0
VLM2Vec-V2 Qwen2-VL-2B 62.9 56.3 69.5 77.3 64.9 39.3 34.3 28.8 38.5 34.9 75.5 44.9 79.4 39.4 65.4 58.0
UME-R1 Qwen2-VL-2B 64.8 62.8 67.6 77.2 66.6 44.3 51.2 32.9 39.7 42.2 72.4 46.2 79.2 37.2 63.9 60.1
PLUME Qwen2-VL-2B 66.5 59.2 67.6 79.7 66.3 45.0 52.3 33.5 **46.7** 44.1 72.1 49.8 78.1 57.4 67.5 61.6
RIME Qwen2-VL-2B **67.9** 64.4 **69.8** 82.1 69.1 48.0 52.1 33.6 39.2 43.7 76.4 51.4 81.7 **63.9** 71.4 64.1
PILOT Qwen2-VL-2B 65.2 63.8 69.0 78.1 67.5 47.7 **58.3** 34.8 40.8 **45.9** 80.6 51.9 **82.5** 42.1 69.9 63.3
**Causal-R1** Qwen2-VL-2B 64.5 **68.1** 68.9 **88.9** **70.0** **56.3** 52.8 **47.6** 42.5 43.7 74.1 **56.0** 78.9 48.3 72.5 **64.4**


_Medium-size_ _Models_


GME Qwen2-VL-7B 57.7 34.7 71.2 59.3 56.0 37.4 50.4 28.4 38.2 38.6 **89.4** 55.6 85.0 44.4 **75.2** 57.8
LamRA Qwen2-VL-7B 59.2 26.5 70.0 62.7 54.1 39.3 42.6 24.3 34.6 35.2 22.0 11.5 37.4 21.0 23.9 40.4
LamRA Qwen2.5-VL-7B 51.7 34.1 66.9 56.7 52.4 32.9 42.6 23.2 37.6 33.7 56.3 33.3 58.2 40.1 50.2 47.4
VLM2Vec Qwen2-VL-7B 62.7 56.9 69.4 82.2 65.5 39.1 30.0 29.0 40.6 34.0 56.9 9.4 59.1 38.1 46.4 52.3
CAFe LLaVA-OV-7B 63.6 61.7 69.1 **87.6** 67.6 35.8 58.7 34.4 39.5 42.4 70.7 49.6 79.5 38.1 63.9 60.6
UME-R1 Qwen2-VL-7B 67.1 69.2 71.9 84.9 71.3 48.6 60.7 38.2 39.3 47.5 75.7 50.5 83.7 37.6 67.1 64.5
PILOT Qwen2-VL-7B 68.7 70.2 **73.2** 87.2 72.7 50.1 **62.8** **40.2** **41.4** **49.4** 83.6 **60.8** 85.1 43.3 73.5 67.6
**Causal-R1** Qwen2-VL-7B **70.3** **71.2** 72.5 85.8 **73.0** **52.1** 61.5 37.9 41.1 48.9 80.2 55.1 **85.8** **66.4** 75.1 **68.1**


where _zi_ is the normalized embedding, _d_ [¯][+] is the mean normalized embedding of the corresponding positive
responses, and sg denotes stop-gradient. The perturbation probes the local stability of positive alignment
without requiring additional reasoning rollouts.


**Tracing** **token-level** **credit.** We trace the alignment signal backward through the reasoning-to-embedding
computation. For token input embedding _ei,t_, its attribution is



_∇ei,t_ ∆ _i,_ _ei,t_



_._ (8)



⟩︁⃓⃓



_ci,t_ =



⟨︁



Gradient _×_ input attribution measures sensitivity to local scaling of each token representation, providing a
tractable proxy for dependence between reasoning and the final embedding rather than a direct estimate of
token deletion effects. Since absolute scores do not distinguish beneficial from harmful tokens, they control
update strength, while the sequence advantage determines update direction.


We use normalized attribution weights to assign stronger updates to tokens with greater embedding sensitivity
while preserving the mean sequence advantage. Weighting applies only to valid generated tokens before the
final embedding token, excluding the direct embedding marker. Other positions and responses with constant
attribution scores retain uniform weights.


**Causal-credit policy optimization.** We redistribute the sequence advantage as _wi,tAi_ and optimize




[︄



1
_Ti_



_Ti_
∑︂(︂


_t_ =1



_ri,twi,tAi,_



_L_ RL = E _i_




_−_ min{︁



(9)



_._



clip( _ri,t,_ 1 _−_ _ϵl,_ 1 + _ϵh_ ) _wi,tAi_ }︁


**7**



+ _β_ KL _i,t_



)︂]︂

**Unlocking the Embedding Potential of MLLMs through Causal Reasoning**


**Table 2** Results on the MRMR benchmark across 11 subtasks grouped into Knowledge (Art, Medicine, Science, and
Humanities), Theorem (Mathematics, Physics, Engineering, and Business), and Contradiction (Negation, Design, and
Traffic). We report nDCG@10 for all subtasks except Negation, which uses Hit@1. All denotes the macro-average over
the 11 subtasks.


Knowledge Theorem Contradiction
Model Backbone All
Art Med. Sci. Hum. Math Phy. Eng. Bus. Neg. Des. Tra.


EVA-CLIP EVA-ViT-0.4B 10.2 13.5 26.1 12.9 6.2 10.5 9.3 11.7 8.5 4.4 5.4 10.8

OpenCLIP ViT-G/14-1B 56.0 17.9 33.2 22.0 5.7 5.0 7.0 9.7 13.0 8.1 12.4 17.3

VISTA Qwen2-VL-2B 21.3 27.8 32.6 17.0 18.8 17.1 17.3 28.6 20.0 20.2 9.4 20.9
ColPali PaliGemma-3B 36.1 29.9 42.7 29.2 5.7 14.8 12.0 24.6 **28.5** 19.4 18.2 23.7
E5-V LLaVA-Next-8B 25.1 11.7 16.6 10.8 2.1 3.4 2.5 5.2 11.5 3.7 2.1 8.6

VLM2Vec Qwen2-VL-7B 53.5 22.4 36.7 24.0 2.1 2.8 2.8 2.9 11.5 5.6 18.3 18.1

GME Qwen2-VL-7B 54.3 40.1 46.8 45.6 28.8 36.0 30.2 45.1 15.0 26.3 29.6 36.2

MM-Embed NV-Embed-8B 65.6 53.0 63.5 62.8 23.6 30.8 27.4 44.9 7.0 23.8 34.9 39.8
Ops-MM-Embed Qwen2-VL-7B **79.3** 52.5 70.0 67.8 27.7 39.5 30.1 52.3 8.0 55.9 **45.8** 48.1
Embed-RL Qwen3-VL-4B 73.5 53.1 60.5 69.8 **32.9** **45.6** 35.1 **52.6** 6.0 54.3 31.7 46.8
UME-R1 Qwen2-VL-7B 77.8 55.7 72.9 64.1 27.2 39.2 32.2 47.8 7.5 61.9 41.7 48.0
LaME Qwen2-VL-7B 73.4 58.2 **73.8** 65.6 29.5 44.4 **36.4** 52.2 8.5 **64.9** 40.9 49.8
RIME Qwen2-VL-7B 76.8 58.5 73.6 71.4 29.2 43.0 35.6 51.8 8.5 64.1 39.5 50.2

**Causal-R1** Qwen2-VL-7B 77.1 **58.7** 73.5 **71.8** 29.8 43.4 35.9 52.1 8.4 64.0 39.9 **50.4**


where _ri,t_ is the current-to-old policy probability ratio and KL _i,t_ regularizes the policy against a fixed
reference. Thus, influential tokens receive stronger reinforcement for positive-advantage trajectories and
stronger suppression for negative-advantage trajectories. We detach attribution weights during optimization
and apply the objective symmetrically to query and target responses.

##### **4 Experiments**


**4.1** **Experiment Setup**


**Datasets.** We train on MMEB-Train and evaluate on MMEB-V2 (Meng et al., 2025) and MRMR Zhang et al.
(2026b). MMEB-V2 covers 78 classification, VQA, retrieval, and grounding tasks, evaluated using Hit@1 for

image/video tasks and NDCG@5 for visual documents. MRMR assesses reasoning-intensive retrieval across
knowledge, theorem, and contradiction tasks, using NDCG@10 except for negation (Hit@1).


**Implementation Details.** We use Qwen2-VL-2B-Instruct and Qwen2-VL-7B-Instruct as backbones. Joint SFT
runs for one epoch on approximately 1 _._ 5M samples, comparable in scale to UME-R1 and VLM2Vec-V2 (Lan
et al., 2026; Meng et al., 2025), with an effective batch size of 512 via gradient accumulation and a learning
rate of 5 _×_ 10 _[−]_ [5] . Causal RL uses GRPO for one epoch on approximately 15K samples equally drawn from the
three modalities, with group size _K_ = 8, _α_ = 0 _._ 2, and _β_ = 0 _._ 04. All experiments run on 16 A800 GPUs.


**4.2** **Comparison to State-of-the-Art Methods.**


We compare against a broad set of multimodal embedding models, including classical MLLM-based models such

as GME (Zhang et al., 2025), ColPali (Faysse et al., 2024), VLM2Vec (Jiang et al., 2025), and VLM2Vec-V2
(Meng et al., 2025); recent methods like LamRA (Liu et al., 2025), CAFe (Yu et al., 2025a), and RzenEmbed
(Radford et al., 2021); and reasoning-driven models including UME-R1 (Lan et al., 2026), TTE (Cui et al.,

2025), and Embed-RL (Jiang et al., 2026a). All methods are evaluated on MMEB-V2 (Meng et al., 2025)
across Image, Video, and VisDoc modalities (Tab. 1).


In the MMEB-V2 comparison, Causal-R1 achieves the highest aggregate scores within the small- and mediumsize groups, exceeding RIME-2B and PILOT-7B by 0 _._ 3 and 0 _._ 5 points, respectively. The 2B variant performs
particularly well on image QA and grounding, video classification, and video retrieval. The 7B variant leads


**8**

**Unlocking the Embedding Potential of MLLMs through Causal Reasoning**


**Table 3** Ablation of CoT pruning and GRPO credit assignment on MMEB-V2.


Variant Image Video VisDoc All


Standard SFT 67.5 41.7 71.7 62.8
SFT with Random Pruning 65.5 37.7 71.0 60.8
SFT with Causal Pruning 67.6 41.8 71.7 62.9


SFT + Uniform-Credit GRPO 68.8 44.5 69.7 63.5
SFT + Random-Credit GRPO 67.9 43.2 68.5 62.4
SFT + Entropy-Aware GRPO 68.4 44.0 69.2 63.0


**Table 4** Query-encoding latency and MMEB-V2 performance. Accuracy denotes the aggregate benchmark score.


Method Latency (s) _↓_ Accuracy (%) _↑_


UME-R1 459 60.1
Standard SFT 347 62.8


its group on image classification, image QA, and VisRAG. These advantages are task-dependent: PILOT
retains stronger aggregate video performance, while GME remains slightly ahead on visual-document averages.


The MRMR results in Table 2 show performance close to RIME, with a modest aggregate improvement of 0 _._ 2
points. Gains are concentrated in knowledge and theorem retrieval, while contradiction tasks exhibit mixed
changes, indicating that the aggregate improvement does not extend equally to every reasoning category.


**4.3** **Ablation Studies**


**Training stages.** The comparison in Table 3 follows the training pipeline from supervised initialization to
reinforcement learning. During SFT, random CoT pruning degrades retrieval performance, whereas causalguided pruning largely preserves it, consistent with refining supervision through redundancy removal rather
than indiscriminate compression. Subsequent GRPO introduces retrieval-level feedback, with uniform credit
assignment serving as the sequence-level optimization baseline. Starting from the same SFT checkpoint
and holding rewards and training budgets fixed, we then examine how this feedback is distributed across
tokens. Shuffling causal weights weakens performance despite preserving their distribution, highlighting
token–weight correspondence as the relevant control. Entropy-aware weighting produces a smaller degradation,
but predictive uncertainty remains an indirect proxy for representation utility. Intervention-guided credit
instead grounds update strength in embedding sensitivity and achieves the strongest aggregate performance
in this setting.


**Inference efficiency.** Table 4 shows that Causal-R1 achieves a better quality–efficiency trade-off than UME-R1
and standard SFT, improving aggregate MMEB-V2 performance while reducing encoding time.


**Sensitivity to CoT pruning strength.** We vary the maximum pruning budget _K_, fixing the scoring backbone,
editing constraints, utility tolerance, and SFT training budget. Figure 4a reports changes relative to standard
SFT at _K_ = 0. The curves show modest gains from removing a few steps, followed by degradation under
larger budgets, illustrating the trade-off between reducing redundancy and retaining useful reasoning.


**Sensitivity to embedding perturbation.** We vary _σ_ in _ϵ ∼N_ (0 _, σ_ [2] _I/d_ ), fixing the SFT initialization, retrieval
rewards, credit-to-weight mapping, and rollout budget. At _σ_ = 0, we explicitly use unit token weights to
recover Uniform-Credit GRPO. Figure 4b illustrates near-baseline performance at low noise, improvements at
moderate scales, and degradation under excessive perturbation.


**Metric choice for CoT pruning.** Figure 4c compares pruning criteria using final performance after SFT and
identically configured GRPO. Positive-similarity drop performs best in this illustration, aligning step selection
with positive-target verification and retrieval supervision. Embedding-similarity drop remains competitive,


**9**

**Unlocking the Embedding Potential of MLLMs through Causal Reasoning**





70


60


50


40



Emb. drop Pos. drop KL JS



0


-0.4


-0.8



Image Video VisDoc


0 1 2 3 4 5

(a) CoT pruning budget _K_



0.8


0


-0.8







![](../images/source-p10-1.png)

30


|Col1|Col2|Col3|Col4|Col5|Col6|Col7|Col8|Col9|Col10|Col11|Col12|Col13|Col14|Col15|Col16|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|||||||||||||||||
|||||||||||||||||
|||||||||||||||||
|e|I<br>t;|m<br> <br>|ag<br>(d<br>(|e<br>)<br>b|Attri<br>) n|V<br> b<br>|id<br> uti<br>oi|e<br> on<br>s|o<br>  o<br>e|bje<br> sc|Vi<br>  cti<br>a|s<br>  ve<br>le|Do<br> <br>;|c<br>|(c|



15


0


|Image Video VisDoc ) Emb. drop Pos. drop KL JS|Col2|Emb. drop Pos. drop KL JS|Col4|Col5|Col6|Col7|Col8|
|---|---|---|---|---|---|---|---|
|0<br>0.025<br>0.05<br>0.075<br>0.1<br>(b) Embedding noise scale_σ_<br>Image<br>Video<br>VisDoc<br>(c) Pruning criterion<br>40<br>50<br>60<br>70<br>MMEB-V2 score (%<br>y and metric ablations on MMEB-V2: (a) prunin<br>jective.<br>**Masking hurts**<br>**Masking helps**|0<br>0.025<br>0.05<br>0.075<br>0.1<br>(b) Embedding noise scale_σ_<br>Image<br>Video<br>VisDoc<br>(c) Pruning criterion<br>40<br>50<br>60<br>70<br>MMEB-V2 score (%<br>y and metric ablations on MMEB-V2: (a) prunin<br>jective.<br>**Masking hurts**<br>**Masking helps**|||||||
|0<br>0.025<br>0.05<br>0.075<br>0.1<br>(b) Embedding noise scale_σ_<br>Image<br>Video<br>VisDoc<br>(c) Pruning criterion<br>40<br>50<br>60<br>70<br>MMEB-V2 score (%<br>y and metric ablations on MMEB-V2: (a) prunin<br>jective.<br>**Masking hurts**<br>**Masking helps**|0<br>0.025<br>0.05<br>0.075<br>0.1<br>(b) Embedding noise scale_σ_<br>Image<br>Video<br>VisDoc<br>(c) Pruning criterion<br>40<br>50<br>60<br>70<br>MMEB-V2 score (%<br>y and metric ablations on MMEB-V2: (a) prunin<br>jective.<br>**Masking hurts**<br>**Masking helps**|||||||
|0<br>0.025<br>0.05<br>0.075<br>0.1<br>(b) Embedding noise scale_σ_<br>Image<br>Video<br>VisDoc<br>(c) Pruning criterion<br>40<br>50<br>60<br>70<br>MMEB-V2 score (%<br>y and metric ablations on MMEB-V2: (a) prunin<br>jective.<br>**Masking hurts**<br>**Masking helps**|0<br>0.025<br>0.05<br>0.075<br>0.1<br>(b) Embedding noise scale_σ_<br>Image<br>Video<br>VisDoc<br>(c) Pruning criterion<br>40<br>50<br>60<br>70<br>MMEB-V2 score (%<br>y and metric ablations on MMEB-V2: (a) prunin<br>jective.<br>**Masking hurts**<br>**Masking helps**|||||||
|0<br>0.025<br>0.05<br>0.075<br>0.1<br>(b) Embedding noise scale_σ_<br>Image<br>Video<br>VisDoc<br>(c) Pruning criterion<br>40<br>50<br>60<br>70<br>MMEB-V2 score (%<br>y and metric ablations on MMEB-V2: (a) prunin<br>jective.<br>**Masking hurts**<br>**Masking helps**|0<br>0.025<br>0.05<br>0.075<br>0.1<br>(b) Embedding noise scale_σ_<br>Image<br>Video<br>VisDoc<br>(c) Pruning criterion<br>40<br>50<br>60<br>70<br>MMEB-V2 score (%<br>y and metric ablations on MMEB-V2: (a) prunin<br>jective.<br>**Masking hurts**<br>**Masking helps**|||||||
|0<br>0.025<br>0.05<br>0.075<br>0.1<br>(b) Embedding noise scale_σ_<br>Image<br>Video<br>VisDoc<br>(c) Pruning criterion<br>40<br>50<br>60<br>70<br>MMEB-V2 score (%<br>y and metric ablations on MMEB-V2: (a) prunin<br>jective.<br>**Masking hurts**<br>**Masking helps**|0<br>0.025<br>0.05<br>0.075<br>0.1<br>(b) Embedding noise scale_σ_<br>Image<br>Video<br>VisDoc<br>(c) Pruning criterion<br>40<br>50<br>60<br>70<br>MMEB-V2 score (%<br>y and metric ablations on MMEB-V2: (a) prunin<br>jective.<br>**Masking hurts**<br>**Masking helps**|mage<br>(<br>EB|Video<br>VisDoc<br>c) Pruning criterion<br>-V2: (a) prunin<br>**Masking helps**|Video<br>VisDoc<br>c) Pruning criterion<br>-V2: (a) prunin<br>**Masking helps**|Do<br>u|c<br>n|c<br>n|
|||||||||
|||||||||



-0.10 -0.05 0 +0.04

Utility change, _U_ mask − _U_ full



**Figure 5** Distribution of step-masking effects on target alignment, approximately reconstructed from the experimental
scatterplot.


whereas KL/JS vary more across subsets and yield lower aggregate scores. These alternatives capture geometric
or distributional changes without directly indicating whether masking improves or weakens positive alignment.


**Metric choice for causal credit assignment.** In the illustrative comparison in Figure 4d, positive-similarity
drop performs best, while embedding-similarity drop remains competitive. KL/JS show greater variation
across modalities and lower aggregate scores. This ordering is consistent with the retrieval objective: positivesimilarity drop anchors attribution to target relevance, whereas geometric displacement and distributional
shifts provide less direct measures of retrieval utility.


**Step-level reasoning utility.** Figure 5 reveals heterogeneous step-level utility. Negative masking effects identify
steps that support target alignment, whereas positive effects indicate that suppressing the step improves
alignment. Many effects cluster near zero, suggesting limited conditional influence. These observations
motivate pruning low-impact or potentially interfering steps, followed by constrained rewriting.

##### **5 Conclusion**


We presented Causal-R1 to address uneven CoT utility and coarse trajectory-level credit in multimodal

embedding learning. Step-level attention interventions guide CoT pruning and rewriting, producing concise
supervision that preserves target alignment for joint SFT. Building on this initialization, embedding perturbations and gradient attribution estimate token-level representation sensitivity and redistribute sequence
advantages during GRPO, directing policy updates toward reasoning that influences the final representation.
Experiments on MMEB-V2 and MRMR demonstrate improved retrieval quality, alongside reduced encoding
latency. By grounding reasoning quality in its contribution to the final embedding, Causal-R1 enables concise,
effective reasoning that strengthens multimodal representations with less computation.


**10**

**Unlocking the Embedding Potential of MLLMs through Causal Reasoning**

##### **References**


Xuanming Cui, Jianpeng Cheng, Hong you Chen, Satya Narayan Shukla, Abhijeet Awasthi, Xichen Pan, Chaitanya

Ahuja, Shlok Kumar Mishra, Yonghuan Yang, Jun Xiao, Qi Guo, Ser-Nam Lim, Aashu Singh, and Xiangjun Fan.
Think Then Embed: Generative Context Improves Multimodal Embedding, 2025. URL [https://arxiv.org/abs/](https://arxiv.org/abs/2510.05014)
[2510.05014.](https://arxiv.org/abs/2510.05014)


DeepSeek-AI et al. DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning, 2025. URL

[https://arxiv.org/abs/2501.12948.](https://arxiv.org/abs/2501.12948)


Zhichen Dong, Yang Li, Yuhan Sun, Weixun Wang, Yijia Luo, Zinian Peng, Taiheng Ye, Chao Yang, Wenbo Su,

Yu Cheng, Bo Zheng, and Junchi Yan. How Does Reasoning Flow? Tracing Attention-Induced Information Flow for
Targeted RL in LLMs, 2026. URL [https://arxiv.org/abs/2606.10646.](https://arxiv.org/abs/2606.10646) Accepted to ICML 2026.


Fartash Faghri, David J. Fleet, Jamie Ryan Kiros, and Sanja Fidler. VSE++: Improving Visual-Semantic Embeddings

with Hard Negatives, July 2017. URL [https://arxiv.org/abs/1707.05612.](https://arxiv.org/abs/1707.05612)


Manuel Faysse, Hugues Sibille, Tony Wu, Bilel Omrani, Gautier Viaud, Céline Hudelot, and Pierre Colombo. ColPali:

Efficient Document Retrieval with Vision Language Models, June 2024. URL [https://arxiv.org/abs/2407.01449.](https://arxiv.org/abs/2407.01449)


Andrea Frome, Greg S. Corrado, Jon Shlens, Samy Bengio, Jeff Dean, Marc’Aurelio Ranzato, and Tomas

Mikolov. DeViSE: A Deep Visual-Semantic Embedding Model. In _Advances_ _in_ _Neural_ _Informa-_
_tion_ _Processing_ _Systems_, volume 26, 2013. URL [https://papers.nips.cc/paper_files/paper/2013/hash/](https://papers.nips.cc/paper_files/paper/2013/hash/7cce53cf90577442771720a370c3c723-Abstract.html)
[7cce53cf90577442771720a370c3c723-Abstract.html.](https://papers.nips.cc/paper_files/paper/2013/hash/7cce53cf90577442771720a370c3c723-Abstract.html)


Rohit Girdhar, Alaaeldin El-Nouby, Zhuang Liu, Mannat Singh, Kalyan Vasudev Alwala, Armand Joulin, and Ishan

Misra. ImageBind: One Embedding Space To Bind Them All, May 2023. [URL https://arxiv.org/abs/2305.05665.](https://arxiv.org/abs/2305.05665)


Tiancheng Gu, Kaicheng Yang, Ziyong Feng, Xingjun Wang, Yanzhao Zhang, Dingkun Long, Yingda Chen, Weidong

Cai, and Jiankang Deng. Breaking the Modality Barrier: Universal Embedding Learning with Multimodal LLMs,
April 2025a. URL [https://arxiv.org/abs/2504.17432.](https://arxiv.org/abs/2504.17432)


Tiancheng Gu, Kaicheng Yang, Kaichen Zhang, Xiang An, Ziyong Feng, Yueyi Zhang, Weidong Cai, Jiankang Deng,

and Lidong Bing. UniME-V2: MLLM-as-a-Judge for Universal Multimodal Embedding Learning, October 2025b.
URL [https://arxiv.org/abs/2510.13515.](https://arxiv.org/abs/2510.13515)


Michael Günther, Saba Sturua, Mohammad Kalim Akram, Isabelle Mohr, Andrei Ungureanu, Bo Wang, Sedigheh

Eslami, Scott Martens, Maximilian Werk, Nan Wang, and Han Xiao. jina-embeddings-v4: Universal Embeddings for
Multimodal Multilingual Retrieval, June 2025. URL [https://arxiv.org/abs/2506.18902.](https://arxiv.org/abs/2506.18902)


Xiangzhao Hao, Shijie Wang, Tianyu Yang, Tianyue Wang, Haiyun Guo, and Jinqiao Wang. TRACE: Task-Adaptive

Reasoning and Representation Learning for Universal Multimodal Retrieval, 2026. URL [https://arxiv.org/abs/](https://arxiv.org/abs/2603.02929)
[2603.02929.](https://arxiv.org/abs/2603.02929)


Chenwei He, Xiangzhao Hao, Tianyu Yang, Yuxiang Ma, Yuheng Jia, Lingxiang Wu, Chaoyang Zhao, Haiyun

Guo, and Jinqiao Wang. PLUME: Latent Reasoning Based Universal Multimodal Embedding, April 2026. URL
[https://arxiv.org/abs/2604.02073.](https://arxiv.org/abs/2604.02073)


Chao Jia, Yinfei Yang, Ye Xia, Yi-Ting Chen, Zarana Parekh, Hieu Pham, Quoc V. Le, Yunhsuan Sung, Zhen Li,

and Tom Duerig. Scaling Up Visual and Vision-Language Representation Learning With Noisy Text Supervision,
February 2021. URL [https://arxiv.org/abs/2102.05918.](https://arxiv.org/abs/2102.05918) International Conference on Machine Learning 2021.


Haonan Jiang, Yuji Wang, Yongjie Zhu, Xin Lu, Wenyu Qin, Meng Wang, Pengfei Wan, and Yansong Tang.

Embed-RL: Reinforcement Learning for Reasoning-Driven Multimodal Embeddings, February 2026a. URL [https:](https://arxiv.org/abs/2602.13823)
[//arxiv.org/abs/2602.13823.](https://arxiv.org/abs/2602.13823)


Mingzhou Jiang, Peixi Wu, Hang Cheng, Yunhao Zhou, Biao Yang, Wei Yuan, Yun Li, Fan Yang, Wenwu Ou, and

Honghui He. Reason what matters: Retrieval-grounded reasoning for universal multimodal embeddings. _arXiv_
_preprint_ _arXiv:2609.15296_, 2026b.


Ting Jiang, Minghui Song, Zihan Zhang, Haizhen Huang, Weiwei Deng, Feng Sun, Qi Zhang, Deqing Wang, and

Fuzhen Zhuang. E5-V: Universal Embeddings with Multimodal Large Language Models, July 2024. URL [https:](https://arxiv.org/abs/2407.12580)
[//arxiv.org/abs/2407.12580.](https://arxiv.org/abs/2407.12580)


Ziyan Jiang, Rui Meng, Xinyi Yang, Semih Yavuz, Yingbo Zhou, and Wenhu Chen. VLM2Vec: Training Vision-Language

Models for Massive Multimodal Embedding Tasks. In _International_ _Conference_ _on_ _Learning_ _Representations_, 2025.
URL [https://arxiv.org/abs/2410.05160.](https://arxiv.org/abs/2410.05160) First posted on arXiv in 2024.


**11**

**Unlocking the Embedding Potential of MLLMs through Causal Reasoning**


Takeshi Kojima, Shixiang Shane Gu, Machel Reid, Yutaka Matsuo, and Yusuke Iwasawa. Large Language Models are

Zero-Shot Reasoners. In _Advances_ _in_ _Neural_ _Information_ _Processing_ _Systems_, 2022. URL [https://arxiv.org/abs/](https://arxiv.org/abs/2205.11916)
[2205.11916.](https://arxiv.org/abs/2205.11916)


Zhibin Lan, Liqiang Niu, Fandong Meng, Jie Zhou, and Jinsong Su. UME-R1: Exploring Reasoning-Driven Generative

Multimodal Embeddings. In _International_ _Conference_ _on_ _Learning_ _Representations_, 2026. URL [https://arxiv.](https://arxiv.org/abs/2511.00405)
[org/abs/2511.00405.](https://arxiv.org/abs/2511.00405) First posted on arXiv in 2025.


Tamera Lanham, Anna Chen, Ansh Radhakrishnan, Benoit Steiner, Carson Denison, Danny Hernandez, Dustin Li,

Esin Durmus, Evan Hubinger, Jackson Kernion, Kamil˙e Lukoši¯ut˙e, Karina Nguyen, Newton Cheng, Nicholas Joseph,
Nicholas Schiefer, Oliver Rausch, Robin Larson, Sam McCandlish, Sandipan Kundu, Saurav Kadavath, Shannon
Yang, Thomas Henighan, Timothy Maxwell, Timothy Telleen-Lawton, Tristan Hume, Zac Hatfield-Dodds, Jared
Kaplan, Jan Brauner, Samuel R. Bowman, and Ethan Perez. Measuring Faithfulness in Chain-of-Thought Reasoning,
2023. URL [https://arxiv.org/abs/2307.13702.](https://arxiv.org/abs/2307.13702)


Junnan Li, Dongxu Li, Caiming Xiong, and Steven Hoi. BLIP: Bootstrapping Language-Image Pre-training for Unified

Vision-Language Understanding and Generation. In _Proceedings_ _of_ _the_ _39th_ _International_ _Conference_ _on_ _Machine_
_Learning_, 2022. URL [https://arxiv.org/abs/2201.12086.](https://arxiv.org/abs/2201.12086)


Mingxin Li, Yanzhao Zhang, Dingkun Long, Keqin Chen, Sibo Song, Shuai Bai, Zhibo Yang, Pengjun Xie, An Yang,

Dayiheng Liu, Jingren Zhou, and Junyang Lin. Qwen3-VL-Embedding and Qwen3-VL-Reranker: A Unified
Framework for State-of-the-Art Multimodal Retrieval and Ranking, January 2026. URL [https://arxiv.org/abs/](https://arxiv.org/abs/2601.04720)
[2601.04720.](https://arxiv.org/abs/2601.04720)


Hunter Lightman, Vineet Kosaraju, Yura Burda, Harri Edwards, Bowen Baker, Teddy Lee, Jan Leike, John Schulman,

Ilya Sutskever, and Karl Cobbe. Let’s Verify Step by Step. In _International_ _Conference_ _on_ _Learning_ _Representations_,
2024. URL [https://arxiv.org/abs/2305.20050.](https://arxiv.org/abs/2305.20050)


Sheng-Chieh Lin, Chankyu Lee, Mohammad Shoeybi, Jimmy Lin, Bryan Catanzaro, and Wei Ping. MM-Embed:

Universal Multimodal Retrieval with Multimodal LLMs. In _International_ _Conference_ _on_ _Learning_ _Representations_,
2025. URL [https://arxiv.org/abs/2411.02571.](https://arxiv.org/abs/2411.02571) First posted on arXiv in 2024.


Yikun Liu, Yajie Zhang, Jiayin Cai, Xiaolong Jiang, Yao Hu, Jiangchao Yao, Yanfeng Wang, and Weidi Xie. LamRA:

Large Multimodal Model as Your Advanced Retrieval Assistant. In _Proceedings_ _of_ _the_ _IEEE/CVF_ _Conference_ _on_
_Computer_ _Vision_ _and_ _Pattern_ _Recognition_, pages 4015–4025, June 2025. doi: 10.1109/CVPR52734.2025.00380.

URL [https://openaccess.thecvf.com/content/CVPR2025/html/Liu_LamRA_Large_Multimodal_Model_as_Your_](https://openaccess.thecvf.com/content/CVPR2025/html/Liu_LamRA_Large_Multimodal_Model_as_Your_Advanced_Retrieval_Assistant_CVPR_2025_paper.html)
[Advanced_Retrieval_Assistant_CVPR_2025_paper.html.](https://openaccess.thecvf.com/content/CVPR2025/html/Liu_LamRA_Large_Multimodal_Model_as_Your_Advanced_Retrieval_Assistant_CVPR_2025_paper.html)


Yuhan Liu, Pei Fu, Hang Li, Yukun Qi, Chao Jiang, Jingwen Fu, Zhen Liu, Bin Qin, Zhenbo Luo, Jian Luan,

and Jingmin Xin. ELVA: Exploring Ranking-Driven Universal Multimodal Retrieval, June 2026. URL [https:](https://arxiv.org/abs/2606.20280)
[//arxiv.org/abs/2606.20280.](https://arxiv.org/abs/2606.20280) Accepted by ECCV 2026.


Rui Meng, Ziyan Jiang, Ye Liu, Mingyi Su, Xinyi Yang, Yuepeng Fu, Can Qin, Zeyuan Chen, Ran Xu, Caiming

Xiong, Yingbo Zhou, Wenhu Chen, and Semih Yavuz. VLM2Vec-V2: Advancing Multimodal Embedding for Videos,
Images, and Visual Documents, July 2025. URL [https://arxiv.org/abs/2507.04590.](https://arxiv.org/abs/2507.04590)


Alec Radford, Jong Wook Kim, Chris Hallacy, Aditya Ramesh, Gabriel Goh, Sandhini Agarwal, Girish Sastry,

Amanda Askell, Pamela Mishkin, Jack Clark, Gretchen Krueger, and Ilya Sutskever. Learning Transferable
Visual Models From Natural Language Supervision. In _Proceedings_ _of_ _the_ _38th_ _International_ _Conference_ _on_
_Machine_ _Learning_, volume 139 of _Proceedings_ _of_ _Machine_ _Learning_ _Research_, pages 8748–8763. PMLR, 2021. URL

[https://arxiv.org/abs/2103.00020.](https://arxiv.org/abs/2103.00020)


Amrith Setlur, Chirag Nagpal, Adam Fisch, Xinyang Geng, Jacob Eisenstein, Rishabh Agarwal, Alekh Agarwal,

Jonathan Berant, and Aviral Kumar. Rewarding Progress: Scaling Automated Process Verifiers for LLM Reasoning,
2024. URL [https://arxiv.org/abs/2410.08146.](https://arxiv.org/abs/2410.08146)


Quan Sun, Yuxin Fang, Ledell Wu, Xinlong Wang, and Yue Cao. EVA-CLIP: Improved Training Techniques for CLIP

at Scale, March 2023. URL [https://arxiv.org/abs/2303.15389.](https://arxiv.org/abs/2303.15389)


Miles Turpin, Julian Michael, Ethan Perez, and Samuel R. Bowman. Language Models Don’t Always Say What They

Think: Unfaithful Explanations in Chain-of-Thought Prompting. In _Advances_ _in_ _Neural_ _Information_ _Processing_
_Systems_, 2023. URL [https://arxiv.org/abs/2305.04388.](https://arxiv.org/abs/2305.04388)


Haozhe Wang, Alex Su, Weiming Ren, Fangzhen Lin, and Wenhu Chen. Pixel Reasoner: Incentivizing Pixel-Space

Reasoning with Curiosity-Driven Reinforcement Learning, 2025a. URL [https://arxiv.org/abs/2505.15966.](https://arxiv.org/abs/2505.15966)


**12**

**Unlocking the Embedding Potential of MLLMs through Causal Reasoning**


Peiyi Wang, Lei Li, Zhihong Shao, R. X. Xu, Damai Dai, Yifei Li, Deli Chen, Y. Wu, and Zhifang Sui. Math-Shepherd:

Verify and Reinforce LLMs Step-by-step without Human Annotations, 2023a. URL [https://arxiv.org/abs/2312.](https://arxiv.org/abs/2312.08935)
[08935.](https://arxiv.org/abs/2312.08935)


Xuezhi Wang, Jason Wei, Dale Schuurmans, Quoc Le, Ed Chi, Sharan Narang, Aakanksha Chowdhery, and Denny

Zhou. Self-Consistency Improves Chain of Thought Reasoning in Language Models. In _International_ _Conference_ _on_
_Learning_ _Representations_, 2023b. URL [https://arxiv.org/abs/2203.11171.](https://arxiv.org/abs/2203.11171)


Yuchi Wang, Dingkang Yang, Haiyang Yu, Weikang Bian, Jiefeng Long, Xiao Liang, Chao Feng, and Hongsheng Li.

MMEmb-R1: Reasoning-Enhanced Multimodal Embedding with Pair-Aware Selection and Adaptive Control, April
2026. URL [https://arxiv.org/abs/2604.06156.](https://arxiv.org/abs/2604.06156)


Zhenhailong Wang, Xuehang Guo, Sofia Stoica, Haiyang Xu, Hongru Wang, Hyeonjeong Ha, Xiusi Chen, Yangyi Chen,

Ming Yan, Fei Huang, and Heng Ji. Perception-Aware Policy Optimization for Multimodal Reasoning, 2025b. URL
[https://arxiv.org/abs/2507.06448.](https://arxiv.org/abs/2507.06448)


Jason Wei, Xuezhi Wang, Dale Schuurmans, Maarten Bosma, Brian Ichter, Fei Xia, Ed Chi, Quoc Le, and Denny Zhou.

Chain-of-Thought Prompting Elicits Reasoning in Large Language Models. In _Advances_ _in_ _Neural_ _Information_
_Processing_ _Systems_, 2022. URL [https://arxiv.org/abs/2201.11903.](https://arxiv.org/abs/2201.11903)


Junda Wu, Tong Yu, Xiang Chen, Haoliang Wang, Ryan Rossi, Sungchul Kim, Anup Rao, and Julian McAuley. DeCoT:

Debiasing Chain-of-Thought for Knowledge-Intensive Tasks in Large Language Models via Causal Intervention. In
_Proceedings_ _of_ _the_ _62nd_ _Annual_ _Meeting_ _of_ _the_ _Association_ _for_ _Computational_ _Linguistics_ _(Volume_ _1:_ _Long_ _Papers)_,

pages 14073–14087. Association for Computational Linguistics, 2024. doi: 10.18653/v1/2024.acl-long.758. URL
[https://aclanthology.org/2024.acl-long.758/.](https://aclanthology.org/2024.acl-long.758/)


Junxian Wu, Chenghan Fu, Zhanheng Nie, Daoze Zhang, Bowen Wan, Wanxian Guan, Chuan Yu, Jian Xu, and

Bo Zheng. MOON3.0: Reasoning-aware Multimodal Representation Learning for E-commerce Product Understanding,
April 2026a. URL [https://arxiv.org/abs/2604.00513.](https://arxiv.org/abs/2604.00513) Accepted by the 34th ACM International Conference on
Multimedia.


Peixi Wu, Ke Mei, Feipeng Ma, Bosong Chai, Zhibin Lan, Chenxi Zhao, Shannan Yan, Jie Chen, Zhangchi Hu,

Yansong Peng, Bo Lin, Junjie Zhou, Dacheng Yin, Tianyi Wang, Fengyun Rao, Jing Lyu, Hebei Li, and Xiaoyan
Sun. Beyond Chain-of-Thought: Rewrite as a Universal Interface for Generative Multimodal Embeddings, April
2026b. URL [https://arxiv.org/abs/2604.22280.](https://arxiv.org/abs/2604.22280) Accepted by the ACM International Conference on Multimedia
2026; method name RIME.


Peixi Wu, Biao Yang, Feipeng Ma, Bosong Chai, Bo Lin, Wei Yuan, Fan Yang, Tingting Gao, Hebei Li, and Xiaoyan

Sun. LaME: Learning to Think in Latent Space for Multimodal Embedding via Information Bottleneck, June 2026c.
URL [https://arxiv.org/abs/2606.13061.](https://arxiv.org/abs/2606.13061)


Hu Xu, Saining Xie, Xiaoqing Ellen Tan, Po-Yao Huang, Russell Howes, Vasu Sharma, Shang-Wen Li, Gargi

Ghosh, Luke Zettlemoyer, and Christoph Feichtenhofer. Demystifying CLIP Data, September 2023. URL [https:](https://arxiv.org/abs/2309.16671)
[//arxiv.org/abs/2309.16671.](https://arxiv.org/abs/2309.16671)


Matthew Y. R. Yang, Hao Bai, Ian Wu, Gene Yang, Amrith Setlur, and Aviral Kumar. InT: Self-Proposed Interventions

Enable Credit Assignment in LLM Reasoning, 2026. URL [https://arxiv.org/abs/2601.14209.](https://arxiv.org/abs/2601.14209)


Shunyu Yao, Dian Yu, Jeffrey Zhao, Izhak Shafran, Thomas L. Griffiths, Yuan Cao, and Karthik Narasimhan. Tree of

Thoughts: Deliberate Problem Solving with Large Language Models. In _Advances_ _in_ _Neural_ _Information_ _Processing_
_Systems_, 2023. URL [https://arxiv.org/abs/2305.10601.](https://arxiv.org/abs/2305.10601)


Hao Yu, Zhuokai Zhao, Shen Yan, Lukasz Korycki, Jianyu Wang, Baosheng He, Jiayi Liu, Lizhu Zhang, Xiangjun Fan,

and Hanchao Yu. Cafe: Unifying representation and generation with contrastive-autoregressive finetuning. In _2025_
_IEEE/CVF_ _International_ _Conference_ _on_ _Computer_ _Vision_ _Workshops_ _(ICCVW)_, pages 6345–6356. IEEE, 2025a.


Jiahui Yu, Zirui Wang, Vijay Vasudevan, Legg Yeung, Mojtaba Seyedhosseini, and Yonghui Wu. CoCa: Contrastive

Captioners are Image-Text Foundation Models, May 2022. URL [https://arxiv.org/abs/2205.01917.](https://arxiv.org/abs/2205.01917)


Xiangning Yu, Zhuohan Wang, Linyi Yang, Haoxuan Li, Anjie Liu, Xiao Xue, Jun Wang, and Mengyue Yang. Causal

Sufficiency and Necessity Improves Chain-of-Thought Reasoning, 2025b. [URL https://arxiv.org/abs/2506.09853.](https://arxiv.org/abs/2506.09853)


Zhangyuan Yu, Wanran Sun, Guangjing Yang, Xiaohu Wu, and Qicheng Lao. CFPO: Counterfactual Policy Optimiza
tion for Multimodal Reasoning, 2026. URL [https://arxiv.org/abs/2606.23206.](https://arxiv.org/abs/2606.23206) Accepted to ICML 2026.


Xiaohua Zhai, Xiao Wang, Basil Mustafa, Andreas Steiner, Daniel Keysers, Alexander Kolesnikov, and Lucas Beyer. LiT:

Zero-Shot Transfer with Locked-image text Tuning, November 2021. URL [https://arxiv.org/abs/2111.07991.](https://arxiv.org/abs/2111.07991)


**13**

**Unlocking the Embedding Potential of MLLMs through Causal Reasoning**


Xiaohua Zhai, Basil Mustafa, Alexander Kolesnikov, and Lucas Beyer. Sigmoid Loss for Language Image Pre-Training,

March 2023. URL [https://arxiv.org/abs/2303.15343.](https://arxiv.org/abs/2303.15343)


Longxiang Zhang, Weilong Dai, Guanghao Zhang, Hao Jiang, and Pipei Huang. Think When Needed: Adaptive

Reasoning-Driven Multimodal Embeddings with a Dual-LoRA Architecture, May 2026a. URL [https://arxiv.org/](https://arxiv.org/abs/2605.14448)
[abs/2605.14448.](https://arxiv.org/abs/2605.14448)


Siyue Zhang, Yuan Gao, Xiao Zhou, Yilun Zhao, Tingyu Song, Arman Cohan, Anh Tuan Luu, and Chen Zhao.

Mrmr: A realistic and expert-level multidisciplinary benchmark for reasoning-intensive multimodal retrieval. In
_International_ _Conference_ _on_ _Learning_ _Representations_, volume 2026, pages 100517–100555, 2026b.


Xin Zhang, Yanzhao Zhang, Wen Xie, Mingxin Li, Ziqi Dai, Dingkun Long, Pengjun Xie, Meishan Zhang, Wenjie Li, and

Min Zhang. Bridging Modalities: Improving Universal Multimodal Retrieval by Multimodal Large Language Models.
In _Proceedings_ _of_ _the_ _IEEE/CVF_ _Conference_ _on_ _Computer_ _Vision_ _and_ _Pattern_ _Recognition_, pages 9274–9285, June
2025. URL [https://openaccess.thecvf.com/content/CVPR2025/html/Zhang_Bridging_Modalities_Improving_](https://openaccess.thecvf.com/content/CVPR2025/html/Zhang_Bridging_Modalities_Improving_Universal_Multimodal_Retrieval_by_Multimodal_Large_Language_CVPR_2025_paper.html)
[Universal_Multimodal_Retrieval_by_Multimodal_Large_Language_CVPR_2025_paper.html.](https://openaccess.thecvf.com/content/CVPR2025/html/Zhang_Bridging_Modalities_Improving_Universal_Multimodal_Retrieval_by_Multimodal_Large_Language_CVPR_2025_paper.html) Introduces the General Multimodal Embedder (GME); first posted on arXiv in 2024.


Bin Zhu, Bin Lin, Munan Ning, Yang Yan, Jiaxi Cui, HongFa Wang, Yatian Pang, Wenhao Jiang, Junwu Zhang,

Zongwei Li, Wancai Zhang, Zhifeng Li, Wei Liu, and Li Yuan. LanguageBind: Extending Video-Language Pretraining
to N-modality by Language-based Semantic Alignment, October 2023. URL [https://arxiv.org/abs/2310.01852.](https://arxiv.org/abs/2310.01852)


**14**

**Unlocking the Embedding Potential of MLLMs through Causal Reasoning**


##### **A Data**



This section details the CoT compression procedure, data-refinement prompts, and final training-data
composition. All embedding readouts are _ℓ_ 2-normalized. We define _U_ ( _C_ ) = _z_ _[G]_ [(] _[q, C]_ [)] _[⊤][z][D]_ [(] _[d]_ [+][)] [and] [use] _[L]_ [(] _[C]_ [)]



_θ_ _[G]_ [(] _[q, C]_ [)] _[⊤][z]_ _θ_ _[D]_



composition. All embedding readouts are _ℓ_ 2-normalized. We define _U_ ( _C_ ) = _zθ_ _[G]_ [(] _[q, C]_ [)] _[⊤][z]_ _θ_ _[D]_ [(] _[d]_ [+][)] [and] [use] _[L]_ [(] _[C]_ [)]

to count reasoning tokens with the backbone tokenizer.



**A.1** **Causal-Driven CoT Compression**


Algorithm 1 uses the original step-masking scores only to order proposals. Masking blocks attention from
subsequent positions to the designated step across all language-model layers and heads, while preserving
sequence length and the remaining text. This score is evaluated on the fixed supervised trace, without
resampling a continuation. Each edited chain is independently re-encoded with the original SFT preprocessing.
Both direct deletions and locally repaired proposals must strictly reduce reasoning length and satisfy the same
utility bound against the fixed original chain.


**Algorithm** **1** Causal-Driven CoT Compression

**Require:** Frozen backbone _θ_ ; query _q_ ; positive _d_ [+] ; segmented CoT _C_ = ( _s_ 1 _, . . ., sT_ ); tolerance _ε_ _≥_ 0;



accepted-deletion budget _K_ _≥_ 0
1: Cache _zθ_ _[D]_ [(] _[d]_ [+][)][;] _[u]_ [0] _[←]_ _[U]_ [(] _[C]_ [)]
2: **for** _t_ = 1 **to** _T_ **do**
3: ∆ [mask] _t_ _←_ _u_ 0 _−_ _U_ ( _C_ ; mask( _st_ ))

4: **end** **for**
5: _O_ _←_ argsort _t_ ∆ _t_ [mask] (ascending)



6: _C_ _←_ _C_ ; _k_ _←_ 0

[˜︁]
7: **for** each original step identity _t ∈O_ **do**
8: **if** _k_ _< K_ and step _t_ is still present in _C_ **then**

[˜︁]
9: _C_ _[′]_ _←_ delete( _C, t_ )

[˜︁]
10: **if** deletion disrupts references or discourse **then**



11: _C_ _[′]_ _←_ LocalRepair( _q,_ _C, C_ _[′]_ _, t_ )

[˜︁]
12: **end** **if**
13: **if** _L_ ( _C_ _[′]_ ) _< L_ ( _C_ ) and ValidEdit( _C, C_ _[′]_ _, t_ ) **then**

[˜︁] [˜︁]
14: _u_ _[′]_ _←_ _U_ ( _C_ _[′]_ ) _▷_ full-chain re-encoding
15: **if** _u_ _[′]_ _≥_ _u_ 0 _−_ _ε_ **then**



16: _C_ ˜︁ _←_ _C_ _[′]_ ; _k_ _←_ _k_ + 1
17: Update retained step spans and identities
18: **end** **if**
19: **end** **if**
20: **end** **if**
21: **end** **for**



22: **return** _C_

[˜]


LocalRepair uses the frozen backbone to repair only the spans adjacent to the deletion. ValidEdit requires
well-formed, coherent reasoning, unchanged non-reasoning inputs and markers, preserved retained facts and
order, and no new facts or restoration of deleted content. A failed repair or invalid proposal is rejected.
Retained step identities are tracked through local edits; scores are not recomputed. Rejection leaves the
accepted chain unchanged. Consequently, every accepted state satisfies _U_ ( _C_ [˜︁] ) _≥_ _u_ 0 _−_ _ε_, without accumulating
a separate tolerance for each edit. This bounds positive-alignment loss on the refinement pair; it does not
guarantee unchanged retrieval ranks or downstream benchmark scores.


**A.2** **Data Refinement Prompts**


We use the following instruction for local repair after deleting a reasoning step. TARGET denotes the remaining

reasoning chain supplied to the editor.


**15**

**Unlocking the Embedding Potential of MLLMs through Causal Reasoning**


**Table 5** Final training-data composition. Counts refer to retained training pairs; modality denotes the query–target
mapping.


Dataset Final count Modality


_Image-based_ _(MMEB-Train)_
A-OKVQA 15,304 Text-Image _→_ Text
CIRR 22,189 Text-Image _→_ Text-Image
ChartQA 25,479 Text-Image _→_ Text
DocVQA 37,049 Text-Image _→_ Text
HatefulMemes 7,352 Text-Image _→_ Text
ImageNet-1K 43,607 Text-Image _→_ Text
InfographicsVQA 21,059 Text-Image _→_ Text
MSCOCO 23,417 Text-Image _→_ Text-Image
MSCOCO-i2t 44,630 Text-Image _→_ Text
MSCOCO-t2i 43,229 Text _→_ Text-Image
N24News 40,960 Text-Image _→_ Text
NIGHTS 12,615 Text-Image _→_ Text-Image
OK-VQA 8,022 Text-Image _→_ Text
SUN397 18,879 Text-Image _→_ Text
VOC2007 6,456 Text-Image _→_ Text
Visual7W 44,382 Text-Image _→_ Text
VisDial 39,557 Text _→_ Text-Image
VisualNews-i2t 41,177 Text-Image _→_ Text
VisualNews-t2i 39,823 Text _→_ Text-Image
WebQA 12,978 Text _→_ Text-Image
_Video-based_ _(LLaVA-Hound)_
Caption Retrieval 232,044 Video _→_ Text
Video QA 207,829 Video-Text _→_ Text
Video Retrieval 244,327 Text _→_ Video
_Document-based_
ViDoRe 90,415 Text-Image _→_ Text
VisRAG 81,086 Text _→_ Image


**Image-based** **548,164** Image-centric
**Video-based** **684,200** Video-centric
**Document-based** **171,501** Document-centric
**Total** **1,403,865** Multimodal


Repair only local transitions/pronouns in TARGET after pruning. Preserve its factual claims.
Do not reconstruct deleted information.


**A.3** **Final Training-Data Composition**


Table 5 lists the final number of training pairs and the query–target modality for each data source. The table
reports retained counts only.

##### **B Training Parameters**


**B.1** **CoT Compression**


We use a frozen SFT-initialized backbone to score and verify edits. Step interventions mask attention across

all language-model layers and heads. The positive-alignment tolerance is _ε_ = 0 _._ 005, and the budget permits
at most _K_ = 8 accepted deletions per trace. Original mask scores determine a single ascending-order scan.
Local rewriting repairs only neighboring spans, preserves retained facts and order, and introduces no new
facts. Every accepted proposal must shorten the reasoning and satisfy the fixed-reference utility constraint in
Algorithm 1.


**16**

**Unlocking the Embedding Potential of MLLMs through Causal Reasoning**


**B.2** **Joint Supervised Fine-Tuning**


We use Qwen2-VL-2B-Instruct and Qwen2-VL-7B-Instruct as backbones. Joint SFT runs for one epoch on the

retained multimodal pairs in Table 5, using AdamW with a learning rate of 5 _×_ 10 _[−]_ [5], an effective batch size of
512, a cosine learning-rate schedule, and a warmup ratio of 0.03. The loss weights are _λD_ = _λG_ = _λ_ CoT = 1 _._ 0,
with contrastive temperature _τ_ = 0 _._ 02. The maximum sequence length is 12,288 tokens, and the image pixel
budget ranges from 768 to 2,359,296. We uniformly sample eight frames per video. Training uses bfloat16,
DeepSpeed ZeRO-3, and gradient checkpointing; the vision encoder is frozen.


**B.3** **Causal-Credit GRPO**


GRPO runs for one epoch on approximately 15K samples, equally drawn from image, video, and visualdocument tasks. We sample _G_ = 8 responses per input with temperature 1.0 and a maximum generation length
of 1,024 tokens. The learning rate is 10 _[−]_ [6], with a per-device batch size of eight and two gradient-accumulation
steps. The lower and upper clipping thresholds are ( _ϵl, ϵh_ ) = (0 _._ 2 _,_ 0 _._ 28), and the KL coefficient is _β_ = 0 _._ 04.
We use noise scale _σ_ = 0 _._ 05 and gradient _×_ input attribution. Credit weights are normalized to mean one over

eligible positions and detached before policy optimization. Experiments use 16 A800 GPUs.


**B.4** **Reward Definitions**


For one encoding direction, let _S_ [+] and _S_ _[−]_ be nonempty sets of fixed, normalized positive and negative target
embeddings. Define their arithmetic means as _d_ [¯][+] = _|S_ [+] _|_ _[−]_ [1][ ∑︁] [+] _[ s]_ [and] _[d]_ [¯] _[−]_ [=] _[ |][S][−][|][−]_ [1][ ∑︁] _[−]_ _[s]_ [;] [these] [mean]



_s∈S_ [+] _[ s]_ [and] _[d]_ [¯] _[−]_ [=] _[ |][S][−][|][−]_ [1][ ∑︁]



embeddings. Define their arithmetic means as _d_ [¯][+] = _|S_ [+] _|_ _[−]_ [1][ ∑︁] _s∈S_ [+] _[ s]_ [and] _[d]_ [¯] _[−]_ [=] _[ |][S][−][|][−]_ [1][ ∑︁] _s∈S_ _[−]_ _[s]_ [;] [these] [mean]

vectors are not renormalized. For a sampled response _oi_, the format reward is



_R_ fmt( _oi_ ) = **1** [ValidFormat( _oi_ )] _,_ (10)


where format validity is determined by the output parser. The positive–negative separation reward is


_R_ gap( _oi_ ) = _zθ_ _[G]_ [(] _[q, o][i]_ [)] _[⊤]_ [( ¯] _[d]_ [+] _[ −]_ _[d]_ [¯] _[−]_ [)] _[.]_ (11)



The process bonus compares this generative gap against the direct-embedding gap using the same fixed
candidate representations:



_θ_ _[D]_ [(] _[q]_ [)] _[⊤]_ [( ¯] _[d]_ [+] _[ −]_ _[d]_ [¯] _[−]_ [)]] _[.]_ (12)



_R_ proc( _oi_ ) = **1** [ _R_ gap( _oi_ ) _> zθ_ _[D]_



The total reward is the unweighted sum


_R_ ( _oi_ ) = _R_ fmt( _oi_ ) + _R_ gap( _oi_ ) + _R_ proc( _oi_ ) _._ (13)


All three coefficients are one. The strict inequality gives no process bonus when the two gaps are equal. These
three terms provide format, retrieval-separation, and direct-to-generative improvement signals, respectively.
Rewards are held fixed during the corresponding policy update and group-normalized to obtain sequence
advantages. The same definitions apply after swapping the query and target directions.


**B.5** **Optimization Procedure**


Algorithm 2 describes one update for one encoding direction. Responses are sampled from the frozen rollout
policy _π_ old. Rewards and target embeddings are held fixed during the update. A differentiable teacher-forced
replay of each sampled trajectory, with its original multimodal inputs, provides the final embedding and the
token-input embeddings needed for attribution.


Let _Vi_ contain valid generated positions before <gen_emb>, excluding <disc_emb>, and let _Ni_ = _|Vi|_ . We use
mean-one normalization on these positions; other generated positions retain unit weights. Constant attribution
scores retain uniform weights, as specified in the main paper. The numerical stabilizer _δ_ _>_ 0 prevents division
by zero in advantage normalization.



For every nonempty _Vi_, the weights satisfy _N_ _[−]_ [1]



For every nonempty _Vi_, the weights satisfy _Ni_ [1] ∑︁ _t∈Vi_ _[w][i,t]_ [= 1] [and] _[ w][i,t]_ _[≥]_ [0][.] [Thus,] [the] [mean] [token] [advantage]

is preserved and its sign is not reversed. This normalization does not imply an unchanged parameter-gradient
direction or norm. Absolute gradient _×_ input scores measure local sensitivity, rather than signed token utility



_i_



∑︁



**17**

**Unlocking the Embedding Potential of MLLMs through Causal Reasoning**


**Algorithm** **2** Causal-Credit GRPO (one direction, one update)

**Require:** Current policy _πθ_ ; frozen rollout/reference policies _π_ old _, π_ ref ; input _x_ ; fixed normalized target

embeddings _S_ [+] _, S_ _[−]_ ; group size _G_ ; noise scale _σ_ ; stabilizer _δ_ _>_ 0
1: Sample _{oi}_ _[G]_ _i_ =1 [from] _[π]_ [old][(] _[· |][ x]_ [)]
2: Compute and detach rewards _{Ri}_ _[G]_ _i_ =1 [using] [the] [retrieval] [reward] [in] [Sec.] [B.4]
3: _µR_ _←_ mean _i Ri_ ; _sR_ _←_ std _i Ri_
4: _Ai_ _←_ sg(( _Ri −_ _µR_ ) _/_ max( _sR, δ_ )) for all _i_

5: _d_ [¯][+] _←_ sg(mean( _S_ [+] ))
6: **for** _i_ = 1 **to** _G_ **do**
7: Initialize _wi,t_ _←_ 1 at every generated position
8: **if** _σ_ _>_ 0 and _Ni_ _>_ 0 **then**
9: Replay ( _x, oi_ ) with gradients enabled to obtain _zi_ and _{ei,t}_
10: Sample _ϵi_ _∼N_ (0 _, σ_ [2] _I/d_ )



11: _z_ ˜︁ _i_ _←_ norm( _zi_ + _ϵi_ )
12: ∆ _i_ _←_ sg(︁ _zi_ _[⊤][d]_ [¯][+][)︁] _−_



_i_ _[⊤][d]_ [¯][+]




_−_ _z_ ˜︁ _i_ _[⊤]_



(︁



_z_ _[⊤]_



_i_ _[⊤][d]_ [¯][+][)︁]



13: **for** _t ∈Vi_ **do**
14: _ci,t_ _←_ _⟨∇ei,t_ ∆ _i, ei,t⟩_
15: **end** **for**
16: **if** scores _{ci,t_ : _t ∈Vi}_ are finite and nonconstant **then**



17: _c_ ¯ _i_ _←_ _Ni_ _[−]_ [1]



17: _c_ ¯ _i_ _←_ _Ni_ ∑︁ _t∈Vi_ _[c][i,t]_

18: _wi,t_ _←_ _ci,t/c_ ¯ _i_ for _t ∈Vi_
19: **end** **if**
20: **end** **if**
21: Detach all _wi,t_ before policy optimization



_i_



∑︁



22: **end** **for**
23: Compute current-to-old policy ratios and reference-policy KL on valid generated positions
24: Minimize the weighted clipped GRPO loss in Eq. (9) of the main paper, with _Ai_ and _wi,t_ fixed



or a token-deletion effect; the sequence advantage supplies the update sign. Attribution weights are detached,
so policy optimization does not differentiate through the attribution computation. At _σ_ = 0, we explicitly
use unit weights to recover Uniform-Credit GRPO. The same procedure is applied in both query and target
directions, holding the opposite-side representations fixed for each direction and averaging the two policy
losses.

##### **C Experimental Results**


**C.1** **Per-Task Results on MMEB-V2**


We use Hit@1 for image and video tasks and NDCG@5 for visual-document tasks. Table 6 reports all 78 tasks

in one table, grouped into 36 image, 18 video, and 24 visual-document tasks.


**18**

**Unlocking the Embedding Potential of MLLMs through Causal Reasoning**


**Table 6** Per-dataset scores on MMEB-V2 (78 tasks). Image and video tasks use Hit@1, and visual-document tasks use
NDCG@5.


ColPali GME VLM2Vec VLM2Vec-V2 UME-R1 UME-R1 Embed-RL Causal-R1 [S] Causal-R1 [S]
Dataset v1.3 7B 7B 2B 2B 7B 4B 2B 7B
_Image_ _(36_ _tasks)_
ImageNet-1K 42.4 64.6 80.1 80.8 75.3 80.4 79.5 79.5 81.7
N24News 25.5 50.5 79.7 72.9 83.2 82.3 48.3 85.8 84.6
HatefulMemes 50.6 53.6 69.7 56.3 75.2 79.0 66.2 77.5 81.5
VOC2007 69.8 80.3 80.7 85.0 80.0 90.8 79.5 84.5 91.9
SUN397 56.1 69.5 77.4 71.0 79.4 80.3 79.2 83.1 83.3
Place365 27.5 39.1 37.4 35.9 42.6 46.8 43.1 45.6 47.3
ImageNet-A 14.9 41.2 58.1 47.4 50.4 53.9 58.1 52.5 56.1
ImageNet-R 64.6 83.9 73.9 89.3 88.7 90.1 88.2 93.4 91.5
ObjectNet 45.6 69.0 40.1 65.2 52.0 42.3 75.4 56.0 43.1
Country211 6.0 24.8 29.8 30.2 23.4 25.0 19.4 26.1 27.6
OK-VQA 9.4 33.2 56.8 51.5 62.4 71.7 67.3 65.4 74.6
A-OKVQA 6.6 21.0 47.3 43.6 51.1 58.7 59.3 54.9 59.4
DocVQA 11.3 41.4 89.7 90.1 92.2 93.8 94.3 96.5 95.3
InfographicsVQA 5.0 20.3 60.0 58.8 67.7 79.2 77.5 70.2 81.3
ChartQA 5.7 17.8 56.9 47.4 64.9 75.1 80.9 67.6 76.3
Visual7W 6.1 22.2 52.7 52.9 54.1 55.2 55.3 58.2 57.6
ScienceQA 16.3 28.0 38.5 38.2 42.7 53.7 61.6 47.2 56.3
VizWiz 27.6 39.0 39.9 43.3 46.8 51.6 56.2 48.9 52.6
GQA 8.3 76.9 55.1 64.9 67.3 69.3 68.5 70.5 69.8
TextVQA 18.8 46.8 71.6 72.2 78.6 83.5 84.3 82.2 86.6
VisDial 41.2 60.8 81.9 82.7 76.6 80.7 84.9 80.5 82.7
CIRR 8.2 54.9 51.1 57.5 53.7 55.3 61.2 56.6 56.9
VisualNews_t2i 50.1 79.7 80.5 74.5 71.7 76.8 73.7 74.1 79.5
VisualNews_i2t 47.6 83.6 81.2 78.2 74.2 82.0 73.9 78.6 82.7
MSCOCO_t2i 59.2 71.2 77.2 75.3 75.1 78.3 78.9 78.6 79.3
MSCOCO_i2t 49.9 57.7 73.9 71.4 68.9 71.4 76.3 72.2 73.8
NIGHTS 65.5 67.6 67.6 68.6 67.2 68.1 66.4 69.8 70.3
WebQA 53.8 91.4 88.3 90.6 90.0 90.9 90.5 94.2 92.1
FashionIQ 5.9 37.8 17.1 19.5 17.1 23.4 31.9 21.1 23.9
Wiki-SS-NQ 80.5 78.2 62.3 66.9 62.0 72.5 69.6 64.7 75.4
OVEN 50.0 75.1 66.5 64.3 66.9 71.4 60.7 69.1 73.2
EDIS 64.7 96.0 85.7 84.1 88.0 92.0 87.4 92.6 93.6
MSCOCO (GD) 36.7 31.4 75.7 67.1 69.5 72.7 93.6 73.3 75.3
RefCOCO 64.5 60.9 87.6 87.1 83.3 91.4 95.9 86.3 92.2
RefCOCO-Matching 3.9 78.4 84.6 85.8 84.4 91.1 88.0 88.8 92.4
Visual7W-Pointing 56.1 66.5 81.0 69.2 71.5 84.2 87.9 73.9 86.3
_Video_ _(18_ _tasks)_
K700 23.4 39.7 35.5 38.0 35.8 42.8 56.8 36.4 44.8
SmthSmthV2 25.1 30.6 32.1 42.8 44.1 50.4 59.5 46.5 51.2
HMDB51 24.8 47.9 42.2 40.9 54.4 58.3 60.1 56.3 58.6
UCF101 49.4 54.7 61.8 60.0 67.2 70.0 78.5 68.3 72.5
Breakfast 10.9 14.3 23.8 14.8 20.1 21.5 33.0 22.9 23.2
MVBench 33.7 46.6 28.5 33.7 49.9 58.2 55.9 50.1 59.3
Video-MME 30.6 39.2 27.8 30.7 41.7 47.3 50.5 42.6 49.5
NExTQA 35.2 53.6 20.3 20.9 59.9 69.6 58.2 62.0 70.2
EgoSchema 38.4 46.8 21.8 34.0 45.4 52.4 52.8 47.1 52.5
ActivityNetQA 51.3 65.6 51.4 52.3 57.8 76.0 74.4 59.1 78.7
DiDeMo 22.8 26.4 29.3 30.4 32.4 40.0 46.8 32.8 41.9
MSR-VTT 17.6 31.8 34.5 28.3 34.3 38.9 46.2 36.8 39.8
MSVD 45.4 49.7 46.7 48.1 55.4 60.8 65.8 57.3 61.8
VATEX 16.7 24.9 25.5 26.5 29.9 32.6 43.4 30.8 34.4
YouCook2 5.3 9.1 9.0 10.6 12.7 18.5 23.3 13.4 20.8
QVHighlight 19.9 59.5 57.7 49.4 57.5 54.9 73.6 59.7 55.4
Charades-STA 29.0 14.0 19.8 20.2 20.4 21.9 25.0 22.2 23.0
MomentSeeker 27.6 37.4 39.3 40.8 41.2 41.1 49.9 42.3 42.6
_VisDoc_ _(24_ _tasks)_
ViDoRe_arxivqa 81.7 86.9 60.2 80.6 73.9 73.6 88.7 83.3 80.7
ViDoRe_docvqa 56.6 57.5 34.7 44.9 37.9 41.1 47.5 45.8 50.2
ViDoRe_infovqa 84.9 91.6 70.4 83.7 76.2 80.8 86.9 83.7 89.3
ViDoRe_tabfquad 86.9 94.6 78.2 89.2 86.1 90.2 94.7 96.0 97.9
ViDoRe_tatdqa 70.9 74.1 27.6 43.8 40.6 46.7 54.8 49.7 55.9
ViDoRe_shiftproject 75.1 96.8 38.6 60.8 66.8 65.0 69.0 75.0 72.0
ViDoRe_artificial_intelligence 95.7 99.6 67.7 88.5 85.9 89.5 91.6 94.3 97.0
ViDoRe_energy 94.7 95.3 60.4 86.5 83.3 85.7 88.1 92.3 94.4
ViDoRe_government_reports 93.6 98.8 61.8 85.0 82.6 89.8 90.7 92.1 98.7
ViDoRe_healthcare_industry 95.9 99.3 69.9 92.2 90.8 94.3 90.4 98.5 99.2
ViDoRe_esg_reports_human_labeled_v2 51.3 63.4 6.8 45.6 50.2 50.4 59.8 57.7 58.7
ViDoRe_biomedical_lectures_v2_multilingual 54.7 49.5 5.1 44.3 46.2 50.7 50.1 55.9 58.6
ViDoRe_economics_reports_v2_multilingual 49.0 54.2 13.9 43.0 45.7 57.8 53.9 54.5 64.5
ViDoRe_esg_reports_v2_multilingual 52.9 55.4 11.9 46.6 42.7 43.2 49.7 51.1 52.5
VisRAG_ArxivQA 80.9 87.4 52.6 76.9 74.3 80.5 86.9 81.6 89.2
VisRAG_ChartQA 72.3 86.1 57.7 83.7 86.0 85.0 88.5 95.9 92.3
VisRAG_MP-DocVQA 82.0 89.7 60.6 88.1 75.6 83.4 79.3 84.8 91.1
VisRAG_SlideVQA 85.1 92.6 54.7 84.1 87.1 91.5 92.6 95.1 99.8
VisRAG_InfoVQA 83.5 88.6 66.0 82.3 84.4 89.2 89.6 92.6 98.4
VisRAG_PlotQA 79.3 76.5 62.7 75.9 68.0 72.7 72.4 77.0 79.5
ViDoSeek-page 38.1 32.6 16.3 29.1 21.2 21.3 84.4 30.8 28.9
ViDoSeek-doc 87.5 90.3 69.4 79.0 75.9 75.3 82.4 83.5 83.8
MMLongBench-page 27.1 36.9 0.4 15.8 11.9 12.3 51.0 20.4 21.3
MMLongBench-doc 80.4 85.2 28.8 63.0 39.7 41.3 50.7 48.4 48.5


**19**

**Unlocking the Embedding Potential of MLLMs through Causal Reasoning**


**C.2** **Qualitative Analysis**



The supplied cases on pages 21 and 22 illustrate
compression under a frozen SFT scoring backbone (0824-RIME-2B-SFT). They report original and
pruned reasoning in full, together with reasoningtoken counts and positive-target cosine similarities.
The displayed difference is _U_ ( _C_ ) _−_ _U_ ( _C_ ) after actual

[˜︁]
pruning, rather than a step-masking score. Negative
values therefore indicate improved positive alignment.
These cases concern offline data refinement, not the
final GRPO checkpoint.


_Case_ _1:_ _MSCOCO_ _motorcycle_ _grounding._ For sample P_MSCOCO_98_85bad120, removing steps 0 and
2 reduces the reasoning from 79 to 41 tokens, a reduction of 38 tokens (48 _._ 1%). Positive-target cosine
similarity increases from 0.82550 to 0.83163, giving
_U_ ( _C_ ) _−_ _U_ ( _C_ ) = _−_ 0 _._ 00613. The retained steps de
[˜︁]
scribe protective gear and the sky, while the deleted
steps explicitly mention the motorcycle and stunt.
Thus, the result should not be read as evidence that
the edited text is a better standalone explanation of
the target object. Rather, the reasoning-conditioned
embedding still has access to the original query image
and instruction; the additional textual descriptions
are not required to preserve positive alignment for
this particular pair. This example illustrates why
semantic relevance alone does not determine the conditional utility of a reasoning step.


_Case_ _2:_ _NIGHTS_ _interior-image_ _retrieval._ For sample P_NIGHTS_18_dcc7fd1e, removing steps 0 and 3
reduces reasoning from 87 to 47 tokens, a reduction
of 40 tokens (46 _._ 0%). Positive-target cosine similarity
increases from 0.80025 to 0.80405, corresponding to
_U_ ( _C_ ) _−_ _U_ ( _C_ ) = _−_ 0 _._ 00380. The pruned chain retains

[˜︁]
floor reflections, chandelier appearance, wall colors,
and trim, while removing the broad room description
and the conjecture about possible event use. A broad
aesthetic summary also remains, showing that the
retained text is not determined by a fixed rule that
removes every generic statement. The observed gain
is specific to the encoded pair and edited context.



_Scope_ _and_ _visual_ _provenance._ Both displayed edits
are direct deletions: the retained steps are reproduced
verbatim, so these examples do not independently
validate local rewriting. Both shorten the reasoning
and improve the recorded utility, satisfying the length
and positive-alignment conditions. Neither case reports candidate rankings, negative-target similarities,
or individual masking scores; consequently, the examples do not establish improved retrieval rank or
validate the step-ordering mechanism on their own.
As disclosed in the supplied PDFs, the visual panels are AI-assisted watermark-cleaned illustrations,
whereas the reported metrics were computed on the
original inputs. We preserve that distinction when
reproducing the case pages.


_Token-level_ _credit_ _allocation._ Page 23 reproduces
three supplied qualitative examples. In the memorandum case, the explicit date strings, including
10/10/2010 and October, receive stronger displayed
highlights than much of the surrounding description.
In the imports case, the value 30% is strongly highlighted in both the chart description and the answer.
In the lunch-break case, emphasis also appears on the
low-information assessment and the absence of evidence needed to infer a time. These patterns illustrate
nonuniform attribution across evidence descriptions,
answer content, and uncertainty statements. Structural headings are also prominently highlighted, so
the visualization does not establish that attribution
is confined to task-specific facts.


The supplied PDF remaps the relative intensities
visible in screenshots: token boundaries and shades
are approximate, and numerical credit weights were
not provided. The panels therefore illustrate qualitative variation, not calibrated values of _wi,t_ . Neither sequence advantages nor update magnitudes are
available, so color intensity alone cannot establish an
update’s sign or quantify its training effect. We retain the original disclosure and do not infer numerical
weights from the shades.



**20**

#### **CoT pruning: motorcycle grounding**

MSCOCO | SFT-supervised CoT | 0824-RIME-2B-SFT **CASE 01**



![](../images/source-p21-1.png)



![](../images/source-p21-2.png)



![](../images/source-p21-3.png)

![](../images/source-p21-4.png)

![](../images/source-p21-5.png)



**(c) Original CoT** **79 tokens**


**0** ~~The image depicts a motocross rider performing an aerial stunt on a green motorcycle.~~


**1** The rider is wearing protective gear, including a helmet, gloves, and a full-body suit.


**2** ~~The motorcycle is airborne, with the rider's body positioned upside down, showcasing~~
~~impressive acrobatic skills.~~


**3** The background features a clear blue sky with some scattered clouds, emphasizing the height
and daring nature of the stunt.


**(d) Pruned CoT** **41 tokens**


**1** The rider is wearing protective gear, including a helmet, gloves, and a full-body suit.


**3** The background features a clear blue sky with some scattered clouds, emphasizing the height
and daring nature of the stunt.


Red strike-through: deleted steps 0, 2. Blue: retained steps. Both CoTs are shown in full.

Input panels show task text; shared encoding instructions and special tokens are omitted.

Images are AI-assisted watermark-cleaned illustrations; reported metrics refer to the original inputs.


P_MSCOCO_98_85bad120


21

#### **CoT pruning: interior image retrieval**

NIGHTS | SFT-supervised CoT | 0824-RIME-2B-SFT **CASE 02**



![](../images/source-p22-1.png)



![](../images/source-p22-2.png)



![](../images/source-p22-3.png)

![](../images/source-p22-4.png)

![](../images/source-p22-5.png)



**(c) Original CoT** **87 tokens**


**0** ~~The image depicts a grand, spacious room with high ceilings and large arched windows~~
~~allowing natural light to flood in.~~


**1** The floor is highly polished, reflecting the ornate chandelier hanging from the ceiling.


**2** The walls are painted in a soft, neutral tone, complemented by dark trim around the windows
and doors.


**3** ~~The room appears to be empty, suggesting it could be used for events or gatherings.~~


**4** The overall atmosphere is elegant and sophisticated.


**(d) Pruned CoT** **47 tokens**


**1** The floor is highly polished, reflecting the ornate chandelier hanging from the ceiling.


**2** The walls are painted in a soft, neutral tone, complemented by dark trim around the windows
and doors.


**4** The overall atmosphere is elegant and sophisticated.


Red strike-through: deleted steps 0, 3. Blue: retained steps. Both CoTs are shown in full.

Input panels show task text; shared encoding instructions and special tokens are omitted.

Images are AI-assisted watermark-cleaned illustrations; reported metrics refer to the original inputs.


P_NIGHTS_18_dcc7fd1e


22

### **Token-level credit allocation**

Three reasoning examples | Reflowed from the supplied screenshots


**Displayed intensity** Lower Higher **QUALITATIVE**



![](../images/source-p23-1.png)



![](../images/source-p23-2.png)



![](../images/source-p23-3.png)

Blue shades remap the relative highlight intensity visible in the screenshots.
Token boundaries/intensities are approximate; no numeric credit weights were supplied.
Visible response text is preserved; trailing partial closing markup is omitted.


23

