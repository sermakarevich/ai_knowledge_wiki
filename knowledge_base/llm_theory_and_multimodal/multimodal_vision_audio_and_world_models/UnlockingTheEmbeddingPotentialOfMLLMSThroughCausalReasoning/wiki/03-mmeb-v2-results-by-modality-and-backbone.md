> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# MMEB-V2 Results by Modality and Backbone

**In one sentence:** Causal-R1 (Qwen2-VL-2B and Qwen2-VL-7B) achieves the highest aggregate MMEB-V2 scores within the small- and medium-size model groups and narrowly leads on MRMR, by tracing token-level credit through gradient×input attribution and redistributing the GRPO sequence advantage in proportion to embedding sensitivity.

## Key points
- On MMEB-V2, Causal-R1 with Qwen2-VL-2B scores 64.4 overall, exceeding RIME-2B (64.1) by 0.3 points and achieving the highest aggregate score within the small-size group.
- Causal-R1 with Qwen2-VL-7B scores 68.1 overall on MMEB-V2, exceeding PILOT-7B (67.6) by 0.5 points and achieving the highest aggregate score within the medium-size group.
- The 2B variant is strongest on image QA (68.1), image grounding (88.9), video classification (56.3), and video retrieval (47.6); the 7B variant leads its group on image classification (70.3), image QA (71.2), and VisRAG (VisDoc VR column 85.8).
- The advantage is task-dependent: PILOT-7B retains stronger aggregate video performance (video Overall 49.4 vs. Causal-R1-7B 48.9), while GME-7B remains slightly ahead on visual-document averages (75.2 vs. 75.1).
- On MRMR, Causal-R1-7B scores 50.4 overall, a modest 0.2-point aggregate improvement over RIME-7B (50.2), with gains concentrated in knowledge and theorem retrieval and mixed changes on contradiction tasks.
- Token-level credit uses gradient×input attribution: absolute attribution controls update strength while the sequence advantage determines update direction, normalized weights preserve the mean sequence advantage, and they apply only to valid generated tokens before the final embedding token, excluding the direct embedding marker.
- In the ablation (Table 3), causal CoT pruning preserves SFT performance (62.9 vs. 62.8 standard SFT, 60.8 random pruning), and among the listed GRPO variants uniform credit is best (63.5) ahead of entropy-aware (63.0) and random credit (62.4), while the text reports intervention-guided credit achieves the strongest aggregate performance in its setting.
- Training evaluates on MMEB-V2 (78 tasks; Hit@1 for image/video, NDCG@5 for visual documents) and MRMR (NDCG@10, except negation Hit@1), with backbones Qwen2-VL-2B-Instruct and Qwen2-VL-7B-Instruct, ~1.5M-sample one-epoch SFT, and GRPO on ~15K samples with group size K = 8, α = 0.2, β = 0.04 on 16 A800 GPUs.

---
## MMEB-V2 comparison by modality and backbone (Table 1)

Table 1 reports, for Image: CLS, QA, RET, GD, Overall; for Video: CLS, QA, RET, MRET, Overall; for VisDoc: VDRv1, VDRv2, VR, OOD, Overall; and a final All score. Rows are grouped into _Methods with Dual Models or Additional Data_, _Small-size Models_, and _Medium-size Models_. The Overall columns and All score are reproduced below.

| Model | Backbone | Image Overall | Video Overall | VisDoc Overall | All |
|---|---|---:|---:|---:|---:|
| TTE [†] s | Qwen3-VL-2B | 70.1 | 32.1 | 68.8 | 63.1 |
| RzenEmbed-v1 | Qwen2-VL-2B | 68.5 | 42.6 | 74.4 | 64.4 |
| Embed-RL | Qwen3-VL-2B | 69.2 | 52.1 | 74.1 | 66.8 |
| Embed-RL | Qwen3-VL-4B | 70.1 | 53.0 | 74.7 | 68.1 |
| TTE [†] s | Qwen2-VL-7B | 74.2 | 46.8 | 76.4 | 68.6 |
| RzenEmbed-v1 | Qwen2-VL-7B | 73.6 | 48.9 | 76.8 | 68.9 |
| GME | Qwen2-VL-2B | 51.9 | 33.9 | 72.7 | 54.1 |
| ColPali-V1.3 | PaliGemma-3B | 34.9 | 28.2 | 71.0 | 44.4 |
| VLM2Vec | Qwen2-VL-2B | 59.7 | 29.0 | 41.6 | 47.0 |
| VLM2Vec-V2 | Qwen2-VL-2B | 64.9 | 34.9 | 65.4 | 58.0 |
| UME-R1 | Qwen2-VL-2B | 66.6 | 42.2 | 63.9 | 60.1 |
| PLUME | Qwen2-VL-2B | 66.3 | 44.1 | 67.5 | 61.6 |
| RIME | Qwen2-VL-2B | 69.1 | 43.7 | 71.4 | 64.1 |
| PILOT | Qwen2-VL-2B | 67.5 | 45.9 | 69.9 | 63.3 |
| **Causal-R1** | **Qwen2-VL-2B** | **70.0** | 43.7 | 72.5 | **64.4** |
| GME | Qwen2-VL-7B | 56.0 | 38.6 | 75.2 | 57.8 |
| LamRA | Qwen2-VL-7B | 54.1 | 35.2 | 23.9 | 40.4 |
| LamRA | Qwen2.5-VL-7B | 52.4 | 33.7 | 50.2 | 47.4 |
| VLM2Vec | Qwen2-VL-7B | 65.5 | 34.0 | 46.4 | 52.3 |
| CAFe | LLaVA-OV-7B | 67.6 | 42.4 | 63.9 | 60.6 |
| UME-R1 | Qwen2-VL-7B | 71.3 | 47.5 | 67.1 | 64.5 |
| PILOT | Qwen2-VL-7B | 72.7 | **49.4** | 73.5 | 67.6 |
| **Causal-R1** | **Qwen2-VL-7B** | **73.0** | 48.9 | 75.1 | **68.1** |

