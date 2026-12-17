> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Autonomous Discovery and Deployment Without Added Inference-Time Cost
**In one sentence:** Frontier-model-assisted controller discovery can be done offline — e.g. Claude Opus for Granite 4.1-8B on BFCL — and the learned controllers then run around the fixed host at inference without the optimization model, so collaboration need not raise the cost of every subsequent execution.

## Key points
- In the heterogeneous BFCL setting, Claude Opus supports failure attribution and controller proposal for Granite 4.1-8B, while the deployed host remains Granite 4.1-8B.
- Once controllers are learned and installed, the optimization model is no longer required during ordinary inference: the runtime evaluates their conditions and dispatches interventions around the fixed Granite host.
- Whether this separation is attractive depends on the application's execution volume, cost structure, and stability of its failure distribution, and may make frontier-model-assisted optimization practical even when deploying the frontier model for every agent interaction would be impractical.
- AnchorOpt treats consequential runtime decisions as the units of optimization and deployment, decomposing runtime-control optimization via boundary-conditioned feasibility, alternating signal–policy search, and residual-driven sequential portfolio construction into smaller, executable decision problems evaluated by downstream task performance.
- The discussion summarises the evidence cautiously: learned controllers improve task success on several hosts and reliability in a repeated-execution study; at common token budgets AnchorOpt achieves higher TRAIN+DEV success in five of six comparisons and frozen composition with GEPA shows further test gains on two hosts, but neither result establishes uniform superiority.
- Key limits are that AnchorOpt optimises runtime control within an existing harness rather than redesigning memory, orchestration, or the agent loop; the structured controller space limits expressiveness; sequential optimisation may miss beneficial joint modifications; empirical acceptance does not guarantee safety or generalisation; some cross-method BFCL results use different native configurations; and autonomous discovery is constrained by the adapter's available signals and actions.
- Each controller exposes an interpretable activation condition, intervention boundary, and action, making behavioural corrections amenable to inspection, revalidation, or retirement; cross-host reuse without relearning occurred in some settings, but a compatible interface alone does not ensure benefit, and systematic portfolio maintenance under drift remains future work.

---
## Offline discovery, deployment without recurring frontier-model cost

> "Crucially, this collaboration need not increase the cost of every subsequent agent execution."

In the chunk's heterogeneous BFCL example, the stronger model helps discover controllers for the fixed host:

> "In our heterogeneous BFCL setting, Claude Opus supports failure attribution and controller proposal for Granite 4.1-8B."

> "Once the controllers are learned and installed, the optimization model is no longer required during ordinary inference: the runtime evaluates their conditions and dispatches interventions around the fixed Granite host."

The economic condition for this to pay off is stated explicitly:

> "Depending on the application's execution volume, cost structure, and stability of its failure distribution, this separation may make frontier-model-assisted optimization attractive even when deploying the frontier model for every agent interaction would be impractical."

## 5 Discussion and Conclusion

### What AnchorOpt optimises

> "AnchorOpt offers a structured approach to agent harness optimization by treating consequential runtime decisions as the units of optimization and deployment. Boundary-conditioned feasibility, alternating signal–policy search, and residual-driven sequential portfolio construction decompose runtime-control optimization into smaller, executable decision problems evaluated by downstream task performance."

### What the results do — and do not — establish

| Claim in the discussion | Exact scope stated in the chunk |
|---|---|
| Learned controllers improve task success | "on several hosts" across agent benchmarks |
| Learned controllers improve reliability | in a repeated-execution study |
| Higher TRAIN+DEV success at common token budgets | in five of six comparisons |
| Frozen composition with GEPA shows further test gains | on two hosts |
| Uniform superiority | established by neither of the two results above |
| Constraint-mitigation ablation lesson | intervention costs must be weighed alongside local benefits |
| Human-guided vs. autonomous discovery | identify partly distinct failure mechanisms |

> "Across agent benchmarks, learned controllers improve task success on several hosts and, in a repeated-execution study, reliability. At common token budgets, AnchorOpt achieves higher TRAIN+DEV success in five of six comparisons; frozen composition with GEPA shows further test gains on two hosts, though neither result establishes uniform superiority. A focused constraint-mitigation ablation illustrates the need to weigh intervention costs alongside local benefits. Human-guided and autonomous discovery identify partly distinct failure mechanisms."

### Limitations

- AnchorOpt optimises runtime control within an existing harness rather than redesigning its underlying architecture, such as memory systems, agent orchestration, or the agent loop itself.
- The structured controller space limits expressiveness, and sequential optimisation may miss beneficial joint modifications.
- Empirical acceptance does not guarantee safety or generalisation, and adaptive selection requires an untouched final evaluation.
- Some cross-method BFCL results use different native configurations.
- Autonomous discovery remains constrained by the adapter's available signals and actions.

> "Empirical acceptance does not guarantee safety or generalization; adaptive selection requires an untouched final evaluation."

### Separation of optimisation from deployment, and portfolio maintenance

> "An important practical consequence is the separation of optimization from deployment: a stronger model can assist controller discovery offline, while the accepted portfolio runs around a fixed host without that model at inference time."

Beyond initial deployment, agents must evolve as host models, workflows, and task distributions change. Because each controller exposes its activation condition, intervention boundary, and action, individual corrections can be inspected, revalidated, or retired. The chunk reports reuse without relearning in some cross-host settings, while showing that a compatible interface alone does not ensure benefit:

> "Systematic portfolio maintenance under model and environment drift remains future work."

## References (start of list, truncated in chunk)

The chunk includes the beginning of the References section (pages 12–13) and ends mid-entry at "Jiayi Zhang, Jinyu Xiang, Zhaoyang Yu, Fengwei Teng, Xiong-Hui Chen, Jiaqi Chen, Mingchen Zhuge,". No figure is referenced in this chunk.

**Covers:** End of the pre-Section 5 text (p.11) through Section 5 "Discussion and Conclusion" and the start of References (pp.12–13, truncated) — autonomous/human-guided controller discovery and deployment without added inference-time cost
