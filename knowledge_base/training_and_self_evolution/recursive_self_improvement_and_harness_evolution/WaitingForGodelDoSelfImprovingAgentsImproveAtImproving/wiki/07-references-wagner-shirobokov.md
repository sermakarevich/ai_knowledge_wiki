[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# References: Wagner, Shirobokov et al. citation block and Appendix A opening
**In one sentence:** This chunk is a bibliography span from AlphaEvolve through Zweiger et al. plus the opening of Appendix A, which defines agents as fixed model weights paired with an editable harness stored as patch stacks with a 6-hour edit limit.
## Key points
- This chunk is mostly a references-only span carrying no result or conclusion about recursive self-improvement.
- The reference span runs alphabetically from AlphaEvolve (arXiv:2506.13131, 2025) through Zweiger et al. (self-adapting language models, NeurIPS 2025), across paper pages 14–16.
- Appendix A opens by listing its contents: what an agent is (A.1), editable code (A.2), the initial agent A0 harness (A.3), prompts (A.4), prior-generation logs (A.5), parent selection (A.6), benchmarks (A.7), and the Hyperagents ablation (A.8).
- An agent is defined as model weights plus a harness code repository, and within each run the weights stay fixed so every edit changes only the harness.
- The harness implements two roles — a task agent that solves benchmark tasks and a meta agent that edits a repository — with the model assignment described in Section 4.1.
- Every agent after the initial A0 is stored as a stack of code patches against a read-only trusted snapshot of A0 and rebuilt by applying that patch stack to a fresh copy.
- Each edit is limited to 6 h of wall-clock time, with no separate token or cost limit, and during an edit the editor A can inspect its own repository while editing a copy of B.
- Section A.2 appears only as the heading "Trusted and editable code" with no further content in this chunk.
---
## Reference entries in this span
**Covers:** Reference entries (Wagner, Shirobokov et al. citation block); chunk lines 1–257, paper pages 14–16

| Entry | Citation as given in chunk |
|---|---|
| AlphaEvolve | P.-S., Wagner, A. Z., Shirobokov, S., Kozlovskii, B., Ruiz, F. J. R., Mehrabian, A., Kumar, M. P., See, A., Chaudhuri, S., Holland, G., Davies, A., Nowozin, S., Kohli, P., and Balog, M. AlphaEvolve: A coding agent for scientific and algorithmic discovery. arXiv preprint arXiv:2506.13131, 2025. |
| Preparedness Framework | OpenAI. Preparedness Framework, Version 2, April 2025. |
| Research acceleration | OpenAI. Research acceleration: The jagged frontier. November 2026. |
| Intelligence explosions | Ord, T. The dynamics of intelligence explosions. arXiv preprint arXiv:2608.14426, 2026. |
| KernelBench | Ouyang, A., Guo, S., Arora, S., Zhang, A. L., Hu, W., Ré, C., and Mirhoseini, A. KernelBench: Can LLMs write efficient GPU kernels? In International Conference on Machine Learning, 2025. |
| PostTrainBench | Rank, B., Bhatnagar, H., Prabhu, A., Eisenberg, S., Nguyen, K., Bethge, M., and Andriushchenko, M. PostTrainBench: Can LLM agents automate LLM post-training? In International Conference on Machine Learning, 2026. |
| Self-improving coding agent | Robeyns, M., Szummer, M., and Aitchison, L. A self-improving coding agent. arXiv preprint arXiv:2504.15228, 2025. |
| RSI-Exam | RSI-Exam Team. RSI-Exam: Benchmarking recursive self improvement through executable research. 2026. |
| Schmidhuber thesis | Schmidhuber, J. Evolutionary principles in self-referential learning, or on learning how to learn: the meta-meta-... hook. Diploma thesis, Technische Universität München, 1987. |
| Fast-weight memories | Schmidhuber, J. Learning to control fast-weight memories: An alternative to dynamic recurrent networks. Neural Computation, 4(1):131–139, 1992. |
| Self-referential weight matrix | Schmidhuber, J. A 'self-referential' weight matrix. In International conference on artificial neural networks, pp. 446–450. Springer, 1993. |
| Gödel machines | Schmidhuber, J. Gödel machines: Self-referential universal problem solvers making provably optimal self-improvements. arXiv preprint cs/0309048, 2003. |
| Shifting inductive bias | Schmidhuber, J., Zhao, J., and Wiering, M. Shifting inductive bias with success-story algorithm, adaptive levin search, and incremental self-improvement. Machine Learning, 28(1):105–130, 1997. |
| Beyond human data | Singh, A., et al. Beyond human data: Scaling self-training for problem-solving with language models. Transactions on Machine Learning Research, 2024. |
| Recursive self-improvement of AI research agents | Srikanth, D., Zhao, B., Xu, D., Wu, Y., and Jiang, Z. Recursive self-improvement of AI research agents. arXiv preprint arXiv:2609.26457, 2026. |
| Algorithm discovery with LLMs | Surina, A., Mansouri, A., Quaedvlieg, L. C. P. M., Seddas, A., Viazovska, M., Abbe, E., and Gulcehre, C. Algorithm discovery with LLMs: Evolutionary search meets reinforcement learning. In Second Conference on Language Modeling (COLM), 2025. |
| Weight-space programming | Takehi, R., Teoh, J., Zhang, A., and Khattab, O. Sparks of weight-space programming: LLMs can natively read & write neural network weights. Blog post, 2026. |
| AI-driven formal proof search | Tsoukalas, G., Kovsharov, A., Shirobokov, S., Surina, A., et al. Advancing mathematics research with AI-driven formal proof search. arXiv preprint arXiv:2605.22763, 2026. |
| HarnessOpt-Bench | Ursekar, V., Shanker, A., Maurya, Y., Yasser, S., Kalmath, V. S., Chatrath, V., and Xue, Y. HarnessOpt-Bench: Evaluating LLMs at harness optimization. arXiv preprint arXiv:2608.06301, 2026. |
| Huxley-Gödel machine | Wang, W., Piekos, P., Li, N., Laakom, F., Chen, Y., Ostaszewski, M., Zhuge, M., and Schmidhuber, J. Huxley-Gödel machine: Human-level coding agent development by an approximation of the optimal self-improving machine. In International Conference on Learning Representations, 2026. |
| Learned optimizers | Wichrowska, O., Maheswaranathan, N., Hoffman, M. W., Gómez Colmenarejo, S., Denil, M., de Freitas, N., and Sohl-Dickstein, J. Learned optimizers that scale and generalize. In International Conference on Machine Learning, 2017. |
| RE-Bench | Wijk, H., et al. RE-Bench: Evaluating frontier AI R&D capabilities of language model agents against human experts. In International Conference on Machine Learning, 2025. |
| StreamBench | Wu, C.-K., Tam, Z. R., Lin, C.-Y., Chen, Y.-N., and Lee, H.-y. StreamBench: Towards benchmarking continuous improvement of language agents. In Advances in Neural Information Processing Systems Datasets and Benchmarks Track, 2024. |
| Harness [2] | Xu, R., et al. Harness [2]: Recursive agent harnessing for an open world. arXiv preprint arXiv:2610.14224, 2026. |
| LLMs as optimizers | Yang, C., Wang, X., Lu, Y., Liu, H., Le, Q. V., Zhou, D., and Chen, X. Large language models as optimizers. In International Conference on Learning Representations, 2024a. |
| SWE-agent | Yang, J., Jimenez, C. E., Wettig, A., Lieret, K., Yao, S., Narasimhan, K., and Press, O. SWE-agent: Agent-computer interfaces enable automated software engineering. In Advances in Neural Information Processing Systems, 2024b. |
| Gödel agent | Yin, X., Wang, X., Pan, L., Lin, L., Wan, X., and Wang, W. Y. Gödel agent: A self-referential agent framework for recursively self-improvement. In Annual Meeting of the Association for Computational Linguistics, 2025. |
| Self-rewarding LMs | Yuan, W., Pang, R. Y., Cho, K., Li, X., Sukhbaatar, S., Xu, J., and Weston, J. Self-rewarding language models. In International Conference on Machine Learning, 2024. |
| Intelligence explosion microeconomics | Yudkowsky, E. Intelligence explosion microeconomics. Technical Report 2013-1, Machine Intelligence Research Institute, 2013. |
| Learning to discover at test time | Yuksekgonul, M., Koceja, D., Li, X., Bianchi, F., McCaleb, J., Wang, X., Kautz, J., Choi, Y., Zou, J., Guestrin, C., and Sun, Y. Learning to discover at test time. In International Conference on Machine Learning, 2026. |
| GLM-5.3-Flash | Z.ai. GLM-5.3-Flash. August 2026. |
| STaR | Zelikman, E., Wu, Y., Mu, J., and Goodman, N. D. STaR: Bootstrapping reasoning with reasoning. In Advances in Neural Information Processing Systems, 2022. |
| STOP | Zelikman, E., Lorch, E., Mackey, L., and Kalai, A. T. Self taught optimizer (STOP): Recursively self-improving code generation. In Conference on Language Modeling, 2024. |
| Self-Harness | Zhang, H., et al. Self-Harness: Harnesses that improve themselves. arXiv preprint arXiv:2606.09498, 2026a. |
| AFlow | Zhang, J., et al. AFlow: Automating agentic workflow generation. In International Conference on Learning Representations, 2025. |
| Darwin Gödel machine | Zhang, J., Hu, S., Lu, C., Lange, R., and Clune, J. Darwin Gödel machine: Open-ended evolution of self-improving agents. In International Conference on Learning Representations, 2026b. |
| Hyperagents | Zhang, J., Zhao, B., Yang, W., Foerster, J., Clune, J., Jiang, M., Devlin, S., and Shavrina, T. Hyperagents. In Advances in Neural Information Processing Systems, 2026c. |
| EvalResearchBench | Zhang, Y., Xu, T., Zhao, Y., Zhao, J., Wu, Q., and Wang, H. EvalResearchBench: Can AI agents build their own feedback for recursive self-improvement? arXiv preprint arXiv:2610.04184, 2026d. |
| Absolute zero | Zhao, A., et al. Absolute zero: Reinforced self-play reasoning with zero data. In Advances in Neural Information Processing Systems, 2025. |
| SEAGym | Zheng, C., Xue, C., Liang, B., Yang, J., and Zhang, C. SEAGym: An evaluation environment for self-evolving LLM agents. arXiv preprint arXiv:2606.17546, 2026. |
| Human-level prompt engineers | Zhou, Y., Muresanu, A. I., Han, Z., Paster, K., Pitis, S., Chan, H., and Ba, J. Large language models are human-level prompt engineers. In International Conference on Learning Representations, 2023. |
| GPTSwarm | Zhuge, M., Wang, W., Kirsch, L., Faccio, F., Khizbullin, D., and Schmidhuber, J. GPTSwarm: Language agents as optimizable graphs. In Proceedings of the 41st International Conference on Machine Learning, volume 235, pp. 62743–62767, 2024. |
| Self-adapting LMs | Zweiger, A., Pari, J., Guo, H., Akyürek, E., Kim, Y., and Agrawal, P. Self-adapting language models. In Advances in Neural Information Processing Systems, 2025. |

## Appendix A opening and what it lists
**Covers:** Appendix A intro (chunk lines 259–264, paper page 16)

The chunk's complete Appendix A scope statement is:

> "This appendix describes what an agent is (Section A.1), what parts of code an editor can change (Section A.2), the harness of the initial agent A0 (Section A.3), its prompts (Section A.4), the logs of previous generations that editors can access (Section A.5), the parent selection rule (Section A.6), the benchmarks (Section A.7) and the details of the Hyperagents ablation (Section A.8)."

## Agents as model weights and repositories (A.1)
**Covers:** Section A.1 (chunk lines 266–275)

The chunk defines the object of study verbatim as:

> "An agent pairs the weights of a language model with its harness, a code repository that runs the model (Section 3.1). In this study the weights stay fixed within each run, so every edit changes only the harness."

The harness implements two roles verbatim:

> "a task agent, which solves benchmark tasks, and a meta agent, which edits a repository. Which model runs each role is described in Section 4.1."

On storage and editing, the chunk states:

> "At the start of a run, the initial repository A0 is written once to a read-only trusted snapshot. Every later agent is stored as a stack of code patches against this snapshot, its patch stack, and is rebuilt on demand by applying the stack to a fresh copy."

> "During an edit to produce B [[A]], the editor A can inspect its own repository while it edits a copy of B. An edit is limited to 6 h of wall-clock time, with no separate token or cost limit."

## Trusted and editable code (A.2, heading only)
**Covers:** Section A.2 heading (chunk lines 277–277)

The chunk contains only the heading:

> "A.2. Trusted and editable code"

with no further sentences in this chunk. No tasks, metrics, numerical results, or figure references (`../images/*.png`) appear in this chunk, so no figures are embedded.
