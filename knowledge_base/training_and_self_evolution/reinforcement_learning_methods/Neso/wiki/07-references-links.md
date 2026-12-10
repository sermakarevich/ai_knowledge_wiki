> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# References: Links, Blogs, and Harness Appendix Start
**In one sentence:** This chunk is the link-heavy tail of the bibliography (Qwen blogs, Gemini 4 Argon for Robotics, ORA, GPT-6 Astra reports, and RL/bottleneck references) followed by the start of the appendix on contributors and the robot interaction harness.
## Key points
- The chunk cites the Qwen3.5 blog (February 2026, `https://qwen.ai/blog?id=qwen3.5`) and the Qwen3.8 blog entry (`https://qwen.ai/blog?id=qwen3.8`).
- It cites Kanishka Rao, "Gemini 4 Argon for Robotics," Google Developers Blog, October 2026.
- It cites Yuanbo Yang et al., "ORA: Open robot-use agents," Hao AI Lab blog, October 2026 (`https://haoailab.com/blogs/ora/`).
- It cites contemporaneous GPT-6 / robot-agent reports, including Si et al. on "14% Higher Success Rate but 65% Fewer Tokens" and Zhang et al. and Zhou et al. on GPT-6 Astra evaluations.
- It lists RL and training-system references present in the chunk: PPO (Schulman et al., 2017), DeepSeekMath, DAPO (NeurIPS 38:113222–113244, 2025), RLinf-VLA, and slime (`https://github.com/THUDM/slime`).
- The appendix names core contributors Kehan Li, Kun Xiang, Zesen Cheng, Pengchong Qiao, Minghao Zhu, Bohan Hou, Xin Li, plus additional contributors and senior advisors.
- The harness appendix states the agent loop is built on Codex CLI with ReAct-style interleaved reasoning-and-acting, using Codex native context-compaction to continue episodes within budget.
- The harness exposes six MCP-server tools (init, get_environment_info, get_observation, move_by, move_to, set_gripper), with single-arm versus dual-arm (`left_`/`right_` prefix) schemas.
---
## Bibliographic entries cited in this chunk
**Covers:** References segment (link/blog portion), refs [39]–[65] range as present in chunk

The chunk preserves the following entries verbatim as listed:

- Qwen3.8 blog: `https://qwen.ai/blog?id=qwen3.8`.
- `[40] Kanishka Rao. Gemini 4 Argon for Robotics. Google Developers Blog, October 2026.` — `https://developers.googleblog.com/en/gemini-4-argon-for-robotics/`.
- `[41] John Schulman, Filip Wolski, Prafulla Dhariwal, Alec Radford, and Oleg Klimov. Proximal policy optimization algorithms. _arXiv preprint arXiv:1707.06347_, 2017.`
- `[42] DeepSeekMath: Pushing the limits of mathematical reasoning in open language models, arXiv:2402.03300, 2024.`
- `[43] Ruiyang Si et al. Fewer Tokens, Better Action: GPT-6 Astra Robot Agents with 14% Higher Success Rate but 65% Fewer Tokens, 2026.` — `https://arxiv.org/abs/2610.01939`.
- `[44] Richard S. Sutton and Andrew G. Barto. _Reinforcement Learning: An Introduction_. MIT Press, Cambridge, MA, 2 edition, 2018. ISBN 9780262039246.`
- `[45] Jiaming Tang et al. Training Reasoning Models in Simulation to Natively Use Real Robots, 2026.` — `https://arxiv.org/abs/2611.18562`.
- `[46] Qwen Team. Qwen3.5: Towards native multimodal agents, February 2026.` — `https://qwen.ai/blog?id=qwen3.5`.
- `[47] Zimo Wen et al. RoboRSI: Stable, Efficient, and Reusable Robot Self-Evolution in Complex Real-World Environments, 2026.` — `https://arxiv.org/abs/2610.12424`.
- `[48] DeepSeek-V4.1-Flash: Pushing the limits of kv cache compression, arXiv:2609.19969, 2026.`
- `[49] Mi Yan et al. Zeta: A controlled study of zero-shot cross-embodiment vla transfer for tabletop manipulation. In _Conference on Robot Learning (CoRL)_, 2026.`
- `[50] Yuanbo Yang, Siyi Chen, Jun Gao, and Hao Zhang. ORA: Open robot-use agents. Hao AI Lab blog, October 2026.` — `https://haoailab.com/blogs/ora/`.
- `[51] Shunyu Yao et al. React: Synergizing reasoning and acting in language models. _arXiv preprint arXiv:2210.03629_, 2022.`
- `[52] Seonghyeon Ye et al. World Action Models are Zero-shot Policies, 2026.` — `https://arxiv.org/abs/2602.15922`.
- `[53] Jingkun Yi et al. VLMs are Native Action Models: Unleashing the Manipulation Capabilities of VLMs with Explicit Action-Space Grounding, 2026.` — `https://arxiv.org/abs/2610.12832`.
- `[54] Qiying Yu et al. Dapo: An open-source llm reinforcement learning system at scale. _Advances in Neural Information Processing Systems_, 38:113222–113244, 2025.`
- `[55] Jiarui Yuan et al. Democratizing Robot-Use Agents: A Unified Harness with Open Models, 2026.` — `https://arxiv.org/abs/2611.01560`.
- `[56] Tianyuan Yuan et al. Fast-wam: Do world action models need test-time future imagination? _arXiv preprint arXiv:2603.16666_, 2026.`
- `[57] Hongzhi Zang et al. RLinf-VLA: A unified and efficient framework for reinforcement learning of vision-language-action models. _arXiv preprint arXiv:2510.06710_, 2025.`
- `[58] Shiduo Zhang et al. Vlabench: A large-scale benchmark for language-conditioned robotics manipulation with long-horizon reasoning tasks. _arXiv preprint arXiv:2412.18194_, 2024.`
- `[59] Wenbo Zhang et al. An Unexpected Robot Policy: Early Evaluations of GPT-6 Astra on RoboDojo and Beyond, 2026.` — `https://arxiv.org/abs/2609.24170`.
- `[60] Yixian Zhang et al. Harness VLA: Steering Frozen VLAs into Reliable Manipulation Primitives via Memory-Guided Agents, 2026.` — `https://arxiv.org/abs/2607.08448`.
- `[61] Tony Z. Zhao et al. Learning Fine-Grained Bimanual Manipulation with Low-Cost Hardware, 2023.` — `https://arxiv.org/abs/2304.13705`.
- `[62] Jiaming Zhou et al. Exploring the limits of vision-language-action manipulation in cross-task generalization. In _Advances in Neural Information Processing Systems (NeurIPS)_, 2025.`
- `[63] Xueyang Zhou et al. LIBERO-PRO: Towards Robust and Fair Evaluation of Vision-Language-Action Models Beyond Memorization, 2025.` — `https://arxiv.org/abs/2510.03827`.
- `[64] Youwei Zhou et al. Large multimodal models for direct robot control: GPT-6 as a beginning. _arXiv preprint arXiv:2610.28259_, 2026.` — `https://arxiv.org/abs/2610.28259`.
- `[65] Zilin Zhu, Chengxing Xie, Xin Lv, and slime Contributors. slime: An LLM post-training framework for RL scaling.` — `https://github.com/THUDM/slime, 2025. GitHub repository.`

