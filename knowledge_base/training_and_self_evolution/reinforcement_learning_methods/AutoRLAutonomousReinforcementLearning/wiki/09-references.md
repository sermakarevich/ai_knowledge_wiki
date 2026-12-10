> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]

# References (tail) and Appendix opening

**In one sentence:** This chunk is the tail of the AutoRL reference list (pages 16–17) plus the opening of Appendix A.1, listing cited works and the first training-data reproducibility details.

## Key points
- The chunk opens mid-citation with Hong Liu, Jiaqi Zhang, Chao Wang, et al., "Scaling embeddings outperforms scaling experts in language models," arXiv:2601.21204 (2026).
- It cites Qiying Yu et al., "DAPO: An open-source LLM reinforcement learning system at scale," arXiv:2503.14476 (2025).
- Math evaluation sources listed include the MAA American Invitational Mathematics Examination (2024–2025, accessed November 8, 2026), the MathArena HMMT February 2025 dataset, and the ByteDance Seed BeyondAIME dataset (2025, accessed November 8, 2026).
- Language and code benchmarks cited include MMLU-Pro (arXiv:2406.01574, 2024), GPQA (arXiv:2311.12022, 2023), program synthesis with LLMs (arXiv:2108.07732, 2021), and LiveCodeBench (arXiv:2403.07974, 2024).
- Model and tooling references include OpenAI GPT-6.1 Sol model docs (2026a, accessed November 9, 2026), Z.ai GLM-5.2 docs (2026, accessed November 9, 2026), and OpenAI Codex CLI repository (2026b, accessed November 9, 2026).
- Autonomous-research and multi-agent related citations include Agent Laboratory (arXiv:2501.04227, 2025), R&D-Agent (arXiv:2505.14738, 2025b), AI-Researcher (arXiv:2505.18705, 2025a), MLGym (arXiv:2502.14499, 2025), AIRS-Bench (arXiv:2602.06855, 2026), AI Scientist-v2 (arXiv:2504.08066, 2025), ImproveAnyTask (arXiv:2610.06347, 2026), AutoLLMResearch (arXiv:2605.11518, 2026), AutoGen (arXiv:2308.08155, 2023), and MetaGPT (arXiv:2308.00352, 2023).
- Appendix A.1 ("Task Configurations and Reproducibility") states Table 4 lists detailed initial recipes and training-dataset sizes: both Qwen experiments use 17,390 DAPO-Math-17K examples after removing prompts longer than 1,024 tokens; 9,340 private LongCat-Flash-Lite mathematical reasoning problems (mainly combinatorics and geometry, plus number theory, analysis, probability); and a coding-agent training dataset of 700+ repository-level tasks with executable tests.

---

## Reference entries (pages 16–17, verbatim details)

**Covers:** reference list tail, AutoRL pp. 16–17

