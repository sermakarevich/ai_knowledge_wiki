> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# References and Replication Package
**In one sentence:** The paper grounds its claims in 26 references spanning memory systems, memory benchmarks, and retrieval/agent foundations, plus its own experiment code and study dataset for replication.
## Key points
- The chunk lists 26 numbered references [1]–[26] forming the paper's evidence base for memory systems and evaluation.
- Three memory-system references anchor the compared backends: AContext (2026, Agent Skills as a Memory Layer), Mem0 (Chhikara et al. 2025, production-ready long-term memory), and Hindsight is 20/20 (Latimer et al. 2025, memory that retains, recalls, and reflects).
- Additional memory architectures cited include MemGPT (Packer et al. 2023), MemoryBank (Zhong et al. 2024), MIRIX (Wang and Chen 2025), A-MEM (Xu et al. 2025), and Memory-R1 (Yan et al. 2026).
- Memory evaluation references include MemoryArena (He et al. 2026, interdependent multi-session tasks), MemBench (Tan et al. 2025), LongMemEval (Wu et al. 2025), and prior long-term memory studies by Maharana et al. (2024) and Hu et al. (2026).
- Retrieval and agent foundations cited are Retrieval-Augmented Generation (Lewis et al. 2020), Lost in the Middle (Liu et al. 2024), ReAct (Yao et al. 2023), Reflexion (Shinn et al. 2023), Toolformer (Schick et al. 2023), and Generative Agents (Park et al. 2023).
- The replication package is reference [18]: Experiment Code for Memory Matters, but Retrieval Is Not Enough at https://github.com/nasiriubat/memory-benchmark.
- The study dataset is reference [19]: Study Dataset for Memory Matters, but Retrieval Is Not Enough, doi:10.5281/zenodo.23118933.
---
## Memory systems cited
**Covers:** References [1], [3], [6], [11], [17], [21], [22], [26]

| Ref | Citation as listed |
|-----|--------------------|
| [1] | AContext. 2026. AContext: Agent Skills as a Memory Layer. https://acontext.io/. Accessed: 2026-05-28. |
| [3] | Prateek Chhikara, Dev Khant, Saket Aryan, Taranjeet Singh, and Deshraj Yadav. 2025. Mem0: Building Production-Ready AI Agents with Scalable Long-Term Memory. arXiv preprint arXiv:2504.19413 (2025). doi:10.48550/arXiv.2504.19413 |
| [6] | Chris Latimer, Nicoló Boschi, Andrew Neeser, Chris Bartholomew, Gaurav Srivastava, Xuan Wang, and Naren Ramakrishnan. 2025. Hindsight is 20/20: Building Agent Memory that Retains, Recalls, and Reflects. arXiv preprint arXiv:2512.12818 (2025). doi:10.48550/arXiv.2512.12818 |
| [11] | Charles Packer, Sarah Wooders, Kevin Lin, Vivian Fang, Shishir G. Patil, Ion Stoica, and Joseph E. Gonzalez. 2023. MemGPT: Towards LLMs as Operating Systems. arXiv:2310.08560 [cs.AI] https://arxiv.org/abs/2310.08560 |
| [17] | Yu Wang and Xi Chen. 2025. MIRIX: Multi-Agent Memory System for LLM-Based Agents. arXiv preprint arXiv:2507.07957 (2025). doi:10.48550/arXiv.2507.07957 |
| [21] | Wujiang Xu, Zujie Liang, Kai Mei, Hang Gao, Juntao Tan, and Yongfeng Zhang. 2025. A-MEM: Agentic Memory for LLM Agents. In Advances in Neural Information Processing Systems. |
| [22] | Sikuan Yan et al. 2026. Memory-R1: Enhancing Large Language Model Agents to Manage and Utilize Memories via Reinforcement Learning. In Proceedings of the 64th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), 12805–12825. doi:10.18653/v1/2026.acl-long.583 |
| [26] | Wanjun Zhong et al. 2024. MemoryBank: Enhancing Large Language Models with Long-Term Memory. In Proceedings of the AAAI Conference on Artificial Intelligence, Vol. 38. 19724–19731. doi:10.1609/aaai.v38i17.29946 |

## Memory benchmarks and evaluation cited
**Covers:** References [2], [4], [5], [10], [15], [20], [24]

