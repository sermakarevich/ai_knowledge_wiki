> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Genetic Search Run and Implementation
**In one sentence:** RAGSmith searches 46,080 possible RAG configurations with a tuned genetic algorithm that evaluates ~100 unique combinations per run, using caching and elite-preserving operators to find top performers tractably.
## Key points
- The pipeline contains 46,080 possible technique combinations, so exhaustive testing was deemed computationally expensive and a genetic algorithm (GA) was used to guide the search.
- Each genetic search run evaluated approximately 100 unique combinations, from 16 individuals over 20 generations.
- A caching mechanism stores each evaluated configuration as an array of selected option indices alongside its fitness value, preventing redundant evaluations.
- Fitness scores use the formulations in Section 3.4, Equations (1), (2), and (3), where F(x) is the fitness score employed by the genetic search.
- The framework implements 6 mutation operators, 5 crossover operators, and 4 selection methods to allow flexible experimentation.
- The stable high-performing configuration uses population 16, 20 generations, crossover rate 0.6, mutation rate 0.08, elitism count 5, Elite Selection, Uniform Crossover, and Adaptive Mutation (0.01 ≤ rate ≤ 0.2), with convergence threshold 100, target fitness 1.0, and random seed 42.
- Adaptive Mutation dynamically adjusted the rate between 0.01 and 0.2 according to population diversity, while Elite Selection gave faster and more stable convergence than Tournament or Rank Selection in this setup.
---
## Search space and run scale
The chunk states the experimental pipeline contains a total of 46,080 possible combinations of techniques, and that on average each run of the genetic search evaluated approximately 100 unique combinations. With population size 16 and 20 generations, the text notes this yields approximately 100 evaluated unique configurations per run, described as computationally tractable yet effective given the high-dimensionality of the search space.

**Covers:** Section 4.6 (lines 4-9, 55-66)

## Caching mechanism
To ensure efficient execution, each evaluated configuration was represented as an array encoding the selected options for each component, and stored alongside its corresponding fitness value. Example given verbatim:

> a configuration such as [1, 0, 5, 2, 0, 1, 0, 2, 0, 1] corresponds to a fitness score of 0.8254.

The array elements denote the selected indices for each configurable component, while the associated score indicates the resulting fitness value; this prevented redundant evaluations and significantly improved runtime performance.

**Covers:** Section 4.6 (lines 10-16)

## Fitness formulation
The fitness score values shown in the results were computed using the formulations provided in Section 3.4, specifically Equations (1), (2), and (3). The term F(x) in those equations directly represents the fitness score employed by the genetic search algorithm.

**Covers:** Section 4.6 (lines 17-19)

## Operator framework
The framework was designed to support a wide range of implementations for each core GA component:

- Mutation Operators: Adaptive Mutation, Random Mutation, Categorical Mutation, Swap Mutation, Inversion Mutation, and Composite Mutation — varying from adaptive probability adjustments to categorical and position-based perturbations.
- Crossover Operators: Single-Point Crossover, Multi-Point Crossover, Uniform Crossover, Order Crossover, and Segment Crossover — differing in how they recombine parent chromosomes, allowing both localized and global genetic mixing.
- Selection Methods: Tournament Selection, Roulette Wheel Selection, Rank Selection, and Elite Selection — allowing balancing between exploration and exploitation depending on desired convergence characteristics.

**Covers:** Section 4.6 (lines 20-36)

## Tuned configuration
Although full customization is supported, the configuration that yielded the most stable and high-performing results across experiments, chosen after several pilot runs and empirical tuning, is:

| Parameter | Value / Method |
| --- | --- |
| Population size | 16 |
| Number of generations | 20 |
| Crossover rate | 0.6 |
| Mutation rate | 0.08 |
| Elitism count | 5 |
| Selection method | Elite Selection |
| Crossover method | Uniform Crossover |
| Mutation method | Adaptive Mutation (0.01 ≤ rate ≤ 0.2) |
| Convergence threshold | 100 |
| Target fitness | 1.0 |
| Random seed | 42 |

In this configuration, population 16 and 20 generations balance exploration capability and computational feasibility; elitism count 5 preserves top solutions across generations improving convergence stability; Uniform Crossover at 0.6 maintains diversity while retaining useful genetic information; Adaptive Mutation balances exploration and exploitation; Elite Selection led to faster and more stable convergence compared to Tournament or Rank Selection in this setup.

**Covers:** Section 4.6 (lines 38-69)

**Covers:** Section 4.6 Genetic Search Run and Implementation Details
