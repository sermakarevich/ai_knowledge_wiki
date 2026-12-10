[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# References
**In one sentence:** The paper grounds its harness-efficiency claims in a bibliography spanning agent harnesses and software, coding/web/OS benchmarks, tool-use and context-management methods, and human-interruption and cost-modeling foundations.
## Key points
- The harness/software references pin specific compared versions, including Claude Code 2.1.280, Sandbox Runtime 0.0.74, DeepSeek Harness 0.2.0-rc.2, Hermes Agent 0.18.2, Codex CLI 0.153.4, OpenCode 1.18.32, oh-my-pi 18.2.7, and Pi coding agent 0.80.7.
- The benchmark references cover SWE-bench Verified, Terminal-Bench (including Terminal-Bench 4.0 v4.0.0 with a 63-task CPU-only subset), OSWorld and OSWorld 2.0, WebArena and WebArena Verified, GDPval, DeepSWE, LiveSQLBench, MCP-Atlas, OfficeQA Pro, AutomationBench, DRACO, APEX-Agents, BrowseComp, and ProgramBench.
- The tool-use and protocol references include Model Context Protocol (MCP, 2024), Anthropic advanced tool use (24 November 2025), code execution with MCP (November 2025), code mode (Cloudflare Blog, September 2025), Toolformer, ToolLLM (16,000+ APIs), Gorilla, AutoGen, ReAct, SWE-agent, MemGPT, and Agent Workflow Memory.
- The context/inference-efficiency references include Prompt Cache (modular attention reuse), LLMLingua (prompt compression), ACON (context compression for long-horizon agents), FrugalGPT, SGLang, Lost in the Middle, Beyond a Million Tokens, and trajectory reduction (FSE, 3:1241–1263, 2026).
- The human-factors and work-interruption references include task-interruption resumption lag and cues (Altmann and Trafton, 2004), disruption and recovery of computing tasks (Iqbal and Horvitz, 2007), fragmented work (Mark et al., 2005), resumption strategies for interrupted programming tasks (Parnin and Rugaber, 2011), mixed-initiative user interfaces (Horvitz, 1999), and NASA-TLX (Hart, 2006).
- The cost, statistics, and evaluation-method references include validity of the single-processor approach (Amdahl, AFIPS '67 Spring, pp. 483–485), Green AI (CACM 63(12):54–63, 2020), bootstrap methods (Efron, Annals of Statistics 7(1):1–26, 1979), BM25 probabilistic relevance framework, CONSORT noninferiority/equivalence reporting (JAMA 308(24):2594–2604, 2012), reading rate meta-analysis (Brysbaert, 2019), typing observations from 136 million keystrokes (CHI 2018), measuring AI ability on long tasks, early-2025 AI productivity effects, AI agents that matter, and the holistic agent leaderboard.
- The harness-engineering and agent-design references include Harness engineering: Leveraging Codex in an agent-first world (OpenAI blog, 11 February 2026), Exploring super-agent design (DeepSeek Technical Article and Open-Source Prototype, 2026), Magentic-UI, Voyager, Hybrid Computer Use, Executable code actions elicit better LLM agents, AgentOccam, Terminal-Bench-Science v0.1.0, and A programming paradigm for spatiotemporal composability.
---
## References
**Covers:** References section (pp. 42–45 in chunk pagination)

### Agent harnesses, CLIs, and protocols
- Erik M. Altmann and J. Gregory Trafton. Task interruption: Resumption lag and the role of cues. In *Proceedings of the 26th Annual Conference of the Cognitive Science Society*, 2004.
- Gene M. Amdahl. Validity of the single processor approach to achieving large scale computing capabilities. In *Proceedings of the April 18–20, 1967, Spring Joint Computer Conference (AFIPS '67 Spring)*, pages 483–485, 1967.
- Anthropic. Introducing advanced tool use on the Claude developer platform. Anthropic engineering blog, 2025. Published 24 November 2025.
- Anthropic. Claude Code. Software, version 2.1.280, 2026a.
- Anthropic. Sandbox Runtime. Software, version 0.0.74, 2026b.
- Anthropic and Model Context Protocol contributors. Model Context Protocol (MCP). Specification / documentation, 2024.
- DeepSeek-AI. DeepSeek Harness. Software, version 0.2.0-rc.2, 2026.
- DeepSeek Harness Team. Exploring super-agent design: Towards a more autonomous agent system. DeepSeek Technical Article and Open-Source Prototype, 2026.
- Nous Research. Hermes Agent. Software, version 0.18.2, 2026.
- OpenAI. Codex CLI. Software, version 0.153.4, 2026.
- OpenCode contributors. OpenCode. Software, version 1.18.32, 2026.
- Stencil Labs. oh-my-pi (omp). Software, version 18.2.7, 2026.
- Mario Zechner. Pi coding agent. Software, version 0.80.7, 2026.
- Adam Jones and Conor Kelly. Code execution with MCP: Building more efficient agents. Anthropic Engineering Blog, November 2025.
- Kenton Varda and Sunil Pai. Code mode: the better way to use MCP. Cloudflare Blog, September 2025.
- Ryan Lopopolo. Harness engineering: Leveraging Codex in an agent-first world. OpenAI blog, 2026. Published 11 February 2026.

### Benchmarks and evaluation environments
- Chaithanya Bandi et al. MCP-Atlas: A large-scale benchmark for tool-use competency with real MCP servers. *arXiv preprint arXiv:2602.00933*, 2026.
- Joel Becker, Nate Rush, Elizabeth Barnes, and David Rein. Measuring the impact of early-2025 AI on experienced open-source developer productivity. *arXiv preprint arXiv:2507.09089*, 2025.
- BIRD Team. LiveSQLBench: A dynamic and contamination-free benchmark for evaluating LLMs on real-world text-to-SQL tasks. Public benchmark repository, 2025.
- Neil Chowdhury et al. Introducing SWE-bench Verified, 2024.
- Datacurve. DeepSWE. Public benchmark repository, 2026. Accessed 2026-11-23.
- Amine El Hattami, Megh Thakkar, Nicolas Chapados, and Chris Pal. WebArena Verified: Reliable evaluation for web agents. NeurIPS 2025 Workshop on Scaling Environments for Agents, 2025.
- Sayash Kapoor et al. Holistic agent leaderboard: The missing infrastructure for AI agent evaluation. In *International Conference on Learning Representations*, pages 98778–98849, 2026.
- Thomas Kwa et al. Measuring AI ability to complete long tasks. *arXiv preprint arXiv:2503.14499*, 2025.
- Ryan Marten. Terminal-Bench 4.0, 2026. Release v4.0.0; the CPU-only subset contains 63 tasks.
- Mike A. Merrill et al. Terminal-Bench: Benchmarking agents on hard, realistic tasks in command line interfaces. In *The Fourteenth International Conference on Learning Representations*, 2026.
- Krista Opsahl-Ong et al. OfficeQA Pro: An enterprise benchmark for end-to-end grounded reasoning. *arXiv preprint arXiv:2603.08655*, 2026.
- Tejal Patwardhan et al. GDPval: Evaluating AI model performance on real-world economically valuable tasks. In *The Fourteenth International Conference on Learning Representations*, 2026.
- Daniel Shepard and Robin Salimans. AutomationBench. *arXiv preprint arXiv:2604.18934*, 2026.
- Terminal-Bench-Science Team. Terminal-Bench-Science: Evaluating AI agents on research workflows across scientific domains, 2026. Version v0.1.0.
- Bertie Vidgen et al. APEX-Agents. *arXiv preprint arXiv:2601.14242*, 2026.
- Haoqing Wang et al. Hybrid Computer Use: A unified programmatic, semantic, and visual interface for general agents. *arXiv preprint arXiv:2610.41432*, 2026.
- Jason Wei et al. BrowseComp: A simple yet challenging benchmark for browsing agents. *arXiv preprint arXiv:2504.12516*, 2025.
- Tianbao Xie et al. OSWorld: Benchmarking multimodal agents for open-ended tasks in real computer environments. In *The Thirty-eighth Conference on Neural Information Processing Systems Datasets and Benchmarks Track*, 2024.
- John Yang et al. ProgramBench: Can language models rebuild programs from scratch? *arXiv preprint arXiv:2605.03546*, 2026.
- Mengqi Yuan et al. OSWorld 2.0: Benchmarking computer use agents on long-horizon real-world tasks. *arXiv preprint arXiv:2606.29537*, 2026.
- Joey Zhong et al. DRACO: A cross-domain benchmark for deep research accuracy, completeness, and objectivity. *arXiv preprint arXiv:2602.11685*, 2026.
- Shuyan Zhou et al. WebArena: A realistic web environment for building autonomous agents. In *The Twelfth International Conference on Learning Representations*, 2024.

### Tool use, agents, and context management
- Timo Schick et al. Toolformer: Language models can teach themselves to use tools. In *Advances in Neural Information Processing Systems*, volume 36, 2023.
- Yujia Qin et al. ToolLLM: Facilitating large language models to master 16000+ real-world APIs. In *International Conference on Learning Representations*, 2024.
- Shishir G. Patil et al. Gorilla: Large language model connected with massive APIs. In *Advances in Neural Information Processing Systems*, 2024.
- Qingyun Wu et al. AutoGen: Enabling next-gen LLM applications via multi-agent conversation. *arXiv preprint arXiv:2308.08155*, 2023.
- Shunyu Yao et al. ReAct: Synergizing reasoning and acting in language models. In *International Conference on Learning Representations*, 2023.
- John Yang et al. SWE-agent: Agent-computer interfaces enable automated software engineering. In *Advances in Neural Information Processing Systems*, volume 37, pages 50528–50652, 2024.
- Charles Packer et al. MemGPT: Towards LLMs as operating systems. *arXiv preprint arXiv:2310.08560*, 2023.
- Zora Zhiruo Wang et al. Agent workflow memory. In *Proceedings of the 42nd International Conference on Machine Learning*, 2025.
- In Gim et al. Prompt cache: Modular attention reuse for low-latency inference. In *Proceedings of Machine Learning and Systems*, volume 6, 2024.
- Huiqiang Jiang et al. LLMLingua: Compressing prompts for accelerated inference of large language models. In *Proceedings of the 2023 Conference on Empirical Methods in Natural Language Processing*, 2023.
- Minki Kang et al. ACON: Optimizing context compression for long-horizon LLM agents. In *Proceedings of the 43rd International Conference on Machine Learning*, volume 306 of *Proceedings of Machine Learning Research*, pages 55321–55375. PMLR, 2026.
- Lingjiao Chen, Matei Zaharia, and James Zou. FrugalGPT: How to use large language models while reducing cost and improving performance. *arXiv preprint arXiv:2305.05176*, 2023.
- Lianmin Zheng et al. SGLang: Efficient execution of structured language model programs. In *Advances in Neural Information Processing Systems*, 2024.
- Nelson F. Liu et al. Lost in the middle: How language models use long contexts. *Transactions of the Association for Computational Linguistics*, 12:157–173, 2024.
- Mohammad Tavakoli et al. Beyond a million tokens: Benchmarking and enhancing long-term memory in LLMs. *arXiv preprint arXiv:2510.27246*, 2025.
- Yuan-An Xiao et al. Reducing cost of LLM agents with trajectory reduction. *Proceedings of the ACM on Software Engineering*, 3(FSE):1241–1263, 2026.
- Xingyao Wang et al. Executable code actions elicit better LLM agents. In *International Conference on Machine Learning*, 2024.
- Ke Yang et al. AgentOccam: A simple yet strong baseline for LLM-based web agents. In *International Conference on Learning Representations*, pages 97533–97565, 2025.
- Guanzhi Wang et al. Voyager: An open-ended embodied agent with large language models. *arXiv preprint arXiv:2305.16291*, 2023.
- Hussein Mozannar et al. Magentic-UI: Towards human-in-the-loop agentic systems. *arXiv preprint arXiv:2507.22358*, 2025.
- Sayash Kapoor et al. AI agents that matter. *Transactions on Machine Learning Research*, 2025.
- Yifan Shi, Wei Zhang, and Tianyi Cui. A programming paradigm for spatiotemporal composability. *arXiv preprint arXiv:2608.25512*, 2026.

### Human factors, cost, and methods foundations
- Shamsi T. Iqbal and Eric Horvitz. Disruption and recovery of computing tasks: Field study, analysis, and directions. In *Proceedings of the SIGCHI Conference on Human Factors in Computing Systems*, pages 677–686, 2007.
- Gloria Mark, Victor M. Gonzalez, and Justin Harris. No task left behind? Examining the nature of fragmented work. In *Proceedings of the SIGCHI Conference on Human Factors in Computing Systems*, pages 321–330, 2005.
- Chris Parnin and Spencer Rugaber. Resumption strategies for interrupted programming tasks. *Software Quality Journal*, 19(1):5–34, 2011.
- Eric Horvitz. Principles of mixed-initiative user interfaces. In *Proceedings of the SIGCHI Conference on Human Factors in Computing Systems*, pages 159–166, 1999.
- Sandra G. Hart. NASA-Task Load Index (NASA-TLX); 20 years later. In *Proceedings of the Human Factors and Ergonomics Society Annual Meeting*, volume 50, pages 904–908, 2006.
- Marc Brysbaert. How many words do we read per minute? A review and meta-analysis of reading rate. *Journal of Memory and Language*, 109:104047, 2019.
- Vivek Dhakal et al. Observations on typing from 136 million keystrokes. In *Proceedings of the 2018 CHI Conference on Human Factors in Computing Systems*, 2018.
- Bradley Efron. Bootstrap methods: Another look at the jackknife. *The Annals of Statistics*, 7(1):1–26, 1979.
- Stephen Robertson and Hugo Zaragoza. The probabilistic relevance framework: BM25 and beyond. *Foundations and Trends in Information Retrieval*, 2009.
- Roy Schwartz et al. Green AI. *Communications of the ACM*, 63(12):54–63, 2020.
- Gilda Piaggio et al. and CONSORT Group. Reporting of noninferiority and equivalence randomized trials: Extension of the CONSORT 2010 statement. *JAMA*, 308(24):2594–2604, 2012.
