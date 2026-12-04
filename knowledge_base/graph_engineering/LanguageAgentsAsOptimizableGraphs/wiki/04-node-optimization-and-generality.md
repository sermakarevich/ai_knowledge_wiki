[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# MMLU Adversarial Setup and Mini Crosswords Intro
**In one sentence:** Edge optimization with REINFORCE recovers single-agent MMLU accuracy by filtering k adversarial agents from a k-truthful-agent swarm, and with 7 diverse roles improves over baseline by 2.1% ± 1.1%, motivating Mini Crosswords tests of whether edge connections can discover high-performance algorithms.
## Key points
- MMLU adversarial setup initializes a swarm of k Input-Output (IO) agents plus k adversarial agents on the 4-choice MMLU general-knowledge QA dataset.
- IO agents query an LLM and relay the response directly, while adversarial agents are deliberately programmed to manipulate the LLM to provide incorrect answers.
- The final answer is decided by majority voting with no additional LLM query, so no corrective intelligence can intervene against adversarial influence.
- The single IO agent is the benchmark baseline, and successful optimization is expected to elevate swarm performance to match that baseline level.
- Edge optimization uses REINFORCE (Alg. 2) for 200 iterations with 4 graph samples per iteration, each on a specific MMLU dev-set problem, using GPT-4-Turbo at temperature 0.2, with scores from the initial 10% of the MMLU validation set.
- Compared configurations are the baseline, the loop-free sequentially built "full graph", a randomly connected swarm from initial distribution Dθ with θ = 0.5, and the optimized swarm; the optimized score aligns asymptotically with the baseline.
- In the collaborative setting with 7 differently-role-prompted IO agents (roles in Appendix E.1.3), the optimized swarm improves over the Sec. 3.1.1 baseline by 2.1% ± 1.1% averaged over 5 training seeds, after identically prompted agents showed no gain.
- Mini Crosswords uses a 20-problem subset (per Yao et al., 2023; Sel et al., 2023) to test whether edge connections determine algorithmic structure, comparing TOT (word-by-word branching), Reflexion (greedy proposal plus critic-informed alternative), and a 3-node COT (per-node brute-force subset selection scored by the LLM).
---
## Framework modules note
**Covers:** pre-Sec. 3 fragment

> "and index-based memory. By offering a wide range of modules, our framework makes it easier to implement various language agent systems. See Section 3.4 for further details."

## 3.1.1 Adversarial setting — motivation and setup
**Covers:** Sec. 3–3.1.1

> "edge optimization effectively filters adversarial agents from a swarm, mirroring a scenario in multi-agent systems where some agents are detrimental rather than beneficial. Ideally, optimization would automatically eliminate harmful agents."

- Dataset: 4-choice MMLU general knowledge question answering dataset (Hendrycks et al., 2021b;a).
- Swarm: k Input-Output (IO) agents and k adversarial agents, terminology following Besta et al. (2023).
- IO agents query an LLM and relay the LLM's responses directly.
- Adversarial agents are deliberately programmed to manipulate the LLM to provide incorrect answers.
- Decision: majority voting, "bypassing any additional LLM query that could introduce corrective intelligence against adversarial influence."
- Baseline: performance of a single IO agent; effective optimization should match this baseline level.

## 3.1.1 Adversarial setting — analysis and optimization protocol
**Covers:** Sec. 3.1.1 analysis; Figure 2 caption and evaluation protocol

| Item | Exact value / definition from chunk |
|---|---|
| Evaluation scores source | "initial 10% of the MMLU validation set" |
| Optimizer | "REINFORCE (Alg. 2) for 200 iterations" |
| Samples per iteration | "four graph samples, each on a specific problem sourced from the MMLU dev set" |
| Model and temperature | "GPT-4-Turbo with the token sampling temperature 0.2" |
| "T" / "A" | "T denotes truthful and A adversarial agents, e.g., a 3T3A swarm has 3 of each" |
| Random ablation | "random graphs sampled according to distribution D0.5" / "initial distribution Dθ with θ = 0.5" |
| Full-graph ablation | "graph formed by sequentially including edges that do not create loops (denoted as the 'full graph')" |
| Dashed line in Figure 2 | "corresponds to the direct answer baseline" |
| Score axis in Figure 2 | 0.0–0.8 |
| Outcome | "the optimized swarm score aligns asymptotically with that of the baseline" and "our approach successfully safeguards a swarm against harmful adversaries" (Table 4 compiles key statistics and findings) |

## 3.1.2 Collaborative setting
**Covers:** Sec. 3.1.2

> "In the adversarial setting above, we observe no score improvement over the single agent baseline. We attribute this to the fact that all IO agents are prompted identically."

- Fix: "a set of 7 different IO agents instructed to behave according to various roles" (role list in Appendix E.1.3).
- Result: "The optimized swarm improves over the baseline from Sec. 3.1.1 by 2.1% ± 1.1% averaged over 5 training seeds."

## 3.2 Mini Crosswords — motivation
**Covers:** Sec. 3.2 motivation

> "This section investigates to what extent edge optimization can improve the performance of standard agents from the literature."

- Dataset: Mini Crosswords dataset; "A subset of 20 problems is used to optimize and evaluate our methods, in agreement with previous studies (Yao et al., 2023; Sel et al., 2023)."
- Rationale: "highlights how the algorithmic structure of the solvers, such as the tree search employed by TOT, significantly influences their performance (Yao et al., 2023)."
- Hypothesis: "edge connections can meaningfully determine the algorithmic structure" and "Through edge optimization, we anticipate the automatic discovery and implementation of high-performance algorithms."

## 3.2 Mini Crosswords — agents under test
**Covers:** Sec. 3.2 analysis (truncated in chunk)

- Agent 1 (TOT): "iteratively branches over candidate solutions provided by an LLM, processing one word at each step."
- Agent 2 (Reflexion, Shinn et al., 2023): "first proposes a solution through a greedy approach and then creates an alternative solution informed by feedback from a critic, which is based on an LLM analysis of the initial solution."
- Agent 3 (COT, three nodes): "Each node within the COT performs an internal brute-force search to select the optimal subset of candidates generated by the LLM for the current state, scored by the LLM."
- Chart labels visible in chunk (values garbled): "Mini Crosswords Performance", "Final Distribution with GPT-4-Turbo", "Final Distribution with GPT-3.5-Turbo", "0.125 Parameter-Valued Distribution", "Initial Distribution" (x-axis 0–10).
