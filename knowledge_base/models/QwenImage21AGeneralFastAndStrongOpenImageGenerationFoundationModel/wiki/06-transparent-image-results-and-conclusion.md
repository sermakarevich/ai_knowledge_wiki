> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Transparent Image Results and Conclusion

**In one sentence:** Qwen-Image-2.1 leads on transparent image editing and referring matting, and the ablations support latent-aligned RGB/RGBA VAEs, hybrid-granularity causal attention with KV-cache reuse, and decoupled RGB–RGBA post-training as the mechanisms behind a unified general model.

## Key points
- For transparent image generation (Figure 10), the chunk states that "Qwen-Image-2.1 excels at text rendering and prompt adherence," with text prompts provided above each row.
- On transparent image editing (TransEdit-Bench), Qwen-Image-2.1 achieves the highest overall scores in both languages — 8.78 on TransEdit-Bench-EN and 8.63 on TransEdit-Bench-CN — ahead of Qwen-Image-Layered 1.5 (8.65 / 8.54) and Editing+Matting (8.30 / 8.25), while AlphaVAE+SDEdit scores only 1.94 / 1.92 overall.
- Qualitatively, AlphaVAE+SDEdit fails to follow editing instructions and Editing+Matting misidentifies the foreground and introduces noticeable matting artifacts, whereas Qwen-Image-2.1 faithfully follows instructions while maintaining transparency consistency.
- On referring image matting (RefMatte-RW100), Qwen-Image-2.1 reaches state-of-the-art MSE (0.016) and MAD (0.021), although its SAD (36.840) is not the lowest — OmniAlpha records SAD 14.768.
- Replacing the RGB or RGBA encoder/decoder in the latent-aligned VAE pair only slightly degrades ImageNet RGB reconstruction (PSNR 31.68 for RGB→RGBA and 31.51 for RGBA→RGB, versus 33.30 for RGB→RGB), which the authors cite as evidence of compatibility between the RGB and RGBA latent spaces.
- Hybrid-granularity causal attention raises Qwen-Image-Bench EN overall from 57.84 (full attention) to 60.28 while enabling KV-cache reuse, and KV-cache reuse preserves that 60.28 score while cutting GEdit EN latency from 94.14s to 56.12s (107.99s for full attention).
- The full decoupled RGB–RGBA post-training model beats OPD without RGB reinforcement learning on all four reported benchmarks (60.28, 8.366, 0.89, 8.78 versus 56.46, 7.815, 0.81, 8.43), and removing the RGBA anchor collapses TransEdit-Bench to 5.36.

---
## Figure 10: Qualitative comparison of transparent image generation

> "Figure 10: **Qualitative comparison of transparent image generation.** Text prompts are provided above each row. Qwen-Image-2.1 excels at text rendering and prompt adherence."

No panel image links for Figure 10 appear in this chunk; only its caption is present before section 5.3.4 begins.

## 5.3.4 Transparent Image Editing

Table 5 presents quantitative results for transparent image editing on TransEdit-Bench [88]. The chunk states:

> "Qwen-Image2.1 achieves the highest overall scores in both languages, demonstrating its strong general-purpose generative capabilities."

Figure 11 further provides a qualitative comparison: AlphaVAE+SDEdit fails to follow the editing instructions (second column), while Editing+Matting misidentifies the foreground and introduces noticeable matting artifacts (third column). In contrast, Qwen-Image-2.1 faithfully follows the editing instructions while maintaining transparency consistency.

Table 5: Quantitative evaluation of transparent image editing on TransEdit-Bench [88]. SC: Semantic Consistency. PQ: Perceptual Quality. TC: Transparency Consistency. O: Overall.

