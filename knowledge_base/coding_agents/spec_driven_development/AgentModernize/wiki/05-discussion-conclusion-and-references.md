> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Discussion, Conclusion and References
**In one sentence:** This chunk contains only the reference entries [4] through [26] cited by the paper, with no discussion, limitation, or conclusion prose.
## Key points
- Reference [4] is S. Rugaber and K. Stirewalt, "Model-driven reverse engineering," *IEEE Software*, vol. 21, no. 4, pp. 45–53, 2004, doi:10.1109/MS.2004.23.
- References [5]–[7] cover LLMs trained on code and for software engineering: Chen *et al.* (2021, arXiv:2107.03374), Li *et al.* StarCoder (2023, arXiv:2305.06161), and Hou *et al.* systematic literature review (*ACM TOSEM*, 2024, doi:10.1145/3695988).
- References [8]–[9] and [26] cover reverse-engineering and workflow extraction: Brunelière *et al.* MoDisco (*Information and Software Technology*, vol. 56, no. 8, pp. 1012–1032, 2014), De Lucia *et al.* on COBOL-based applications (CSMR 2001), and Zou and Hung on extracting workflows from e-commerce applications (ICPC 2006, pp. 127–136).
- References [10]–[13] cover LLM code analysis, review, repair, and translation bugs: Li *et al.* (arXiv:2310.12357, 2023), Li *et al.* automating code review (ESEC/FSE 2022), Xia and Zhang on zero-shot program repair (ESEC/FSE 2022), and Pan *et al.* on bugs introduced while translating code (ICSE 2024).
- References [14]–[16] plus [23]–[24] cover multi-agent and self-refinement frameworks: Hong *et al.* MetaGPT (ICLR 2024), Qian *et al.* ChatDev (ACL 2024), Huang *et al.* AgentCoder (arXiv:2312.13010, 2023), Madaan *et al.* Self-Refine (NeurIPS 2023), and Shinn *et al.* Reflexion (NeurIPS 2023).
- References [17]–[22] and [25] cover testing, specification, and modernization foundations: Milner *Communication and Concurrency* (Prentice Hall, 1989), McKeeman differential testing (*Digital Technical Journal*, vol. 10, no. 1, pp. 100–107, 1998), Chen *et al.* metamorphic testing (Tech. Rep. HKUST-CS98-01, 1998), Leavens *et al.* on JML (Springer, pp. 175–188, 1999), Meyer design by contract (*IEEE Computer*, vol. 25, no. 10, pp. 40–51, 1992), OMG KDM v1.4 (formal/2016-02-01, 2016), and Zhang *et al.* review of source-code summarization (*Empirical Software Engineering*, vol. 29, art. 162, 2024).
---
## Reverse-engineering and modernization references
**Covers:** References [4], [8]–[9], [22], [26]

