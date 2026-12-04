[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# References Part 2 and 700M Token-Efficiency Results
**In one sentence:** This chunk lists references [60]-[71] and reports that at 700M scale U-MoLT reaches OLMo3's 400B-token loss with 1.5× training and 1.7× validation token speedups plus per-domain gains across all 11 domains.
## Key points
- Figure 6 compares smoothed final-loop training CE and 11-domain mean validation CE from 80B to 400B tokens for OLMo3-700M vs U-MoLT-700M.
- U-MoLT achieves a 1.5× input-token speedup on smoothed final-loop training CE with a final gap of 0.035.
- On 11-domain mean validation CE, U-MoLT reaches OLMo3's 400B loss at 232.8B tokens, a 1.7× speedup with a final gap of 0.045.
- Table 10 reports per-domain validation CE at 700M/400B, with speedups from 1.4× (Books) to 2.1× (ICE) and the largest CE drop on WikiText-103 (−0.074).
- Equal-domain mean improves from 2.598 (OLMo3) to 2.553 (U-MoLT), ∆CE −0.045, ∆PPL −4.40%, matched at 232.8B tokens for 1.7× speedup.
- Appendix A notes the paired 700M/400B run uses a separate 400B data split from Tables 4 and 5, so absolute CE values differ slightly with consistent relative gains.
- References [60]-[71] cover crowdsourced science questions, parallel loop/Jacobi/loop-memory/gated-delta work, HellaSwag, PonderLM-2, RMSNorm, loop residuals, mixture-of-depths attention, and looped latent reasoning.
---
## References [60]-[71]
**Covers:** reference list entries [60] through [71]

| # | Citation as in chunk |
|---|---|
| [60] | Johannes Welbl, Nelson F. Liu, and Matt Gardner. Crowdsourcing multiple choice science questions. In WNUT, 2017. |
| [61] | Bohong Wu, Mengzhao Chen, Xiang Luo, Shen Yan, Qifan Yu, Fan Xia, Tianqi Zhang, Hongrui Zhan, Zheng Zhong, Xun Zhou, Siyuan Qiao, and Xingyan Bin. Parallel loop transformer for efficient test-time computation scaling. arXiv:2510.24824, 2025. |
| [62] | Haoyi Wu and Kewei Tu. Layer-condensed KV cache for efficient inference of large language models. In ACL, 2024. |
| [63] | Haoyi Wu, Zhihao Teng, and Kewei Tu. Parallel continuous chain-of-thought with Jacobi iteration. In EMNLP, 2025. |
| [64] | Lele Yang, Muxi Diao, Zhonghao Yan, Jiankang Chen, Bin Wen, Tingting Gao, Wentao Zhang, Kongming Liang, Zhanyu Ma, and Weiran Xu. LooM: Loop-invariant memory for causal encoder–decoder language models. arXiv:2611.06835, 2026. |
| [65] | Songlin Yang, Jan Kautz, and Ali Hatamizadeh. Gated delta networks: Improving Mamba2 with delta rule. In ICLR, 2025. |
| [66] | Rowan Zellers, Ari Holtzman, Yonatan Bisk, Ali Farhadi, and Yejin Choi. HellaSwag: Can a machine really finish your sentence? In ACL, 2019. |
| [67] | Boyi Zeng, He Li, Shixiang Song, Yixuan Wang, Zitong Wang, Ziwei He, Xinbing Wang, and Zhouhan Lin. PonderLM-2: Pretraining LLM with latent thoughts in continuous space. In ICML, 2026. |
| [68] | Biao Zhang and Rico Sennrich. Root mean square layer normalization. In NeurIPS, 2019. |
| [69] | Xuanlei Zhao, Hailun Xu, Kai Wang, Yang Luo, Yingxuan Ren, Zirui Zhu, Yuxuan Lou, Kun Xu, Yan Wang, Kanchan Sarkar, and Yang You. Unlocking the power of loops in pretrained LLMs with loop residuals. arXiv:2611.31094, 2026. |
| [70] | Lianghui Zhu, Yuxin Fang, Bencheng Liao, Shijie Wang, Tianheng Cheng, Zilong Huang, Chen Chen, Lai Wei, Yutao Zeng, Ya Wang, Yi Lin, Yu Li, and Xinggang Wang. Mixture-of-depths attention. arXiv:2603.15619, 2026. |
| [71] | Rui-Jie Zhu, Zixuan Wang, Kai Hua, Tianyu Zhang, Ziniu Li, Haoran Que, Boyi Wei, Zixin Wen, Fan Yin, He Xing, Lu Li, Jiajun Shi, Kaijing Ma, Shanda Li, Taylor Kergan, Andrew Smith, Xingwei Qu, Mude Hui, Bohong Wu, Qiyang Min, Hongzhi Huang, Xun Zhou, Wei Ye, Jiaheng Liu, Jian Yang, Yunfeng Shi, Chenghua Lin, Enduo Zhao, Tianle Cai, Ge Zhang, Wenhao Huang, Yoshua Bengio, and Jason Eshraghian. Scaling latent reasoning via looped language models. arXiv:2510.25741, 2025. |

## Figure 6: Training and validation token efficiency at 700M scale
**Covers:** Figure 6, 80B to 400B tokens, OLMo3-700M vs U-MoLT-700M

Verbatim caption from chunk:

> "Figure 6 Training and validation token efficiency at 700M scale from 80B to 400B tokens. The left panel plots smoothed final-loop training CE, sampled every 100 steps through step 95,300 with a 20-point moving average. The right panel plots the separate 11-domain mean validation CE curve. Teal arrows trace horizontally from OLMo3's final plotted CE to the matching U-MoLT curve, and gray arrows show the final CE gap. U-MoLT achieves a 1.5× input-token speedup on smoothed final-loop training CE with a final gap of 0.035. On 11-domain mean validation CE, U-MoLT reaches OLMo3's 400B loss at 232.8B tokens, yielding a 1.7× speedup and a final gap of 0.045."

Details:
- Left panel y-axis: Training CE Loss, range shown 2.25-2.45; x-axis: Tokens (Billions) 100-400.
- Right panel y-axis: Validation CE Loss, range shown 2.55-2.75; x-axis: Tokens (Billions) 100-400.

## Table 10: Per-domain validation CE and token speedup at 700M/400B
**Covers:** Table 10 header, metric definitions, and all 12 rows

Verbatim table note from chunk:

> "Table 10 Per-domain validation CE and token speedup at 700M scale and 400B tokens. Paired 11-domain run on a separate 400B data split from Table 5. Lower CE is better, and ∆CE and ∆PPL = 100[exp(∆CE) − 1] use unrounded values, giving the relative change in geometric mean perplexity on the equal-domain mean row. Match tokens is where U-MoLT reaches OLMo3's 400B CE. Speedup is 400.0B/Match tokens."

| Domain | OLMo3 CE | U-MoLT CE | ∆CE | ∆PPL (%) | Match tokens (B) | Speedup |
|---|---|---|---|---|---|---|
| C4 | 2.909 | 2.867 | −0.042 | −4.13% | 240.4 | 1.7× |
| Books | 2.774 | 2.729 | −0.045 | −4.38% | 277.1 | 1.4× |
| Common Crawl | 3.051 | 3.010 | −0.041 | −4.00% | 242.6 | 1.6× |
| peS2o | 2.157 | 2.122 | −0.035 | −3.49% | 239.2 | 1.7× |
| Reddit | 3.220 | 3.182 | −0.037 | −3.66% | 240.0 | 1.7× |
| Stack | 1.303 | 1.272 | −0.031 | −3.01% | 249.9 | 1.6× |
| Wiki | 2.536 | 2.493 | −0.044 | −4.27% | 250.5 | 1.6× |
| ICE | 2.893 | 2.832 | −0.061 | −5.87% | 187.9 | 2.1× |
| M2D2-S2ORC | 3.021 | 2.975 | −0.046 | −4.52% | 217.1 | 1.8× |
| Pile | 2.225 | 2.186 | −0.039 | −3.87% | 236.5 | 1.7× |
| WikiText-103 | 2.491 | 2.417 | −0.074 | −7.15% | 201.6 | 2.0× |
| Equal-domain mean | 2.598 | 2.553 | −0.045 | −4.40% | 232.8 | 1.7× |

## Appendix A: 700M/400B Convergence and Scaling Study
**Covers:** Section A / .1 Per-Domain Validation Trajectories intro paragraph

Verbatim text from chunk:

> "A 700M/400B Convergence and Scaling Study"
> "This appendix details the paired 700M/400B convergence and compute study in Section 4.3 across 11 periodic-evaluation domains (including Dolma Wiki). Because it uses a separate 400B data split from Tables 4 and 5, absolute CE values differ slightly from ln(PPL) in Table 5, with consistent relative gains across shared domains."

The chunk also contains axis labels for per-domain trajectory plots (C4, Books, Common Crawl, peS2o, Reddit, Stack, Wiki, ICE, M2D2-S2ORC, Pile, WikiText-103; Tokens (B) 100-400; OLMo3-700M vs U-MoLT-700M legend) but no extractable curve values beyond Figure 6 and Table 10 numbers above.
**Covers:** refs [60]-[71], Figure 6, Table 10, Appendix A intro (chunk pp. 23-25)
