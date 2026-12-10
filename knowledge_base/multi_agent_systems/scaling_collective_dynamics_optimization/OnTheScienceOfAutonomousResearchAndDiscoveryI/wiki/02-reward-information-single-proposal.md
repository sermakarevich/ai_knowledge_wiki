> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# How Much Reward Information a Single Proposal Destroys
**In one sentence:** A single LLM proposal can scramble more than half the reward information, so measured reward roughness — how fast reward correlation decays with program distance relative to the random-pair distance — determines whether sequential refinement or parallel exploration is favored, and the paper's main findings and practitioner takeaways all follow from this landscape view.
## Key points
- Comparing a proposal's reward-correlation decay with the random-pair distance ⟨d⟩ counts how many effectively independent regions the sampled part of program space contains.
- Smooth landscapes that stay correlated over many steps reward sequential refinement, while landscapes that decorrelate within a step or contain many independent regions reward exploration and parallel search.
- After rapid early growth, best reward in the NK model rises only slowly as R̂(C) ∝ ln C with compute C = nt, and larger ruggedness K makes this slow-improvement regime arrive sooner.
- A single Metropolis agent at its optimal temperature (near the "glass temperature") is at least as compute-efficient as a cohort of non-communicating optimally tuned agents for all K; parallel search buys speed but never saves compute.
- Continual learning is non-monotonic in compute: IID sampling leads at smallest compute, then compute efficiency l(C) grows as a power of compute, the gap δ(C) peaks at intermediate compute and shrinks in the slow-growth regime, with smaller advantage on rugged landscapes.
- On bin packing with behavioral distance, about two correlation lengths separate unrelated programs (small K, moderately smooth with a large Best-fit-like plateau), yet LLM proposals are about one correlation length long and scramble more than half the reward information.
- On network pruning, iterative refinement helps most — the Metropolis harness reaches rewards needing ∼160× as many IID calls — while on protein design it helps least and usually does not beat IID sampling.
---
## Roughness as a lens on sequential vs parallel search
**Covers:** tail of Section 1.1 through Section 1.3 (pp. 7–8)

> "much reward information a single proposal destroys, and comparing it with the random-pair distance _⟨d⟩_ tells us how many effectively independent regions the sampled part of program space contains."

- "A landscape that stays smooth over many steps rewards sequential refinement, while one that decorrelates within a step, or contains many independent regions, rewards exploration and parallel search."
- "Roughness from reward correlations thus provides an alternate experimental lens on the preference for sequential or parallelized approaches for any given task and model."

## 1.2 Main findings
**Covers:** Section 1.2 (p. 7–8)

### A minimal theoretical model
- Most autoresearch problems are viewed as optimization on reward landscapes of varying roughness; agent design draws on statistical mechanics of disordered systems.
- Following Kauffman (Kauffman and Levin, 1987), problems are modeled as NK-model landscapes whose ruggedness is set by a single integer _K_: small _K_ gives a smooth landscape where "improvements build on each other (a 'sequential' task)"; large _K_ gives a rugged one "whose optima must be found by parallel search (a 'parallelizable' task)."
- Landscapes are climbed by _n_ Metropolis agents at temperature _T_; after rapid growth, best reward rises only slowly as _R̂_(_C_) _∝_ ln _C_ with _C_ = _nt_. "The larger _K_ is, the more quick the onset of this slow-improvement regime."

### A single agent at its optimal temperature always beats multiagent teams
- "In the NK model, a single agent at its optimal temperature is at least as compute efficient as a cohort of non-communicating agents, each at its own optimal temperature, and for all values of _K_."
- "In our theoretical model, parallel search thus buys speed but never saves compute, regardless of the roughness of the landscape: all of the compute benefits of the diversity of a cohort can be captured by tuning the temperature of a single agent."
- Communication can accelerate multiagent teams but does not beat the single agent in compute efficiency (Section F.1).
- Footnote: "At large compute this temperature lies close to the so-called 'glass temperature', below which agents get stuck for long times near local optima."

### A set of representative autoresearch tasks
Each has an automatic verifier hidden from the agent and a reward LLMs can improve over many steps without quickly saturating, ranging from tasks where iterative refinement helps significantly to where it barely does:

| # | Task | Definition |
|---|------|------------|
| 1 | _bin packing_ | Write an online heuristic packing a stream of items into as few bins as possible |
| 2 | _circle packing_ | Place _n_ non-overlapping circles in the unit square to maximize sum of radii, scored over a range of _n_ |
| 3 | _matrix multiplication_ | Write a fast and accurate GPU kernel for a large single-precision matrix product |
| 4 | _function minimization_ | Write a black-box optimizer locating the minimum of a hidden function from few queries |
| 5 | _loop lines_ | AtCoder Heuristic Contest 010: time-limited C++ program rotating track tiles of a 30 × 30 grid so the product of the two longest closed-loop lengths is maximal |
| 6 | _competitive programming_ | Write an exact C++ solution to a hard Codeforces problem running as fast as possible on fixed hidden tests |
| 7 | _network pruning_ | Define a weight-importance function pruning half the weights of a frozen DINOv3 vision backbone with smallest downstream loss; refinement helps most — Metropolis reaches rewards taking _∼_ 160× as many IID calls (Figure 6) |
| 8 | _protein design_ | Write a program whose output sequence is likely under a frozen protein language model; refinement helps least — Metropolis "does not improve over IID sampling in most settings" |