| Method | EN SC ↑ | EN PQ ↑ | EN TC ↑ | EN O ↑ | CN SC ↑ | CN PQ ↑ | CN TC ↑ | CN O ↑ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| AlphaVAE [75]+SDEdit [54] | 1.64 | 7.49 | 5.43 | 1.94 | 1.46 | 7.38 | 5.21 | 1.92 |
| Editing [76]+Matting [99] | 8.94 | 7.68 | 8.93 | 8.30 | 8.92 | 7.69 | 8.85 | 8.25 |
| Qwen-Image-Layered 1.5 [88] | **9.23** | 7.72 | 9.45 | 8.65 | **9.08** | 7.72 | 9.39 | 8.54 |
| **Qwen-Image-2.1** | **9.23** | **7.80** | **9.60** | **8.78** | 9.06 | **7.80** | **9.48** | **8.63** |

Figure 11: **Qualitative comparison of transparent image editing.** The leftmost column is the input image; text prompts are shown above each row. Qwen-Image-2.1 not only faithfully follows the instructions but also maintains transparency consistency.

Columns: Input Image | AlphaVAE+SDEdit | Editing+Matting | Qwen-Image-2.1

Prompts shown for Figure 11:

- "Change all the red elements in the image (including the scattered stars, the berries on top, and the patterns on the bells) to gold."
- "Change the purple magnolia flowers to white."
- "Turn the man's long hair to pink."

Panels for Figure 11, in the order referenced in the chunk:

![Figure 11 panel source-p13-1](images/source-p13-1.png)
![Figure 11 panel source-p13-2](images/source-p13-2.png)
![Figure 11 panel source-p13-3](images/source-p13-3.png)
![Figure 11 panel source-p13-4](images/source-p13-4.png)
![Figure 11 panel source-p13-5](images/source-p13-5.png)
![Figure 11 panel source-p13-6](images/source-p13-6.png)
![Figure 11 panel source-p13-7](images/source-p13-7.png)
![Figure 11 panel source-p13-8](images/source-p13-8.png)
![Figure 11 panel source-p13-9](images/source-p13-9.png)
![Figure 11 panel source-p13-10](images/source-p13-10.png)
![Figure 11 panel source-p13-11](images/source-p13-11.png)
![Figure 11 panel source-p13-12](images/source-p13-12.png)

## 5.3.5 Referring Image Matting

Table 6 reports quantitative results for referring image matting on RefMatte-RW100 [44], where Qwen-Image-2.1 achieves state-of-the-art performance in MSE and MAD. Figure 12 further presents a qualitative comparison, underscoring the model's strong semantic controllability.

Table 6: Quantitative evaluation of referring image matting on RefMatte-RW100 [44].

| Model | SAD ↓ | MSE ↓ | MAD ↓ |
|---|---:|---:|---:|
| MDETR [32] | 131.580 | 0.068 | 0.075 |
| CLIPSeg [53] | 211.860 | 0.118 | 0.122 |
| SAM [36] | 122.760 | 0.068 | 0.069 |
| MAM [42] | 120.100 | 0.066 | 0.068 |
| CLIPMat [44] | 85.830 | 0.047 | 0.050 |
| OmniAlpha [90] | **14.768** | 0.022 | 0.026 |
| Qwen-Image-Layered 1.5 [88] | 37.942 | 0.019 | 0.022 |
| **Qwen-Image-2.1** | 36.840 | **0.016** | **0.021** |

Figure 12: **Qualitative comparison of referring image matting.** Input images are shown in the leftmost column, with referring prompts displayed above each row.

Columns: Input Image | RMBG 2.0 | OmniAlpha | Qwen-Image-2.1

Prompts shown for Figure 12:

- "Cut out the cartoon character in the picture, the canvas in front of it, and the floating images."
- "Cut out the two people leaning on the railing"

Panels for Figure 12, in the order referenced in the chunk:

