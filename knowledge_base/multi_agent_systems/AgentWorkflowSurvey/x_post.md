> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# A Survey on Agent Workflow -- Status and Future — X post

## Post

Interesting read on agent workflows from Yu et al., Sichuan University (2025): wiring matters as much as models.
Compares 20+ systems by roles, flows, tools, protocols.
Catalog, not winners - checkmarks, no measurements. I log cost per step first.
Do you?
https://arxiv.org/abs/2508.01186

## Long version

Interesting read on agent workflows from Yu et al., Sichuan University (2025): wiring matters as much as models.
Compares 20+ systems by roles, flows, tools, protocols.
Chain, parallel, routing, orchestrator-workers, evaluator-optimizer.
Catalog, not winners. I log cost per step.
ReAct, a think-and-act pattern, underlies many; ReWoo, plan-all-then-execute, lowers coupling; AutoGen, a role-based team setup, iterates Commander, Writer, Safeguard.
Static fixed order vs dynamic adaptive. Four optimizer families - manual, heuristic, Bayesian, LLM-based - each stalls at scale or state.
Token cost is named the driver, never measured; checkmarks have no rubric, years mix 2019 n8n, a no-code shell, with 2025 systems.
So I treat it as design vocabulary and log tokens per step before rewiring.
Do you?
https://arxiv.org/abs/2508.01186

## Reply

Yu et al., Sichuan University, 2025

## Media

Table 1 (capability checkmarks) and Table 2 (architecture: roles, flow, representation, language, protocol, deployment) comparing ~24 systems

## Why this angle

Core idea: agent workflows are a separate design and optimization surface from models, prompts and tools; the post carries it as "wiring matters as much as models".
Chose the catalog-not-winners take with the no-measurements caveat over ranking any system, because the checkmarks have no rubric and no cost, latency or accuracy numbers are reported.
Evidence is the asserted-but-unmeasured token-cost driver plus the four optimizer families stalling at scale or state, which justifies logging cost per step first.
