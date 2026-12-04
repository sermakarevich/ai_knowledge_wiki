[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# ReAPO Method: ReAct Loop
**In one sentence:** ReAPO optimizes prompts by having an optimizer model Mopt run a THINK/ACT ReAct loop each round r = 0...R until agent execution evaluates on Dtrain, then distills diagnostics into a new prompt set with anti-memorization and pipeline-aware error attribution.
## Key points
- Each round r = 0, ..., R, Mopt alternates THINK/ACT until AGENT EXECUTION evaluates A on Dtrain.
- Environment ε dispatches each tool call (right side of Figure 2).
- Generate prompt step distills agent diagnostics into a prompt set π(r+1) encoding recovered strategies as explicit guidance.
- An anti-memorization constraint discourages verbatim reuse of training inputs, gold outputs, or reasoning traces to promote transferability.
- Enhanced error attribution diagnoses the worst-scoring datapoints of round r−1, using gold reasoning trajectories when available or else expected outputs.
- Failures are clustered into dynamically chosen categories of reasoning errors.
- In multi-stage systems, pipeline-aware attribution traces inter-module data flow to localize the most responsible prompt πk for each downstream failure, unlike GEPA's round-robin selection.
---
## ReAct loop per round
**Covers:** Figure 2 Overview of ReAPO, Left/Right captions

> "Each round r = 0, . . . , R, Mopt alternates T HINK/ACT until AGENT E XECUTION evaluates A on Dtrain . Right: Environment ε dispatches each tool call."

## Generate prompt
**Covers:** Figure 2 Overview of ReAPO, Left: Generate prompt bullet

> "The agent distills its diagnostics into a prompt set π (r+1) that encodes recovered strategies as explicit guidance. An anti-memorization constraint discourages verbatim reuse of training inputs, gold outputs, or reasoning traces, promoting transferability."

## Enhanced error attribution
**Covers:** Figure 2 Overview of ReAPO, Left: Enhanced error attribution bullet

> "The agent diagnoses the worst-scoring datapoints of round r−1, scrutinizing gold reasoning trajectories when available or else the expected outputs. It clusters failures into dynamically chosen categories of reasoning errors. In multi-stage systems, pipeline-aware attribution traces inter-module data flow to localize the prompt πk most responsible for each downstream failure, unlike GEPA's round-robin selection."

**Covers:** ReAPO method: problem formulation, ReAct loop, tool interface, protocol
