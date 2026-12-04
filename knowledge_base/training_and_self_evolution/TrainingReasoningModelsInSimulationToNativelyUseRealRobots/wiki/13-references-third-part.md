> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# References third part (Qin to Zhou) and Appendix A training-details lead-in
**In one sentence:** This chunk is the Q–Z reference block (UI-TARS, Qwen3.8-27B, GPQA, RoboDojo leaderboard, PPO, FlashAttention, DeepSeek-Math, OSWorld, RT-2 and others) plus the opening of Appendix A, which states training runs 225 steps on LIBERO then 115 steps on two RoboDojo tasks with JSON-action tool calls, robot-specific controllers, xhigh reasoning effort, and episode-end rules.
## Key points
- The chunk cites Qin et al. UI-TARS (arXiv:2501.12326, 2025) on automated GUI interaction with native agents, plus Wang et al. UI-TARS-2.
- It cites the Qwen Team Qwen3.8-27B (huggingface.co/Qwen/Qwen3.8-27B, 2026) and Si et al. on GPT-6 Astra robot agents with "14% higher success rate but 65% fewer tokens" (arXiv:2610.01939, 2026).
- It cites the RoboDojo sim leaderboard agent track (https://robodojo-benchmark.com/leaderboard, 2026), with agent-track entries added September 16 to October 30, 2026 and accessed November 8, 2026.
- Training per Appendix A lead-in runs on LIBERO (Liu et al., 2023) for 225 steps and then on two RoboDojo (Chen et al., 2026) tasks for 115 steps; RL algorithm and infrastructure are described in Section 3.2.
- During training the framework executes the JSON object of an action as a tool call to the simulator, and the call result is the next observation.
- Controllers are robot-specific: LIBERO's operational-space controller on the Franka, and Cartesian waypoints with inverse kinematics on RoboDojo's ARX.
- Episodes end when the simulator reports success, the step limit or context token budget is reached, or a response contains no valid action; reasoning effort is xhigh in every rollout and earlier rounds remain in context.
---
## Reference entries Q–Z in this chunk
**Covers:** References continued (Qin through Zitkovich) plus Appendix A opening (pp. 13–14 lead-in)

Entries present in the chunk body, in order:
- Qin, Y., Ye, Y., Fang, J., Wang, H., Liang, S., Tian, S., Zhang, J., Li, J., Li, Y., Huang, S., et al. UI-TARS: Pioneering automated GUI interaction with native agents. arXiv:2501.12326, 2025.
- Qwen Team. Qwen3.8-27B. https://huggingface.co/Qwen/Qwen3.8-27B, 2026.
- Rein, D. et al. GPQA: A graduate-level Google-proof Q&A benchmark. COLM, 2024.
- RoboDojo Team. RoboDojo sim leaderboard, agent track. https://robodojo-benchmark.com/leaderboard, 2026. "Agent-track entries added September 16 to October 30, 2026; accessed November 8, 2026."
- Schulman, J. et al. Proximal policy optimization algorithms. arXiv:1707.06347, 2017.
- SenseNova, Joint Research Team et al. Has GPT-6-Astra achieved embodied intelligence? arXiv:2610.22471, 2026.
- Shah, J. et al. FlashAttention-3. arXiv:2407.08608, 2024.
- Shao, Z. et al. DeepSeek-Math. arXiv:2402.03300, 2024.
- Shenfeld, I. et al. RL's Razor: Why online reinforcement learning forgets less. ICLR, 2026.
- Sheng, G. et al. HybridFlow. EuroSys, pp. 1279–1297, 2025.
- Si, R. et al. "Fewer tokens, better action: GPT-6 Astra robot agents with 14% higher success rate but 65% fewer tokens." arXiv:2610.01939, 2026.
- Wang, H. et al. UI-TARS-2 technical report: Advancing GUI agent with multi-turn reinforcement learning. arXiv:2509.02544, 2025.
- Williams, R. J. Simple statistical gradient-following algorithms for connectionist reinforcement learning. Machine Learning, 8(3–4):229–256, 1992.
- xAI. Grok-1.5 Vision preview. https://x.ai/news/grok-1.5v, 2024.
- Xie, T. et al. OSWorld. NeurIPS, volume 37, 2024.
- Yan, G. et al. Flex-π. arXiv:2608.10860, 2026.
- Yang, J. X. et al. Astranomy. NVIDIA Seattle Robotics Lab technical report (CoRL 2026 LBR), October 14, 2026.
- Yang, X. et al. RoboLab. RSS, 2026b.
- Yang, Y. et al. ORA: Open Robot-Use Agents. https://haoailab.com/blogs/ora/, 2026c.
- Ye, S. et al. World action models are zero-shot policies. arXiv:2602.15922, 2026.
- Yu, Q. et al. DAPO. NeurIPS, volume 38, 2025.
- Yuan, J. et al. Democratizing robot-use agents. arXiv:2611.01560, 2026.
- Yue, X. et al. MMMU. CVPR, pp. 9556–9567, 2024; and MMMU-Pro. ACL, pp. 15134–15186, 2025.
- Zadouri, T. et al. FlashAttention-4. arXiv:2603.05451, 2026.
- Zhang, N. et al. Restoring linguistic grounding in VLA models via train-free attention recalibration. arXiv:2603.06001, 2026a.
- Zhang, W. et al. An unexpected robot policy: Early evaluations of GPT-6 Astra on RoboDojo and beyond. arXiv:2609.24170, 2026b.
- Zhang, Y. et al. Harness VLA. arXiv:2607.08448, 2026c.
- Zhao, Y. et al. PyTorch FSDP. VLDB Endowment, 16(12):3848–3860, 2023.
- Zhou, S. et al. WebArena. ICLR, 2024.
- Zhou, X. et al. LIBERO-PRO. arXiv:2510.03827, 2025.
- Zitkovich, B. et al. RT-2: Vision-language-action models transfer web knowledge to robotic control. CoRL, volume 229, pp. 2165–2183, 2023.

## Appendix A lead-in (training details)
**Covers:** Appendix A opening text before Table 1 (p. 14)

Verbatim mechanism claims from the chunk:
- "Training runs on LIBERO (Liu et al., 2023) for 225 steps and then on two RoboDojo (Chen et al., 2026) tasks for 115 steps (Section 4); Section 3.2 describes the RL algorithm and the training infrastructure."
- "During training, the framework executes the JSON object of an action as a tool call to the simulator, and the result of the call is the next observation."
- "The controller that executes an action is specific to each robot: it drives LIBERO's operational-space controller on the Franka and follows Cartesian waypoints with inverse kinematics on RoboDojo's ARX."
- "The reasoning effort is xhigh in every rollout. Earlier rounds remain in the context, and an episode ends when the simulator reports success, when the step limit or the token budget of the context is reached, or when a response contains no valid action."
- "Table 1. Training setup." is announced at the end of the chunk, but the table body itself is not in this chunk.
