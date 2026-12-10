> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Databook — Tackling Tool Surface Pollution with Tool Masking
**In one sentence:** Databook tackled "tool surface pollution" in enterprise agentic AI by introducing "tool masking," an intermediate configuration layer that filters and reshapes tool schemas for specific agents to make them more reliable, cost-effective, and faster.
## Key points
- Databook addressed "tool surface pollution" in enterprise agentic AI systems where LLMs were exposed to full APIs via MCP.
- The problem manifested as excessive irrelevant data, increased costs, and reduced reliability due to "choice entropy."
- The solution, "tool masking," introduces an intermediate configuration layer between agents and tools.
- Tool masking filters and reshapes tool input/output schemas rather than exposing full APIs directly.
- Tool interfaces are customized for specific agents, and the tools themselves can be prompt-engineered.
- The reported result is more reliable, cost-effective, and faster agents with enhanced self-correction and agile adaptation.
- The approach is presented as crucial for production-scale enterprise workflows.
---
## Problem: tool surface pollution
**Covers:** Covers Databook case study on tackling tool-surface challenges.

| Element | Chunk wording |
|---|---|
| Context | enterprise agentic AI systems |
| Exposure | LLMs exposed to full APIs via MCP |
| Symptoms | excessive irrelevant data; increased costs; reduced reliability |
| Attributed cause | "choice entropy" |
| Label | "tool surface pollution" |

## Solution: tool masking
**Covers:** Covers Databook case study on tackling tool-surface challenges.

| Mechanism | What it does per chunk |
|---|---|
| Intermediate configuration layer | sits between agents and tools |
| Filter and reshape | filters and reshapes tool input/output schemas |
| Per-agent customization | customizes tool interfaces for specific agents |
| Tool prompt engineering | enables prompt engineering of the tools themselves |

No numeric metrics, latencies, costs, or verbatim code/config are given for Databook in the chunk; the stated outcomes are qualitative: more reliable, cost-effective, and faster agents with enhanced self-correction and agile adaptation, described as crucial for production-scale enterprise workflows.
