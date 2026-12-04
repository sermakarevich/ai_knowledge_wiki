[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Related Work and References
**In one sentence:** This chunk lists references [3]–[36] covering R1-Zero-like training analysis, RLHF frameworks, math benchmarks, RL-at-scale systems, and memory-efficient training methods, plus the start of Appendix A on gradient-retention theory.
## Key points
- References [3] and [4] cite 2025 Conference on Language Modeling works on R1-Zero-like training and zero-RL for open base models.
- Reference [5] cites LoGRA (arXiv:2610.06647, 2026) on scaling LLM RL with low-rank gradient sketches.
- References [6]–[8] cite LoRA (ICLR 2022), GaLore (ICML 2024, pages 61121–61143), and Flora (ICML 2024, pages 17554–17571).
- References [14]–[17] list RL alignment frameworks: OAT (github.com/sail-sg/oat, 2024), HybridFlow (EuroSys 2025), OpenRLHF (EMNLP 2025 demos), and TRL (huggingface/trl, 2020).
- References [18]–[20] cite Qwen2.5-Math (arXiv:2409.12122, 2024), Qwen3.8-27B model card (2026), and the MATH dataset (NeurIPS Datasets and Benchmarks 2021).
- References [21]–[26] cite RL/reasoning systems ExGRPO, RePO, process RL through implicit rewards, GPG, DAPO, and Thinker.
- References [27]–[32] cite memory-efficient training works: QLoRA, CompAct, explained variance adaptation, PRAC, FlashOptim, and error-diffusion binary-weight training.
- Appendix A sets up theory with N total batch tokens, stacked activations X in R^(N×k), output gradients Γ in R^(N×d), and weight gradient G = Γ⊤X in R^(d×k).
---
## References [3]–[13]
**Covers:** Reference entries [3] through [13], pages 11–12

| Ref | Work | Venue / ID |
|---|---|---|
| [3] | Liu et al., Understanding R1-Zero-Like Training: A Critical Perspective | Conference on Language Modeling, 2025, openreview.net/forum?id=5PAF7PAY2Y |
| [4] | Zeng et al., SimpleRL-Zoo | Conference on Language Modeling, 2025, openreview.net/forum?id=vSMCBUgrQj |
| [5] | Zhang et al., LoGRA: Scaling LLM Reinforcement Learning with Low-Rank Gradient Sketches | arXiv:2610.06647, 2026 |
| [6] | Hu et al., LoRA: Low-rank adaptation of large language models | ICLR 2022 |
| [7] | Zhao et al., GaLore: Memory-Efficient LLM Training by Gradient Low-Rank Projection | ICML 2024, pages 61121–61143 |
| [8] | Hao et al., Flora: Low-Rank Adapters Are Secretly Gradient Compressors | ICML 2024, pages 17554–17571 |
| [9] | Kingma and Ba, Adam: A method for stochastic optimization | ICLR 2015 |
| [10] | Halko et al., Finding structure with randomness | SIAM Review, 53(2):217–288, 2011 |
| [11] | Zamirai et al., Revisiting BFloat16 training | arXiv:2010.06192, 2020 |
| [12] | Micikevicius et al., Mixed Precision Training | ICLR 2018 |
| [13] | Gupta et al., Deep Learning with Limited Numerical Precision | ICML 2015, pages 1737–1746 |

## References [14]–[26]
**Covers:** Reference entries [14] through [26], pages 11–12

| Ref | Work | Venue / ID |
|---|---|---|
| [14] | Liu et al., OAT: A research-friendly framework for LLM online alignment | https://github.com/sail-sg/oat, 2024 |
| [15] | Sheng et al., HybridFlow: A Flexible and Efficient RLHF Framework | EuroSys 2025, pages 1279–1297 |
| [16] | Hu et al., OpenRLHF | EMNLP 2025 System Demonstrations, pages 656–666 |
| [17] | von Werra et al., TRL: Transformers Reinforcement Learning | https://github.com/huggingface/trl, 2020 |
| [18] | Yang et al., Qwen2.5-Math Technical Report | arXiv:2409.12122, 2024 |
| [19] | Qwen Team, Qwen3.8-27B model card | huggingface.co/Qwen/Qwen3.8-27B, 2026 |
| [20] | Hendrycks et al., Measuring mathematical problem solving with the MATH dataset | NeurIPS Datasets and Benchmarks Track, 2021 |
| [21] | Zhan et al., ExGRPO: Learning to Reason from Experience | ICLR 2026, openreview.net/forum?id=701tjQXWVk |
| [22] | Li et al., RePO: Replay-Enhanced Policy Optimization | arXiv:2506.09340, 2025 |
| [23] | Cui et al., Process reinforcement through implicit rewards | TMLR 2026, ISSN 2835-8856 |
| [24] | Chu et al., GPG: A Simple and Strong Reinforcement Learning Baseline for Model Reasoning | ICLR 2026, pages 59637–59659 |
| [25] | Yu et al., DAPO: An Open-Source LLM Reinforcement Learning System at Scale | NeurIPS 2025 |
| [26] | Chung et al., Thinker: Learning to Think Fast and Slow | NeurIPS 2025 |

## References [27]–[36]
**Covers:** Reference entries [27] through [36], page 12

| Ref | Work | Venue / ID |
|---|---|---|
| [27] | Dettmers et al., QLoRA: Efficient Finetuning of Quantized LLMs | NeurIPS 2023, pages 10088–10115 |
| [28] | Shamshoum et al., CompAct: Compressed activations for memory-efficient LLM training | NAACL 2025 (Vol. 1: Long Papers), pages 1511–1524 |
| [29] | Paischer et al., Parameter efficient fine-tuning via explained variance adaptation | NeurIPS 2025, Vol. 38, pages 46215–46267 |
| [30] | Li et al., PRAC: Principal-random subspace for LLM activation compression and memory-efficient training | ICML 2026, Vol. 306, pages 72331–72349 |
| [31] | Gonzalez Ortiz et al., FlashOptim: Optimizers for memory-efficient training | ICML 2026, Vol. 306, pages 36180–36196 |
| [32] | Bonin, Error Diffusion Replaces Latent Weights | arXiv:2610.34566, 2026 |
| [33] | Lightman et al., Let's verify step by step | ICLR 2024 |
| [34] | Lewkowycz et al., Solving Quantitative Reasoning Problems with Language Models | NeurIPS 2022, pages 3843–3857 |
| [35] | He et al., OlympiadBench | ACL 2024 (Vol. 1: Long Papers), pages 3828–3850 |
| [36] | Kwon et al., Efficient memory management for large language model serving with PagedAttention | SOSP 2023 |

## Appendix A — Theoretical Analysis (opening)
**Covers:** Appendix A through Proposition 1 proof, pages 12–13

Setup verbatim from chunk:

> "Throughout this appendix, let N denote the total number of tokens in a batch. Stacking the layer activations row by row into X ∈ RN ×k and the corresponding output gradients into matching rows of Γ ∈ RN ×d gives the layer weight gradient G = Γ⊤ X ∈ Rd×k."

Key statements present in the chunk:
- Section A.1 is titled "Bounds on the Retention Ratio".
- Proposition 1 proof: with P = QQ⊤ in R^(k×k), tr(P) = r gives E[P] = (r/k)I_k, and E[‖GQ‖²_F] = (r/k)‖G‖²_F.
- "The same r/k retention ratio holds in expectation for orthogonal projection onto the span of LoGRA's random sign matrix, conditional on full rank."
- Proposition 2 proof begins with P = QQ⊤ and complementary projectors P and I_k − P, but the chunk cuts off mid-proof.
