> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# GraphFlow: An Architecture for Formally Verifiable Visual Workflows Enabling Reliable Agentic AI Automation — X post

## Post

Interesting read on GraphFlow from MedFlow, a clinic AI group: diagrams as code.
Agents pick approved flows, not plan steps.
Copy boundaries now; proofs pending.
8,728 runs at 97.08%, all fails external, pre-proof.
Should agents only run approved flows?
https://arxiv.org/abs/2605.14968

## Long version

Interesting read on GraphFlow from MedFlow, a clinic AI group: diagrams as code.
Agents pick approved flows, not plan steps.
Copy boundaries now; proofs pending.
8,728 runs at 97.08% over one year in 3 clinics, all 255 fails at outside systems, none in diagram logic — pre-proof.
Swimlanes mark checked logic vs steps recorded at human, AI or outside systems. Fails were permissions and bad records.
Counts cover one order gate per run, downstream care steps not logged as nodes.
Should agents only run approved flows?
https://arxiv.org/abs/2605.14968

## Reply

Morris, Valles & Ghomi (MedFlow), Jan 2026

## Media

none

## Why this angle

Core idea is diagrams-as-executable-specification with boundary discipline, carried by "Interesting read on GraphFlow from MedFlow, a clinic AI group: diagrams as code."
Chose the boundary-discipline take over proof claims because the verified core is specified but unevaluated while the pilot covers only the pre-proof runtime with failure localization.
Evidence 8,728 runs at 97.08% with all fails external carries feasibility, with pre-proof plus one-gate caveat to avoid overstating verification.
