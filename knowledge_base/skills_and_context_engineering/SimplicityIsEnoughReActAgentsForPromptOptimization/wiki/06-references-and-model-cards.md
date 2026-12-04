[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# References and Model Cards
**In one sentence:** This chunk is the paper's references tail (including the GPT-5 system card entry) plus Appendix A results with a GPT-4.1 Mini optimizer and Appendix B ReAPO implementation and MCP-tool details.
## Key points
- The chunk cites "OpenAI. GPT-5 system card. Technical report, OpenAI, 2025. URL https://cdn.openai.com/gpt-5-system-card.pdf."
- The chunk also cites Qwen model cards: "Qwen Team. Qwen3.5-9B. Hugging Face model card, Alibaba Cloud, 2026a" and "Qwen3.5-122B-A10B ... 2026b".
- Appendix A repeats the headline protocol with "GPT-4.1 Mini as both Mopt and Msys, holding everything else fixed", extended to MIPROv2 and GEPA-Merge.
- Appendix A reports test scores with "95% CIs over five runs" and optimization cost in evaluation rollouts, with "MIPROv2, GEPA and GEPA-Merge on the same budget".
- Appendix B states "ReAPO is implemented as a LangGraph ReAct agent" and "The optimizer is model-agnostic: every optimizer model uses the same skill prompt σ."
- Context management uses a "context budget (600K characters, 400K for local models)" via a pre_model_hook, enabling "runs spanning >30 tool calls without context overflow".
- Target programs are "the same DSPy programs released with GEPA's artifact" (e.g. HoverMultiHop, HotpotQAProgram), wrapped into LangGraph nodes, with HotpotQA/HoVer as four-predictor pipelines, IFBench/PUPA two predictors, AIME/LiveBench-Math single predictor.
---
## References tail
**Covers:** Chunk bibliography section, paper pp. 11–12

Cited entries present in this chunk (verbatim):

- "OpenAI. GPT-5 system card. Technical report, OpenAI, 2025. URL https://cdn.openai.com/gpt-5-system-card.pdf."
- "Krista Opsahl-Ong, Michael J Ryan, Josh Purtell, David Broman, Christopher Potts, Matei Zaharia, and Omar Khattab. Optimizing Instructions and Demonstrations for Multi-Stage Language Model Programs. In Proceedings of the 2024 Conference on Empirical Methods in Natural Language Processing, pages 9340–9366. Association for Computational Linguistics, 2024. doi: 10.18653/v1/2024.emnlp-main.525."
- "Reid Pryzant, Dan Iter, Jerry Li, Yin Tat Lee, Chenguang Zhu, and Michael Zeng. Automatic prompt optimization with "gradient descent" and beam search. In Proceedings of the 2023 Conference on Empirical Methods in Natural Language Processing (EMNLP), pages 7957–7968. Association for Computational Linguistics, 2023."
- "Valentina Pyatkin, Saumya Malik, Victoria Graf, Hamish Ivison, Shengyi Huang, Pradeep Dasigi, Nathan Lambert, and Hannaneh Hajishirzi. Generalizing verifiable instruction following. In Advances in Neural Information Processing Systems (NeurIPS) Datasets and Benchmarks Track, 2025."
- "Qwen Team. Qwen3.5-9B. Hugging Face model card, Alibaba Cloud, 2026a. URL https://huggingface.co/Qwen/Qwen3.5-9B."
- "Qwen Team. Qwen3.5-122B-A10B. Hugging Face model card, Alibaba Cloud, 2026b. URL https://huggingface.co/Qwen/Qwen3.5-122B-A10B."
- "Zhihong Shao, Peiyi Wang, Qihao Zhu, Runxin Xu, Junxiao Song, Xiao Bi, Haowei Zhang, Mingchuan Zhang, Y.K. Li, Y. Wu, and Daya Guo. DeepSeekMath: Pushing the limits of mathematical reasoning in open language models. arXiv preprint arXiv:2402.03300, 2024."
- "Claudio Spiess, Mandana Vaziri, Louis Mandel, and Martin Hirzel. AutoPDL: Automatic prompt optimization for LLM agents. In Proceedings of the Fourth International Conference on Automated Machine Learning, volume 293 of Proceedings of Machine Learning Research, pages 13/1–20. PMLR, 2025."
- "Xinyuan Wang, Zhen Wang, Chenxi Li, Fan Bai, Haotian Luo, Jiayou Zhang, Nebojsa Jojic, Eric Xing, and Zhiting Hu. PromptAgent: Strategic planning with large language models enables expert-level prompt optimization. In International Conference on Learning Representations (ICLR), 2024."
- "Colin White, Samuel Dooley, Manley Roberts, Arka Pal, Benjamin Feuer, Siddhartha Jain, Ravid Shwartz-Ziv, Neel Jain, Khalid Saifullah, Sreemanti Dey, Shubh-Agrawal, Sandeep Singh Sandha, Siddartha Naidu, Chinmay Hegde, Yann LeCun, Tom Goldstein, Willie Neiswanger, and Micah Goldblum. LiveBench: A challenging, contamination-limited LLM benchmark. In International Conference on Learning Representations (ICLR), 2025."
- "Chengrun Yang, Xuezhi Wang, Yifeng Lu, Hanxiao Liu, Quoc V. Le, Denny Zhou, and Xinyun Chen. Large language models as optimizers. In International Conference on Learning Representations (ICLR), 2024."
- "Zhilin Yang, Peng Qi, Saizheng Zhang, Yoshua Bengio, William W. Cohen, Ruslan Salakhutdinov, and Christopher D. Manning. HotpotQA: A dataset for diverse, explainable multi-hop question answering. In Proceedings of the 2018 Conference on Empirical Methods in Natural Language Processing, pages 2369–2380. Association for Computational Linguistics, 2018."
- "Shunyu Yao, Jeffrey Zhao, Dian Yu, Nan Du, Izhak Shafran, Karthik Narasimhan, and Yuan Cao. ReAct: Synergizing reasoning and acting in language models. In International Conference on Learning Representations (ICLR), 2023."
- "Mert Yuksekgonul, Federico Bianchi, Joseph Boen, Sheng Liu, Pan Lu, Zhi Huang, Carlos Guestrin, and James Zou. Optimizing generative AI by backpropagating language model feedback. Nature, 639:609–616, 2025. doi: 10.1038/s41586-025-08661-4."
- "Qizheng Zhang, Changran Hu, Shubhangi Upasani, Boyuan Ma, Fenglu Hong, Vamsidhar Kamanuru, Jay Rainton, Chen Wu, Mengmeng Ji, Hanchen Li, Urmish Thakker, James Zou, and Kunle Olukotun. Agentic context engineering: Evolving contexts for self-improving language models. In International Conference on Learning Representations (ICLR), 2026."
- "Yongchao Zhou, Andrei Ioan Muresanu, Ziwen Han, Keiran Paster, Silviu Pitis, Harris Chan, and Jimmy Ba. Large language models are human-level prompt engineers. In International Conference on Learning Representations (ICLR), 2023."

## Appendix A — Results with a GPT-4.1 Mini optimizer
**Covers:** Appendix A / Figure 4

Verbatim setup:

> "The headline figure in the main text reports test scores under a GPT-5 optimizer. Figure 4 repeats the same protocol with GPT-4.1 Mini as both Mopt and Msys, holding everything else fixed."

Verbatim caption:

> "Figure 4: Same protocol as Figure 1 with GPT-4.1 Mini as both optimizer and system model, extended to MIPROv2 and GEPA-Merge. Left: Test scores with 95% CIs over five runs. Right: Optimization cost in evaluation rollouts, with MIPROv2, GEPA and GEPA-Merge on the same budget."

Numbers legible in the chunk's Figure 4 (right panel groupings and x-axis):

| Benchmark | Associated sample-size label | Associated optimization-cost label (rollouts) |
|---|---|---|
| HotpotQA | 900 | 6,871 |
| HoVer | 900 | 7,051 |
| AIME | 270 | 1,839 |
| LiveBench | 726 | 1,839 |
| IFBench | 1,050 | 3,593 |
| PUPA | 666 | 2,426 |

Left panel compares "Baseline", "MIPROv2", "GEPA", "GEPA-Merge", "ReAPO" on test score (%) from 30 to 100 across HotpotQA, HoVer, AIME, LiveBench, IFBench, PUPA. Exact bar heights are not legible as text in this chunk.

## Appendix B — Implementation details
**Covers:** Appendix B, p. 13

Verbatim lead:

> "ReAPO is implemented as a LangGraph ReAct agent with several engineering adaptations for long-horizon optimization:"

- "Context management. When the conversation exceeds a context budget (600K characters, 400K for local models), a pre_model_hook prunes older messages while preserving the system prompt, skill instructions, and recent evaluation results. This enables optimization runs spanning >30 tool calls without context overflow."
- "Anti-termination guard. A post_model_hook detects when the model attempts to terminate prematurely (producing text without tool calls before completing all requested rounds) and appends a continuation instruction."
- "Version tracking. Each prompt modification is tagged with a round identifier, enabling deterministic rollback via saved checkpoints. The optimizer writes prompts to a log directory before applying them, creating an immutable audit trail."

Verbatim model-agnostic claim:

> "The optimizer is model-agnostic: every optimizer model uses the same skill prompt σ."

Target program wrapping (verbatim):

> "On the public benchmarks, the systems being optimized are the same DSPy programs released with GEPA's artifact (e.g. HoverMultiHop, HotpotQAProgram), run as-is rather than reimplemented."

> "HotpotQA and HoVer are four-predictor retrieval pipelines, IFBench and PUPA have two predictors, and AIME and LiveBench-Math a single one. In every case the optimization target is each predictor's instruction ... Each program is wrapped into a LangGraph node."

Optimizer environment (verbatim):

> "The optimizer agent communicates with the gym through an MCP server that exposes the five tool categories of Section 3 as JSON-schemed function calls."

> "Each evaluation run streams OpenTelemetry spans into a per-experiment workspace, from which the Results Analysis tools reconstruct aggregate scores, per-datapoint pass/fail breakdowns, and execution traces."

## Table 9 — Per-tool functionality of the MCP tools
**Covers:** Table 9, p. 13

Verbatim table title: "Table 9: Per-tool functionality of the MCP tools exposed to the ReAct optimizer agent."

| Tool | Category | Functionality |
|---|---|---|
| get_agent_files | Inspection | List the files that constitute an agent's directory. |
| read_agent_file | Inspection | Read the raw contents of any agent file (e.g. agent.yaml). |
| summarize_agent | Inspection | Produce a concise summary of input/output schemas, prompts, and tools. |
| inspect_agent | Inspection | Return detailed agent metadata (full schemas, tags, evaluators). |
| inspect_tools | Inspection | Enumerate the tools attached to an agent with their signatures. |
| get_prompt | Inspection | Read a single named prompt (e.g. system, user). |
| update_prompt | Editing | Replace an agent prompt with a candidate revision, tagged with a round label. |
| run_agent_async | Execution | Launch an asynchronous evaluation of the agent on Dtrain. |
| get_run_status | Execution | Poll the status of an in-progress run. |
| wait_for_run | Execution | Block until an asynchronous run completes. |
| check_evals | Analysis | Inspect the evaluators and evaluation sets attached to an agent. |
| get_datapoint | Analysis | Retrieve a single datapoint, including gold expected behavior. |
| list_experiments | Analysis | Enumerate completed and in-progress experiments, e.g. when resuming a run. |
| get_experiment_results | Analysis | Return per-datapoint scores and details for a specific experiment/agent. |
| get_full_results | Analysis | Aggregate score plus a per-datapoint pass/fail breakdown. |
| get_agent_messages | Analysis | Recover the full LLM message history (turns, tool calls, results) of a run. |
| save_optimizer_log | Logging | Persist a file (prompt snapshot, score summary) in the optimizer workspace. |
| read_optimizer_log | Logging | Read back a previously saved optimizer log entry. |
| get_usage_stats | Logging | Report cumulative rollouts and prompt updates consumed so far. |
| reset_usage_stats | Logging | Reset the usage tracker for an agent. |
