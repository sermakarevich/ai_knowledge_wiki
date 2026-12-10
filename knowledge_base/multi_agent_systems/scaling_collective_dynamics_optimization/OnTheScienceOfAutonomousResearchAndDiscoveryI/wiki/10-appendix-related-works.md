[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Appendix A — Related Works
**In one sentence:** Appendix A situates the work across NK-model/rugged-landscape theory with Metropolis sampling, program-search/code-optimization predecessors, LLM-driven evolutionary autoresearch systems, and agentic/multi-agent research systems whose mixed scaling results motivate the paper's compute- and time-matched independent-agent comparison and first-passage analysis.
## Key points
- NK models interpolate ruggedness with one parameter: at _K_ = 0 the landscape is additive with a single peak, while at _K_ = _N_ − 1 neighboring-state rewards are uncorrelated and equivalent to the random energy model, with correlation length shrinking and local-optimum count growing as _K_ grows.
- In organization-science uses of NK search, well-connected networks converge faster to worse peaks, partially isolated subgroups balance exploration and exploitation, and cooperative search barely beats independent search at equal computational cost.
- The paper keeps the Metropolis acceptance rule (Equation (4)) with acceptance probability min(1, _e_^{ΔR/T}) and lets an LLM supply proposals, so temperature _T_ tunes exploration the same way in the NK model and in code tasks; parallelism in such combinatorial optimization helps only up to a critical level.
- The closest non-LLM analogue of the paper's harness is Stochastic Superoptimization, a Metropolis search over programs; earlier approaches include genetic programming, genetic improvement, and exhaustive or MCMC superoptimization.
- LLM autoresearch systems (FunSearch, AlphaEvolve, OpenEvolve/ShinkaEvolve and variants) call the model through an API inside a fixed outer loop where LLM compute budget and evolution machinery (_harness_) can be explicitly controlled.
- Agentic autoresearch instead gives a coding agent a workspace to decide what to run; such systems are reported scaled to groups of order 10^4 concurrent agents on the Navier–Stokes Millennium Prize problem.
- Long-running agents plateau (independent runs stay in distinct "idea basins"; single, parallel and communicating agents stall as history accumulates unless search state is periodically discarded), and multi-agent gains are mixed: much gain is matched by sampling and voting, coordination benefit shrinks as single agents improve, and dense communication accelerates diversity collapse — though communicating teams can match many more independent agents on hard tasks and many small parallel teams can beat one large team and independent agents at matched compute.
---
## NK models, rugged landscapes and Metropolis dynamics
**Covers:** Appendix A, NK models / rugged landscapes / Metropolis dynamics (source pp. 44–45)

NK models were introduced to study adaptive walks of evolving populations on tunably rugged fitness landscapes (Kauffman and Levin, 1987; Kauffman and Weinberger, 1989), building on Wright (1932), with immune-response maturation as an early application; later uses include RNA and protein evolution (Fontana et al., 1993; Perelson and Macken, 1995) and organization science as a model of firm/team strategy search (Levinthal, 1997).

Organization-search findings cited:

- Well-connected networks converge faster to worse peaks (Lazer and Friedman, 2007).
- Partially isolated subgroups balance exploration and exploitation (Fang et al., 2010; Bernstein et al., 2018).
- Cooperative search barely beats independent search at equal computational cost (Reia et al., 2020).

Ruggedness interpolation, quoted mechanism:

> "a single parameter interpolates between two well-understood limits. At _K_ = 0 the landscape is additive with a single peak, while at _K_ = _N_ − 1 the rewards of neighboring states are uncorrelated and the model becomes equivalent to the random energy model (Derrida, 1980, 1981)."

In between, correlation length shrinks and the number of local optima grows with _K_ (Weinberger, 1990, 1991; Kauffman, 1993), and local search slows down as in glassy systems (Bouchaud, 1992; Bouchaud et al., 1997; Baity-Jesi et al., 2018). The chunk states LLM-driven algorithm-search landscapes are also multimodal and rugged (Liu et al., 2025a), making the NK model a natural controlled testbed for autoresearch.

Metropolis rule: a proposed move is accepted with probability min(1, _e_^{ΔR/T}), so the chain visits states with weight proportional to _e_^{R/T}; since reward plays the role of negative energy, lowering _T_ concentrates the chain on high-reward states, and the sampler becomes an optimization heuristic as in simulated annealing (Kirkpatrick et al., 1983) and replica exchange (Swendsen and Wang, 1986; Hukushima and Nemoto, 1996). Restart strategies (Luby et al., 1993) and parallel Metropolis variants (Liu et al., 2000; Brockwell, 2006) trade wall-clock time against total work, and in combinatorial optimization parallelism helps only up to a critical level (Macready et al., 1996). The paper states:

> "We keep the Metropolis acceptance rule (Equation (4)) and let an LLM supply the proposals, so that the temperature _T_ tunes exploration in the same way in the NK model and in code tasks."

## Program search and code optimization
**Covers:** Appendix A, program search and code optimization

The paper's code tasks are optimization problems where a candidate solution is a program following hard rules and an external verifier scores its output. Examples cited: packing problems (Coffman et al., 1996; Castillo et al., 2008), fast matrix-multiplication search (Strassen, 1969; Fawzi et al., 2022), and low-level code optimization such as sorting routines and GPU kernels (Mankowitz et al., 2023; Ouyang et al., 2025).

Pre-LLM approaches: genetic programming (Koza, 1992), genetic improvement of existing software (Petke et al., 2018), and superoptimization over instruction sequences either exhaustively or with Markov chain Monte Carlo (Massalin, 1987). The chunk identifies the closest analogue:

> "Stochastic Superoptimization (Schkufza et al., 2013), in particular, is a Metropolis search over programs and the closest analogue of our harness (without the LLM component)."

Recent benchmarks collect such verifiable tasks for LLMs, from algorithm engineering and numerical code to combinatorial optimization (Imajuku et al., 2025; Press et al., 2025; Feng et al., 2025).

## LLM autoresearch
**Covers:** Appendix A, LLM autoresearch

LLMs entered program search as mutation and crossover operators inside evolutionary loops (Lehman et al., 2022; Meyerson et al., 2024). Systems cited:

- FunSearch pairs an LLM with an evaluator and an island-based program database, and found new cap set constructions and better online bin-packing heuristics (Romera-Paredes et al., 2024).
- Follow-ups evolve heuristics together with natural-language thoughts or reflections (Liu et al., 2024; Ye et al., 2024; Liu et al., 2026), reward functions (Ma et al., 2023), and training objectives (Lu et al., 2024a).
- AlphaEvolve scales the approach to whole code files and many mathematical/engineering problems (Novikov et al., 2025).
- OpenEvolve and ShinkaEvolve are open implementations; ShinkaEvolve adds novelty-based rejection sampling, adaptive parent selection and a bandit over LLMs to improve sample efficiency (Sharma, 2025; Lange et al., 2026).
- Other variants add deep research (Liu et al., 2025b), adaptive resource allocation across populations (Cemri et al., 2026), niching (Hu and Zhang, 2026), or tree search (Jiang et al., 2025b; Inoue et al., 2025).

Common structure, quoted:

> "All of these systems call the model through an API and keep the search logic in a fixed outer loop, where LLM computational budget and evolution machinery (_harness_) can be explicitly controlled (Beck et al., 2026; Gideoni et al., 2026; Gupta et al., 2026; Oved et al., 2026; Brown et al., 2024; Schaeffer et al., 2025; Snell et al., 2024; Stroebl et al., 2026)."

The control allows monitoring solution properties such as program diversity (Jiang et al., 2025a; Ma et al., 2026; Zhang et al., 2026).

## Agentic autoresearch and multi-agent systems
**Covers:** Appendix A, agentic autoresearch and multi-agent systems

Beyond fixed-outer-loop API calls, a second line gives a coding agent a workspace and lets it decide what to run. Software-engineering agents (Yang et al., 2024; Wang et al., 2024; Anthropic, 2025) become research agents that write code, run experiments and iterate (Lu et al., 2024b; Yamada et al., 2025; Jiang et al., 2025b; Toledo et al., 2025; Chen et al., 2026a; Karpathy, 2026), evaluated on ML-engineering/research benchmarks (Chan et al., 2025; Wijk et al., 2024; Nathani et al., 2025) such as GPU-kernel optimization (Lange et al., 2025; Liao et al., 2025; Cao et al., 2026). Scale claim:

> "Such agent-driven autoresearch systems are scaled to run at an extremely large scale, with groups of order 10^4 concurrent agents on the Navier–Stokes Millennium Prize problem (OpenAI, 2026e)."

Plateau/cohort findings cited:

- Independent runs of the same agent stay in distinct "idea basins" (Cai et al., 2026).
- Single, parallel and communicating agents all stall as they accumulate history unless the search state is periodically discarded (Tan et al., 2026).
- Multi-agent frameworks assign roles, converse/debate, or learn communication topology (Qian et al., 2024; Hong et al., 2024; Wu et al., 2024; Du et al., 2023; Zhang et al., 2025), but much gain can be matched by sampling and voting (Li et al., 2024; Choi et al., 2025), and they fail systematically (Cemri et al., 2025).
- Coordination benefit shrinks as single agents become more capable (Kim et al., 2026); a single agent matches or outperforms multi-agent systems at equal thinking-token budgets (Tran and Kiela, 2026); independent sampling beats agentic reasoning at fixed compute on competitive programming (Dong and Shigida, 2026).
- Agents acting for different users can end up worse off than one agent acting for everyone (Paliskara et al., 2026), and dense communication accelerates diversity collapse (Chen et al., 2026b).
- On the other hand, communicating teams can match many more independent agents on hard tasks (Park et al., 2026), and many small parallel teams beat both one large team and independent agents at matched compute (Wang et al., 2026).

Motivation for this paper's design, quoted:

> "These mixed results motivate our compute- and time-matched comparison of independent agents against a single agent, together with the first-passage analysis of Section 4.3, which predicts when a cohort should help."

Scope note, quoted verbatim:

> "While this first release does not pursue agentic autoresearch, we will go into them in depth in future series."

Note on chunk boundary: the chunk file continues past Appendix A into Appendix B ("Semantic distance for code tasks," describer/embedding/similarity details, Table 1, Figure 18 and benchmark generation); that material is not covered here and belongs with the Appendix B / describer-model page. No figures are embedded here because Appendix A itself references no figures; the `../images/source-p46-*` and `../images/source-p48-*` references in the chunk file belong to the Appendix B spillover.
