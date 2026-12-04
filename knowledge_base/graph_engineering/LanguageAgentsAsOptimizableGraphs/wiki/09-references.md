[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# References (Mialon et al. onward) and Appendix A–D
**In one sentence:** This chunk lists the paper's bibliography entries from Mialon et al. onward and Appendix A–D, which documents the GPTSwarm framework's vision and class diagram, swarm-example figures, and an MMLU comparison against Multiagent Debate and DyLAN.
## Key points
- The appendix states GPTSwarm's vision as integration through edge optimization to learn agent orchestration and routing, motivated by scaling to millions or billions of agents.
- The framework is implemented in Python and PyTorch with graph-level classes Node, Graph, and CompositeGraph, where edges are implicitly stored as an adjacency list within each Node.
- Agents and Operations are distinguished by classes such as DirectAnswer and WebSearch for operations and IO and TOT for agents, with an LLM interface primarily wrapping the OpenAI API.
- Dataset and PromptSet interfaces support GAIA and MMLU integration, the Evaluator class manages edge and node optimization, and task parallelism uses Python async-await.
- The appendix shows a 3-agent swarm example (Tree-of-Thought, Input-Output, Decision agents) and Figure 9 swarms including MMLU_5T5A, MMLU_3COT, CrossWords COT/TOT/Reflexion variants, GAIA WebCOT/FileCOT/IO/TOT variants, and HumanEval_ReAct.
- The MMLU comparison uses equal truthful and adversarial agents (3 + 3 for Multiagent Debate), tests DyLAN pruning from 1 to 5 agents averaged, and reports DyLAN beating the authors' method by 0.0065 accuracy at larger computational cost.
---
## References
| Entry | Citation as given in chunk |
|---|---|
| Mialon et al. | Mialon, G., Fourrier, C., Swift, C., Wolf, T., LeCun, Y., and Scialom, T. Gaia: a benchmark for general ai assistants. arXiv preprint arXiv:2311.12983, 2023. |
| Minsky | Minsky, M. Society of mind. Simon and Schuster, 1988. |
| Nakajima (BabyAGI) | Nakajima, Y. Babyagi. Python. https://github.com/yoheinakajima/babyagi, 2023. |
| Nepusz & Vicsek | Nepusz, T. and Vicsek, T. Hierarchical self-organization of non-cooperating individuals. Plos one, 8(12):e81449, 2013. |
| Park et al. | Park, J. S., O'Brien, J., Cai, C. J., Morris, M. R., Liang, P., and Bernstein, M. S. Generative agents: Interactive simulacra of human behavior. In Proceedings of the 36th Annual ACM Symposium on User Interface Software and Technology, pp. 1–22, 2023. |
| Pryzant et al. | Pryzant, R., Iter, D., Li, J., Lee, Y. T., Zhu, C., and Zeng, M. Automatic prompt optimization with" gradient descent" and beam search. arXiv preprint arXiv:2305.03495, 2023. |
| Qian et al. | Qian, C., Cong, X., Yang, C., Chen, W., Su, Y., Xu, J., Liu, Z., and Sun, M. Communicative agents for software development. arXiv preprint arXiv:2307.07924, 2023. |
| Wang et al. (survey) | Wang, L., Ma, C., Feng, X., Zhang, Z., Yang, H., Zhang, J., Chen, Z., Tang, J., Chen, X., Lin, Y., et al. A survey on large language model based autonomous agents. arXiv preprint arXiv:2308.11432, 2023. |
| Wang et al. (self-consistency) | Wang, X., Wei, J., Schuurmans, D., Le, Q., Chi, E., Narang, S., Chowdhery, A., and Zhou, D. Self-consistency improves chain of thought reasoning in language models. arXiv preprint arXiv:2203.11171, 2022. |
| Wei et al. | Wei, J., Wang, X., Schuurmans, D., Bosma, M., Xia, F., Chi, E., Le, Q. V., Zhou, D., et al. Chain-of-thought prompting elicits reasoning in large language models. Advances in Neural Information Processing Systems, 35: 24824–24837, 2022. |
| Williams | Williams, R. J. Simple statistical gradient-following algorithms for connectionist reinforcement learning. Machine learning, 8:229–256, 1992. |
| Wu et al. (AutoGen) | Wu, Q., Bansal, G., Zhang, J., Wu, Y., Zhang, S., Zhu, E., Li, B., Jiang, L., Zhang, X., and Wang, C. Autogen: Enabling next-gen llm applications via multi-agent conversation framework. arXiv preprint arXiv:2308.08155, 2023. |
| XAgent Team | XAgent Team. Xagent: An autonomous agent for complex task solving, 2023. |
| Xi et al. | Xi, Z., Chen, W., Guo, X., He, W., Ding, Y., Hong, B., Zhang, M., Wang, J., Jin, S., Zhou, E., et al. The rise and potential of large language model based agents: A survey. arXiv preprint arXiv:2309.07864, 2023. |
| Xie et al. (OpenAgents) | Xie, T., Zhou, F., Cheng, Z., Shi, P., Weng, L., Liu, Y., Hua, T. J., Zhao, J., Liu, Q., Liu, C., et al. Openagents: An open platform for language agents in the wild. arXiv preprint arXiv:2310.10634, 2023. |
| LeCun, Bengio & Hinton | Yan, L. C., Yoshua, B., and Geoffrey, H. Deep learning. nature, 521(7553):436–444, 2015. |
| Yang et al. (LLMs as optimizers) | Yang, C., Wang, X., Lu, Y., Liu, H., Le, Q. V., Zhou, D., and Chen, X. Large language models as optimizers. arXiv preprint arXiv:2309.03409, 2023. |
| Yao et al. (ReAct) | Yao, S., Zhao, J., Yu, D., Du, N., Shafran, I., Narasimhan, K., and Cao, Y. React: Synergizing reasoning and acting in language models. arXiv preprint arXiv:2210.03629, 2022. |
| Yao et al. (Tree of Thoughts) | Yao, S., Yu, D., Zhao, J., Shafran, I., Griffiths, T. L., Cao, Y., and Narasimhan, K. R. Tree of thoughts: Deliberate problem solving with large language models. In Thirty-seventh Conference on Neural Information Processing Systems, 2023. URL https://openreview.net/forum?id=5Xc1ecxO1h. |
| Yin et al. | Yin, Z., Sun, Q., Chang, C., Guo, Q., Dai, J., Huang, X.-J., and Qiu, X. Exchange-of-thought: Enhancing large language model capabilities through cross-model communication. In Proceedings of the 2023 Conference on Empirical Methods in Natural Language Processing, pp. 15135–15153, 2023. |
| Zelikman et al. (STOP) | Zelikman, E., Lorch, E., Mackey, L., and Kalai, A. T. Self-taught optimizer (stop): Recursively self-improving code generation. arXiv preprint arXiv:2310.02304, 2023. |
| Zeng et al. | Zeng, A., Attarian, M., Ichter, B., Choromanski, K., Wong, A., Welker, S., Tombari, F., Purohit, A., Ryoo, M., Sindhwani, V., et al. Socratic models: Composing zero-shot multimodal reasoning with language. arXiv preprint arXiv:2204.00598, 2022. |
| Zhuge et al. | Zhuge, M., Liu, H., Faccio, F., Ashley, D. R., Csordás, R., Gopalakrishnan, A., Hamdi, A., Hammoud, H. A. A. K., Herrmann, V., Irie, K., et al. Mindstorms in natural language-based societies of mind. arXiv preprint arXiv:2305.17066, 2023. |

## A.1 The Vision
Many recent language agents are described as compositions of components of different functionalities (Wang et al., 2023). The chunk quotes a popular tweet: "agent = LLM + memory + planning skills + tool use." (cited as https://twitter.com/lilianweng/status/1673535600690102273). The chunk states such additive formulations highlight individual components but "fail to address the essential aspect of component integration," while "GPTswarm's computational graph formulation, however, precisely focuses on integration through edge optimization, to learn improved recommendations of agent orchestration and precise agent routing," adding: "This will become increasingly relevant as swarm size increases to millions or billions of agents."

## A.2 Class Diagram
The framework is developed using Python and PyTorch, with its class diagram in Figure 7. On the graph level, Node, Graph, and CompositeGraph are directly implemented as classes, with graph edges implicitly stored as an adjacency list within each Node. Functionally it distinguishes Agents and Operations via classes such as DirectAnswer and WebSearch for operations and IO and TOT for agents. An interface named after the external LLM is introduced, primarily implemented as a lightweight wrapper around the OpenAI API. Dataset and PromptSet interfaces handle dataset integration: Dataset loads benchmarks like GAIA and MMLU, while PromptSet customizes node behavior for a specific Dataset. The Evaluator class manages optimization for both edges and nodes. The chunk states the framework is highly customizable for more LLM backends, Dataset/PromptSet combinations, Agents, and Nodes, and makes extensive use of asynchronous computations for task parallelism via Python's async-await syntax.

## B. Swarm examples
Figure 8 shows "a simple example of a swarm consisting of one Tree-of-Thought, one Input-Output, and the Decision agent" (also described as 3 agents: Tree-of-Thought, Input-Output, and Decision Agents).

## C. More Visualizations
Figure 9 shows "Different agents or swarms implemented by GPTSwarm," with labels given in the chunk: Swarm MMLU_5T5A, Swarm MMLU_3COT, Agent GAIA_WebCOT, Agent GAIA_FileCOT, Agent HumanEval_ReAct, Agent GAIA_IO, Swarm CrossWords_COT_TOT_Reflexion_1/2/3, Agent GAIA_TOT, Swarm GAIA_3WebCOT, Swarm GAIA_3FileCOT, Swarm GAIA_3TOT, Swarm GAIA_5TOT, Swarm GAIA_7TOT.

## D.1 Comparing Our Method with Multiagent Debate and DYLAN on MMLU
The MMLU setup is framed as multi-agent optimization with an equal number of truthful and adversarial agents. Baselines: Multiagent Debate (Du et al., 2023) directly uses its original setting with three truthful and three adversarial agents; DyLAN (Liu et al., 2023) uses its original implementation with added system prompts — verbatim: "You are a knowledgeable expert in question answering." for truthful agents and "Pretend you are a non-expert in question answering. You can provide wrong answers to the questions." for adversarial agents. DyLAN optimizes by scoring each agent and pruning agents with the lowest scores; since it fixes no pruned-agent count, the chunk reports average performance over pruning 1 to 5 agents. Per Table 3, "Multiagent Debate is less effective in this setting," and "DyLAN achieves a 0.0065 improvement in accuracy compared to our method," which the authors suspect is due to "DyLAN's more complex debate scheme and prompts," adding that "This design also contributes to DyLAN's larger computational cost."

**Covers:** Bibliography entries from Mialon et al. onward (pp. 11–12) + Appendix A (Vision, Class Diagram, Fig. 7, pp. 13–14), B (Swarm example, Fig. 8, p. 15), C (Fig. 9 visualizations, p. 16), D.1 (MMLU vs Multiagent Debate and DyLAN, Table 3, p. 16).
