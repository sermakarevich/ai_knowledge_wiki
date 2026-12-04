[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# References Fragment, Limitations, and SkillGrep Indexing Start
**In one sentence:** This chunk states SkillBrowser's limitations around imperfect need recognition, a fixed-repository six-subset evaluation, and asymmetric latency measurement, followed by a long references list and the opening of Appendix A defining SkillGrep's indexed skill representation.
## Key points
- SkillBrowser depends on imperfect capability-need recognition, and models may under-invoke useful skills on problems resembling ordinary internal reasoning, especially LogicBench and CHAMP.
- The beneficial/unnecessary partitions are model- and outcome-dependent diagnostics, not intrinsic necessity labels, and they omit two reference-outcome groups plus variability across repeated runs.
- Future work named in the chunk is improving need recognition through targeted training, preference optimization, or uncertainty modeling.
- The six-subset evaluation includes multi-step ToolQA interactions but uses a fixed repository, so it does not test continual skill addition, removal, updating, persistent cross-session reuse, or long-horizon interaction with an evolving repository.
- A static corpus isolates exposure behavior from indexing, versioning, and invalidation, and while the separation between agent interface and offline index could support dynamic repositories, this extensibility has not been evaluated.
- Retrieval adds latency and token savings depend on the task, while the LLM Selection timing excludes precomputed BM25 retrieval so reported latency is not a fully symmetric online-system comparison, and pooled significance tests do not establish the truncated claim.
- SkillGrep is introduced as the retrieval tool used by SkillBrowser to map an agent-generated retrieval intent to task-relevant skills, with Appendix A covering repository construction, query representation, hybrid retrieval procedure, and compatibility-aware selection.
- SkillGrep operates over an indexed skill repository where each skill is represented as the pair `sj = (mj, fj)` in equation (9), with Section A.1 titled "Retrieval-Oriented Skill Indexing".
---
## Limitations stated in the chunk
**Covers:** Limitations paragraphs preceding references (p. 10)

- Need recognition is imperfect: "S KILL B ROWSER depends on imperfect capability-need recognition. Models may under-invoke useful Skills on problems resembling ordinary internal reasoning, especially LogicBench and CHAMP."
- Partition caveat: "The beneficial/unnecessary partitions are model- and outcome-dependent diagnostics, not intrinsic necessity labels. They omit two reference-outcome groups and do not capture variability across repeated runs."
- Named remedy: "Improving need recognition through targeted training, preference optimization, or uncertainty modeling is future work."
- Fixed-repository scope: "Our six-subset evaluation includes multi-step ToolQA interactions but uses a fixed repository. It does not test continual Skill addition, removal, or updating, persistent cross-session reuse, or long-horizon interaction with an evolving repository."
- Static-corpus isolation: "A static corpus isolates exposure behavior from indexing, versioning, and invalidation. The separation between the agent interface and offline index could support dynamic repositories, but this extensibility has not been evaluated."
- Latency/token caveat: "Retrieval adds latency, and token savings depend on the task. The LLM Selection timing excludes precomputed BM25 retrieval, so reported latency is not a fully symmetric online-system comparison. Pooled significance tests do not establish" [sentence truncated in chunk].

## References fragment present in the chunk
**Covers:** References list fragment, Cai et al. through Zheng et al. plus Appendix A header

The chunk is dominated by a references fragment; cited entries visible include, verbatim in abbreviated form:

- Yuxuan Cai, Wei Li, Jie Zhou, Qin Chen, Xin Li, Bo Zhang, and Liang He. 2026. Ask only when needed: Proactive retrieval from memory and skills for experience-driven lifelong agents. Preprint, arXiv:2604.20572.
- Chishui Chen et al. 2026. Skill or skip? learning selective skill invocation in agentic tasks via dual-granularity preference learning. Preprint, arXiv:2606.00510.
- Hongcheol Cho, Ryangkyung Kang, and Youngeun Kim. 2026. Skillret: A large-scale benchmark for skill retrieval in llm agents.
- Xiang Fei, Xiawu Zheng, and Hao Feng. 2025. Mcp-zero: Active tool discovery for autonomous llm agents. Preprint, arXiv:2506.01056.
- Shuang Guo et al. 2026. Towards strategy-level rsi for skill-augmented agents: Learning when to reuse skills from execution feedback. Preprint, arXiv:2609.26863.
- Tingxu Han et al. 2026. Swe-skills-bench: Do agent skills actually help in real-world software engineering? Preprint, arXiv:2603.15401.
- Yanna Jiang et al. 2026. Sok: Agentic skills – beyond tool use in llm agents. Preprint, arXiv:2602.20867.
- Minghao Li et al. 2023. API-bank: A comprehensive benchmark for tool-augmented LLMs. In Proceedings of EMNLP 2023, pages 3102–3116.
- Qingyao Li et al. 2026a. Skillgate: Training in-policy skill selection in long-horizon agents. Preprint, arXiv:2608.18852.
- Xiangyi Li et al. 2026b. Skillsbench: Benchmarking how well agent skills work across diverse tasks. Preprint, arXiv:2602.12670.
- Dawei Liu et al. 2026. Graph of skills: Dependency-aware structural retrieval for massive agent skills. Preprint, arXiv:2604.05333.
- Elias Lumer et al. 2025. Scalemcp: Dynamic and auto-synchronizing model context protocol tools for llm agents. Preprint, arXiv:2505.06416.
- Bhrij Patel et al. 2026. Dynamic tool dependency retrieval for lightweight function calling. Preprint, arXiv:2512.17052.
- Shishir G. Patil et al. 2024. Gorilla: Large language model connected with massive apis. In NeurIPS, volume 37, pages 126544–126565.
- Yujia Qin et al. 2024. Toolllm: Facilitating large language models to master 16000+ real-world apis. In ICLR, volume 2024, pages 9695–9717.
- Hayley Ross et al. 2025. When2Call: When (not) to call tools. In Proceedings of NAACL 2025 (Volume 1: Long Papers), pages 3391–3409.
- Zhengliang Shi et al. 2025. Retrieval models aren't tool-savvy: Benchmarking tool retrieval for large language models. In Findings of ACL 2025, pages 24497–24524.
- Weihang Su et al. 2026. Skill retrieval augmentation for agentic ai. Preprint, arXiv:2604.24594.
- Chung-En Sun et al. 2026. Llm agents already know when to call tools – even without reasoning. Preprint, arXiv:2605.09252.
- Renxi Wang et al. 2025. Toolgen: Unified tool retrieval and calling via generation. In ICLR 2025 (Thirteenth International Conference on Learning Representations).
- Qiancheng Xu et al. 2024. Enhancing tool retrieval with iterative feedback from large language models. In Findings of EMNLP 2024, pages 9609–9619.
- Renjun Xu and Yang Yan. 2026. Agent skills for large language models: Architecture, acquisition, security, and the path forward. In First Workshop on Agent Skills.
- Shunyu Yao et al. 2023. React: Synergizing reasoning and acting in language models. In ICLR.
- YanZhao Zheng et al. 2026. Skillrouter: Skill routing for llm agents at scale. Preprint, arXiv:2603.22455.

No findings, numbers, or mechanisms beyond bibliographic facts are contained in this fragment.

## Appendix A opening — Detailed Design of SkillGrep
**Covers:** Appendix A header through A.1 opening, equation (9)

- Verbatim purpose statement: "S KILL G REP is the retrieval tool used by S KILL - B ROWSER to map an agent-generated retrieval intent to task-relevant skills. This appendix describes its repository construction, query representation, hybrid retrieval procedure, and compatibility-aware selection mechanism."
- Section header: "A.1 Retrieval-Oriented Skill Indexing"
- Verbatim representation: "S KILL G REP operates over an indexed skill repository. Each skill sj is represented as a pair" with equation (9): `sj = (mj , fj )`.
- The chunk ends mid-sentence after introducing the pair, so the meanings of `mj` and `fj` beyond the next chunk's structured-metadata detail are not present here.
