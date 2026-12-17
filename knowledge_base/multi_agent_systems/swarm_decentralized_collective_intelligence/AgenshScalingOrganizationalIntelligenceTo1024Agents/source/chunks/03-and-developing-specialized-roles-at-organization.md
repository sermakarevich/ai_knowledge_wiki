# and developing specialized roles at organization

and developing specialized roles at organization scale. Surprisingly, these forms of cooperation
are entirely self-organized: workers themselves choose collaborators, divide responsibilities, and
establish and revise their workflows through peer interactions. This further illustrates the scaling
potential of self-organized multi-agent systems.

**4** **Related Work**

**Multi-agent organization and cooperation harnesses.** Existing harnesses organize multi-agent
systems through varying approaches to task assignment, communication, and integration. Claude
Code supports persistent sub-agents and asynchronous agent teams, but the collaboration is still
organized around a fixed lead session that spawns other agents, manages shared tasks, and coordinates
with inter-agent messages [6, 7]. Codex supports sub-agent workflows with delegated parallel
workers whose results are routed back to the parent for consolidation [5]. Kimi Agent Swarm
trains an orchestrator to decompose tasks and schedule sub-agents concurrently for lower latency,
but the harness remains an orchestrator-worker parallelization scheme [9]. We study a multi-agent
organization structure in which self-organized workers share responsibility for discovering tasks,
coordinating dependencies, and integrating results over persistent work cycles.

**Shared context and decentralized coordination.** DeLM combines asynchronous workers, a task
queue, and shared context so that agents can build on accumulated progress without routing every
update through a central controller [14]. Existing collaboration tools also support coordination among
agents. ChatCollab places human and AI participants in Slack as peers that coordinate roles, requests,
and progress [21]. SlackAgents embeds AI agents into Slack workspaces for communication and task
orchestration [22]. For the shared workspace, Carlini’s compiler-building experiment coordinates
16 Claude agents through a Git repository and task-lock files, with workers selecting tasks and
merging changes without an orchestration agent [23]. STORM reframes multi-agent coding as a
state-management problem, replacing isolated multi-agent worktrees with a shared workspace that
enforces local state consistency and detects stale or conflicting edits at write time [24].

**5** **Conclusion**

We introduced Agensh, a scalable multi-agent organization harness that couples a multi-agent
cooperation loop with lightweight agentic organization infrastructure. Through a shared workspace, a
message interface, and shared context, self-organized workers discover and claim sub-tasks, exchange
findings, and integrate contributions while proceeding concurrently and asynchronously. This design
enables individual progress to accumulate into shared work and knowledge without relying on
a central orchestrator to allocate tasks and manage workers. In our experiments, with the same
agent model GPT-5.6-sol (high) and 6h budget, scaling from 1 to 128 agents on the five hardest
ProgramBench tasks raises the mean final test-pass rate from 19.31% to 28.78%, an approximately
49% relative improvement. Larger organizations can reach comparable test-pass rates earlier, reducing
the latency to a given level of performance. In `pandoc`, scaling to 1,024 agents raises the final testpass rate from 33.89% with 1 agent to 55.06%. Worker trajectories further reveal the forms of selforganized cooperation broadening with scale, from peer coordination and multi-worker integration
to standardized workflows and organization-scale role specialization. These results demonstrate the
number of agents as a new scaling dimension for multi-agent organizations. Through Agensh, scaling
cooperation not only offers a practical approach to complex tasks under hard latency constraints or
time budgets, but also opens a path to expand the frontier of general intelligence.

8

**Agensh:** **Scaling Organizational Intelligence to 1,024 Agents**

**References**

[1] Pandoc Contributors. Pandoc source repository. GitHub repository, `[https://github.](https://github.com/jgm/pandoc/tree/5caad90fc44669ced0abdd7a890108a995689a90)`
`[com/jgm/pandoc/tree/5caad90fc44669ced0abdd7a890108a995689a90](https://github.com/jgm/pandoc/tree/5caad90fc44669ced0abdd7a890108a995689a90)`, 2026. Commit 5caad90; accessed: 2026-09-22.

[2] Shunyu Yao, Jeffrey Zhao, Dian Yu, Nan Du, Izhak Shafran, Karthik Narasimhan, and Yuan

Cao. ReAct: Synergizing reasoning and acting in language models. In _International Confer-_
_ence on Learning Representations_, 2023. URL `[https://openreview.net/forum?id=WE_](https://openreview.net/forum?id=WE_vluYUL-X)`
`[vluYUL-X](https://openreview.net/forum?id=WE_vluYUL-X)` .

