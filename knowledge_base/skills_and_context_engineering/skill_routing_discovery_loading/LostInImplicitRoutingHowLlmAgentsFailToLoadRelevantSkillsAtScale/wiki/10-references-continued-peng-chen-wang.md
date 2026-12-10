> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# References Continued (Peng, Chen, Wang) and SkillsBench Dataset Details
**In one sentence:** This chunk lists late-alphabet references (SkillRL, Anthropic agent skills, ExpeL, SkillWeaver, ReAct) and documents the SkillsBench setup used in the study — 82 adopted tasks after exclusions, their golden-skill distribution, per-run cost, and execution environment.
## Key points
- The chunk cites Peng Xia et al. 2026 SkillRL as "Evolving agents via recursive skill-augmented reinforcement learning" (Preprint, arXiv:2602.08234).
- It cites Barry Zhang et al. 2025 "Equipping agents for the real world with agent skills" via the Anthropic engineering URL, accessed 2026-05-24.
- It cites Andrew Zhao et al. 2024 ExpeL ("LLM agents are experiential learners," AAAI) and Boyuan Zheng et al. 2025 SkillWeaver (Preprint, arXiv:2504.07079).
- It cites Shunyu Yao et al. 2023 ReAct ("Synergizing reasoning and acting in language models," ICLR).
- The authors use the official SkillsBench GitHub repository containing 87 tasks and, after excluding the five Appendix B tasks, adopt 82 tasks for the main controlled study.
- Among the 82 adopted tasks, golden-skill counts are skewed low: 26 tasks have 1, 20 have 2, 16 have 3, 11 have 4, 6 have 5, 2 have 6, and 1 has 7 (Table 10).
- A single valid implicit-routing run averages over 15 minutes and roughly half a million input tokens even before adding irrelevant skills, rising to 1.95M input tokens at 1,000 added irrelevant skills (Table 11).
---
## Cited references in this chunk
| Authors | Year | Work |
|---|---|---|
| Peng Xia, Jianwen Chen, Hanyang Wang, Jiaqi Liu, Kaide Zeng, Yu Wang, Siwei Han, Yiyang Zhou, Xujiang Zhao, Haifeng Chen, Zeyu Zheng, Cihang Xie, and Huaxiu Yao | 2026 | SkillRL: Evolving agents via recursive skill-augmented reinforcement learning. Preprint, arXiv:2602.08234. |
| Barry Zhang, Keith Lazuka, and Mahesh Murag | 2025 | Equipping agents for the real world with agent skills. https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills. Engineering at Anthropic; accessed 2026-05-24. |
| Andrew Zhao, Daniel Huang, Quentin Xu, Matthieu Lin, Yong-Jin Liu, and Gao Huang | 2024 | ExpeL: LLM agents are experiential learners. In Proceedings of the AAAI Conference on Artificial Intelligence. |
| Boyuan Zheng, Michael Y. Fatemi, Xiaolong Jin, Zora Zhiruo Wang, Apurva Gandhi, Yueqi Song, Yu Gu, Jayanth Srinivasa, Gaowen Liu, Graham Neubig, and Yu Su | 2025 | SkillWeaver: Web agents can self-improve by discovering and honing skills. Preprint, arXiv:2504.07079. |
| Shunyu Yao, Jeffrey Zhao, Dian Yu, Nan Du, Izhak Shafran, Karthik Narasimhan, and Yuan Cao | 2023 | ReAct: Synergizing reasoning and acting in language models. In Proceedings of the International Conference on Learning Representations. |
| Aohan Zeng, Xin Lv, Zhenyu Hou, Zhengxiao Du, Qinkai Zheng, Bin Chen, Da Yin, Chendi Ge, Chenghua Huang, Chengxing Xie, Chenzheng Zhu, Congfeng Yin, Cunxiang Wang, Gengzheng Pan, Hao Zeng, Haoke Zhang, Haoran Wang, Huilong Chen, Jiajie Zhang, Jian Jiao, Jiaqi Guo, Jingsen Wang, Jingzhao Du, Jinzhu Wu, Kedong Wang, Lei Li, Lin Fan, Lucen Zhong, Mingdao Liu, Mingming [truncated in chunk] | — | Entry truncated in chunk body. |

