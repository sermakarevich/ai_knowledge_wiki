> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# References
**In one sentence:** This section is the paper's bibliography, listing the prior works on efficient attention, state-space and hybrid models, distillation, benchmarks, and infrastructure that the paper builds on and compares against.
## Key points
- The bibliography cites sparse and recall-focused sequence modeling works including Raven (2026), Zoology (2023a), and simple linear attention balancing recall-throughput tradeoff (2024).
- It cites attention variants and efficiency methods including GQA (2023), Performers (2021), linear attention/Transformers are RNNs (2020), gated linear attention (2023), Gated Delta Networks (2024a), and Hedgehog/Porcupine (2024).
- It cites state-space and hybrid architectures including Mamba (2024), Mamba-3 (2026), Llamba (2025a), Jamba (2024), Zamba (2024), Samba (2024), Hymba (2024), Nemotron-H (2025), and Kimi Linear (2025).
- It cites distillation and hybrid-conversion works including Transformers to SSMs (2025b), Mamba in the Llama (2024), Retrieval-aware distillation for transformer-SSM hybrids (2026), and Thinking slow, fast (2025).
- It cites KV-cache and long-context inference works including Ada-KV (2024), SnapKV (2024), H2O (2023), attention sinks (2023), DuoAttention (2024), YOCO/You only cache once (2024), Native Sparse Attention (2025), and Mixture of Block Attention/MoBA (2025).
- It cites evaluation benchmarks and datasets including PIQA (2020), ARC (2018), DROP (2019), TriviaQA (2017), Natural Questions (2019), HellaSwag (2019), HotpotQA (2018), LAMBADA (2016), and Ruler (2024).
- It cites optimization and systems infrastructure including FlashAttention (2022), FlashAttention-4 (2026), Triton (2019), Adam (2015), LoRA (2022), RoFormer (2021), and SlimPajama 627B-token dataset (2023).
---
## References list
**Covers:** Bibliography entries backing the paper (reference list, minimal synthesis)

The chunk contains only bibliography entries (pp. 21–25 in the parsed text); no results, mechanisms, or figures are introduced here.