| Cited work (as given in chunk) | Identifier / venue / access note |
|---|---|
| Hong Liu, Jiaqi Zhang, Chao Wang, et al. Scaling embeddings outperforms scaling experts in language models | arXiv:2601.21204, 2026; URL https://arxiv.org/abs/2601.21204v2 |
| Qiying Yu, Zheng Zhang, Ruofei Zhu, et al. DAPO: An open-source LLM reinforcement learning system at scale | arXiv:2503.14476, 2025; URL https://arxiv.org/abs/2503.14476 |
| Mathematical Association of America. American invitational mathematics examination. MAA Invitational Competitions, 2024–2025 | 2024 and 2025 competition problems; accessed November 8, 2026 |
| MathArena. HMMT february 2025 | Dataset, 2025; https://huggingface.co/datasets/MathArena/hmmt_feb_2025 |
| ByteDance Seed. BeyondAIME: Advancing math reasoning evaluation beyond high school olympiads | Dataset, 2025; accessed November 8, 2026 |
| Thang Luong, Dawsen Hwang, Hoang H. Nguyen, et al. Towards robust mathematical reasoning | Proc. of the 2025 Conf. on Empirical Methods in Natural Language Processing, 2025 |
| Yubo Wang, Xueguang Ma, Ge Zhang, et al. MMLU-Pro | arXiv:2406.01574, 2024 |
| David Rein, Betty Li Hou, Asa Cooper Stickland, et al. GPQA: A graduate-level google-proof Q&A benchmark | arXiv:2311.12022, 2023 |
| Jacob Austin, Augustus Odena, Maxwell Nye, et al. Program synthesis with large language models | arXiv:2108.07732, 2021 |
| Naman Jain, King Han, Alex Gu, et al. LiveCodeBench | arXiv:2403.07974, 2024 |
| OpenAI. GPT-6.1 Sol model. OpenAI API documentation, 2026a | Accessed November 9, 2026 |
| Z.ai. GLM-5.2. Developer documentation, 2026 | Accessed November 9, 2026 |
| OpenAI. Codex CLI, 2026b | Software repository; accessed November 9, 2026 |
| Samuel Schmidgall et al. Agent Laboratory: Using LLM Agents as Research Assistants | arXiv:2501.04227, 2025 |
| Xu Yang et al. R&D-Agent: An LLM-Agent Framework Towards Autonomous Data Science | arXiv:2505.14738, 2025b |
| Jiabin Tang et al. AI-Researcher: Autonomous Scientific Innovation | arXiv:2505.18705, 2025a |
| Deepak Nathani et al. MLGym: A New Framework and Benchmark for Advancing AI Research Agents | arXiv:2502.14499, 2025 |
| Alisia Lupidi et al. AIRS-Bench: a Suite of Tasks for Frontier AI Research Science Agents | arXiv:2602.06855, 2026 |
| Yutaro Yamada et al. The AI Scientist-v2: Workshop-Level Automated Scientific Discovery via Agentic Tree Search | arXiv:2504.08066, 2025 |
| Xingbo Yao et al. ImproveAnyTask: An Autonomous Post-Training Harness for Iterative Model Self-Improvement | arXiv:2610.06347, 2026 |
| Taicheng Guo et al. AutoLLMResearch: Training Research Agents for Automating LLM Experiment Configuration | arXiv:2605.11518, 2026 |
| Qingyun Wu et al. AutoGen: Enabling Next-Gen LLM Applications via Multi-Agent Conversation | arXiv:2308.08155, 2023 |
| Sirui Hong et al. MetaGPT: Meta Programming for A Multi-Agent Collaborative Framework | arXiv:2308.00352, 2023 |
| Shengji Tang et al. Open-source llms collaboration beats closed-source llms: A scalable multi-agent system | arXiv:2507.14200, 2025b |
| Shengji Tang et al. Beyond gemini-3-pro: Revisiting llm routing and aggregation at scale | arXiv:2601.01330, 2026 |
| Wujiang Xu et al. A-MEM: Agentic Memory for LLM Agents | arXiv:2502.12110, 2025 |
| Qizheng Zhang et al. Agentic Context Engineering: Evolving Contexts for Self-Improving Language Models | arXiv:2510.04618, 2025b |
| Hyunji Lee et al. MINTEval: Evaluating Memory under Multi-Target Interference in Long-Horizon Agent Systems | arXiv:2605.18565, 2026 |
| Yifan Zhang et al. Agora: Git as Shared Memory for Collective AutoResearch | arXiv:2609.18094, 2026 |
| Zihao Zhao et al. When Debate Helps: Proposal Supply and Verification-Aware Readout in Multi-Agent Reasoning | arXiv:2610.04686, 2026 |
| Blaž Bertalanič and Carolina Fortuna. The Cost of Consensus: Isolated Self-Correction Prevails Over Unguided Homogeneous Multi-Agent Debate | arXiv:2605.00914, 2026 |
| Zichen Liu, Changyu Chen, Wenjun Li, et al. Understanding R1-Zero-like training: A critical perspective | arXiv:2503.20783, 2025 |
| Ilya Loshchilov and Frank Hutter. Decoupled weight decay regularization | International Conference on Learning Representations, 2019 |
| Mohammad Shoeybi et al. Megatron-LM: Training multi-billion parameter language models using model parallelism | arXiv:1909.08053, 2019 |
| Woosuk Kwon et al. Efficient memory management for large language model serving with PagedAttention | Proc. of the 29th Symposium on Operating Systems Principles, 2023 |
| William S. Zwicker. Introduction to the theory of voting. In Handbook of Computational Social Choice, pages 23–56 | Cambridge University Press, 2016 |

## Appendix A.1 opening — task configurations and reproducibility

**Covers:** Appendix A, section A.1 opening (chunk lines 117–124)

- Verbatim framing: "Table 4 lists the detailed initial recipes and size of the training dataset."
- "Both Qwen experiments use 17,390 DAPO-Math-17K examples after removing prompts longer than 1,024 tokens."
- "The 9,340 private LongCat-Flash-Lite mathematical reasoning problems mainly cover combinatorics and geometry, with additional problems in number theory, analysis, and probability."
- "The coding-agent training dataset contains 700+ repository-level tasks with executable tests."
- "Coding-agent progress is evaluated on SWE-related tasks."
- "The Qwen evaluations additionally measure performance on general-knowledge and coding benchmarks."

**Covers:** reference-list tail pp. 16–17 + Appendix A.1 opening (chunk 09-hong-liu-jiaqi-zhang-chao-wang)