[3] Noah Shinn, Federico Cassano, Ashwin Gopinath, Karthik Narasimhan, and Shunyu Yao.

Reflexion: Language agents with verbal reinforcement learning. In _Advances_ _in_ _Neural_
_Information_ _Processing_ _Systems_, volume 36, pages 8634–8652. Curran Associates, Inc.,
2023. doi: 10.52202/075280-0377. URL `[https://papers.nips.cc/paper_files/paper/](https://papers.nips.cc/paper_files/paper/2023/hash/1b44b878bb782e6954cd888628510e90-Abstract-Conference.html)`
`[2023/hash/1b44b878bb782e6954cd888628510e90-Abstract-Conference.html](https://papers.nips.cc/paper_files/paper/2023/hash/1b44b878bb782e6954cd888628510e90-Abstract-Conference.html)` .

[4] Yubin Kim, Ken Gu, Chanwoo Park, Chunjong Park, Samuel Schmidgall, A. Ali Heydari, Yao

Yan, Zhihan Zhang, Yuchen Zhuang, Yun Liu, Mark Malhotra, Paul Pu Liang, Hae Won Park,
Yuzhe Yang, Xuhai Xu, Yilun Du, Shwetak Patel, Tim Althoff, Daniel McDuff, and Xin Liu.
Towards a science of scaling agent systems. _arXiv preprint arXiv:2512.08296_, 2025. URL
`[https://arxiv.org/abs/2512.08296](https://arxiv.org/abs/2512.08296)` .

[5] OpenAI. Subagents. `[https://learn.chatgpt.com/docs/agent-configuration/](https://learn.chatgpt.com/docs/agent-configuration/subagents)`
`[subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents)`, 2026. Accessed: 2026-09-22.

[6] Anthropic. Create custom subagents. `[https://code.claude.com/docs/en/sub-agents](https://code.claude.com/docs/en/sub-agents)`,

2026. Accessed: 2026-09-22.

[7] Anthropic. Orchestrate teams of Claude Code sessions. `[https://code.claude.com/docs/](https://code.claude.com/docs/en/agent-teams)`

`[en/agent-teams](https://code.claude.com/docs/en/agent-teams)`, 2026. Accessed: 2026-09-22.

[8] GitHub. Speeding up task completion with the /fleet command. `[https:](https://docs.github.com/en/copilot/how-tos/copilot-cli/use-copilot-cli/speed-up-task-completion)`
```
  //docs.github.com/en/copilot/how-tos/copilot-cli/use-copilot-cli/
```

`[speed-up-task-completion](https://docs.github.com/en/copilot/how-tos/copilot-cli/use-copilot-cli/speed-up-task-completion)`, 2026. Accessed: 2026-09-22.

[9] Kimi Team. Kimi K2.5: Visual agentic intelligence. _arXiv preprint arXiv:2602.02276_, 2026.

URL `[https://arxiv.org/abs/2602.02276](https://arxiv.org/abs/2602.02276)` .

[10] Yingxuan Yang, Huacan Chai, Shuai Shao, Yuanyi Song, Siyuan Qi, Renting Rui,

and Weinan Zhang. AgentNet: Decentralized evolutionary coordination for LLMbased multi-agent systems. In _Advances_ _in_ _Neural_ _Information_ _Processing_ _Sys-_
_tems_, volume 38, pages 107309–107336. Curran Associates, Inc., 2025. doi: 10.
52202/085713-3578. URL `[https://papers.nips.cc/paper_files/paper/2025/hash/](https://papers.nips.cc/paper_files/paper/2025/hash/9a379c1b05793d1c42dc832269834515-Abstract-Conference.html)`
`[9a379c1b05793d1c42dc832269834515-Abstract-Conference.html](https://papers.nips.cc/paper_files/paper/2025/hash/9a379c1b05793d1c42dc832269834515-Abstract-Conference.html)` .

[11] Anthropic. How we built our multi-agent research system. Anthropic Engineering, June 2025.

URL `[https://www.anthropic.com/engineering/multi-agent-research-system](https://www.anthropic.com/engineering/multi-agent-research-system)` .
Accessed: 2026-09-22.

[12] Anthropic. Patterns and problems in emerging multiagent systems. Anthropic Research, August

2026. URL `[https://www.anthropic.com/research/multiagent-systems](https://www.anthropic.com/research/multiagent-systems)` . Accessed:
2026-09-22.

[13] John Yang, Kilian Lieret, Jeffrey Ma, Parth Thakkar, Dmitrii Pedchenko, Sten Sootla, Emily

