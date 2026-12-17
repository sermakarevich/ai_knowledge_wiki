# Figure 10: **Qualitative comparison of transparent

Figure 10: **Qualitative comparison of transparent image generation.** Text prompts are provided above each row.
Qwen-Image-2.1 excels at text rendering and prompt adherence.

**5.3.4** **Transparent Image Editing**

Table 5 presents quantitative results for transparent image editing on TransEdit-Bench [88]. Qwen-Image2.1 achieves the highest overall scores in both languages, demonstrating its strong general-purpose
generative capabilities. Figure 11 further provides a qualitative comparison: AlphaVAE+SDEdit fails to
follow the editing instructions (second column), while Editing+Matting misidentifies the foreground and
introduces noticeable matting artifacts (third column). In contrast, Qwen-Image-2.1 faithfully follows the
editing instructions while maintaining transparency consistency.

Table 5: Quantitative evaluation of transparent image editing on TransEdit-Bench [88]. SC: Semantic Consistency.
PQ: Perceptual Quality. TC: Transparency Consistency. O: Overall.

**TransEdit-Bench-EN** _↑_ **TransEdit-Bench-CN** _↑_
**Method**

**SC** **PQ** **TC** **O** **SC** **PQ** **TC** **O**

AlphaVAE [75]+SDEdit [54] 1.64 7.49 5.43 1.94 1.46 7.38 5.21 1.92
Editing [76]+Matting [99] 8.94 7.68 8.93 8.30 8.92 7.69 8.85 8.25
Qwen-Image-Layered 1.5 [88] **9.23** 7.72 9.45 8.65 **9.08** 7.72 9.39 8.54

**Qwen-Image-2.1** **9.23** **7.80** **9.60** **8.78** 9.06 **7.80** **9.48** **8.63**

13

![](../images/source-p13-1.png)

![](../images/source-p13-2.png)

![](../images/source-p13-3.png)

![](../images/source-p13-4.png)

![](../images/source-p13-5.png)

![](../images/source-p13-6.png)

![](../images/source-p13-7.png)

![](../images/source-p13-8.png)

![](../images/source-p13-9.png)

![](../images/source-p13-10.png)

![](../images/source-p13-11.png)

![](../images/source-p13-12.png)

Change all the red elements in the image (including the scattered stars, the berries on top, and the patterns on the bells) to gold.

Change the purple magnolia flowers to white.

Turn the man's long hair to pink.

Input Image AlphaVAE+SDEdit Editing+Matting Qwen-Image-2.1

Figure 11: **Qualitative** **comparison** **of transparent** **image** **editing.** The leftmost column is the input image; text
prompts are shown above each row. Qwen-Image-2.1 not only faithfully follows the instructions but also maintains
transparency consistency.

**5.3.5** **Referring Image Matting**

Table 6 reports quantitative results for referring image matting on RefMatte-RW100 [44], where QwenImage-2.1 achieves state-of-the-art performance in MSE and MAD. Figure 12 further presents a qualitative
comparison, underscoring our model’s strong semantic controllability.

Table 6: Quantitative evaluation of referring image matting on RefMatte-RW100 [44].

**Model** **SAD** _↓_ **MSE** _↓_ **MAD** _↓_

MDETR [32] 131.580 0.068 0.075
CLIPSeg [53] 211.860 0.118 0.122
SAM [36] 122.760 0.068 0.069
MAM [42] 120.100 0.066 0.068
CLIPMat [44] 85.830 0.047 0.050
OmniAlpha [90] **14.768** 0.022 0.026
Qwen-Image-Layered 1.5 [88] 37.942 0.019 0.022

**Qwen-Image-2.1** 36.840 **0.016** **0.021**

14

![](../images/source-p14-1.png)

![](../images/source-p14-2.png)

![](../images/source-p14-3.png)

![](../images/source-p14-4.png)

![](../images/source-p14-5.png)

![](../images/source-p14-6.png)

![](../images/source-p14-7.png)

![](../images/source-p14-8.png)

![](../images/source-p14-9.png)

![](../images/source-p14-10.png)

![](../images/source-p14-11.png)

![](../images/source-p14-12.png)

Cut out the cartoon character in the picture, the canvas in front of it, and the floating images.

Cut out the two people leaning on the railing

Input Image RMBG 2.0 OmniAlpha Qwen-Image-2.1

Figure 12: **Qualitative comparison of referring image matting.** Input images are shown in the leftmost column,
with referring prompts displayed above each row.

**5.4** **Ablation Study**

**Latent-aligned** **RGB** **and** **RGBA** **VAE** **replacement.** Table 7 reports RGB reconstruction results on
ImageNet [17] using different RGB/RGBA encoder–decoder combinations. Although the replacement of
the encoder or decoder introduces a slight degradation, the model retains competitive reconstruction
performance, outperforming several baselines. These results provide empirical evidence of compatibility
between the RGB and RGBA latent spaces, supporting our decoupled RGB–RGBA post-training design.

Table 7: RGB reconstruction quality on ImageNet [17] under different VAE configurations. Baselines use their original
encoder–decoder pairs; “–” indicates replacement is not applicable.