### The benefits of continual learning are non-monotonic in compute
- In the NK model, IID beats greedy Metropolis at smallest compute ("a few independent draws reach higher rewards than a few small improvements"); beyond crossover Metropolis pulls ahead and efficiency _l_(_C_) grows as a power of compute.
- "The gap _δ_(_C_) peaks at intermediate compute and then shrinks as both samplers enter the slow-growth regime, and the advantage is smaller on rugged landscapes."
- Real autoresearch experiments show the same shape: "IID calls lead early on, after which _l_(_C_) grows with _C_."
- "Whether continual learning pays off is therefore a question about a range of compute, and comparisons of harnesses at a single computational budget can point in either direction."

### More agents buy speed, not reward, at fixed compute
- A cohort of optimally tuned agents reaches a given reward sooner in wall-clock time than a single agent but never with less compute (Figure 1(d)).
- "On smooth landscapes extra agents give strongly diminishing returns, while on rugged ones they give nearly perfect speedup."
- Cohorts beat a single agent at equal compute only when that agent is poorly tuned: too-greedy agents stuck near a local optimum are rescued by a cohort from different starts over an intermediate compute range.
- Real tasks reproduce this: "at a fixed total number of steps, larger cohorts lag during the initial rise and then nearly collapse onto the single-agent curve, while at fixed wall-clock time they consistently raise the reward frontier."

### Memory in autoresearch
- Memory is measured by comparing an agent's distance from its own past with the distance between different agents.
- In the NK model, low-temperature agents "keep this memory essentially indefinitely, and the longer they have been running, the more slowly they forget"; high-temperature agents "forget within a few steps, and the optimal temperature lies near the boundary between the two."
- Code-optimization Metropolis agents behave the same way: at low temperature they remember earlier programs for hundreds of steps; at high temperature they forget rapidly.
- "An agent that never forgets where it started is exactly the kind of agent that a cohort of independent agents (with a diverse enough distribution of initially sampled programs) can most strongly compete with."

### Roughness of the reward landscape
- Correlating rewards with program distance places real task landscapes on the NK axis, using bin packing as canonical example.
- "With the behavioral distance, about two correlation lengths separate unrelated programs, which corresponds to a small _K_ in the theoretical model: a moderately smooth landscape with a large plateau of _Best-fit_-like programs favored by the model's prior."
- "LLM proposals, however, are about one correlation length long, so a single proposal scrambles more than half of the reward information, and the landscape looks much rougher to the agent than its correlation length alone suggests."
- "Temperature then controls how often such a step is accepted rather than how large it is."
- "The semantic distance resolves the landscape only coarsely: two independent sets of descriptions of the same program are already a third of the random-pair distance apart."

### Where the theory falls short
- NK analysis uses a uniform sampler making small moves; real LLMs satisfy neither assumption.
- "LLMs strongly prefer a few solutions, and this makes prompt steering a form of exploration that our present model of dynamics cannot capture: prohibiting the dominant strategy in the prompt moves the sampler to other ideas the model already knows (Figure 1(c)), and in matrix multiplication and circle packing this alone is as compute efficient as the Metropolis harness."
- Reward-landscape measurements indicate large plateaus for many problems, which the NK reward landscape does not possess.

## 1.3 Takeaways for practitioners
**Covers:** Section 1.3 (p. 8)

- **Start with IID calls and inspect the proposals.** "A few dozen proposals with a plain prompt, grouped by behavior, usually reveal one dominant strategy, and the same samples give the baseline _R̂_ IID(_C_) against which any harness should be measured."
- **Try prompt steering before building a harness.** "Ask the model to explore beyond its dominant strategy, and name that strategy explicitly: generic instructions such as 'be creative' or 'try many approaches' do not significantly alter the agent's behavior." In several experiments "this prompt alone was as compute efficient as the Metropolis harness."
- **Measure continual learning against the stronger IID baseline, across compute.** A continuous single agent "should beat best-of-_n_ IID sampling at the same computational cost, and it should beat the prompt-steered IID sampler as well as the plain one." Report _l_(_C_) as a curve, not at a single budget, since the advantage is non-monotonic.
- **Use continual learning when better ideas are refinements of good ones.** "In function minimization and fixed-stream bin packing the Metropolis harness was far more compute efficient than both IID samplers. Its advantage appears only after the first 4–16 requests and can keep growing up to the largest budgets we ran."
- **Track diversity over time.** "Measure (appropriately defined) idea and behavioral diversity during hillclimbing to make sure it is not collapsing. MARS is a system that consumes compute and idea entropy; if it runs out of either, progress stops."
- **Use teams of agents to reduce wall-clock time, but don't expect them to reduce compute.** "Plot the time and computational cost at equal rewards and for different numbers of agents _n_, and optimize these curves. If a team beats a single agent at fixed compute, the single agent is probably stuck near a local optimum, and raising its temperature or restarting it may recover the difference."
- **Compare against independent agents.** "If a multiagent system does not have well-defined individual agents, make sure it beats a simple system of _n_ well-defined, non-communicating agents at fixed computational cost."
