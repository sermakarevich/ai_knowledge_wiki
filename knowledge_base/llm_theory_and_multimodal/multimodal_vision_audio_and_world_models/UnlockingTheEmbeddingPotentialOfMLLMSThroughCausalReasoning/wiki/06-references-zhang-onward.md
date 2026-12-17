> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# References from Zhang onward, and Appendix Data and Training Parameters
**In one sentence:** This chunk closes the bibliography from Zhang onward and then specifies the appendix procedure for causal-driven CoT compression under a fixed utility bound, the final 1,403,865-pair training-data composition, and the joint SFT and causal-credit GRPO settings used for training.
## Key points
- The bibliography segment lists Min Zhang, “Bridging Modalities: Improving Universal Multimodal Retrieval by Multimodal Large Language Models,” CVPR 2025, pages 9274–9285, which introduces the General Multimodal Embedder (GME), first posted on arXiv in 2024.
- Causal-driven CoT compression orders steps by original step-masking scores in a single ascending scan, masks attention from subsequent positions to the designated step across all language-model layers and heads, and uses at most K = 8 accepted deletions with positive-alignment tolerance ε = 0.005.
- Every accepted deletion or locally repaired proposal must strictly reduce reasoning-token length and satisfy the same fixed-reference utility constraint, with every accepted state satisfying U(C̃) ≥ u0 − ε without accumulating a separate tolerance for each edit.
- Local repair is restricted to spans adjacent to a deletion and must preserve retained facts and order, introduce no new facts, and not reconstruct deleted content; failed repairs and invalid proposals are rejected, leaving the accepted chain unchanged.
- The final retained training set in Table 5 contains 1,403,865 pairs: 548,164 image-based, 684,200 video-based, and 171,501 document-based pairs.
- Joint supervised fine-tuning uses Qwen2-VL-2B-Instruct or Qwen2-VL-7B-Instruct for one epoch with AdamW at learning rate 5 × 10⁻⁵, effective batch size 512, cosine schedule, warmup ratio 0.03, loss weights λD = λG = λCoT = 1.0, and contrastive temperature τ = 0.02.
- Causal-credit GRPO runs for one epoch on approximately 15K samples equally drawn from image, video, and visual-document tasks, sampling G = 8 responses per input at temperature 1.0 with maximum generation length 1,024 tokens on 16 A800 GPUs.
- The compression bound is explicitly limited: it “bounds positive-alignment loss on the refinement pair; it does not guarantee unchanged retrieval ranks or downstream benchmark scores.”
---
## References: Zhang onward
- Min Zhang. “Bridging Modalities: Improving Universal Multimodal Retrieval by Multimodal Large Language Models.” *Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition*, pages 9274–9285, June 2025. The chunk notes that this work “Introduces the General Multimodal Embedder (GME); first posted on arXiv in 2024.”
- Bin Zhu, Bin Lin, Munan Ning, Yang Yan, Jiaxi Cui, HongFa Wang, Yatian Pang, Wenhao Jiang, Junwu Zhang, Zongwei Li, Wancai Zhang, Zhifeng Li, Wei Liu, and Li Yuan. “LanguageBind: Extending Video-Language Pretraining to N-modality by Language-based Semantic Alignment,” October 2023, arXiv:2310.01852.

## A. Data
This section details the CoT compression procedure, data-refinement prompts, and final training-data composition. All embedding readouts are ℓ2-normalized. The chunk defines U(C) = z^θG(q, C)⊤z^θD(d+) and uses L(C) to count reasoning tokens with the backbone tokenizer.

### A.1 Causal-Driven CoT Compression
Algorithm 1 uses the original step-masking scores only to order proposals. Masking blocks attention from subsequent positions to the designated step across all language-model layers and heads, while preserving sequence length and the remaining text. This score is evaluated on the fixed supervised trace, without resampling a continuation. Each edited chain is independently re-encoded with the original SFT preprocessing. Both direct deletions and locally repaired proposals must strictly reduce reasoning length and satisfy the same utility bound against the fixed original chain.

