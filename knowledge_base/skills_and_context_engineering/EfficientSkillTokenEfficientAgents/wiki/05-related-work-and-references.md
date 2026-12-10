[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Related Work and References (with Evaluation Setup Appendix)
**In one sentence:** This chunk is the paper's bibliography tail (Khanal through Zhao, pp. 7–9) plus the start of Appendix A giving frozen benchmark splits, action spaces, turn caps, and deterministic verifiers for MATH-500, ALFWorld, and SpreadsheetBench-Verified.
## Key points
- The chunk lists prior methods the paper builds on or contrasts with, including DSPy (Khattab et al. 2024, ICLR), Reflexion (Shinn et al. 2023, NeurIPS vol. 36), Voyager (Wang et al. 2024a, TMLR), and SWE-agent (Yang et al. 2024, NeurIPS vol. 37).
- Token/compression-related prior work cited includes LLMLingua-2 (Pan et al. 2024, ACL Findings pp. 963–981), Chain of Draft (Xu et al. 2025, arXiv:2502.18600), CodeAgents (Yang et al. 2025, arXiv:2507.03254), and CROP (Shah et al. 2026, IJCNLP-AACL pp. 934–951).
- Skill/agent-memory prior work cited includes SkillsBench (Li et al. 2026, arXiv:2602.12670), GRASP (Moll et al. 2026, EMNLP pp. 10390–10415), SkillOpt (Yang et al. 2026, NeurIPS), Agent Workflow Memory (Wang et al. 2025, ICML pp. 63897–63911), and TroVE (Wang et al. 2024c, ICML pp. 51177–51191).
- Multi-turn/reliability context cited includes Laban et al. 2026 "LLMs get lost in multi-turn conversation" (ICLR pp. 54738–54778), MINT (Wang et al. 2024b, ICLR), ALFWorld (Shridhar et al. 2021, ICLR), Beyond pass@1 reliability frame (Khanal et al. 2026, arXiv:2603.29231), and harness token-economics (Sayed Ali et al. 2026, arXiv:2607.06906).
- Appendix Table 3 freezes 1,198 unique tasks with 20%/10%/70% splits (seed 42): 400-task SpreadsheetBench-Verified, first 80/40/280 of shuffled MATH-500 (matched Ntest = 280), and 398 ALFWorld games balanced across all 6 task types.
- Per-benchmark turn caps and verifiers are: MATH-500 up to 10 turns with SymPy exact/symbolic match (3 s timeout); ALFWorld up to 25 turns with per-step simulator goal check; SpreadsheetBench up to 20 turns with cell-by-cell cached-value match (|va − vg| < 10−4 for floats; case-insensitive trimmed match for strings).
---
## References (pp. 7–9 tail)
**Covers:** bibliography entries from "7 Aaditya Khanal, Yangyang Tao, and" through Zhao et al. 2025

Verbatim entries present in the chunk include:

- Aaditya Khanal, Yangyang Tao, and Junxiu Zhou. 2026. Beyond pass@1: A reliability science framework for long-horizon LLM agents. arXiv preprint arXiv:2603.29231.
- Omar Khattab, Arnav Singhvi, Paridhi Maheshwari, Zhiyuan Zhang, Keshav Santhanam, Sri Vardhamanan, Saiful Haq, Ashutosh Sharma, Thomas T. Joshi, Hanna Moazam, Heather Miller, Matei Zaharia, and Christopher Potts. 2024. DSPy: Compiling declarative language model calls into state-of-the-art pipelines. In International Conference on Learning Representations (ICLR).
- Philippe Laban, Hiroaki Hayashi, Yingbo Zhou, and Jennifer Neville. 2026. LLMs get lost in multi-turn conversation. In International Conference on Learning Representations (ICLR), pages 54738–54778.
- Xiangyi Li, Yimin Liu, Wenbo Chen, Bingran You, Zonglin Di, Yifeng He, Shenghan Zheng, Kyoung Whan Choe, Jiankai Sun, Shuyi Wang, Chujun Tao, Binxu Li, Xuandong Zhao, Hejia Geng, Xiaojun Wu, Junwei Zhou, Xiaokun Chen, Hanwen Xing, Yubo Li, and 59 others. 2026. SkillsBench: Benchmarking how well agent skills work across diverse tasks. arXiv preprint arXiv:2602.12670.
- Shuyu Liu. 2026. What does context compression cost an agent? Interaction costs unrevealed by task-completion metrics. arXiv preprint arXiv:2608.16370.
- Zeyao Ma, Bohan Zhang, Jing Zhang, Jifan Yu, Xiaokang Zhang, Xiaohan Zhang, Sijia Luo, Xi Wang, and Jie Tang. 2024. SpreadsheetBench: Towards challenging real world spreadsheet manipulation. In Advances in Neural Information Processing Systems (NeurIPS), Datasets and Benchmarks Track, pages 94871–94908.
- Johannes Moll, Jean-Philippe Corbeil, Jiazhen Pan, Martin Hadamitzky, Daniel Rueckert, Lisa C. Adams, and Keno Bressem. 2026. GRASP: Gated regression-aware skill proposer for self-improving LLM agents. In Proceedings of the 2026 Conference on Empirical Methods in Natural Language Processing (EMNLP), pages 10390–10415.
- Sania Nayab, Giulio Rossolini, Marco Simoni, Andrea Saracino, Giorgio Buttazzo, Nicolamaria Manes, and Fabrizio Giacomelli. 2026. Concise thoughts: Impact of output length on LLM reasoning and cost. Information Sciences, 757:123939.
- Krista Opsahl-Ong, Michael J. Ryan, Josh Purtell, David Broman, Christopher Potts, Matei Zaharia, and Omar Khattab. 2024. Optimizing instructions and demonstrations for multi-stage language model programs. In Proceedings of the 2024 Conference on Empirical Methods in Natural Language Processing (EMNLP), pages 9340–9366.
- Linyue Pan, Lexiao Zou, Shuo Guo, Jingchen Ni, and Hai-Tao Zheng. 2026. Natural-language agent harnesses. arXiv preprint arXiv:2603.25723.
- Zhuoshi Pan, Qianhui Wu, Huiqiang Jiang, Menglin Xia, Xufang Luo, Jue Zhang, Qingwei Lin, Victor Rühle, Yuqing Yang, Chin-Yew Lin, H. Vicky Zhao, Lili Qiu, and Dongmei Zhang. 2024. LLMLingua-2: Data distillation for efficient and faithful task-agnostic prompt compression. In Findings of the Association for Computational Linguistics: ACL 2024, pages 963–981.
- Cheng Qian, Chi Han, Yi R. Fung, Yujia Qin, Zhiyuan Liu, and Heng Ji. 2023. CREATOR: Tool creation for disentangling abstract and concrete reasoning of large language models. In Findings of the Association for Computational Linguistics: EMNLP 2023, pages 6922–6939.
- Muayad Sayed Ali et al. (19 named + 13 others). 2026. The harness effect: How orchestration design sets the token economics of enterprise agentic AI. arXiv preprint arXiv:2607.06906.
- Tobias Schnabel and Jennifer Neville. 2024. Symbolic prompt program search: A structure-aware approach to efficient compile-time prompt optimization. In Findings of the Association for Computational Linguistics: EMNLP 2024, pages 670–686.
- Deep Shah, Sanket Badhe, Nehal Kathrotia, and Priyanka Tiwari. 2026. CROP: Token-efficient reasoning in large language models via regularized prompt optimization. In Proceedings of the 15th International Joint Conference on Natural Language Processing and the 5th Conference of the Asia-Pacific Chapter of the Association for Computational Linguistics (Volume 1: Long Papers), pages 934–951.
- Noah Shinn, Federico Cassano, Ashwin Gopinath, Karthik Narasimhan, and Shunyu Yao. 2023. Reflexion: Language agents with verbal reinforcement learning. In Advances in Neural Information Processing Systems (NeurIPS), volume 36, pages 8634–8652.
- Mohit Shridhar, Xingdi Yuan, Marc-Alexandre Côté, Yonatan Bisk, Adam Trischler, and Matthew Hausknecht. 2021. ALFWorld: Aligning text and embodied environments for interactive learning. In International Conference on Learning Representations (ICLR).
- Guanzhi Wang, Yuqi Xie, Yunfan Jiang, Ajay Mandlekar, Chaowei Xiao, Yuke Zhu, Linxi Fan, and Anima Anandkumar. 2024a. Voyager: An open-ended embodied agent with large language models. Transactions on Machine Learning Research (TMLR).
- Xingyao Wang, Zihan Wang, Jiateng Liu, Yangyi Chen, Lifan Yuan, Hao Peng, and Heng Ji. 2024b. MINT: Evaluating LLMs in multi-turn interaction with tools and language feedback. In International Conference on Learning Representations (ICLR).
- Zhiruo Wang, Graham Neubig, and Daniel Fried. 2024c. TroVE: Inducing verifiable and efficient toolboxes for solving programmatic tasks. In Proceedings of the 41st International Conference on Machine Learning (ICML), pages 51177–51191.
- Zora Zhiruo Wang, Jiayuan Mao, Daniel Fried, and Graham Neubig. 2025. Agent workflow memory. In Proceedings of the 42nd International Conference on Machine Learning (ICML), pages 63897–63911.
- Silei Xu, Wenhao Xie, Lingxiao Zhao, and Pengcheng He. 2025. Chain of draft: Thinking faster by writing less. arXiv preprint arXiv:2502.18600.
- Bruce Yang, Xinfeng He, Huan Gao, Yifan Cao, Xiaofan Li, and David Hsu. 2025. CodeAgents: A token-efficient framework for codified multi-agent reasoning in LLMs. arXiv preprint arXiv:2507.03254.
- John Yang, Carlos E. Jimenez, Alexander Wettig, Kilian Lieret, Shunyu Yao, Karthik Narasimhan, and Ofir Press. 2024. SWE-agent: Agent-computer interfaces enable automated software engineering. In Advances in Neural Information Processing Systems (NeurIPS), volume 37, pages 50528–50652.
- Yifan Yang et al. 2026. SkillOpt: Executive strategy for self-evolving agent skills. In Advances in Neural Information Processing Systems (NeurIPS).
- Mert Yuksekgonul et al. 2025. Optimizing generative AI by backpropagating language model feedback. Nature, 639(8055):609–616.
- Guang Zhao et al. 2025. Pareto prompt optimization. In International Conference on Learning Representations (ICLR), pages 6770–6785.

## Appendix A.1 — Benchmarks, Execution Environment & Grading
**Covers:** Appendix A, section A.1 with Table 3 (frozen splits, action spaces, verifiers)

Table caption verbatim in chunk:

> "Table 3: Benchmark specifications, frozen 20%/10%/70% dataset splits (seed 42; 1,198 unique tasks: 400-task SPREADSHEETBENCH-Verified, first 80/40/280 of shuffled MATH-500 for matched Ntest = 280, and 398 ALFWorld games balanced across all 6 task types), action spaces with per-episode turn caps, and deterministic binary verifiers."

| Benchmark | Train / Val / Test | Action Space & Turn Cap | Deterministic Verifier (R ∈ {0, 1}) |
|---|---|---|---|
| MATH-500 | 80 / 40 / 280 | Optional Python code block or final \boxed{...} (up to 10 turns) | Exact string match or symbolic equivalence via SymPy (3 s timeout). |
| ALFWorld | 79 / 39 / 280 | One TextWorld command per turn (up to 25 turns) | Simulator goal check run after every step. |
| SPREADSHEETBENCH | 80 / 40 / 280 | Python script (openpyxl) editing target workbook, or completion signal (up to 20 turns) | Cell-by-cell cached-value match against reference workbook (\|va − vg\| < 10−4 for floats; case-insensitive trimmed match for strings). |

**Covers:** chunk 05-7-aaditya-khanal-yangyang-tao-and (refs pp. 7–9 tail through Appendix Table 3 header/rows)