McMilin, Pengcheng Yin, Rui Hou, Gabriel Synnaeve, Diyi Yang, and Ofir Press. ProgramBench: Can language models rebuild programs from scratch? _arXiv preprint arXiv:2605.03546_,
2026. URL `[https://arxiv.org/abs/2605.03546](https://arxiv.org/abs/2605.03546)` .

[14] Yuzhen Mao and Azalia Mirhoseini. Decentralized multi-agent systems with shared context.

_arXiv preprint arXiv:2606.10662_, 2026. URL `[https://arxiv.org/abs/2606.10662](https://arxiv.org/abs/2606.10662)` .

9

**Agensh:** **Scaling Organizational Intelligence to 1,024 Agents**

[15] Gitea Contributors. Gitea source repository. GitHub repository, `[https://github.com/](https://github.com/go-gitea/gitea/tree/de5913d6471614468096c0b99c352c17bb1115bf)`

`[go-gitea/gitea/tree/de5913d6471614468096c0b99c352c17bb1115bf](https://github.com/go-gitea/gitea/tree/de5913d6471614468096c0b99c352c17bb1115bf)`, 2026. Commit de5913d; accessed: 2026-09-22.

[16] Mattermost, Inc. Mattermost source repository. GitHub repository, `[https://github.](https://github.com/mattermost/mattermost/tree/493723d4001af32c0fd76cd8ac51dd522a69131e)`
`[com/mattermost/mattermost/tree/493723d4001af32c0fd76cd8ac51dd522a69131e](https://github.com/mattermost/mattermost/tree/493723d4001af32c0fd76cd8ac51dd522a69131e)`,
2026. Commit 493723d; accessed: 2026-09-22.

[17] FFmpeg Developers. FFmpeg source repository. GitHub repository, `[https://github.com/](https://github.com/FFmpeg/FFmpeg/tree/360a4025fb2582d52d871ea2129d6b659598bb49)`

`[FFmpeg/FFmpeg/tree/360a4025fb2582d52d871ea2129d6b659598bb49](https://github.com/FFmpeg/FFmpeg/tree/360a4025fb2582d52d871ea2129d6b659598bb49)`, 2026. Commit
360a402; accessed: 2026-09-22.

[18] GROMACS Development Team. GROMACS source repository.
GitHub repository, `[https://github.com/gromacs/gromacs/tree/](https://github.com/gromacs/gromacs/tree/665ea4ca703128d057f978d9d2f99871aa816618)`
`[665ea4ca703128d057f978d9d2f99871aa816618](https://github.com/gromacs/gromacs/tree/665ea4ca703128d057f978d9d2f99871aa816618)`, 2026. Commit 665ea4c; accessed:
2026-09-22.

[19] The PHP Group. PHP source repository. GitHub repository, `[https://github.com/](https://github.com/php/php-src/tree/c8912639008a89a195a258fc8cb924b5763c6766)`
`[php/php-src/tree/c8912639008a89a195a258fc8cb924b5763c6766](https://github.com/php/php-src/tree/c8912639008a89a195a258fc8cb924b5763c6766)`, 2026. Commit
c891263; accessed: 2026-09-22.

[20] Universal Ctags Developers. Universal Ctags source repository.
GitHub repository, `[https://github.com/universal-ctags/ctags/tree/](https://github.com/universal-ctags/ctags/tree/243595eebc1178ac04695524ee5f8356cc28d480)`
`[243595eebc1178ac04695524ee5f8356cc28d480](https://github.com/universal-ctags/ctags/tree/243595eebc1178ac04695524ee5f8356cc28d480)`, 2026. Commit 243595e; accessed:
2026-09-22.

[21] Benjamin Klieger, Charis Charitsis, Miroslav Suzara, Sierra Wang, Nick Haber, and John C.

Mitchell. ChatCollab: Exploring collaboration between humans and AI agents in software teams.
_arXiv preprint arXiv:2412.01992_, 2024. URL `[https://arxiv.org/abs/2412.01992](https://arxiv.org/abs/2412.01992)` .

[22] Zhiwei Liu, Weiran Yao, Zuxin Liu, Juntao Tan, Jianguo Zhang, Frank Wang, Sukhandeep Nahal,

Huan Wang, Shelby Heinecke, Silvio Savarese, and Caiming Xiong. SlackAgents: Scalable
collaboration of AI agents in workspaces. In _Proceedings of the 2025 Conference on Empirical_
_Methods in Natural Language Processing:_ _System Demonstrations_, pages 969–982. Association
for Computational Linguistics, November 2025. doi: 10.18653/v1/2025.emnlp-demos.76. URL
`[https://aclanthology.org/2025.emnlp-demos.76/](https://aclanthology.org/2025.emnlp-demos.76/)` .