| Cited work (as listed) | Year / venue |
|---|---|
| Afzal et al. Raven: High-recall sequence modeling with sparse memory routing | 2026, https://arxiv.org/abs/2607.25357 |
| Ainslie et al. GQA: Training generalized multi-query transformer models from multi-head checkpoints | 2023, https://arxiv.org/abs/2305.13245 |
| Arora et al. Zoology: Measuring and improving recall in efficient language models | 2023a, https://arxiv.org/abs/2312.04927 |
| Arora et al. Language models enable simple systems for generating structured views of heterogeneous data lakes | 2023b, arXiv:2304.09433 |
| Arora et al. Simple linear attention language models balance the recall-throughput tradeoff | 2024, arXiv:2402.18668 |
| Behrouz et al. Memory caching: RNNs with growing memory | 2026, https://arxiv.org/abs/2602.24281 |
| Beltagy et al. Longformer: The long-document transformer | 2020, arXiv:2004.05150 |
| Bengio et al. Estimating or propagating gradients through stochastic neurons for conditional computation | 2013 |
| Bick et al. Llamba: Scaling distilled recurrent models for efficient language processing | 2025a, https://arxiv.org/abs/2502.14458 |
| Bick et al. Transformers to SSMs: Distilling quadratic knowledge to subquadratic models | 2025b, https://arxiv.org/abs/2408.10189 |
| Bick et al. Understanding the skill gap in recurrent language models: The role of the gather-and-aggregate mechanism | 2025c, https://arxiv.org/abs/2504.18574 |
| Bick et al. Retrieval-aware distillation for transformer-SSM hybrids | 2026, https://arxiv.org/abs/2602.11374 |
| Bisk et al. PIQA: Reasoning about physical commonsense in natural language, AAAI vol. 34, pp. 7432–7439 | 2020 |
| Blakeman et al. Nvidia Nemotron 3: Efficient and open intelligence | 2025, arXiv:2512.20856 |
| Choromanski et al. Rethinking attention with Performers, ICLR | 2021 |
| Clark et al. Think you have solved question answering? Try ARC, the AI2 reasoning challenge | 2018, arXiv:1803.05457 |
| Dao and Gu. Transformers are SSMs: Generalized models and efficient algorithms through structured state space duality, ICML | 2024 |
| Dao et al. FlashAttention: Fast and memory-efficient exact attention with IO-awareness | 2022 |
| DeepSeek-AI. DeepSeek-V3.2: Pushing the frontier of open large language models | 2025, https://arxiv.org/abs/2512.02556 |
| DeepSeek-AI et al. DeepSeek-V2: A strong, economical, and efficient mixture-of-experts language model | 2024, https://arxiv.org/abs/2405.04434 |
| Deng and Lindauer. Neural attention search | 2025, https://arxiv.org/abs/2502.13251 |
| Dong et al. Hymba: A hybrid-head architecture for small language models | 2024, https://arxiv.org/abs/2411.13676 |
| Dua et al. DROP: A reading comprehension benchmark requiring discrete reasoning over paragraphs, NAACL-HLT | 2019 |
| Dubey et al. The Llama 3 herd of models | 2024, arXiv:2407.21783 |
| Feng et al. Ada-KV: Optimizing KV cache eviction by adaptive budget allocation for efficient LLM inference | 2024, https://arxiv.org/abs/2407.11550 |
| Gao et al. A framework for few-shot language model evaluation | 07 2024, https://zenodo.org/records/12608602 |
| Glorioso et al. Zamba: A compact 7B SSM hybrid model | 2024, https://arxiv.org/abs/2405.16712 |
| Gu and Dao. Mamba: Linear-time sequence modeling with selective state spaces, COLM 2024 | 2024 |
| Guo et al. Log-linear attention | 2026, https://arxiv.org/abs/2506.04761 |
| Henry et al. Query-key normalization for transformers | 2020, arXiv:2010.04245 |
| Hsieh et al. Ruler: What's the real context size of your long-context language models? | 2024, https://arxiv.org/abs/2404.06654 |
| Hu et al. LoRA: Low-rank adaptation of large language models, ICLR | 2022 |
| Jelassi et al. Repeat after me: Transformers are better than state space models at copying | 2024, https://arxiv.org/abs/2402.01032 |
| Jiang et al. D-LLM: A token adaptive computing resource allocation strategy for large language models, NeurIPS | 2024 |
| Joshi et al. TriviaQA: A large scale distantly supervised challenge dataset for reading comprehension, ACL | 2017 |
| Katharopoulos et al. Transformers are RNNs: Fast autoregressive transformers with linear attention, ICML pp. 5156–5165 | 2020 |
| Kazemnejad et al. The impact of positional encoding on length generalization in transformers, NeurIPS 36: 24892–24928 | 2023 |
| Kimi Team et al. Kimi Linear: An expressive, efficient attention architecture | 2025, arXiv:2510.26692 |
| Kingma and Ba. Adam: A method for stochastic optimization, ICLR | 2015 |
| Kuratov et al. Babilong: Testing the limits of LLMs with long context reasoning-in-a-haystack, NeurIPS vol. 37, pp. 106519–106554 | 2024, https://arxiv.org/abs/2406.10149 |
| Kwiatkowski et al. Natural questions: A benchmark for question answering research, TACL 7:453–466 | 2019 |
| Lahoti et al. Mamba-3: Improved sequence modeling using state space principles, ICLR | 2026, https://arxiv.org/abs/2603.15569 |
| Li et al. Multi-mixer models: Flexible sequence modeling with shared representations | 2026, https://arxiv.org/abs/2605.28769 |
| Li et al. SnapKV: LLM knows what you are looking for before generation | 2024, https://arxiv.org/abs/2404.14469 |
| Lieber et al. Jamba: A hybrid transformer-mamba language model | 2024, arXiv:2403.19887 |
| Lin et al. Forgetting transformer: Softmax attention with a forget gate | 2025, arXiv:2503.02130 |
| Lu et al. MoBA: Mixture of block attention for long-context LLMs | 2025, https://arxiv.org/abs/2502.13189 |
| Lufkin et al. Hybrid associative memories | 2026, https://arxiv.org/abs/2603.22325 |
| Milakov and Gimelshein. Online normalizer calculation for softmax | 2018 |
| NVIDIA. Nemotron-H: A family of accurate and efficient hybrid mamba-transformer models | 2025, https://arxiv.org/abs/2504.03624 |
| Paliotta et al. Thinking slow, fast: Scaling inference compute with distilled reasoners | 2025, https://arxiv.org/abs/2502.20339 |
| Paperno et al. The LAMBADA dataset: Word prediction requiring a broad discourse context, ACL pp. 1525–1534 | 2016 |
| Qwen Team. Qwen3-next | 2025, https://qwen.ai/blog?id=qwen3-next |
| Rahimi and Recht. Random features for large-scale kernel machines, NeurIPS 20 | 2007 |
| Rajpurkar et al. Know what you don't know: Unanswerable questions for SQuAD | 2018, arXiv:1806.03822 |
| Raposo et al. Mixture-of-depths: Dynamically allocating compute in transformer-based language models | 2024 |
| Ren et al. Samba: Simple hybrid state space models for efficient unlimited context language modeling | 2024, https://arxiv.org/abs/2406.07522 |
| Sakaguchi et al. Winogrande: An adversarial Winograd schema challenge at scale, CACM 64(9):99–106 | 2021 |
| Sharma et al. DTRNet: Dynamic token routing network to reduce quadratic costs in transformers | 2025 |
| Shazeer. Fast transformer decoding: One write-head is all you need | 2019, https://arxiv.org/abs/1911.02150 |
| Shazeer. GLU variants improve transformer | 2020, arXiv:2002.05202 |
| Soboleva et al. SlimPajama: A 627B token cleaned and deduplicated version of RedPajama | June 2023, https://huggingface.co/datasets/cerebras/SlimPajama-627B |
| Su et al. RoFormer: Enhanced transformer with rotary position embedding | 2021, arXiv:2104.09864 |
| Sun et al. You only cache once: Decoder-decoder architectures for language models | 2024, https://arxiv.org/abs/2405.05254 |
| Tillet et al. Triton: an intermediate language and compiler for tiled neural network computations, MAPL pp. 10–19 | 2019 |
| Vaswani et al. Attention is all you need | 2023 (reprint listing of 1706.03762), https://arxiv.org/abs/1706.03762 |
| Wang et al. The mamba in the llama: Distilling and accelerating hybrid models | 2024, https://arxiv.org/abs/2408.15237 |
| Xiao et al. Efficient streaming language models with attention sinks | 2023 |
| Xiao et al. DuoAttention: Efficient long-context LLM inference with retrieval and streaming heads | 2024 |
| Yang et al. Qwen3 technical report | 2025, arXiv:2505.09388 |
| Yang et al. Gated linear attention transformers with hardware-efficient training | 2023, arXiv:2312.06635 |
| Yang et al. Gated delta networks: Improving mamba2 with delta rule | 2024a, arXiv:2412.06464 |
| Yang et al. Parallelizing linear transformers with the delta rule over sequence length | 2024b, arXiv:2406.06484 |
| Yang et al. HotpotQA: A dataset for diverse, explainable multi-hop question answering, EMNLP | 2018 |
| Yuan et al. Native sparse attention: Hardware-aligned and natively trainable sparse attention | 2025 |
| Zadouri et al. FlashAttention-4: Algorithm and kernel pipelining co-design for asymmetric hardware scaling | 2026, https://arxiv.org/abs/2603.05451 |
| Zellers et al. HellaSwag: Can a machine really finish your sentence? ACL | 2019 |
| Zhang et al. The hedgehog & the porcupine: Expressive linear attentions with softmax mimicry | 2024, https://arxiv.org/abs/2402.04347 |
| Zhang et al. LoLCats: On low-rank linearizing of large language models | 2025, https://arxiv.org/abs/2410.10254 |
| Zhang et al. H2O: Heavy-hitter oracle for efficient generative inference of large language models | 2023, https://arxiv.org/abs/2306.14048 |

No figures are referenced by this chunk, so none are embedded.