**Model** **Enc** **Dec** **PSNR** _↑_ **SSIM** _↑_ **LPIPS** _↓_

SD-3.5 [19]         -         - 31.22 0.8839 0.0459
FLUX.1-dev [39]        -        - 32.84 0.9155 0.0445
HunyuanImage 3.0 [9]        -        - 31.08 0.8655 0.0812
Cosmos-CI8x8 [1]        -        - 32.23 0.9010 0.1086

![](../images/source-p15-1.png)

![](../images/source-p15-2.png)

![](../images/source-p15-3.png)

![](../images/source-p15-4.png)

**Qwen-Image-2.1**

![](../images/source-p15-5.png)

![](../images/source-p15-6.png)

![](../images/source-p15-7.png)

![](../images/source-p15-8.png)

RGB RGB 33.30 0.9220 0.0363
RGB RGBA 31.68 0.9099 0.0444
RGBA RGBA 33.08 0.9170 0.0302
RGBA RGB 31.51 0.9059 0.0447

**Hybrid-granularity** **causal** **attention** **and** **KV** **cache** **reuse.** Table 8 evaluates the impact of hybridgranularity causal attention and KV cache reuse. Compared with full attention, hybrid-granularity causal
attention not only maintains competitive performance but also enables KV cache reuse. Furthermore, KV
cache reuse preserves the benchmark scores while significantly reducing inference latency, particularly
for image editing.

Table 8: Ablation study on attention masks and KV cache reuse.

**Qwen-Image-Bench EN** **GEdit EN**
**Method** **KV cache**

**Overall** _↑_ **Latency**

**Overall** _↑_ **Latency**

**(s)** _↓_

**(s)** _↓_

Full attention  - 57.84 43.92 **8.370** 107.99
Hybrid-granularity causal attention _×_ **60.28** 42.97 8.366 94.14
Hybrid-granularity causal attention ✓ **60.28** **40.28** 8.366 **56.12**

**Decoupled RGB–RGBA Post-Training.** Table 9 validates the effectiveness of decoupled RGB–RGBA
post-training. Compared with OPD using the RGB base as a teacher (OPD w/o RGB RL), the full model
achieves higher scores on all four benchmarks, indicating that gains from raster-centric reinforcement

15

learning also benefit transparency-aware tasks. Furthermore, removing the RGBA anchor substantially
degrades performance on transparency-aware tasks, highlighting its importance in preserving these
capabilities during on-policy distillation.

Table 9: Ablation of decoupled RGB–RGBA post-training. We report overall scores on raster-centric and transparencyaware benchmarks.

**Raster-centric** **Transparency-aware**
**Model**

**Qwen-Image-Bench** **GEdit** **GenEval** **TransEdit-Bench**

RGB base 57.69 7.835  -  RGBA branch 55.93 7.870 0.84 8.40

OPD w/o RGB RL 56.46 7.815 0.81 8.43
OPD w/o RGBA anchor 60.57 8.359 0.76 5.36

**Full model** 60.28 8.366 0.89 8.78

**6** **Conclusion**

We present Qwen-Image-2.1, a general, fast, and strong open image generation foundation model. To
unify text-to-image generation, single- and multi-image editing, and transparent image generation, we
introduce a pair of latent-aligned RGB and RGBA VAEs. This design enables Decoupled RGB–RGBA
Post-Training, where raster-centric reinforcement learning and transparency-aware continual training
are conducted separately and subsequently merged into a unified model via on-policy distillation.
Furthermore, we propose hybrid-granularity causal attention, which enables prefix KV cache reuse
to accelerate inference. Extensive experiments demonstrate that Qwen-Image-2.1 achieves superior
performance on different tasks, establishing a practical foundation for future research and development.

**7** **Authors**

Shengming Yin, Zhening Liu, Ningyuan Tang, Zekai Zhang, Yanran Zhang, Chenyang Zhu, Kun Yan,
Xiao Xu, Jiahao Li,Kaiyuan Gao, Yuxiang Chen, Jie Zhang, Xiaoyue Chen, Zikai Zhou, Lihan Jiang,
Donghao Zhou, Shuo Cao, Zihao Liu, Binxuan Zhao, Jiahao Wang, Qihang Ai, Rui Song, Yitong Wang,
Zhendong Wang, Yan Shu, Zhouyang Li, Niantong Li, Weixu Qiao, Guangzheng Hu, Hu Wei, Yanan
Wang, Bing Zhao, Yunfei Mao, Siyu Wang, Hongqing Chen, Chang Si, Zhixiang Ruan, Xing Wang,
Langshi Chen, Man Yuan, Deqing Li, Yujia Wu, Keyue Jiang, Xingrui Wang, Kuan Zhou, Yu Wu, Hao
Meng, Xiaofei Sun, Na Ni, Zenan Liu, Tingkun Wen, Xiaoxiao Xu, Lin Qu, Dayiheng Liu, An Yang, Fei
Zong, Hongzhu Shi, Hai Xu, Wei Wang, Yichang Zhang, Jiamang Wang, Lionel M. Ni, Heung-Yeung
Shum, Bo Zheng, Chenfei Wu [*]