![Figure 12 panel source-p14-1](images/source-p14-1.png)
![Figure 12 panel source-p14-2](images/source-p14-2.png)
![Figure 12 panel source-p14-3](images/source-p14-3.png)
![Figure 12 panel source-p14-4](images/source-p14-4.png)
![Figure 12 panel source-p14-5](images/source-p14-5.png)
![Figure 12 panel source-p14-6](images/source-p14-6.png)
![Figure 12 panel source-p14-7](images/source-p14-7.png)
![Figure 12 panel source-p14-8](images/source-p14-8.png)
![Figure 12 panel source-p14-9](images/source-p14-9.png)
![Figure 12 panel source-p14-10](images/source-p14-10.png)
![Figure 12 panel source-p14-11](images/source-p14-11.png)
![Figure 12 panel source-p14-12](images/source-p14-12.png)

## 5.4 Ablation Study

### Latent-aligned RGB and RGBA VAE replacement

Table 7 reports RGB reconstruction results on ImageNet [17] using different RGB/RGBA encoder–decoder combinations. Although the replacement of the encoder or decoder introduces a slight degradation, the model retains competitive reconstruction performance, outperforming several baselines. These results provide empirical evidence of compatibility between the RGB and RGBA latent spaces, supporting the decoupled RGB–RGBA post-training design.

Table 7: RGB reconstruction quality on ImageNet [17] under different VAE configurations. Baselines use their original encoder–decoder pairs; "–" indicates replacement is not applicable.

| Model | Enc | Dec | PSNR ↑ | SSIM ↑ | LPIPS ↓ |
|---|---|---|---:|---:|---:|
| SD-3.5 [19] | - | - | 31.22 | 0.8839 | 0.0459 |
| FLUX.1-dev [39] | - | - | 32.84 | 0.9155 | 0.0445 |
| HunyuanImage 3.0 [9] | - | - | 31.08 | 0.8655 | 0.0812 |
| Cosmos-CI8x8 [1] | - | - | 32.23 | 0.9010 | 0.1086 |
| Qwen-Image-2.1 | RGB | RGB | 33.30 | 0.9220 | 0.0363 |
| Qwen-Image-2.1 | RGB | RGBA | 31.68 | 0.9099 | 0.0444 |
| Qwen-Image-2.1 | RGBA | RGBA | 33.08 | 0.9170 | 0.0302 |
| Qwen-Image-2.1 | RGBA | RGB | 31.51 | 0.9059 | 0.0447 |

Extracted panels source-p15-1.png … source-p15-8.png appear interwoven with Table 7 in the chunk text without a caption, so they are not embedded here.

### Hybrid-granularity causal attention and KV cache reuse

Table 8 evaluates the impact of hybrid-granularity causal attention and KV cache reuse. Compared with full attention, hybrid-granularity causal attention not only maintains competitive performance but also enables KV cache reuse. Furthermore, KV cache reuse preserves the benchmark scores while significantly reducing inference latency, particularly for image editing.

Table 8: Ablation study on attention masks and KV cache reuse.

| Method | KV cache | Qwen-Image-Bench EN Overall ↑ | Qwen-Image-Bench EN Latency (s) ↓ | GEdit EN Overall ↑ | GEdit EN Latency (s) ↓ |
|---|---|---:|---:|---:|---:|
| Full attention | - | 57.84 | 43.92 | **8.370** | 107.99 |
| Hybrid-granularity causal attention | × | **60.28** | 42.97 | 8.366 | 94.14 |
| Hybrid-granularity causal attention | ✓ | **60.28** | **40.28** | 8.366 | **56.12** |

### Decoupled RGB–RGBA Post-Training

Table 9 validates the effectiveness of decoupled RGB–RGBA post-training. Compared with OPD using the RGB base as a teacher (OPD w/o RGB RL), the full model achieves higher scores on all four benchmarks, indicating that gains from raster-centric reinforcement learning also benefit transparency-aware tasks. Furthermore, removing the RGBA anchor substantially degrades performance on transparency-aware tasks, highlighting its importance in preserving these capabilities during on-policy distillation.

