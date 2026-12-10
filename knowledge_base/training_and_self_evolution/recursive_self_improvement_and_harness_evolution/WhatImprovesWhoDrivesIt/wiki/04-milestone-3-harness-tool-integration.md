> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Milestone III Harness Evolution — Tool Integration (Section 5.2)
**In one sentence:** Tool integration improves agents by creating, reusing, consolidating, and documenting callable functions, because simply adding more tools does not guarantee better use.
## Key points
- Tool integration changes which callable functions and interfaces are available in later runs, instead of only training models to call fixed tools.
- LATM and CRAFT create, validate, and retain reusable functions, while TroVE and ReGAL extend reuse through toolbox upkeep and programmatic abstraction [25, 313, 356, 429].
- A growing tool library can become redundant, hard to retrieve, or mismatched to new needs, so creation alone is not enough.
- ToolLibGen consolidates shared functionality, and GATE evolves tool implementations and hierarchical dependencies through merging, checking, and pruning [229, 431].
- Tool behavior and the knowledge needed to invoke it are separate targets for improvement.
- ContDa updates tool documentation, usage preferences, and fallback relations as capabilities change [370].
- These updates preserve working functionality and access to it, but a larger toolset alone need not lead to better utilization.
---
## Creating and reusing tools
**Covers:** Section 5.2, creation and reuse

Systems cited for creating, validating, and retaining reusable functions are LATM and CRAFT, while TroVE and ReGAL extend reuse through toolbox maintenance and programmatic abstraction [25, 313, 356, 429].

Verbatim: "Tool integration changes the callable functions and interfaces available in subsequent executions, rather than merely training models to invoke fixed tools."

## Maintaining a growing library
**Covers:** Section 5.2, consolidation and pruning

The chunk states the failure mode directly: "creating a new function is insufficient when a growing library becomes redundant, difficult to retrieve, or incompatible with changed usage requirements." The cited remedies are ToolLibGen, which "consolidates shared functionality," and GATE, which "evolves tool implementations and hierarchical dependencies through merging, checking, and pruning [229, 431]."

## Behavior versus invocation knowledge
**Covers:** Section 5.2, documentation and accessibility

The chunk separates two targets: "Tool behavior and the knowledge required to invoke it are separate evolution targets." ContDa is cited as the system that "additionally updates tool documentation, usage preferences, and fallback relations as capabilities change [370]."

Verbatim closing claim: "These updates preserve external executable functionality and its accessibility, but a larger toolset alone need not yield better utilization."