Full subtask breakdown for the two Causal-R1 rows (bold in the source marks the best in group):

| Model | Backbone | Image CLS | QA | RET | GD | Video CLS | QA | RET | MRET | VisDoc VDRv1 | VDRv2 | VR | OOD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **Causal-R1** | Qwen2-VL-2B | 64.5 | **68.1** | 68.9 | **88.9** | **56.3** | 52.8 | **47.6** | 42.5 | 74.1 | **56.0** | 78.9 | 48.3 |
| **Causal-R1** | Qwen2-VL-7B | **70.3** | **71.2** | 72.5 | 85.8 | **52.1** | 61.5 | 37.9 | 41.1 | 80.2 | 55.1 | **85.8** | **66.4** |

> "In the MMEB-V2 comparison, Causal-R1 achieves the highest aggregate scores within the small- and medium-size groups, exceeding RIME-2B and PILOT-7B by 0.3 and 0.5 points, respectively. The 2B variant performs particularly well on image QA and grounding, video classification, and video retrieval. The 7B variant leads its group on image classification, image QA, and VisRAG. These advantages are task-dependent: PILOT retains stronger aggregate video performance, while GME remains slightly ahead on visual-document averages."

## Tracing token-level credit

The chunk defines token attribution through the perturbation setup in which _zi_ is the normalized embedding, _d_ with a bar plus is the mean normalized embedding of the corresponding positive responses, and sg denotes stop-gradient. The method text continues:

> "The perturbation probes the local stability of positive alignment without requiring additional reasoning rollouts."

> "We trace the alignment signal backward through the reasoning-to-embedding computation."

> "Gradient × input attribution measures sensitivity to local scaling of each token representation, providing a tractable proxy for dependence between reasoning and the final embedding rather than a direct estimate of token deletion effects. Since absolute scores do not distinguish beneficial from harmful tokens, they control update strength, while the sequence advantage determines update direction."

> "We use normalized attribution weights to assign stronger updates to tokens with greater embedding sensitivity while preserving the mean sequence advantage. Weighting applies only to valid generated tokens before the final embedding token, excluding the direct embedding marker. Other positions and responses with constant attribution scores retain uniform weights."

## Causal-credit policy optimization

> "We redistribute the sequence advantage as _wi,tAi_ and optimize" the objective in Eq. (9), where _ri,t_ is the current-to-old policy probability ratio and KL _i,t_ regularizes the policy against a fixed reference.

> "Thus, influential tokens receive stronger reinforcement for positive-advantage trajectories and stronger suppression for negative-advantage trajectories. We detach attribution weights during optimization and apply the objective symmetrically to query and target responses."

## MRMR results (Table 2)

**Table 2** is captioned: "Results on the MRMR benchmark across 11 subtasks grouped into Knowledge (Art, Medicine, Science, and Humanities), Theorem (Mathematics, Physics, Engineering, and Business), and Contradiction (Negation, Design, and Traffic). We report nDCG@10 for all subtasks except Negation, which uses Hit@1. All denotes the macro-average over the 11 subtasks."

| Model | Backbone | Art | Med. | Sci. | Hum. | Math | Phy. | Eng. | Bus. | Neg. | Des. | Tra. | All |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| RIME | Qwen2-VL-7B | 76.8 | 58.5 | 73.6 | 71.4 | 29.2 | 43.0 | 35.6 | 51.8 | 8.5 | 64.1 | 39.5 | 50.2 |
| **Causal-R1** | **Qwen2-VL-7B** | 77.1 | **58.7** | 73.5 | **71.8** | 29.8 | 43.4 | 35.9 | 52.1 | 8.4 | 64.0 | 39.9 | **50.4** |

Other All scores in Table 2, for context: EVA-CLIP (EVA-ViT-0.4B) 10.8; OpenCLIP (ViT-G/14-1B) 17.3; VISTA (Qwen2-VL-2B) 20.9; ColPali (PaliGemma-3B) 23.7; E5-V (LLaVA-Next-8B) 8.6; VLM2Vec (Qwen2-VL-7B) 18.1; GME (Qwen2-VL-7B) 36.2; MM-Embed (NV-Embed-8B) 39.8; Ops-MM-Embed (Qwen2-VL-7B) 48.1; Embed-RL (Qwen3-VL-4B) 46.8; UME-R1 (Qwen2-VL-7B) 48.0; LaME (Qwen2-VL-7B) 49.8.