Page markers in the chunk read `22`, `23`, and `24`, each followed by `December 3, 2026`.

## Appendix A — Contributors (as listed in chunk)
**Covers:** Appendix A

Verbatim contributor statement:

- **Core contributors:** Kehan Li, Kun Xiang, Zesen Cheng, Pengchong Qiao, Minghao Zhu, Bohan Hou, Xin Li.
- **Contributors:** Minghua Zeng, Siteng Huang, Yaxi Zhao, Xu Wang, Siheng Li.
- **Senior advisory:** Chengju Liu, Jianfei Yang, Deli Zhao, Mingxiu Chen.

## Appendix B.1 — Core Agent Loop (as listed in chunk)
**Covers:** Appendix B–B.1

- The harness "is developed on top of Codex CLI [32] and follows the interleaved reasoning-and-acting structure of ReAct [51]."
- At each turn the policy "reasons over the task instruction and interaction history, generates tool calls, and incorporates the resulting observations and execution feedback into the context for subsequent decisions."
- For extended interaction, it uses "Codex's native context-compaction mechanism to summarize the preceding history when the configured context threshold is reached, allowing the episode to continue within the available context budget without resetting the physical environment."
- "The context window, compaction threshold, and permitted number of compaction operations are configurable for each training or evaluation setting."
- "We retain the same base prompt used by the Codex agent runtime and provide the robotic task through the user instruction."

The chunk references a representative task-instruction figure at its B.1 position:

![Representative task instruction referenced in Appendix B.1](images/source-p25-1.png)

## Appendix B.2 — Robot Interaction Interfaces (partial in chunk)
**Covers:** Appendix B.2, Table 6 and environment_info lead-in

- "Embodiment-specific capabilities are exposed through a registered Model Context Protocol (MCP) [2] server."
- The harness "provides a minimal closed-loop interface in which the policy decides when to query observations and which robot primitives to invoke" rather than prescribing sequences or delegating to an external planner.
- Single-arm setups use unprefixed fields such as `eef_position`, `eef_rotation_deg`, and `gripper`; dual-arm embodiments add `left_` and `right_` prefixes such as `left_eef_position` and `right_gripper`.
- "The server exposes six tools whose JSON schemas are generated automatically for the active backend and arm configuration. Table 6 summarizes all six tools."

Table 6 as present in the chunk:

| Tool | Arguments (Single-Arm) | Return Payload | Key Semantics |
|---|---|---|---|
| init | `{}` (empty) | environment_info, initial observation | Must be called first, once per episode (repeats rejected). |
| get_environment_info | `{}` (empty) | environment_info | Read-only; returns units, cameras, and frame conventions. |
| get_observation | `{}` (empty) | Multimodal observation | Read-only; queries state and images without advancing physics. |
| move_by | `eef_position_delta?`, `eef_rotation_delta_deg?` | Multimodal observation | Relative EEF pose target from entry state; ≥ 1 arg required. |
| move_to | `eef_position?`, `eef_rotation_deg?` | Multimodal observation | Absolute EEF pose target in declared frame; ≥ 1 arg required. |
| set_gripper | `gripper: "open" \| "close"` | Multimodal observation | Discrete gripper command while holding current EEF pose. |

Verbatim schema note in the chunk: "A trailing ? marks optional fields; omitted pose components retain their call-entry measured values, and omitted gripper or motion targets preserve prior gripper setpoints."

The chunk begins the environment-information definition with: "The environment_info payload provides the static embodiment conventions needed to interpret observations and issue commands," followed by `robot_type`, camera names/viewpoint descriptions (`images`), units (`position_unit` in meters, `rotation_unit` in degrees), optional `gripper_max_opening_m`, and `coordinate_system`.