*Corresponding author.

16

**References**

[1] Niket Agarwal, Arslan Ali, Maciej Bala, Yogesh Balaji, Erik Barker, Tiffany Cai, Prithvijit Chattopadhyay,

Yongxin Chen, Yin Cui, Yifan Ding, Daniel Dworakowski, Jiaojiao Fan, Michele Fenzi, Francesco Ferroni, Sanja
Fidler, Dieter Fox, Songwei Ge, Yunhao Ge, Jinwei Gu, Siddharth Gururani, Ethan He, Jiahui Huang, Jacob
Huffman, Pooya Jannaty, Jingyi Jin, Seung Wook Kim, Gergely Klár, Grace Lam, Shiyi Lan, Laura Leal-Taixe,
Anqi Li, Zhaoshuo Li, Chen-Hsuan Lin, Tsung-Yi Lin, Huan Ling, Ming-Yu Liu, Xian Liu, Alice Luo, Qianli
Ma, Hanzi Mao, Kaichun Mo, Arsalan Mousavian, Seungjun Nah, Sriharsha Niverty, David Page, Despoina
Paschalidou, Zeeshan Patel, Lindsey Pavao, Morteza Ramezanali, Fitsum Reda, Xiaowei Ren, Vasanth Rao Naik
Sabavat, Ed Schmerling, Stella Shi, Bartosz Stefaniak, Shitao Tang, Lyne Tchapmi, Przemek Tredak, Wei-Cheng
Tseng, Jibin Varghese, Hao Wang, Haoxiang Wang, Heng Wang, Ting-Chun Wang, Fangyin Wei, Xinyue Wei,
Jay Zhangjie Wu, Jiashu Xu, Wei Yang, Lin Yen-Chen, Xiaohui Zeng, Yu Zeng, Jing Zhang, Qinsheng Zhang,
Yuxuan Zhang, Qingqing Zhao, and Artur Zolkowski. Cosmos world foundation model platform for physical
ai. _arXiv preprint arXiv:2501.03575_, 2025.

[2] Shuai Bai, Yuxuan Cai, Ruizhe Chen, Keqin Chen, Xionghui Chen, Zesen Cheng, Lianghao Deng, Wei Ding,

Chang Gao, Chunjiang Ge, Wenbin Ge, Zhifang Guo, Qidong Huang, Jie Huang, Fei Huang, Binyuan Hui,
Shutong Jiang, Zhaohai Li, Mingsheng Li, Mei Li, Kaixin Li, Zicheng Lin, Junyang Lin, Xuejing Liu, Jiawei Liu,
Chenglong Liu, Yang Liu, Dayiheng Liu, Shixuan Liu, Dunjie Lu, Ruilin Luo, Chenxu Lv, Rui Men, Lingchen
Meng, Xuancheng Ren, Xingzhang Ren, Sibo Song, Yuchong Sun, Jun Tang, Jianhong Tu, Jianqiang Wan, Peng
Wang, Pengfei Wang, Qiuyue Wang, Yuxuan Wang, Tianbao Xie, Yiheng Xu, Haiyang Xu, Jin Xu, Zhibo Yang,
Mingkun Yang, Jianxin Yang, An Yang, Bowen Yu, Fei Zhang, Hang Zhang, Xi Zhang, Bo Zheng, Humen Zhong,
Jingren Zhou, Fan Zhou, Jing Zhou, Yuanzhi Zhu, and Ke Zhu. Qwen3-vl technical report. _arXiv_ _preprint_
_arXiv:2511.21631_, 2025.

[3] Tim Brooks, Aleksander Holynski, and Alexei A Efros. Instructpix2pix: Learning to follow image editing

instructions. In _2023 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)_, pp. 18392–18402.
IEEE, 2023.

[4] ByteDance Seed. "seedream 4.5", 2026. [URL https://seed.bytedance.com/en/seedream4_5.](https://seed.bytedance.com/en/seedream4_5) Accessed: 2026-05
14.

[5] ByteDance Seed. "seedream 5.0 lite", 2026. [URL https://seed.bytedance.com/en/seedream5_0_lite.](https://seed.bytedance.com/en/seedream5_0_lite)

[6] ByteDance Seed. "seedream 5.0 pro", 2026. [URL https://seed.bytedance.com/en/seedream5_0_pro.](https://seed.bytedance.com/en/seedream5_0_pro)

[7] Huanqia Cai, Sihan Cao, Ruoyi Du, Peng Gao, Aiming Hao, Steven Hoi, Zhaohui Hou, Shijie Huang, Dengyang

Jiang, Yuming Jiang, et al. Z-image: An efficient image generation foundation model with single-stream
diffusion transformer. _arXiv preprint arXiv:2511.22699_, 2025.

[8] Qi Cai, Jingwen Chen, Yang Chen, Yehao Li, Fuchen Long, Yingwei Pan, Zhaofan Qiu, Yiheng Zhang, Fengbin
