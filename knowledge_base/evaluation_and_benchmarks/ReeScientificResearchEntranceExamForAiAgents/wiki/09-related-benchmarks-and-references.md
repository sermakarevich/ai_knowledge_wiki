[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Related Benchmarks and References — Long-Horizon-Terminal-Bench 2.0 and Appendices
**In one sentence:** This chunk lists related long-horizon and research-agent benchmarks in the references and then defines REE's five kinds of expert solution, five sources of problem difficulty, and the 12-hour run and evaluation settings.
## Key points
- Reference entry 14 is "Long-Horizon-Terminal-Bench 2.0: Automating Diverse Task Construction and Measuring Sustained Agent Progress", arXiv preprint arXiv:2610.14146, 2026.
- Expert solutions come in five kinds with exact counts: organized-evaluation entries (24 tasks), published methods (36 tasks), reference methods with a benchmark/dataset/toolkit (20 tasks), released tools with standing (9 tasks), and standard field methods differing from the starter (11 tasks).
- Section 5.2 reports margin and win rate only on the first two kinds, described as "the solutions built for the problem itself".
- Five challenge situations are illustrated, one task each: unseen sources, the field's own metric, approximate models, strong expert solutions, and a fixed budget.
- Each run gets four CPUs, 16 GB of memory, no network beyond the model interface, 12 hours of wall time, with the agent model's inference outside this budget and the context window set to each model's maximum.
- Final solutions are evaluated in a separate container with four CPUs and 8 GB of memory within the per-statement time limit, using the same grader, memory and time for starter and expert solutions.
- Grok 4.7 ran in Claude Code rather than its developer's harness, often ending turns with text-only replies without the tool call that would start further work, so runs stopped with hours left; its scores are therefore "those of Grok 4.7 in Claude Code".
---
## References cited in this chunk
**Covers:** reference list entries including item 14 Long-Horizon-Terminal-Bench 2.0

The chunk body is a reference list. Entries present in the chunk include:

- Item 14: "Long-Horizon-Terminal-Bench 2.0: Automating Diverse Task Construction and Measuring Sustained Agent Progress. arXiv preprint arXiv:2610.14146, 2026. https://arxiv.org/abs/2610.14146."
- Lupidi et al.: "AIRS-Bench: A Suite of Tasks for Frontier AI Research Science Agents. Transactions on Machine Learning Research, 2026. ISSN 2835-8856. https://openreview.net/forum?id=ELg8kRK9Wd. arXiv:2602.06855."
- Majumder et al.: "DiscoveryBench: Towards Data-Driven Discovery with Large Language Models. In International Conference on Learning Representations (ICLR), 2025. https://arxiv.org/abs/2407.01725."
- Mang et al.: "FrontierCS 2: A Benchmark for Computer Science R&D. arXiv preprint arXiv:2610.29932, 2026. https://arxiv.org/abs/2610.29932."
- Meng et al.: "RSIBench-Data: Benchmarking Data-Centric Research for Recursive Self-Improvement. arXiv preprint arXiv:2607.25886, 2026."
- Novikov et al.: "AlphaEvolve: A coding agent for scientific and algorithmic discovery. arXiv preprint arXiv:2506.13131, 2025."
- Gao et al.: "SINCERITIES: Inferring gene regulatory networks from time-stamped single cell transcriptional expression profiles. Bioinformatics, 34(2):258–266, 2018. doi: 10.1093/bioinformatics/btx575."
- Rossman: "EPANET 2 users manual. Technical Report EPA/600/R-00/057, U.S. Environmental Protection Agency, 2000."
- RSI-Exam Team: "RSI-Exam: Benchmarking Recursive Self-Improvement through Executable Research. GitHub repository and website https://rsi-exam.ai, 2026. https://github.com/aiming-lab/RSI-Exam. Accessed 24 October 2026."
- Sakana AI blog, 2026: "Sakana AI Agent Wins AtCoder Heuristic Contest (First AI to Place 1st). https://sakana.ai/ahc058/. 5 January 2026, on AtCoder Heuristic Contest 058, held 14 December 2025."
- Srikanth et al.: "Recursive self-improvement of AI research agents. arXiv preprint arXiv:2609.26457, 2026."
- Starace et al.: "PaperBench: Evaluating AI's Ability to Replicate AI Research. In Proceedings of the 42nd International Conference on Machine Learning, volume 267 of Proceedings of Machine Learning Research, pages 56843–56873, 2025."
- Tian et al.: "SciCode: A Research Coding Benchmark Curated by Scientists. In Advances in Neural Information Processing Systems 37 (NeurIPS 2024), Datasets and Benchmarks Track, 2024. https://arxiv.org/abs/2407.13168."
- Wang et al.: "NatureBench: Can Coding Agents Match the Published SOTA of Nature-Family Papers? arXiv preprint arXiv:2606.24530, 2026."
- Wijk et al.: "RE-Bench: Evaluating Frontier AI R&D Capabilities of Language Model Agents against Human Experts. In Proceedings of the 42nd International Conference on Machine Learning, volume 267 of Proceedings of Machine Learning Research, pages 66772–66832, 2025."
- Yamada et al.: "The AI Scientist-v2: Workshop-Level Automated Scientific Discovery via Agentic Tree Search. arXiv preprint arXiv:2504.08066, 2025."
- Zhang et al.: "MLRC-Bench: Can Language Agents Solve Machine Learning Research Challenges? In Advances in Neural Information Processing Systems (NeurIPS 2025), Datasets and Benchmarks Track, 2025. https://arxiv.org/abs/2504.09702."
- Zhong et al.: "Automating ML for Science: Can Frontier Agents Climb Scientific Hills in the Wild? arXiv preprint arXiv:2610.28763, 2026."

## Appendix A — Kinds of Expert Solution
**Covers:** Appendix A, five kinds with task counts

Verbatim framing: "The expert solution of a task is an established human solution of one of five kinds."

| # | Kind | Tasks |
|---|---|---|
| 1 | An entry in the problem's organized evaluation, in which entries to one problem are ranked on a common metric | 24 |
| 2 | A method published for the problem, in a peer-reviewed paper or its authors' code | 36 |
| 3 | A reference method released with the problem's benchmark, dataset or toolkit | 20 |
| 4 | A released tool for the problem, with evidence of standing: wide use, use in later papers, or adoption as an official reference method | 9 |
| 5 | A standard method of the field that differs from the starter solution | 11 |

Verbatim note: "Section 5.2 gives the margin and the win rate on the first two kinds, the solutions built for the problem itself."

## Appendix B — What Makes the Problems Challenging
**Covers:** Appendix B, five situations each shown on one task

Verbatim framing: "The problems are challenging for reasons that go beyond implementation effort, and five situations, each shown on one task, illustrate the decisions that an agent must make with the data it has."

- Unseen sources: "In seizure detection from EEG, each test recording comes from a source of its own that does not appear in the development data, so a method tuned to the patients that the agent can see may not hold on new ones."
- The field's own metric: "In building gene trees from protein sequences, the solution outputs distances that a fixed neighbor-joining procedure turns into a tree, and the score counts the branchings that differ from a curated tree, ignoring the root and the branch lengths, so distances that are accurate on average can still yield a wrong tree."
- Approximate models: "In decoding quantum error-correction experiments, the supplied circuit model approximates the noise as Pauli errors, while the measured shots from superconducting qubits can also contain leakage and correlated faults outside that model, which a decoder built on the model alone does not account for."
- Strong expert solutions: "In confluence proofs for term rewriting systems, a property that is undecidable in general, a claim counts only when an independent proof verifier certifies it. The expert solution is a portfolio of provers written by experts in the field, so an agent that surpasses it must build a prover of comparable strength within 12 hours."
- A fixed budget: "In mate search in chess, only the exact distance to mate earns credit for a position and the method is stopped at the deadline of each instance, so the agent must trade the depth of its search against the time it has." Verbatim constraint: "Each solution must finish within the time limit that its statement declares, and the agent has 12 hours to build it."

## Appendix C — Run Settings
**Covers:** Appendix C, compute, storage, evaluation and harness notes

- Each run gets "four CPUs, 16 GB of memory and no network access beyond its model interface, for 12 hours of wall time."
- "The inference of the agent's model lies outside this compute budget, and Table 6 reports its token use."
- "The context window is set to each model's maximum."
- "Every version of the solution that the agent saves is stored with its timestamp and the tokens spent so far."
- "The final solution is evaluated in a separate container with four CPUs and 8 GB of memory within the time limit that the statement declares, and the starter solution and the expert solution are evaluated by the same grader with the same memory and time."
- "Grok 4.7 runs in Claude Code rather than in a harness of its developer's, and the pairing costs it. In this harness Grok 4.7 often closes its turn with a reply in text alone that announces further work, such as the next test it will run, without the tool call that would start it. Claude Code, run non-interactively, takes a turn without a tool call as the end of the task, so such a run stops with hours left. GLM-5.3, in the same harness, does not end its runs this way. Grok 4.7's scores are therefore those of Grok 4.7 in Claude Code, and a harness built for the model may take it further."