Algorithm 1, “Causal-Driven CoT Compression,” requires a frozen backbone θ, query q, positive d+, segmented CoT C = (s1, …, sT), tolerance ε ≥ 0, and accepted-deletion budget K ≥ 0. It caches the positive target embedding and initial utility u0 ← U(C), computes Δmaskt ← u0 − U(C; mask(st)) for each step, orders steps by ascending Δmaskt, then scans that order once. For each still-present step, it tries deletion, applies LocalRepair(q, C, C′, t) if deletion disrupts references or discourse, and accepts only if L(C′) < L(C), ValidEdit(C, C′, t) holds, and the fully re-encoded utility satisfies u′ ≥ u0 − ε.

LocalRepair uses the frozen backbone to repair only the spans adjacent to the deletion. ValidEdit requires well-formed, coherent reasoning, unchanged non-reasoning inputs and markers, preserved retained facts and order, and no new facts or restoration of deleted content. A failed repair or invalid proposal is rejected. Retained step identities are tracked through local edits; scores are not recomputed. Rejection leaves the accepted chain unchanged. Consequently, every accepted state satisfies U(C) ≥ u0 − ε, without accumulating a separate tolerance for each edit. This bounds positive-alignment loss on the refinement pair; it does not guarantee unchanged retrieval ranks or downstream benchmark scores.

### A.2 Data Refinement Prompts
The chunk gives the following instruction for local repair after deleting a reasoning step, where TARGET denotes the remaining reasoning chain supplied to the editor:

> “Repair only local transitions/pronouns in TARGET after pruning. Preserve its factual claims. Do not reconstruct deleted information.”

### A.3 Final Training-Data Composition
Table 5 lists the final number of training pairs and the query–target modality for each data source. The table reports retained counts only; counts refer to retained training pairs, and modality denotes the query–target mapping.

**Table 5 — Final training-data composition**

| Dataset | Final count | Modality |
|---|---:|---|
| _Image-based (MMEB-Train)_ |  |  |
| A-OKVQA | 15,304 | Text-Image → Text |
| CIRR | 22,189 | Text-Image → Text-Image |
| ChartQA | 25,479 | Text-Image → Text |
| DocVQA | 37,049 | Text-Image → Text |
| HatefulMemes | 7,352 | Text-Image → Text |
| ImageNet-1K | 43,607 | Text-Image → Text |
| InfographicsVQA | 21,059 | Text-Image → Text |
| MSCOCO | 23,417 | Text-Image → Text-Image |
| MSCOCO-i2t | 44,630 | Text-Image → Text |
| MSCOCO-t2i | 43,229 | Text → Text-Image |
| N24News | 40,960 | Text-Image → Text |
| NIGHTS | 12,615 | Text-Image → Text-Image |
| OK-VQA | 8,022 | Text-Image → Text |
| SUN397 | 18,879 | Text-Image → Text |
| VOC2007 | 6,456 | Text-Image → Text |
| Visual7W | 44,382 | Text-Image → Text |
| VisDial | 39,557 | Text → Text-Image |
| VisualNews-i2t | 41,177 | Text-Image → Text |
| VisualNews-t2i | 39,823 | Text → Text-Image |
| WebQA | 12,978 | Text → Text-Image |
| _Video-based (LLaVA-Hound)_ |  |  |
| Caption Retrieval | 232,044 | Video → Text |
| Video QA | 207,829 | Video-Text → Text |
| Video Retrieval | 244,327 | Text → Video |
| _Document-based_ |  |  |
| ViDoRe | 90,415 | Text-Image → Text |
| VisRAG | 81,086 | Text → Image |
| **Image-based** | **548,164** | Image-centric |
| **Video-based** | **684,200** | Video-centric |
| **Document-based** | **171,501** | Document-centric |
| **Total** | **1,403,865** | Multimodal |

## B. Training Parameters

### B.1 CoT Compression
Compression uses a frozen SFT-initialized backbone to score and verify edits. Step interventions mask attention across all language-model layers and heads. The positive-alignment tolerance is ε = 0.005, and the budget permits at most K = 8 accepted deletions per trace. Original mask scores determine a single ascending-order scan. Local rewriting repairs only neighboring spans, preserves retained facts and order, and introduces no new facts. Every accepted proposal must shorten the reasoning and satisfy the fixed-reference utility constraint in Algorithm 1.

