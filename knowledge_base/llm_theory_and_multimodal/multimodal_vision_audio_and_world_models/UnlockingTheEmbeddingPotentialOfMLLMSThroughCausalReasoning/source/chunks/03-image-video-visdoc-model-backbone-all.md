# Image Video VisDoc Model Backbone All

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
