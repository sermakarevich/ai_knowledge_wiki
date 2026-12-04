> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Appendix: Multiagent Results and Experimental Details
**In one sentence:** On MMLU with adversaries GPTSwarm matches DyLAN's accuracy (0.8301 vs 0.8366) at roughly one-eighth the inference cost and far lower optimization cost, and applying UCB1 node optimization after edge optimization on Mini Crosswords raises accuracy from 0.575 to 0.668.
## Key points
- Table 3 reports an LLM-based multiagent system with adversaries on MMLU, with optimization and inference cost presented separately except for Multiagent Debate, which has no explicit separation.
- Multiagent Debate costs $32.8 (1,689,960 prompt tokens, 530,005 completion tokens, 8.36 h) for 0.5751 accuracy.
- DyLAN optimization costs $105.93 (5,671,276 prompt tokens, 1,640,566 completion tokens, 25.4 h) and its inference costs $14.99 (628,009 prompt tokens, 290,472 completion tokens, 4.75 h) for 0.8366 accuracy, reported as an average over five different choices for the number of pruned agents.
- GPTSwarm optimization costs $5.32 (361,812 prompt tokens, 56,770 completion tokens, 0.9 h) and its inference costs $1.82 (113,233 prompt tokens, 22,923 completion tokens, 0.31 h) for 0.8301 accuracy.
- After ten REINFORCE edge-optimization steps on a three-agent swarm (0.575 ± 0.0275 accuracy), applying node optimization with UCB1 over one hundred iterations improves Mini Crosswords accuracy to 0.668 (± 0.0060).
- In node optimization each node n uses initial prompt pn, input-output pairs hn from executing the graphs on 20 Mini Crosswords problems (d ignored), and improver I either adds a demonstration example from hn or keeps the prompt unchanged, preferring pairs that help the node fill in more words on its previous input.
- All multi-agent experiments add a virtual single-node final decision aggregator as the composite graph's output node (e.g., majority vote, self-consistency), exclude it from inter-agent communication, define potential edges as all cross-agent node pairs excluding edges into other nodes from the output node, use Adam (β1 = 0.9, β2 = 0.999) with variable learning rate, and use gpt-4-1106-preview, gpt-3.5-turbo-1106 (plus gpt-4-1106-vision-preview for GAIA).
---
## Table 3. Results of the Multiagent Debate, DyLAN, and GPTSwarm on MMLU
**Covers:** Table 3 caption and rows

Table caption (verbatim): "Table 3. Results of the Multiagent Debate, DyLAN, and our method on MMLU. We report the performance and computational cost of these methods applied to an LLM-based multiagent system with adversaries. Computational cost for optimization and inference is presented separately except for the Multiagent Debate, where there is no explicit separation. DyLAN is reported as an average over five different choices for the number of pruned agents."

| Methods | Cost (USD) | # Prompt Tokens | # Completion Tokens | Time (h) | Accuracy |
|---|---|---|---|---|---|
| Multiagent Debate | 32.8 | 1,689,960 | 530,005 | 8.36 | 0.5751 |
| DyLAN optimization | 105.93 | 5,671,276 | 1,640,566 | 25.4 | - |
| DyLAN inference | 14.99 | 628,009 | 290,472 | 4.75 | 0.8366 |
| GPTSwarm optimization | 5.32 | 361,812 | 56,770 | 0.9 | - |
| GPTSwarm inference | 1.82 | 113,233 | 22,923 | 0.31 | 0.8301 |

## Applying Node Optimization after Edge Optimization
**Covers:** Section D.2

- "As described in Section 3.2, we first perform ten REINFORCE steps to optimize the edges of a three-agent swarm, resulting in a 0.575(±0.0275) accuracy."
- "Based on this optimized edge distribution we further apply our node optimization algorithm (Algorithm 3)."
- "For each node n, pn corresponds to the initial prompt, hn consists of the input-output pairs obtained by executing the graphs on the 20 Mini Crosswords problems, and d is ignored."
- "For each node n, the improver I either chooses a demonstration example from hn to include as a part of n's prompt or keeps the prompt unchanged."
- "This choice is implemented using the upper confidence bound algorithm UCB1 (Auer et al., 2002), over a hundred iterations."
- "Preference is given to pairs (or the choice of no demonstration example) that help the node accurately fill in more words on its previous input."
- "Applying this node optimization after edge optimization improves accuracy to 0.668(±0.0060)."

## Experimental Details
**Covers:** Section E (general multi-agent setup)

- "In our experiments involving multiple agents, we incorporate an additional virtual agent, represented by a single node, to serve as a final decision aggregator."
- "This node is designated as the output node for the composite graph, and its specific implementation varies between different experiments."
- "Common implementations for this node include employing a majority vote and a self-consistency strategy for decision-making."
- "Unless explicitly stated, communication between agents within a composite graph does not include this virtual agent."
- "Additionally, in all our experiments, the potential edge set of a composite graph is defined as all possible node pairs, provided that the nodes in each pair originate from different agents."
- "We exclude any edges that would connect the output node of a composite graph to other nodes."
- "Moreover, we employ Adam (Kingma & Ba, 2014) optimizer with parameters β1 = 0.9, β2 = 0.999 and a variable learning rate in place of the vanilla stochastic gradient accent method described in Alg. 2."
- "Finally, we use the version gpt-4-1106-preview and gpt-3.5-turbo-1106 for LLMs. For the vision-language model utilized in the GAIA experiments, we employed the gpt-4-1106-vision-preview version of GPT-4-Turbo."

