[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Related Work: Adapting LLMs via Prompt Optimization
**In one sentence:** Adapting LLMs splits into weight-changing methods that need gradients and many rollouts versus black-box prompt optimization, and existing single-prompt, multi-stage, and search-heavy approaches leave sample-efficient credit assignment across multi-module pipelines unsolved, motivating ReAPO as a ReAct optimizer agent.
## Key points
- Adapting LLMs proceeds either by modifying weights, e.g. via reinforcement learning methods such as GRPO [Shao et al., 2024], which require gradient access and numerous rollouts, or by modifying the input context; prompt optimization operates solely in text space and treats the LLM as a black box.
- Single-prompt line has the LLM both propose and evaluate candidate instructions: APE [Zhou et al., 2023] introduces a generate-then-select pipeline, while OPRO [Yang et al., 2024] conditions each proposal on the trajectory of prior candidates and scores, framing the LLM itself as the optimizer.
- APO [Pryzant et al., 2023] adds error-driven refinement at the cost of per-task tuning of bandit and beam hyperparameters, while PromptAgent [Wang et al., 2024] performs Monte Carlo tree search over LLM-generated edit operators, requiring evaluation at every expanded node.
- More recent single-prompt-scope agentic methods add machinery: ACE [Zhang et al., 2026] decomposes optimization across three LLM roles (Generator, Reflector, Curator) with per-benchmark prompts and per-datapoint iterative refinement across multiple adaptation epochs that push its LLM-call budget to a different scale, and its optimized state is a playbook consumed by the Generator at inference rather than a standalone prompt, coupling deployment to ACE's pipeline; AutoPDL [Spiess et al., 2025] frames the problem as configuration-space search over a predefined set of prompting patterns, requiring extensive per-task configuration over a combinatorial space that grows with patterns.
- Multi-stage pipelines are harder because changes to one module's instructions can harm downstream modules and credit assignment is non-trivial; TextGrad [Yuksekgonul et al., 2025] sends LLM critiques backward through a user-defined computation graph with an LLM call at every node during the backward pass, DSPy [Khattab et al., 2024] decouples program structure from optimizable signature prompts to define a well-posed credit-assignment problem, MIPROv2 [Opsahl-Ong et al., 2024] factorizes joint instruction and few-shot demonstration optimization via a Bayesian surrogate, and GEPA [Agrawal et al., 2026] applies reflective evolution over a Pareto archive optionally guided by hand-crafted per-module feedback functions.
- GEPA is shown to outperform both TextGrad and MIPROv2 but requires substantial rollout budgets, justifying its use as the principal baseline and focusing the comparison on sample efficiency; ReAPO extends the ReAct paradigm [Yao et al., 2023] plus adjacent evidence from AVO [Chen et al., 2026] that agentic loops can substitute for specialized machinery.
---
## Adapting LLMs: weights vs context
**Covers:** Section 2 Related Work, opening framing

The chunk frames two paths: modifying weights (e.g. GRPO [Shao et al., 2024]) versus modifying input context. Weight-based methods require gradient access and numerous rollouts, motivating prompt optimization in text space with the LLM as a black box.

## Single-prompt optimization
**Covers:** Section 2 Related Work, single-prompt paragraph

Methods covered: APE generate-then-select; OPRO trajectory-conditioned proposals with LLM as optimizer; APO error-driven refinement with per-task bandit/beam tuning cost; PromptAgent Monte Carlo tree search with evaluation at every expanded node; ACE three roles with per-benchmark prompts, per-datapoint refinement across epochs, playbook (not standalone prompt) consumed by Generator; AutoPDL configuration-space search over predefined prompting patterns with combinatorial per-task configuration cost.

Verbatim claim:

> "Despite their algorithmic diversity, none of these methods address credit assignment across multi-module pipelines, the regime in which ReAPO operates, and most require substantial rollout budgets."

## Multi-stage and compound system optimization
**Covers:** Section 2 Related Work, multi-stage paragraph

Core difficulty: "changes to one module's instructions can harm downstream modules and credit assignment across the pipeline is non-trivial."

Methods covered: TextGrad gradient-style backpropagation of critiques through a user-defined graph, LLM call at every node in backward pass; DSPy foundation decoupling program structure from signature prompts; MIPROv2 Bayesian-surrogate factorization of instructions and demonstrations; GEPA reflective evolution over Pareto archive, optionally with hand-crafted per-module feedback.

Verbatim claim: "GEPA is shown to outperform both TextGrad and MIPROv2, but requires substantial rollout budgets, justifying its use as the principal baseline and focusing the comparison on sample efficiency."

## Agentic optimization
**Covers:** Section 2 Related Work, agentic paragraph

ReAct paradigm [Yao et al., 2023] has been applied across software engineering [Jimenez et al., 2024], machine learning design [Huang et al., 2024], and scientific discovery [Boiko et al., 2023]. Adjacent-domain AVO [Chen et al., 2026] shows agentic procedures can match elaborate search in GPU kernel discovery, cited as evidence agentic loops can substitute for specialized machinery.

ReAPO's thesis: casting the optimizer as a ReAct agent whose environment exposes evaluation infrastructure.

Verbatim claim:

> "supplanting Pareto fronts, surrogate models, and hand-crafted feedback functions with a unified reasoning-and-action loop guided by a natural-language protocol."

**Covers:** Section 2 Related Work — single-prompt, multi-stage/compound, and agentic optimization