### B.2 Joint Supervised Fine-Tuning
Joint SFT uses Qwen2-VL-2B-Instruct and Qwen2-VL-7B-Instruct as backbones and runs for one epoch on the retained multimodal pairs in Table 5. It uses AdamW with learning rate 5 × 10⁻⁵, effective batch size 512, a cosine learning-rate schedule, and warmup ratio 0.03. The loss weights are λD = λG = λCoT = 1.0, with contrastive temperature τ = 0.02. Maximum sequence length is 12,288 tokens, and the image pixel budget ranges from 768 to 2,359,296. Eight frames per video are uniformly sampled. Training uses bfloat16, DeepSpeed ZeRO-3, and gradient checkpointing; the vision encoder is frozen.

### B.3 Causal-Credit GRPO
GRPO runs for one epoch on approximately 15K samples, equally drawn from image, video, and visual-document tasks. It samples G = 8 responses per input with temperature 1.0 and maximum generation length 1,024 tokens. The learning rate is 10⁻⁶, with per-device batch size eight and two gradient-accumulation steps. The lower and upper clipping thresholds are (ϵl, ϵh) = (0.2, 0.28), and the KL coefficient is β = 0.04. The method uses noise scale σ = 0.05 and gradient × input attribution. Credit weights are normalized to mean one over eligible positions and detached before policy optimization. Experiments use 16 A800 GPUs.

### B.4 Reward Definitions
For one encoding direction, S+ and S− are nonempty sets of fixed, normalized positive and negative target embeddings. Their arithmetic means are d̄+ = |S+|⁻¹ Σs∈S+ s and d̄− = |S−|⁻¹ Σs∈S− s; these mean vectors are not renormalized. For a sampled response oi, the format reward is Rfmt(oi) = 1[ValidFormat(oi)], where format validity is determined by the output parser. The positive–negative separation reward is Rgap(oi) = z^θG(q, oi)⊤(d̄+ − d̄−). The process bonus Rproc(oi) compares this generative gap against the direct-embedding gap z^θD(q)⊤(d̄+ − d̄−) using the same fixed candidate representations, and is given only under the strict inequality shown in the chunk. The total reward is the unweighted sum R(oi) = Rfmt(oi) + Rgap(oi) + Rproc(oi), with all three coefficients equal to one; the strict inequality gives no process bonus when the two gaps are equal. These three terms provide format, retrieval-separation, and direct-to-generative improvement signals, respectively. Rewards are held fixed during the corresponding policy update and group-normalized to obtain sequence advantages. The same definitions apply after swapping the query and target directions.

### B.5 Optimization Procedure
Algorithm 2 describes one update for one encoding direction. Responses are sampled from the frozen rollout policy πold. Rewards and target embeddings are held fixed during the update. A differentiable teacher-forced replay of each sampled trajectory, with its original multimodal inputs, provides the final embedding and the token-input embeddings needed for attribution.

Let Vi contain valid generated positions before <gen_emb>, excluding <disc_emb>, and let Ni = |Vi|. The chunk uses mean-one normalization on these positions; other generated positions retain unit weights. Constant attribution scores retain uniform weights, as specified in the main paper. The numerical stabilizer δ > 0 prevents division by zero in advantage normalization. For every nonempty Vi, the weights satisfy Ni⁻¹ Σt∈Vi wi,t = 1 and wi,t ≥ 0. Thus, the mean token advantage is preserved and its sign is not reversed. This normalization does not imply an unchanged parameter-gradient direction or norm. Absolute gradient × input scores measure local sensitivity, rather than signed token utility.

The chunk ends at the beginning of Algorithm 2, “Causal-Credit GRPO (one direction, one update),” at its Require line naming the current policy πθ, frozen rollout/reference policies πold and πref, input x, and fixed normalized targets.

**Covers:** Bibliography entries beginning with Zhang, “Bridging Modalities: Improving Universal…” (including the following Zhu et al. LanguageBind entry), followed by Appendix A Data, A.1 Causal-Driven CoT Compression, A.2 Data Refinement Prompts, A.3 Final Training-Data Composition (Table 5), and Appendix B Training Parameters B.1–B.5, through the start of Algorithm 2 (pages 14–17 in the chunk).