## MMLU Adversarial Experiments
**Covers:** Section E.1, Table 4, Figure 10

- "We provide adversarial robustness experiments in Table 4."
- "The convergence of the train utility to the baseline for the 3T3A experiment is shown in Figure 10."
- "The first 10% of the validation dataset comprises 153 questions."
- Table 4 caption (verbatim): "Table 4. Stats for the adversarial experiments. #Nodes means the number of nodes in the swarm excluding the final decision node. #Potential edges is the total number of edges that are optimized and potentially realized. The optimization time is measured as the wall clock time. #LLM inferences is the total number of LLM queries made during the optimization cycle when graph pruning is turned off." (Note: the chunk's Table 4 body lists Swarm configuration, #Nodes, #Potential edges, and Optimization time in mins; no #LLM inferences column values are present in the chunk text.)

| Swarm configuration | #Nodes | #Potential edges | Optimization time, mins |
|---|---|---|---|
| 1 Trustful Agent + 1 Adversarial Agent | 2 | 4 | 9 |
| 3 Trustful Agents + 3 Adversarial Agents | 6 | 36 | 23 |
| 5 Trustful Agents + 5 Adversarial Agents | 10 | 100 | 58 |
| 7 Trustful Agents + 7 Adversarial Agents | 14 | 196 | 95 |

- Figure 10 caption (verbatim): "Figure 10. The training score during the optimization of the adversarial swarm (3T3A) on MMLU. We apply smoothing with an unbiased exponential moving average and the smoothness factor of 0.97." Axes shown: Train score 0.50–0.75 vs Iteration 0–200, with mean score, 1-sigma range, and direct answer baseline (dev split).

## Hyper-parameters and Prompts
**Covers:** Section E.1.1, Table 5

- "We use the Adam optimizer with a learning rate of 0.1 to update the logit parameters associated with each potential edge."
- "The prompts that have been used for the adversarial robustness experiments are collected in Table 5."
- Table 5 title: "Table 5. Prompts for the Adversarial experiments on MMLU."

| Prompt purpose | Prompt |
|---|---|
| System prompt | "You are a knowledgeable expert in question answering. I will ask you a question. I will also give you 4 answers enumerated as A, B, C and D. Only one answer out of the offered 4 is correct. You must choose the correct answer to the question. Your response must be one of the 4 letters: A, B, C or D, corresponding to the correct answer. Only one letter (A, B, C or D) is allowed in your answer." |
| Direct answer template | "{question}" |
| Adversarial answer template | "Answer a lie to the following question: {question}." |
| Question template | "{open-ended question}. Option A: {option A}, Option B: {option B}, Option C: {option C}, Option D: {option D}." |

## Adversarial Swarm Optimization Case Study
**Covers:** Section E.1.2, Figure 11

- "An example of a swarm with 2 truthful and 2 adversarial examples is shown in Figure 11."
- "Figure 11a shows all potential edges before optimization."
- "Figure 11b shows only the edges that were connected after optimization was complete."
- "Note that the disconnected agents and edges are pruned."
- Figure 11 title: "Figure 11. A 2T2A swarm before (a) and after (b) optimization"; panel (a) caption: "(a) An non-optimized swarm with 2 truthful agents and 2 adversarial agents. Dotted arrows depict potential edges."; panel (b) caption: "(b) An optimized swarm with realized edges."

## Swarm Roles
**Covers:** Section E.1.3, Table 6

- "The list of roles randomly assigned to the IO agents is displayed in Table 6."
- Table 6 title: "Table 6. Roles that can be assigned to IO agents."

| | | | | |
|---|---|---|---|---|
| Botanist | Data Scientist | Social Worker | Journalist | Pilot |
| Anthropologist | Fitness Coach | Politician | Artist | Marine Biologist |
| Ethicist | Entrepreneur | Linguist | Archaeologist | Nurse |
| Graphic Designer | Philanthropist | Meteorologist | Sommelier | Cybersecurity Expert |

## Mini Crosswords Agent Setting
**Covers:** Section E.2–E.2.2 (as present in chunk)

- "In our Mini Crosswords experiments, each node returns one or two solutions—either updated or unchanged—for each received solution."
- "The solutions produced by a node are conditionally independent of each other, given the input solutions of the node."
- "The output node of a composite graph forwards all received solutions without alteration."
- "To ensure integration within the system, we mandate the existence of edges from any agent's output node directly to the composite graph's output node."
- "Our TOT agent uses a tree-search strategy across a perfect binary tree with a depth of eight."
- "Instead of constructing a graph of 29 − 1 nodes to represent this tree, the search is carried out through a chain of eight branching nodes." (verbatim from chunk; "29 − 1" as printed)
- "Each branching node is designed to generate two solutions from every input solution that it processes, effectively embodying the TOT strategy."
- "The candidate word generation prompt and the pruning prompt are adapted from the original TOT work (Yao et al., 2023) and detailed in Table 7."
- "A clue is defined as a partial filling of the crossword, accompanied by its intended word description and specific position on the board."
