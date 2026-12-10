[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# References part 2 (Guo through OpenAI author block)
**In one sentence:** This chunk is a bibliography block listing references cited by QDA, from the Guo et al. author list through the start of the OpenAI et al. author list, with venues, years, pages/DOIs, and URLs where given.
## Key points
- The block is references only: it states no method, result, or claim beyond publication details of cited works.
- It lists a Guo, D., Yang, D., Zhang, H., et al. entry with a long author list (no title/venue visible in this chunk).
- It cites reasoning-evaluation works: "A sober look at progress in language model reasoning: Pitfalls and paths to reproducibility" (COLM, 2025) and LiveCodeBench (2025).
- It cites agent/systems works: "AI agents that matter" (TMLR, 2025), AlphaEvolve (arXiv:2506.13131, 2025), PagedAttention (SOSP, 2023), and a massive-parallel hyperparameter-tuning system (MLSys, 2020).
- It cites quantization works including QServe (MLSys, 2025), SpinQuant (ICLR, 2025b), AWQ (MLSys, 2024b), DuQuant (NeurIPS, 2024a), ParoQuant (ICLR, 2026), AMQ (EMNLP 2025, pp. 35532–35550), PV-Tuning (NeurIPS, 2024), FP8 formats (arXiv:2209.05433, 2022), and accuracy-performance trade-offs in LLM quantization (ACL 2025, pp. 26872–26886).
- It cites reasoning-model quantization studies: "Quantization hurts reasoning? An empirical study on quantized reasoning models" (COLM, 2025a), "Quantization inflates reasoning: Token inflation as a hidden cost of low-bit reasoning models" (EMNLP 2026, pp. 46880–46894), and "Quantized reasoning models think they need to think longer, but they do not" (NeurIPS, 2026).
- It cites tool/model artifacts: llama.cpp perplexity KL-divergence tool (PR #5076, merged 2024-01-22), NVIDIA Model Optimizer (GitHub, 2024), GLM-5.3-Flash-NVFP4 (Hugging Face, 2026a), ModelOpt agent skills quant-recipe-search (GitHub, 2026b), Kimi Linear (arXiv:2510.26692, 2025), and an LLM-agent post-training recipe-optimization preprint (arXiv:2610.18572, 2026).
---
## Bibliography entries in this chunk
**Covers:** chunk 10-guo-d-yang-d-zhang-h (references block, Guo author list through OpenAI author list start)

| Cited work (as printed) | Publication details in chunk |
|---|---|
| Guo, D., Yang, D., Zhang, H., et al. (long author list) | Author list only visible in chunk; title/venue not legible here |
| Prabhu, A., Bethge, M., et al. — "A sober look at progress in language model reasoning: Pitfalls and paths to reproducibility" | In COLM, 2025 |
| Jain, N., Han, K., Gu, A., et al. — "LiveCodeBench: Holistic and contamination free evaluation of large language models for code" | In International Conference on Learning Representations, 2025 (as printed) |
| Kapoor, S., Stroebl, B., Siegel, Z. S., Nadgir, N., Narayanan, A. — "AI agents that matter" | TMLR, 2025 |
| Kawrakow, I. — "llama.cpp perplexity tool: KL divergence to the full-precision model (--kl-divergence)" | https://github.com/ggml-org/llama.cpp/pull/5076, 2024; merged 2024-01-22; docs at https://github.com/ggml-org/llama.cpp/blob/master/tools/perplexity/README.md |
| Kimi Team et al. — "Kimi Linear: An expressive, efficient attention architecture" | arXiv preprint arXiv:2510.26692, 2025 |
| Kurtic, E., Marques, A. N., Pandit, S., Kurtz, M., Alistarh, D. — "'Give me BF16 or give me death'? Accuracy-Performance trade-offs in LLM quantization" | In ACL, pp. 26872–26886, 2025; doi: 10.18653/v1/2025.acl-long.1304 |
| Kwon, W., Li, Z., Zhuang, S., Sheng, Y., Zheng, L., Yu, C. H., Gonzalez, J. E., Zhang, H., Stoica, I. — "Efficient memory management for large language model serving with PagedAttention" | In SOSP, 2023 |
| Lee, S., Woo, S.-t., Jin, J.-g., Lee, C., Park, E. — "AMQ: Enabling AutoML for mixed-precision weight-only quantization of large language models" | In Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing, pp. 35532–35550; doi: 10.18653/v1/2025.emnlp-main.1799; URL https://aclanthology.org/2025.emnlp-main.1799/ |
| Li, L., Jamieson, K., Rostamizadeh, A., Gonina, E., Bentzur, J., Hardt, M., Recht, B., Talwalkar, A. — "A system for massively parallel hyperparameter tuning" | In MLSys, 2020 |
| Lian, X., Krichene, W., Huang, B., Tanaka, M., Ruwase, O., Zhang, L., Zhang, M. — "Quantization inflates reasoning: Token inflation as a hidden cost of low-bit reasoning models" | In EMNLP, pp. 46880–46894, 2026; doi: 10.18653/2026.emnlp-main.2059 |
| Liang, Y., Chen, H., Han, S., Liu, Z. — "ParoQuant: Pairwise rotation quantization for efficient reasoning LLM inference" | In ICLR, 2026 |
| Lin, H., Xu, H., Wu, Y., Cui, J., Zhang, Y., Mou, L., Song, L., Sun, Z., Wei, Y. — "DuQuant: Distributing outliers via dual transformation makes stronger quantized LLMs" | In NeurIPS, 2024a |
| Lin, J., Tang, J., Tang, H., Yang, S., Chen, W.-M., Wang, W.-C., Xiao, G., Dang, X., Gan, C., Han, S. — "AWQ: Activation-aware weight quantization for on-device LLM compression and acceleration" | In MLSys, 2024b |
| Lin, Y., Tang, H., Yang, S., Zhang, Z., Xiao, G., Gan, C., Han, S. — "QServe: W4A8KV4 quantization and system co-design for efficient LLM serving" | In MLSys, 2025 |
| Liu, R., Sun, Y., Zhang, M., Bai, H., Yu, X., Yu, T., Yuan, C., Hou, L. — "Quantization hurts reasoning? An empirical study on quantized reasoning models" | In COLM, 2025a |
| Liu, R., Tang, B., Jiang, L., Umenberger, J., Guo, Y. — "LLM agents for automated post-training via structured recipe optimization" | arXiv preprint arXiv:2610.18572, 2026 |
| Liu, Z., Zhao, C., Fedorov, I., Soran, B., Choudhary, D., Krishnamoorthi, R., Chandra, V., Tian, Y., Blankevoort, T. — "SpinQuant: LLM quantization with learned rotations" | In ICLR, 2025b |
| Lotfi, S., Kirichenko, P., Li, S., Liu, Z. — "Quantized reasoning models think they need to think longer, but they do not" | In NeurIPS, 2026 |
| Malinovskii, V., Mazur, D., Ilin, I., Kuznedelev, D., Burlachenko, K., Yi, K., Alistarh, D., Richtárik, P. — "PV-Tuning: Beyond straight-through estimation for extreme LLM compression" | In NeurIPS, 2024 |
| Micikevicius, P. et al. — "FP8 formats for deep learning" | arXiv preprint arXiv:2209.05433, 2022 |
| Novikov, A. et al. — "AlphaEvolve: A coding agent for scientific and algorithmic discovery" | arXiv preprint arXiv:2506.13131, 2025 |
| NVIDIA — "NVIDIA Model Optimizer" | https://github.com/NVIDIA/Model-Optimizer, 2024 |
| NVIDIA — "GLM-5.3-Flash-NVFP4" | Hugging Face, https://huggingface.co/nvidia/GLM-5.3-Flash-NVFP4, 2026a |
| NVIDIA — "ModelOpt agent skills: quant-recipe-search" | https://github.com/NVIDIA/Model-Optimizer/tree/main/plugins/modelopt/skills/quant-recipe-search, 2026b |
| OpenAI, Agarwal, S., Ahmad, L., Ai, J., Altman, S., et al. | Author list only — entry is cut off at the end of this chunk |

## Verbatim quotes
**Covers:** exact titles/strings as printed in the chunk

- "'Give me BF16 or give me death'? Accuracy-Performance trade-offs in LLM quantization."
- "Quantization inflates reasoning: Token inflation as a hidden cost of low-bit reasoning models."
- "Quantization hurts reasoning? An empirical study on quantized reasoning models."
- "Quantized reasoning models think they need to think longer, but they do not."
- "LiveCodeBench: Holistic and contamination free evaluation of large language models for code."
- "A sober look at progress in language model reasoning: Pitfalls and paths to reproducibility."
