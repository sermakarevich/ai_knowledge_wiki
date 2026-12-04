> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Mini Crosswords Edge-Optimization Results
**In one sentence:** Edge-optimizing the composite agent graph with REINFORCE on Mini Crosswords raises average accuracy from 0.465 to 0.575 with GPT-3.5-Turbo (0.800 with GPT-4-Turbo), beating the prior Tree-of-Thought state of the art of 0.675 by more than edge density alone.
## Key points
- Utility is best-of-graph-returned solutions by number of words correctly filled (best state word accuracy, per Yao et al. 2023), averaged over 20 graph samples each evaluated on a unique randomly sampled crossword.
- Optimization uses REINFORCE (Alg. 2) with initial edge probability θ = 10%, learning rate α = 0.4, and M = 20 sampled graphs per iteration, each evaluated on a crossword problem, using GPT-3.5-Turbo at temperature zero.
- Probability parameters in adjacency-like matrices (iterations 0, 2, 4, 6, 8, 10) first change chaotically, then after iteration 6 change almost monotonically (Figure 3).
- After ten iterations the average accuracy over 3 runs is 0.575(±0.0275), surpassing the initial distribution score of 0.465(±0.0509); the chunk also reports a best-of-three aggregation of 0.320(±0.0415).
- A θ = 12.5% control matching the learned edge count (expected edges 32.76(±1.93) learned vs 32.80(±0.11) control) scores only 0.510(±0.0552), attributing gains to structure beyond mere edge density.
- One randomly selected final optimized distribution evaluated with GPT-4-Turbo achieves 0.800(±0.0616), versus 0.675 for Tree of Thought with GPT-4 (Yao et al. 2023) and 0.668 for the same TOT implementation re-evaluated with GPT-4-Turbo.
- Figure 4 is captioned as edge optimization improving over standard methods evaluated with GPT-3.5-Turbo, with the optimized distribution outperforming several baselines.
---
## Setup: utility and REINFORCE configuration
**Covers:** Mini Crosswords evaluation protocol and optimizer settings

| Item | Value from chunk |
|---|---|
| Utility | "best of all the graph-returned solutions according to the number of words correctly filled (i.e., best state word accuracy) as done by Yao et al. (2023)" |
| Evaluation averaging | "average over 20 graph samples from the graph distribution, each evaluated on a unique question randomly sampled from the dataset" |
| Algorithm | "optimize our composite graph of agents using the REINFORCE (Alg. 2)" |
| Initial edge probability | θ = 10% |
| Learning rate | α = 0.4 |
| Graphs per iteration | M = 20, "each evaluated on a crossword problem" |
| Language model | "GPT-3.5-Turbo language model, where the temperature is set to zero" |

## Adjacency evolution (Figure 3)
**Covers:** Figure 3 caption and iterations 0–10

Verbatim:

> "Figure 3. Visualizing the evolution of the probability distribution during optimization in adjacency-like matrices. In this figure, we show the probability parameters (one corresponds to an edge) in an adjacency-like matrix for iterations 0, 2, 4, 6, 8, and 10 of optimizing the objective for the Mini Crosswords task. We observe that the parameters first change chaotically. However, after iteration 6, the parameters change almost monotonically."

## Accuracy, best-of-three, and density control
**Covers:** Ten-iteration results and θ = 12.5% comparison

| Comparison | Accuracy |
|---|---|
| Initial distribution | 0.465(±0.0509) |
| Optimized, average over 3 runs after ten iterations (Eq. 1 via Alg. 2) | 0.575(±0.0275) |
| Best-of-three aggregation across the three agents | 0.320(±0.0415) |
| θ = 12.5% density control | 0.510(±0.0552) |

Supporting details:

- "denser graphs are likely to require more computational resources. To verify that the improvements of our method are not solely due to an increase in the number of edges and therefore a larger computational budget, we compare it with a distribution with all parameters set to θ = 12.5%."
- "This value reflects the average number of edges in the learned distribution, determined by sampling 1000 graphs from each run's resulting distribution."
- "The expected number of edges for both the learned distribution and the 0.125 parameter-valued distribution are approximately 32.76(±1.93) and 32.80(±0.11), respectively."
- "Despite the similarity in the edge count, the 0.125 parameter-valued distribution achieves an accuracy of 0.510(±0.0552), allowing us to attribute the improvements to factors beyond the mere edge density."

## GPT-4-Turbo comparison (Figure 4)
**Covers:** Figure 4 caption and cross-model evaluation

Verbatim caption (reconstructed from chunk order):

> "Figure 4. Edge optimization on the Mini Crosswords dataset improves over standard methods. The baseline methods are evaluated with GPT-3.5-Turbo. The optimized final distribution outperforms several baselines. When evaluating the already optimized edge distribution with GPT-4-Turbo, we achieve better results compared to the previous state-of-the-art method (Tree of Thought evaluated with GPT-4)."

| Evaluation | Accuracy |
|---|---|
| Optimized distribution (one randomly selected) with GPT-4-Turbo | 0.800(±0.0616) |
| Previous state of the art, TOT with GPT-4 (Yao et al., 2023) | 0.675 |
| Same TOT implementation re-evaluated with GPT-4-Turbo | 0.668 |

Note: the chunk header line also contains the fragments "Best-of-Three", "ToT (0.675)", and axis ticks "0.0 0.2 0.4 0.6 0.8" with "Objective Value", consistent with an optimization-curve figure.

## Spillover in chunk: HumanEval lead-in (Figures 5–6 captions)
**Covers:** Start of §3.3 HumanEval motivation/analysis plus Figure 5–6 captions present in chunk body

- Motivation: prior MMLU (math problems) and Mini Crosswords (open-ended puzzles) validated edge optimization; HumanEval (Chen et al., 2021) is "known to be sensitive to prompt design," where prior work manually crafted prompts (Shinn et al., 2023; Hong et al., 2023), while here the authors "explore how node-based optimization can simplify this process."
- Analysis fragment: "In this section, we optimize the prompts of a" (truncated in chunk), with a footnote limiting evaluation "to a single graph distribution due to the high cost associated with API calls for this type of evaluation."
- "Figure 5. Optimization curve on HumanEval. Accuracy as a function of the number of iterations. We observe significant improvements during the first five iterations. The results, including the mean and standard errors, are based on three repeated experiments." Axis fragments: Accuracy 0.76–0.88 vs Number of Iterations 1–8.
- "Figure 6. Solving a wide range of tasks requires many different tools. The GAIA benchmark (Mialon et al., 2023) tests for many of these capabilities by including questions that require several of these tools for successful completion."

**Covers:** Chunk 05-best-of-three-tot-0-675-0-0-0-2-0-4: Mini Crosswords edge-optimization setup, Figure 3 adjacency evolution, accuracy/density-control and GPT-4-Turbo results (Figures 3–4), plus leading §3.3 HumanEval / Figures 5–6 caption spillover.
