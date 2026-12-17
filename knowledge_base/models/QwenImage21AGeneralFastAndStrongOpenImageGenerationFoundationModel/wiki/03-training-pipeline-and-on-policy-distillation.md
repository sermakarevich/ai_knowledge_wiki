> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Training pipeline and on-policy distillation
**In one sentence:** On-policy distillation initializes the student from the RGBA branch, uses the RGB experts (with the latent-aligned RGBA VAE) and the RGBA model as teachers, and transfers raster-centric reinforcement-learning gains into the unified model — after which the 7B-parameter Qwen-Image-2.1 leads all evaluated open-source models on Qwen-Image-Bench text-to-image generation with an overall score of 60.28.
## Key points
- The student is initialized from the RGBA branch, and the RGB experts serve as distillation teachers after their VAEs are replaced with the latent-aligned RGBA VAE; the RGBA model additionally acts as an anchor teacher to preserve transparency-aware capabilities.
- During distillation the student generates samples by solving the reverse ODE and is trained to match the corresponding expert's velocity prediction at each point along the ODE trajectory.
- The final model retains the RGBA VAE for both input encoding and output decoding, supporting opaque and transparent content in one unified generation and editing framework, transferring raster-centric RL quality gains "without requiring any RGBA-specific reward models."
- RGB pretraining uses Adam in two stages: 45K steps at 512/1024 with batch size 4K and learning rate 4×10⁻⁵, then 9.7K steps at mixed 512/1024/2048 with batch size 1.5K and learning rate 2×10⁻⁵, mixing generation and editing data 6:4.
- Raster-centric RL optimizes each expert for 10 steps (Adam, learning rate 1×10⁻⁵), sampling 80 prompts per step with 48 rollouts per prompt at 40 denoising steps each; transparency-aware continual training runs the RGBA branch for 7.8K steps at batch size 1,200, learning rate 2×10⁻⁵, mixing raster-centric and transparency-aware data 19:1.
- On-policy distillation optimizes the student for 90 steps at learning rate 1×10⁻⁵, sampling 160 prompts per step in the ratio 11:3:3:2:1 (Edit-General, T2I-General, T2I-Text, T2I-Portrait, TransparencyAnchor) with one 40-denoising-step rollout per prompt.
- On Qwen-Image-Bench text-to-image generation, Qwen-Image-2.1 scores 60.28 overall — 2.21 points above the next open-source model, MOSS-Image-SFT (58.07) — leading all open-source models in overall score and each of the five dimensions, and outperforming GPT Image 1.5 and Nano Banana 2 overall despite having only 7B parameters.
---
## On-policy distillation
> "Finally, we consolidate the raster-centric reinforcement learning improvements and transparency-aware capabilities through on-policy distillation [82]. We initialize the student from the RGBA branch and use the RGB experts as distillation teachers, replacing their VAEs with the latent-aligned RGBA VAE. To preserve transparency-aware capabilities, we additionally use the RGBA model as an anchor teacher. During distillation, the student generates samples by solving the reverse ODE. The model is then trained to match the corresponding expert's velocity prediction at each point along the ODE trajectory."

The final model retains the RGBA VAE for both input encoding and output decoding, supporting opaque and transparent content within a unified generation and editing framework:

> "This procedure transfers the quality gains from raster-centric reinforcement learning to the final model without requiring any RGBA-specific reward models."

## 5 Experiments

### 5.1 Training Data

**Raster-centric datasets.** To achieve robust general-purpose generation capability, the dataset from Qwen-Image-2.0 [96] is directly utilized, covering diverse domains and tasks, including conventional text-to-image generation, single-image editing, and multi-image editing.

**Transparency-aware datasets.** The transparent image generation and referring image matting datasets collected by Qwen-Image-Layered 1.5 [88] are leveraged. Notably, there are no existing training datasets for transparent image editing.

### 5.2 Implementation Details

| Stage | Optimizer / steps | Resolutions | Batch size | Learning rate | Data mix / sampling |
|---|---|---|---|---|---|
| RGB pretraining, stage 1 | Adam, 45K steps | 512, 1024 | 4K | 4×10⁻⁵ | Generation:editing = 6:4 (throughout RGB pretraining) |
| RGB pretraining, stage 2 | Adam, 9.7K steps | Mixed 512, 1024, 2048 | 1.5K | 2×10⁻⁵ | Generation:editing = 6:4 |
| Raster-centric reinforcement learning | Adam, 10 steps per expert | — | 80 prompts/step, 48 rollouts/prompt, 40 denoising steps | 1×10⁻⁵ | — |
| Transparency-aware continual training | RGBA branch, 7.8K steps | Mixed 512, 1024, 2048 | 1,200 | 2×10⁻⁵ | Raster-centric:transparency-aware = 19:1 |
| On-policy distillation | Student, 90 steps | — | 160 prompts/step, 1 rollout/prompt, 40 denoising steps | 1×10⁻⁵ | 11:3:3:2:1 for Edit-General, T2I-General, T2I-Text, T2I-Portrait, TransparencyAnchor |