| Ref | Verbatim citation details in chunk |
|-----|------------------------------------|
| [4] | S. Rugaber and K. Stirewalt, "Model-driven reverse engineering," *IEEE Software*, vol. 21, no. 4, pp. 45–53, 2004. doi:10.1109/MS.2004.23 |
| [8] | H. Brunelière, J. Cabot, G. Dupé, and F. Madiot, "MoDisco: A model driven reverse engineering framework," *Information and Software Technology*, vol. 56, no. 8, pp. 1012–1032, 2014. doi:10.1016/j.infsof.2014.04.007 |
| [9] | A. De Lucia, A. R. Fasolino, and M. Napoli, "An approach for reverse engineering of COBOL-based applications," in *Proc. European Conference on Software Maintenance and Reengineering*, 2001. doi:10.1109/CSMR.2001.914982 |
| [22] | Object Management Group, "Architecture-Driven Modernization: Knowledge Discovery Meta-Model (KDM), v1.4," OMG Standard [formal/2016-02-01, 2016. Available: https://www.omg.org/spec/KDM/1.4 |
| [26] | Y. Zou and M. Hung, "An approach for extracting workflows from e-commerce applications," in *Proc. 14th IEEE International Conference on Program Comprehension (ICPC)*, 2006, pp. 127–136. doi:10.1109/ICPC.2006.9 |

## LLMs for code and software engineering references
**Covers:** References [5]–[7], [10]–[13], [25]

| Ref | Verbatim citation details in chunk |
|-----|------------------------------------|
| [5] | M. Chen *et al.*, "Evaluating large language models trained on code," *arXiv preprint arXiv:2107.03374*, 2021. |
| [6] | R. Li *et al.*, "StarCoder: may the source be with you!" *arXiv preprint arXiv:2305.06161*, 2023. |
| [7] | C. Hou *et al.*, "Large language models for software engineering: A systematic literature review," *ACM Transactions on Software Engineering and Methodology*, 2024. doi:10.1145/3695988 |
| [10] | Z. Li *et al.*, "Large language models for code analysis: Do LLMs really do their job?" *arXiv preprint arXiv:2310.12357*, 2023. |
| [11] | Z. Li *et al.*, "Automating code review activities by large-scale pre training," in *Proc. 30th ACM Joint European Software Engineering Conference (ESEC/FSE)*, 2022. doi:10.1145/3540250.3549081 |
| [12] | C. S. Xia and L. Zhang, "Less training, more repairing please: revisiting automated program repair via zero-shot learning," in *Proc. 30th ACM Joint European Software Engineering Conference (ESEC/FSE)*, 2022. doi:10.1145/3540250.3549101 |
| [13] | R. Pan *et al.*, "Lost in translation: A study of bugs introduced by large language models while translating code," in *Proc. IEEE/ACM International Conference on Software Engineering (ICSE)*, 2024. doi:10.1145/3597503.3639226 |
| [25] | X. Zhang, X. Hou, X. Qiao *et al.*, "A review of automatic source code summarization," *Empirical Software Engineering*, vol. 29, art. 162, 2024. doi:10.1007/s10664-024-10553-6 |

## Multi-agent, refinement, testing, and specification references
**Covers:** References [14]–[21], [23]–[24]

| Ref | Verbatim citation details in chunk |
|-----|------------------------------------|
| [14] | S. Hong *et al.*, "MetaGPT: Meta programming for a multi-agent collaborative framework," in *ICLR*, 2024. |
| [15] | C. Qian *et al.*, "ChatDev: Communicative agents for software development," in *ACL*, 2024. doi:10.18653/v1/2024.acl-long.810 |
| [16] | K. Huang *et al.*, "AgentCoder: Multi-agent-based code generation with iterative testing and optimisation," *arXiv preprint arXiv:2312.13010*, 2023. |
| [17] | R. Milner, *Communication and Concurrency*. Prentice Hall, 1989. ISBN: 978-0-13-115007-2. |
| [18] | W. McKeeman, "Differential testing for software," *Digital Technical Journal*, vol. 10, no. 1, pp. 100–107, 1998. |
| [19] | T. Y. Chen, S. C. Cheung, and S. M. Yiu, "Metamorphic testing: A new approach for generating next test cases," Tech. Rep. HKUST-CS98-01, 1998. |
| [20] | G. T. Leavens, A. L. Baker, and C. Ruby, "JML: A notation for detailed design," in *Behavioral Specifications of Businesses and Systems*, H. Kilov, B. Rumpe, and I. Simmonds, Eds. Springer, pp. 175–188, 1999. doi:10.1007/978-1-4615-5229-1_12 |
| [21] | B. Meyer, "Applying design by contract," *IEEE Computer*, vol. 25, no. 10, pp. 40–51, 1992. doi:10.1109/2.161279 |
| [23] | A. Madaan *et al.*, "Self-Refine: Iterative refinement with self-feedback," in *Advances in Neural Information Processing Systems (NeurIPS)*, 2023. |
| [24] | N. Shinn *et al.*, "Reflexion: Language agents with verbal reinforcement learning," in *Advances in Neural Information Processing Systems (NeurIPS)*, 2023. |

**Covers:** Reference entries [4]–[26] only; the chunk contains no discussion, limitations, threats-to-validity, or conclusion prose, and no figures.
