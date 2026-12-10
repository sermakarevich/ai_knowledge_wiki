[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Related Work and References: Sandboxes, Stateful Agents, and EDA Agents
**In one sentence:** This chunk is the paper's reference list (refs [2]–[32] on p. 8), citing agent platforms, sandbox/container systems, stateful-agent forking work, and EDA/HDL agent baselines.
## Key points
- Cites generalist agent platforms OpenHands [2], ChatEDA [3], and divergent multi-agent EDA collaboration work [24].
- Cites EDA-specific agent frameworks: VerilogCoder [14], AutoChip [15], RTLFixer [16], AutoBench [17], CorrectBench [18], AssertLLM [19], and MAGE macro placement [4].
- Cites DRC/chip-optimization agent work: EvoDRC [5], DRC-Coder [25], ASIC-agent [26], Toward agentic solution for DRC challenges [31], ORFS-agent [23], and ResizerAgent [32].
- Cites sandbox/container substrates: Docker [6], E2B [7], AgentENV [8], CubeSandbox [9], gVisor [13], and ReDroid GPU-accelerated Android containers [30].
- Cites live-fork / checkpoint state work: forkd [10], TClone live GUI forking [11], DeltaBox millisecond checkpoint/rollback [12], CRIU [27], and Fork-explore-commit OS primitives [28].
- Cites logic-synthesis optimization baselines DRiLLS [20], BOiLS [21], and RTLRewriter [22], plus the Operating System Concepts textbook [29].
---
## Agent platforms and EDA agents
**Covers:** refs [2]–[5], [14]–[26], [31]–[32]

| Ref | Citation as printed in chunk |
|---|---|
| [2] | X. Wang, B. Li, Y. Song, F. F. Xu, X. Tang, M. Zhuge, J. Pan, Y. Song, B. Li, J. Singh, H. H. Tran, F. Li, R. Ma, M. Zheng, B. Qian, Y. Shao, N. Muennighoff, Y. Zhang, B. Hui, J. Lin, R. Brennan, H. Peng, H. Ji, and G. Neubig, "OpenHands: An open platform for AI software developers as generalist agents," arXiv:2407.16741, 2024. |
| [3] | H. Wu, Z. He, X. Zhang, X. Yao, S. Zheng, H. Zheng, and B. Yu, "ChatEDA: A large language model powered autonomous agent for EDA," IEEE TCAD, 2024, arXiv:2308.10204. |
| [4] | A. B. Kahng, S. Kundu, and B. Pramanik, "MAGE: Human-like macro placement via agentic multimodal reasoning," arXiv:2607.18536, 2026. |
| [5] | B.-Y. Wu, C.-T. Ho, H. Yang, B. Khailany, and V. A. Chhabria, "EvoDRC: A self-evolving agentic framework for automated DRC violation repair," ASP-DAC, 2027, arXiv:2607.20019. |
| [14] | C.-T. Ho, H. Ren, and B. Khailany, "VerilogCoder: Autonomous Verilog coding agents with graph-based planning and AST-based waveform tracing tool," AAAI, 2025, arXiv:2408.08927. |
| [15] | S. Thakur et al., "AutoChip: Automating HDL generation using LLM feedback," arXiv:2311.04887, 2023. |
| [16] | Y.-D. Tsai, M. Liu, and H. Ren, "RTLFixer: Automatically fixing RTL syntax errors with large language models," DAC, 2024, arXiv:2311.16543. |
| [17] | R. Qiu et al., "AutoBench: Automatic testbench generation and evaluation using LLMs for HDL design," MLCAD, 2024, arXiv:2407.03891. |
| [18] | R. Qiu et al., "CorrectBench: Automatic testbench generation with functional self-correction using LLMs for HDL design," DATE, 2025, arXiv:2411.08510. |
| [19] | W. Fang et al., "AssertLLM: Generating and evaluating hardware verification assertions from design specifications via multi-LLMs," ASP-DAC, 2025, arXiv:2402.00386. |
| [20] | A. Hosny et al., "DRiLLS: Deep reinforcement learning for logic synthesis," ASP-DAC, 2020. |
| [21] | A. Grosnit et al., "BOiLS: Bayesian optimisation for logic synthesis," DATE, 2022, arXiv:2111.06178. |
| [22] | X. Yao et al., "RTLRewriter: Methodologies for large models aided RTL code optimization," ICCAD, 2024, arXiv:2409.11414. |
| [23] | A. Ghose et al., "ORFS-agent: Tool-using agents for chip design optimization," MLCAD, 2025, arXiv:2506.08332. |
| [24] | H. Wu et al., "Divergent thoughts toward one goal: LLM-based multi-agent collaboration system for electronic design automation," arXiv:2502.10857, 2025. |
| [25] | C.-C. Chang et al., "DRC-Coder: Automated DRC checker code generation using LLM autonomous agent," ISPD, 2025, arXiv:2412.05311. |
| [26] | A. Allam et al., "ASIC-agent: An autonomous multi-agent system for ASIC design with benchmark evaluation," ICLAD, 2025, arXiv:2508.15940. |
| [31] | B.-Y. Wu et al., "Toward agentic solution for DRC challenges in digital VLSI design," DAC, Special Research Session, 2026. |
| [32] | V. A. Chhabria et al., "ResizerAgent: Agentic strategy selection for timing optimization in OpenROAD resizer," MLCAD, 2026. |

## Sandboxes, forking, and checkpoint/restore
**Covers:** refs [6]–[13], [27]–[30]

| Ref | Citation as printed in chunk |
|---|---|
| [6] | "Docker: Accelerated container application development," https://www.docker.com. |
| [7] | "E2B," https://e2b.dev, 2024. |
| [8] | "AgentENV," https://github.com/kvcache-ai/AgentENV, 2026. |
| [9] | "CubeSandbox," https://github.com/TencentCloud/CubeSandbox, 2025. |
| [10] | "forkd," https://github.com/deeplethe/forkd, 2025. |
| [11] | Y. Huang et al., "TClone: Low-latency forking of live GUI environments for computer-use agents," arXiv:2605.17320, 2026. |
| [12] | Y. Dong et al., "DeltaBox: Scaling stateful AI agents with millisecond-level sandbox checkpoint/rollback," arXiv:2605.22781, 2026. |
| [13] | Google LLC, "gVisor," https://gvisor.dev, 2018. |
| [27] | "CRIU: Checkpoint/restore in userspace," https://criu.org. |
| [28] | C. Wang and Y. Zheng, "Fork, explore, commit: OS primitives for agentic exploration," AgenticOS Workshop at ASPLOS, 2026, arXiv:2602.08199. |
| [29] | A. Silberschatz, P. B. Galvin, and G. Gagne, Operating System Concepts, 10th ed. Wiley, 2018. |
| [30] | "ReDroid: Gpu-accelerated Android containers on linux," https://github.com/remote-android/redroid-doc, 2024. |

**Covers:** references [2]–[32] as printed on p. 8 of the chunk (refs [2] X. Wang, B. Li et al. through [32] ResizerAgent).