> "The MRMR results in Table 2 show performance close to RIME, with a modest aggregate improvement of 0.2 points. Gains are concentrated in knowledge and theorem retrieval, while contradiction tasks exhibit mixed changes, indicating that the aggregate improvement does not extend equally to every reasoning category."

## 4 Experiments

### 4.1 Experiment Setup

**Datasets.** "We train on MMEB-Train and evaluate on MMEB-V2 (Meng et al., 2025) and MRMR Zhang et al. (2026b). MMEB-V2 covers 78 classification, VQA, retrieval, and grounding tasks, evaluated using Hit@1 for image/video tasks and NDCG@5 for visual documents. MRMR assesses reasoning-intensive retrieval across knowledge, theorem, and contradiction tasks, using NDCG@10 except for negation (Hit@1)."

**Implementation Details.** "We use Qwen2-VL-2B-Instruct and Qwen2-VL-7B-Instruct as backbones. Joint SFT runs for one epoch on approximately 1.5M samples, comparable in scale to UME-R1 and VLM2Vec-V2 (Lan et al., 2026; Meng et al., 2025), with an effective batch size of 512 via gradient accumulation and a learning rate of 5 × 10−5. Causal RL uses GRPO for one epoch on approximately 15K samples equally drawn from the three modalities, with group size _K_ = 8, _α_ = 0.2, and _β_ = 0.04. All experiments run on 16 A800 GPUs."

### 4.2 Comparison to State-of-the-Art Methods

Comparators are described as classical MLLM-based models (GME, ColPali, VLM2Vec, VLM2Vec-V2), recent methods (LamRA, CAFe, RzenEmbed), and reasoning-driven models (UME-R1, TTE, and Embed-RL), all evaluated on MMEB-V2 across Image, Video, and VisDoc modalities in Table 1.

### 4.3 Ablation Studies

**Training stages.** "During SFT, random CoT pruning degrades retrieval performance, whereas causal-guided pruning largely preserves it, consistent with refining supervision through redundancy removal rather than indiscriminate compression." For GRPO credit assignment, "Shuffling causal weights weakens performance despite preserving their distribution, highlighting token–weight correspondence as the relevant control. Entropy-aware weighting produces a smaller degradation, but predictive uncertainty remains an indirect proxy for representation utility. Intervention-guided credit instead grounds update strength in embedding sensitivity and achieves the strongest aggregate performance in this setting."

**Table 3** Ablation of CoT pruning and GRPO credit assignment on MMEB-V2:

| Variant | Image | Video | VisDoc | All |
|---|---:|---:|---:|---:|
| Standard SFT | 67.5 | 41.7 | 71.7 | 62.8 |
| SFT with Random Pruning | 65.5 | 37.7 | 71.0 | 60.8 |
| SFT with Causal Pruning | 67.6 | 41.8 | 71.7 | 62.9 |
| SFT + Uniform-Credit GRPO | 68.8 | 44.5 | 69.7 | 63.5 |
| SFT + Random-Credit GRPO | 67.9 | 43.2 | 68.5 | 62.4 |
| SFT + Entropy-Aware GRPO | 68.4 | 44.0 | 69.2 | 63.0 |

**Inference efficiency.** "Table 4 shows that Causal-R1 achieves a better quality–efficiency trade-off than UME-R1 and standard SFT, improving aggregate MMEB-V2 performance while reducing encoding time." Table 4 as present in this chunk lists only two rows — UME-R1: latency 459 s, accuracy 60.1%; Standard SFT: latency 347 s, accuracy 62.8% — so no Causal-R1 latency number is given in this chunk fragment.

**Sensitivity to CoT pruning strength.** Varying the maximum pruning budget _K_ (Figure 4a, relative to standard SFT at _K_ = 0) shows "modest gains from removing a few steps, followed by degradation under larger budgets, illustrating the trade-off between reducing redundancy and retaining useful reasoning."

**Sensitivity to embedding perturbation.** Varying _σ_ in _ϵ ∼ N_ (0, _σ_ [2] _I/d_), with "_σ_ = 0" using unit token weights to recover Uniform-Credit GRPO, Figure 4b shows "near-baseline performance at low noise, improvements at moderate scales, and degradation under excessive perturbation."

**Metric choice for CoT pruning.** Figure 4c compares pruning criteria after SFT and identically configured GRPO: "Positive-similarity drop performs best in this illustration, aligning step selection with positive-target verification and retrieval supervision. Embedding-similarity drop remains competitive," — the chunk fragment ends mid-sentence here.

**Covers:** Table 1 MMEB-V2 Image/Video/VisDoc results by model and backbone, token-level credit tracing and causal-credit policy optimization (Eqs. 8–9), Table 2 MRMR results, and §4 Experiments (4.1 setup, 4.2 state-of-the-art comparison, 4.3 ablations including Tables 3–4 and Figure 4 sensitivity/metric discussion, truncated at the chunk boundary).
