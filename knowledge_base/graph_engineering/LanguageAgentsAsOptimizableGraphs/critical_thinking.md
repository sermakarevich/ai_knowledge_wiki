> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Critical Analysis: Language Agents as Optimizable Graphs

## Claims vs. evidence

- Claim: any prompt/multi-agent scheme can be expressed as nodes plus edges. Evidence: strong as formalism — IO, CoT, ToT, Reflexion, ReAct and GAIA WebCOT/FileCOT variants are all reconstructed in the framework.
- Claim: edge optimization filters harmful agents. Evidence: solid but narrow — on MMLU a k-truthful plus k-adversarial swarm with majority vote recovers single-IO baseline after 200 REINFORCE steps; setup is synthetic by design.
- Claim: optimization discovers collaboration, not just pruning. Evidence: moderate — 7 differently-role-prompted IO agents gain 2.1% ± 1.1% over baseline across 5 seeds, while identically prompted agents show no gain.
- Claim: edges discover high-performing algorithms on Mini Crosswords. Evidence: good with a real control — 0.465 (±0.0509) to 0.575 (±0.0275) over 10 iterations on GPT-3.5-Turbo, vs 0.510 (±0.0552) for a θ=12.5% density-matched control; one optimized distribution hits 0.800 (±0.0616) on GPT-4-Turbo vs 0.675 ToT and 0.668 re-evaluated ToT.
- Claim: node optimization stacks with edge optimization. Evidence: moderate — 0.575 to 0.668 (±0.0060) after 100 UCB1 iterations adding demonstration examples; HumanEval reported 0.76 to 0.88 online by swapping in passing programs.
- Claim: swarms generalize to GAIA. Evidence: mixed — 7×ToT with self-consistency reaches 30.56/20.93/3.85 (avg 18.45), +47%/+260%/+90% over non-plugin baselines, but Level 3 is tied at 3.85 and the GPT-4-plugins baseline involved manual tool choice.
- Claim: cheaper than Debate/DyLAN. Evidence: strongest quantitative point — MMLU accuracy 0.8301 vs DyLAN 0.8366 and Debate 0.5751 at $5.32 opt + $1.82 infer / 0.9h + 0.31h vs DyLAN $105.93 + $14.99 / 25.4h + 4.75h.
- Caveats on evidence: N is small (20 crosswords, 10% MMLU val slice), utility is best-of-graph word accuracy minus 0.4 (inflates vs single-shot), and a reported best-of-three 0.320 aggregation is never reconciled.
- Cross-model transfer is thin: the headline 0.800 reuses one randomly selected optimized distribution tuned on GPT-3.5-Turbo and evaluated once on GPT-4-Turbo, not a repeated transfer study.
- HumanEval generality is thin: node updates only swap up to 4 demonstration examples selected on the last 10 inputs, with no held-out generalization curve reported.

## Genuinely new vs. repackaged

- Genuinely new: continuous relaxation of orchestration — max over 2^d DAGs becomes E over D_θ with per-edge θ_i, cycle-creating edges skipped, trained by REINFORCE/Adam with unbiased û_τ estimate.
- Genuinely new at engineering level: Python/PyTorch GPTSwarm with Node, Graph, CompositeGraph plus Evaluator, async parallelism, and Dataset/PromptSet interfaces; vision of learned routing toward millions of agents.
- Useful twist on DSPy: instead of Cartesian product over per-node candidates, coordinate-descent node updates p_n ← I(h_n, p_n, d_n) conditioned on execution history.
- Repackaged: society-of-mind hierarchy (node/agent/swarm), REINFORCE/Adam/UCB1 machinery, OPRO- and PromptBreeder-style LLM improver, ReAct prompts, and majority-vote/self-consistency aggregators.
- Positioning vs DyLAN and STOP is clarifying rather than breakthrough: learned edge distribution vs fixed pruning heuristic, RL over potential edges vs self-applied improver program.

## Weaknesses and blind spots

- DAG-only with order-dependent cycle skipping: the sampling order biases which structures are reachable; no analysis of ordering effects or cyclic workflows common in real agents.
- High-variance optimizer on tiny budgets: M=4–20 samples, 10–200 steps, GPT temperature 0 vs 0.2 across tasks; chaotic-then-monotonic θ trajectory (Fig. 3) suggests instability and seed sensitivity.
- Coordinate node updates assume away interactions the paper admits exist between connected prompts; joint node-plus-edge optimization is only sequential, never truly joint.
- The virtual single-node output aggregator is excluded from communication and optimization, yet majority vote / choose-best drives MMLU and GAIA results — credit assignment is confounded.
- Benchmark fragility: version-locked gpt-3.5-turbo-1106 / gpt-4-1106-preview, GAIA browsing limited to URL downloads plus SearchApi, linear time cost (~415s for 7×ToT), and $377 Mini-Crosswords eval cost in Table 11.
- Missing limitations prose in the surviving chunk (only funding tail plus references) plus future-work note that scaling past 100 agents remains a communication-efficiency and robustness problem.
- No calibration, safety, or failure analysis: adversarial agents are caricatures, and there is no test of distribution shift, tool failure, or contradictory retrieved evidence.
- Reproducibility risk: results hinge on exact model snapshots, role-prompt wordings in Appendix E.1.3, and Adam β/learning-rate settings that are stated as variable without a full sweep.
- Baseline asymmetry: Multiagent Debate has no separated optimization cost and DyLAN is averaged over five pruned-agent choices, so dollar/hour comparisons favor the cheaper method by construction.

## Applicability

- Directly reusable pattern: declare agents as typed graphs, expose a small set of potential cross-agent edges, learn a sparse routing distribution with a cheap utility, then freeze it for inference.
- Cost story transfers: prune-then-route beats always-on debate ensembles; the 8× inference and ~20× optimization savings over DyLAN is the template to copy before scaling agent counts.
- Node-level demo-example mining (keep ≤4 positives, validate on last-10 inputs) is a lightweight alternative to full prompt search for code and extraction nodes.

**Relevance to my work**

- AI/ML engineering: adopt the Evaluator-plus-Dataset harness idea — version prompts, graphs, and θ distributions together, report tokens/cost/hours alongside accuracy as Table 3/11 do.
- Agentic systems: trial edge optimization for router/dispatcher layers (which specialist or retriever to call) rather than hand-wired DAGs; keep the final aggregator inside the optimized set.
- Elisity data platform: watch before wiring into production — the GAIA file/web split (FileAnalyse, DistillWebSearch, CombinedAnswer prompts) maps to data-QA over files plus search, but linear agent cost and browsing limits need a budgeted, cached retrieval design first.

## What this changes

- It reframes orchestration as a learnable parameter, not architecture folklore: connectivity θ is as optimizable as prompts, and structure beats density (0.575 vs 0.510 control).
- It lowers the bar for testing exotic topologies: sample 20 graphs, score best-of-graph, run REINFORCE — a weekend experiment instead of a new framework per paper.
- It clarifies when swarms help: diverse roles plus learned routing help (+2.1%, GAIA gains); identical agents plus random edges do not.
- It does not change the need for joint optimization, cyclic control flow, or cost-aware serving — all left open.
- The honest takeaway is narrower than the title: graphs are a good interface and routers are learnable, but neither node prompts nor swarms are solved problems.

## Verdict

The formalism is useful, the cost-controlled evidence is better than most agent papers, but small-N benchmarks, synthetic adversaries, and a frozen aggregator keep this at proof-of-concept rather than production method. Borrow the routing-distribution trick and the cost accounting, not the whole swarm. **trial**