Table 9: Ablation of decoupled RGB–RGBA post-training. We report overall scores on raster-centric and transparency-aware benchmarks. The chunk header lists "Raster-centric" and "Transparency-aware" above the four benchmark columns; the exact column-span grouping is not recoverable from the chunk text order, so the four columns are reproduced in listed order without assigning spans.

| Model | Qwen-Image-Bench | GEdit | GenEval | TransEdit-Bench |
|---|---:|---:|---:|---:|
| RGB base | 57.69 | 7.835 | - | - |
| RGBA branch | 55.93 | 7.870 | 0.84 | 8.40 |
| OPD w/o RGB RL | 56.46 | 7.815 | 0.81 | 8.43 |
| OPD w/o RGBA anchor | 60.57 | 8.359 | 0.76 | 5.36 |
| **Full model** | 60.28 | 8.366 | 0.89 | 8.78 |

## 6 Conclusion

> "We present Qwen-Image-2.1, a general, fast, and strong open image generation foundation model."

To unify text-to-image generation, single- and multi-image editing, and transparent image generation, the authors introduce a pair of latent-aligned RGB and RGBA VAEs. This design enables Decoupled RGB–RGBA Post-Training, where raster-centric reinforcement learning and transparency-aware continual training are conducted separately and subsequently merged into a unified model via on-policy distillation. Furthermore, they propose hybrid-granularity causal attention, which enables prefix KV cache reuse to accelerate inference. Extensive experiments demonstrate that Qwen-Image-2.1 achieves superior performance on different tasks, establishing a practical foundation for future research and development.

## 7 Authors and start of References

Authors: Shengming Yin, Zhening Liu, Ningyuan Tang, Zekai Zhang, Yanran Zhang, Chenyang Zhu, Kun Yan, Xiao Xu, Jiahao Li, Kaiyuan Gao, Yuxiang Chen, Jie Zhang, Xiaoyue Chen, Zikai Zhou, Lihan Jiang, Donghao Zhou, Shuo Cao, Zihao Liu, Binxuan Zhao, Jiahao Wang, Qihang Ai, Rui Song, Yitong Wang, Zhendong Wang, Yan Shu, Zhouyang Li, Niantong Li, Weixu Qiao, Guangzheng Hu, Hu Wei, Yanan Wang, Bing Zhao, Yunfei Mao, Siyu Wang, Hongqing Chen, Chang Si, Zhixiang Ruan, Xing Wang, Langshi Chen, Man Yuan, Deqing Li, Yujia Wu, Keyue Jiang, Xingrui Wang, Kuan Zhou, Yu Wu, Hao Meng, Xiaofei Sun, Na Ni, Zenan Liu, Tingkun Wen, Xiaoxiao Xu, Lin Qu, Dayiheng Liu, An Yang, Fei Zong, Hongzhu Shi, Hai Xu, Wei Wang, Yichang Zhang, Jiamang Wang, Lionel M. Ni, Heung-Yeung Shum, Bo Zheng, Chenfei Wu [*].

\*Corresponding author.

References [1]–[7] appear in full in the chunk — [1] "Cosmos world foundation model platform for physical ai," [2] "Qwen3-vl technical report," [3] "Instructpix2pix: Learning to follow image editing instructions," [4] ByteDance Seed "seedream 4.5" (2026), [5] ByteDance Seed "seedream 5.0 lite" (2026), [6] ByteDance Seed "seedream 5.0 pro" (2026), [7] "Z-image: An efficient image generation foundation model with single-stream diffusion transformer" — and reference [8] begins with Qi Cai, Jingwen Chen, Yang Chen, and Yehao Li before the chunk ends mid-entry, so no further reference text is included here.

**Covers:** Figure 10 caption; §5.3.4 Transparent Image Editing (Table 5, Figure 11); §5.3.5 Referring Image Matting (Table 6, Figure 12); §5.4 Ablation Study (Tables 7–9); §6 Conclusion; §7 Authors; start of References ([1]–[7] in full, [8] truncated).