Raster-centric RL detail: at each optimization step, 80 prompts are sampled and 48 rollouts per prompt are generated, each with 40 denoising steps. On-policy distillation samples its 160 prompts per step from the teacher-specific training sets.

### 5.3 Quantitative and Qualitative Results

#### 5.3.1 Text-to-Image Generation

Table 1: Overall text-to-image generation performance on Qwen-Image-Bench [45].

| Model | Real-world Fidelity | Quality | Aesthetics | Alignment | Creative Generation | Overall |
|---|---|---|---|---|---|---|
| **Closed-source Models** | | | | | | |
| Kling Image 2.1 [37] | 49.11 | 50.15 | 49.18 | 44.74 | 44.67 | 48.26 |
| Imagen 4.0 [24] | 50.16 | 52.68 | 51.64 | 44.84 | 47.94 | 50.29 |
| Imagen 4.0 Ultra [24] | 50.90 | 54.25 | 54.02 | 45.59 | 51.14 | 51.99 |
| GPT Image 1 [56] | 52.34 | 55.09 | 56.28 | 48.14 | 55.78 | 54.07 |
| FLUX.2 Pro [40] | 52.30 | 56.94 | 57.01 | 47.29 | 56.18 | 54.57 |
| FLUX.2 Max [40] | 53.64 | 56.85 | 57.35 | 49.35 | 56.50 | 55.33 |
| Seedream 4.0 [68] | 54.01 | 58.81 | 56.64 | 51.05 | 58.15 | 56.21 |
| Seedream 4.5 [4] | 54.41 | 58.72 | 57.31 | 51.69 | 60.64 | 56.78 |
| Seedream 5.0 Lite [5] | 52.55 | 58.40 | 58.90 | 51.92 | 65.29 | 57.22 |
| Nano Banana Pro [15] | 55.67 | 60.26 | 61.25 | 54.07 | 66.23 | 59.45 |
| GPT Image 1.5 [57] | 55.14 | 60.88 | 61.72 | 53.95 | 66.35 | 59.65 |
| Nano Banana 2 [26] | 54.77 | 61.08 | 62.40 | 54.28 | 67.05 | 59.82 |
| GPT Image 2 [58] | **58.65** | **67.53** | **65.85** | **57.38** | **75.23** | **64.69** |
| **Open-source Models** | | | | | | |
| GLM Image [92] | 49.26 | 50.64 | 47.90 | 44.69 | 45.23 | 48.19 |
| Qwen-Image [76] | 48.44 | 52.25 | 50.72 | 43.16 | 47.30 | 49.23 |
| HunyuanImage 3.0 [9] | 50.35 | 53.57 | 52.00 | 44.31 | 49.12 | 50.81 |
| Qwen-Image-2512 [63] | 51.76 | 54.74 | 52.72 | 47.00 | 50.19 | 52.06 |
| Boogu-Image-0.1 [11] | 50.58 | 55.20 | 55.99 | 47.35 | 56.74 | 53.57 |
| MOSS-Image-SFT [55] | 54.36 | 59.44 | 59.24 | 52.56 | 64.88 | 58.07 |
| Qwen-Image-2.1 | **57.28** | **62.48** | **60.72** | **54.47** | **66.36** | **60.28** |

Table 1 presents text-to-image performance on Qwen-Image-Bench [45], where Qwen-Image-2.1 leads all evaluated open-source models in both the overall score and each of the five dimensions. It achieves an overall score of 60.28, surpassing MOSS-Image-SFT's 58.07 by 2.21 points. Improvements over MOSS-Image-SFT extend across all five dimensions, including gains of 3.04 points in aesthetics and 1.91 points in real-world fidelity, indicating that the advantage is not driven by a single aspect of generation. With only 7B parameters, Qwen-Image-2.1 also outperforms several evaluated closed-source systems, including GPT Image 1.5 and Nano Banana 2, in overall score.

#### Qualitative example described in the chunk

After the Table 1 discussion, the chunk contains an extended description of an image: an open illustrated cookbook / recipe journal spread about sushi, in a warm handmade watercolor style on cream parchment-like paper. The left page is headed "Sushi Roll" and shows labeled ingredients — Sushi Rice (2 cups), Nori Sheets (4 sheets), Fresh Salmon (200g), Cucumber (1 whole), Avocado (1 whole), Sesame Seeds (2 tbsp), Soy Sauce (50 ml), and Wasabi (1 tube). The right page lays out seven numbered steps as connected panels: Step 1 "Cook Seasoned Rice", Step 2 "Lay Nori on Mat", Step 3 "Spread Rice Evenly", Step 4 "Place Fillings", Step 5 "Roll Tightly", Step 6 "Cut with Wet Knife", and Step 7 "Plate Beautifully", ending near a red seal-style stamp reading "手作り". The chunk gives no figure number or caption for this image.

**Covers:** On-policy distillation (chunk opening, source p. 8); §5 Experiments; §5.1 Training Data; §5.2 Implementation Details; §5.3 Quantitative and Qualitative Results; §5.3.1 Text-to-Image Generation and Table 1 (source pp. 8–9).
