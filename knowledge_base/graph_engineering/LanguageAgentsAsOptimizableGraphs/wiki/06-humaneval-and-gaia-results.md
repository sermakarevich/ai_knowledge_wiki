[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Table 1. Performance on the GAIA
**In one sentence:** A swarm of seven TOT agents with prompt-based self-consistency (GPTSwarm) substantially outperforms GPT-series and AutoGPT baselines on the GAIA benchmark, with ablations showing more and more diverse agents help at approximately linear time cost.
## Key points
- Table 1 reports mean and standard deviation across 5 runs on GAIA Levels 1/2/3 and Avg, with GPTSwarm at 30.56±3.25 / 20.93±1.27 / 3.85±2.43 / 18.45.
- Relative to the next-best non-plugin baseline in Table 1, the Improvement row is 47.3%↑ on Level 1, 260.2%↑ on Level 2, 0.0% on Level 3, and 90.2%↑ on Avg.
- The Table 1 caption notes the 'GPT-4 with plugins' baseline (30.30 / 9.70 / 0 / 14.6) is less significant since it involves manual selection of the appropriate tools per question.
- The analyzed swarm uses seven TOT agents and self-consistency (prompt-based majority vote) for the final decision, compared against GPT-Series with plugins and AutoGPT as reported by Mialon et al. (2023).
- Table 2 ablations on GAIA Level 1 validation set show Swarm(7×TOT) with Self-Consistency at 30.56±3.25 (Best 35.85%, ~414.89s), up from Swarm(3×TOT) Self-Consistency at 28.30±3.38 and Swarm(3×IO) Choose "Best" at 15.85±0.92.
- Time requirement grows approximately linearly with number of agents, while more agents notably improve performance and greater variety of node operations leads to better performance.
- Web browsing is required for 43.9% of tasks (Figure 6); the implementation only downloads materials directly from URLs in the problem statement or queries Google search via SearchApi without further website navigation.
---
## Motivation: GAIA
> "GAIA is a benchmark specifically designed for testing the generality of AI assistants focusing on real-world questions (Mialon et al., 2023)."
- Required abilities include reasoning, multi-modality processing, web browsing, and other tool use.
- Conceptually straightforward for humans but significant challenges for current AI systems.
- Framework evaluated for general applicability by constructing swarms with multiple agents of the same type and employing self-consistency (a prompt-based majority vote) for the final decision (Wang et al., 2022).

## Table 1. Performance on the GAIA Benchmark
**Covers:** Table 1 caption and body

> "Table 1. Performance on the GAIA Benchmark (Mialon et al., 2023). Using our framework, we demonstrate significant improvements across several levels of difficulty. The 'GPT-4 with plugins' baseline is less significant since it involves the manual selection of the appropriate tools per question. We report the mean and standard deviation across 5 runs."

| Method | Level 1 | Level 2 | Level 3 | Avg. |
|---|---|---|---|---|
| GPT-3.5 | 7.55 | 4.65 | 0 | 4.85 |
| GPT-4 | 15.09 | 2.33 | 0 | 6.06 |
| GPT-4-Turbo | 20.75 | 5.81 | 0 | 9.70 |
| AutoGPT | 13.21 | 0 | 3.85 | 4.85 |
| GPTSwarm | 30.56±3.25 | 20.93±1.27 | 3.85±2.43 | 18.45 |
| Improvement | 47.3%↑ | 260.2%↑ | 0.0% | 90.2%↑ |
| GPT4 with Plugins* | 30.30 | 9.70 | 0 | 14.6 |

Analysis verbatim:
> "Analysis: Table 1 shows the results of our swarm with seven TOT agents and the self-consistency strategy for the final decision. We compare the performance of the GPT-Series (Achiam et al., 2023) with plugins and AutoGPT (Torantulino et al., 2023) performance as reported by Mialon et al. (2023). Our methods significantly outperform these baselines."

## Table 2. Ablations on the GAIA benchmark (Level 1 validation set)
**Covers:** Table 2 caption, rows (A)–(M), and observations

> "Table 2. Ablations on the GAIA benchmark (Level 1 validation set) (Mialon et al., 2023). DA = DirectAnswer, GQ = GenerateQuery, WS = WebSearch, FA = FileAnalyzer, CA = CombinedAnswer. '!' indicates the presence of a specific feature in the corresponding framework, '%' its absence. Each type of experiment is run five times to record the mean, standard deviation, and best run (marked as Best). Self-Consistency describes prompt-based self-consistency (Wang et al., 2022); Choose "Best" refers to the LLM's favorite answer among the different agents' answers. All agents and swarms are implemented using our GPTSwarm framework."

| Agent or Swarm | DA | GQ | WS | FA | CA | Decision Strategy | Accuracy | Best | Duration (s) |
|---|---|---|---|---|---|---|---|---|---|
| (A) Agent: IO | ! | % | % | % | % | N/A | 16.60±3.02 | 20.75% | ~13.37 |
| (B) Agent: COTweb | % | ! | ! | % | ! | N/A | 18.87±2.67 | 22.64% | ~60.90 |
| (C) Agent: COTFA | % | ! | % | ! | ! | N/A | 25.28±3.50 | 30.18% | ~56.42 |
| (D) Agent: TOT | % | ! | ! | ! | ! | N/A | 25.66±3.50 | 30.18% | ~71.31 |
| (E) Swarm(3×IO) | ! | % | % | % | % | Choose "Best" | 15.85±0.92 | 18.87% | ~45.65 |
| (F) Swarm(3×COT) | % | ! | ! | % | ! | Choose "Best" | 27.17±3.29 | 32.08% | ~152.89 |
| (G) Swarm(3×TOT) | % | ! | ! | ! | ! | Choose "Best" | 30.18±4.30 | 35.85% | ~198.50 |
| (H) Swarm(3×IO) | ! | % | % | % | % | Self-Consistency | 18.11±3.07 | 22.64% | ~45.70 |
| (I) Swarm(3×COT) | % | ! | ! | % | ! | Self-Consistency | 27.17±4.06 | 32.08% | ~150.26 |
| (J) Swarm(3×TOT) | % | ! | ! | ! | ! | Self-Consistency | 28.30±3.38 | 32.08% | ~181.15 |
| (K) Swarm(5×TOT) | % | ! | ! | ! | ! | Self-Consistency | 29.06±2.56 | 32.08% | ~291.07 |
| (L) Swarm(7×TOT) | % | ! | ! | ! | ! | Self-Consistency | 30.56±3.25 | 35.85% | ~414.89 |
| (M) Human | - | - | - | - | - | - | 94% | - | ~422.26 |

Observations verbatim:
> "Table 2 presents a more comprehensive set of results. We experiment with varying numbers of agents and different node operations, such as different tool uses. Our observations indicate that the time requirement of a swarm grows approximately linearly with the number of agents. Despite the increased computational time, incorporating more agents notably improves the overall performance of the system."
> "We also found that a greater variety of node operations leads to better performance. As illustrated in Figure 6, web browsing is required for 43.9% of the tasks. Our current implementation accesses the Internet by only downloading materials directly from the URLs provided in the problem statement or querying a Google search without further website navigation. Therefore, we believe that enhancing web capabilities would further increase performance significantly."
- Footnote in chunk: "We use SearchApi (https://www.searchapi.io/) in the experiments"

## Adjacent HumanEval optimization fragment in chunk
**Covers:** ReAct-style agent paragraph, Figure 5, online-learning result

- ReAct-style (Yao et al., 2022) agent first generates a Python program; if it passes all test cases in the problem statement it is returned, otherwise the agent regenerates based on execution feedback.
- Prompts optimized by adding input-output pairs selected by assessing effectiveness as demonstration examples, particularly in improving the node operation applied to the node's ten most recent inputs; node operation evaluated by whether generated program solves unit tests in input problem; details in Appendix E.3.1.
- Figure 5 shows optimization results of first eight iterations; after each iteration optimized solution evaluated on entire dataset; mean and standard errors for three repeated runs; accuracy increases during first five iterations.
- Online learning setting, continuously optimizing and evaluating without restarting: improvement from 0.76 (no optimization) to 0.88(±0.007) (mean and standard error).

**Covers:** Section 3.4 GAIA + Table 1 + Table 2 + Figure 5/Figure 6 notes as contained in chunk 06-table-1-performance-on-the-gaia.md