## SkillsBench dataset details (Appendix A)
SkillsBench is described as a benchmark for evaluating how agent skills affect LLM-agent task solving (Li et al., 2026), built by a community-driven process in which 105 contributors submitted 322 candidate tasks, followed by automated checks and human review. The original paper is reported to state 86 tasks, excluding two GPU-dependent tasks from evaluation, and evaluating 84 tasks across 11 domains. Each task is a self-contained module with a human-written instruction, a containerized environment, a reference solution, deterministic verifier scripts, and one or more curated golden skills.

The authors state they use the official SkillsBench GitHub repository, which contains 87 tasks, and that their counts follow the repository. They exclude the five tasks in Appendix B for infrastructure or environment reliability reasons, leaving 82 adopted tasks in the main controlled study. Most adopted tasks require only a small number of skills, but the benchmark still includes multi-skill workflows testing whether routing can recover several complementary procedures.

Table 10 — Distribution of golden-skill counts among the 82 adopted tasks (|G| is the number of golden skills for a task):

| \|G\| | Tasks |
|---|---|
| 1 | 26 |
| 2 | 20 |
| 3 | 16 |
| 4 | 11 |
| 5 | 6 |
| 6 | 2 |
| 7 | 1 |

## Resource footprint by added irrelevant skills (Table 11)
Table 11 gives the average resource footprint of one valid implicit-routing run as the number of added irrelevant skills increases, averaged over the adopted tasks and the three open-weight execution models; time is wall-clock execution time per run, and token columns are LLM input and output tokens per run:

| s | Runs | Time | Input toks | Output toks |
|---|---|---|---|---|
| 0 | 730 | 15.3m | 485k | 13k |
| 10 | 731 | 16.7m | 481k | 13k |
| 100 | 728 | 15.4m | 619k | 13k |
| 1000 | 727 | 17.0m | 1.95M | 13k |

The chunk states that even before adding irrelevant skills, a single run averages more than fifteen minutes and roughly half a million input tokens, which is why the full study is expensive and why the 1,000-skill diagnostic interventions use a smaller task subset.

## Main study task exclusions (Table 12)
The main controlled study excludes the five tasks listed in Table 12 because of infrastructure or environment problems that prevented reliable execution:

| # | Task |
|---|---|
| 1 | fix-visual-stability |
| 2 | mhc-layer-impl |
| 3 | multilingual-video-dubbing |
| 4 | python-scala-translation |
| 5 | speaker-diarization-subtitles |

## License compliance (A.1)
The SkillsBench repository includes an Apache License 2.0 license file. The authors state they do not modify or redistribute the benchmark; they use it as an evaluation benchmark and report the resulting experimental measurements, preserve attribution through citation to the original paper, and that their use is therefore consistent with the permissions and notice requirements of Apache License 2.0.

## Server configuration (A.2)
The main experiments were executed on Linux servers with an AMD EPYC 7K62 processor (16 physical cores, 32 hardware threads) and 62.3 GiB of memory. The field-level masking experiments ran in containerized Linux environments on an Apple Silicon machine with 16 GB of memory; they measure skill-loading behavior and are not used for latency comparisons. LLM inference was provided through Tencent TokenPlan.

## Further appendix pointers in chunk
Section C notes that for budget reasons the controlled interventions in Section 4 use the 10-task subset listed in Table 13, with the same task list used for the original, masked, plan-first, and explicit-preselection comparisons. Section D notes the main text uses Figure 3 and Figure 4 to emphasize the shape of the scaling effects (text truncated in chunk).

**Covers:** References chunk (Peng/Xia/Chen/Wang entries plus Zhang/Zhao/ExpeL/SkillWeaver/ReAct entries) and Appendix A–D fragment: SkillsBench dataset details, Tables 10–12, license and server configuration