| Ref | Citation as listed |
|-----|--------------------|
| [2] | David Castillo-Bolado et al. 2024. Beyond Prompts: Dynamic Conversational Benchmarking of Large Language Models. In Advances in Neural Information Processing Systems. |
| [4] | Zexue He et al. 2026. MemoryArena: Benchmarking Agent Memory in Interdependent Multi-Session Agentic Tasks. arXiv preprint arXiv:2602.16313 (2026). https://arxiv.org/abs/2602.16313 |
| [5] | Yuanzhe Hu, Yu Wang, and Julian McAuley. 2026. Evaluating Memory in LLM Agents via Incremental Multi-Turn Interactions. In Proceedings of the Fourteenth International Conference on Learning Representations. |
| [10] | Adyasha Maharana et al. 2024. Evaluating Very Long-Term Conversational Memory of LLM Agents. In Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), 13851–13870. doi:10.18653/v1/2024.acl-long.747 |
| [15] | Haoran Tan et al. 2025. MemBench: Towards More Comprehensive Evaluation on the Memory of LLM-based Agents. In Findings of the Association for Computational Linguistics: ACL 2025, 19336–19352. doi:10.18653/v1/2025.findings-acl.989 |
| [20] | Di Wu et al. 2025. LongMemEval: Benchmarking Chat Assistants on Long-Term Interactive Memory. In Proceedings of the Thirteenth International Conference on Learning Representations. |
| [24] | Chaoqun Zhan et al. 2026. MemoryLake on MemoryArena: A Matched Study of Agent Memory Backends. arXiv preprint arXiv:2608.13883 (2026). |

## Retrieval, survey, and agent foundations cited
**Covers:** References [7], [8], [9], [12], [13], [14], [16], [23], [25]

| Ref | Citation as listed |
|-----|--------------------|
| [7] | Patrick Lewis et al. 2020. Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks. In Advances in Neural Information Processing Systems, Vol. 33. 9459–9474. |
| [8] | Nelson F. Liu et al. 2024. Lost in the Middle: How Language Models Use Long Contexts. Transactions of the Association for Computational Linguistics 12 (2024), 157–173. |
| [9] | Junyu Luo et al. 2025. Large Language Model Agent: A Survey on Methodology, Applications and Challenges. arXiv preprint arXiv:2503.21460 (2025). doi:10.48550/arXiv.2503.21460 |
| [12] | Joon Sung Park et al. 2023. Generative Agents: Interactive Simulacra of Human Behavior. In Proceedings of the 36th Annual ACM Symposium on User Interface Software and Technology. 1–22. |
| [13] | Timo Schick et al. 2023. Toolformer: Language Models Can Teach Themselves to Use Tools. In Advances in Neural Information Processing Systems, Vol. 36. 68539–68551. |
| [14] | Noah Shinn et al. 2023. Reflexion: Language Agents with Verbal Reinforcement Learning. In Advances in Neural Information Processing Systems, Vol. 36. 8634–8652. |
| [16] | Lei Wang et al. 2024. A Survey on Large Language Model Based Autonomous Agents. Frontiers of Computer Science 18 (2024), 186345. doi:10.1007/s11704-024-40231-1 |
| [23] | Shunyu Yao et al. 2023. ReAct: Synergizing Reasoning and Acting in Language Models. In Proceedings of the 11th International Conference on Learning Representations. |
| [25] | Zeyu Zhang et al. 2025. A Survey on the Memory Mechanism of Large Language Model-Based Agents. ACM Transactions on Information Systems 43, 6 (2025), 1–47. doi:10.1145/3748302 |

## Replication package — code and dataset
**Covers:** References [18]–[19]

Verbatim entries:

> "[18] Muhammad Waseem, Md Nasir Uddin Shuvo, and Md Aidul Islam. 2026. Experiment Code for Memory Matters, but Retrieval Is Not Enough. GitHub. https://github.com/nasiriubat/memory-benchmark"

> "[19] Muhammad Waseem, Md Nasir Uddin Shuvo, and Md Aidul Islam. 2026. Study Dataset for Memory Matters, but Retrieval Is Not Enough. doi:10.5281/zenodo.23118933"

**Covers:** References [1]–[26], with replication pointers at [18]–[19]
