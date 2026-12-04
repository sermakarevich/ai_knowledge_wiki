> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# langchain-ai/langgraphjs — X post

## Post

Interesting read on LangGraph.js from LangChain, the agent-tooling team: agents as graphs with checkpoints.
Steps save state, so runs pause, inspect, resume.
Trial for gated agents, not a platform bet: perf tests use fake models.
Where would you trust one?
https://github.com/langchain-ai/langgraphjs

## Long version

Interesting read on LangGraph.js from LangChain, the agent-tooling team: agents as graphs with checkpoints.
Steps save state, so runs pause, inspect, resume. Trial for gated agents, not a platform bet.
Human approval sits in the graph as interrupts; 4 backends (Postgres, MongoDB, Redis, SQLite) hold state across runs.
But in-memory defaults lose state on restart, perf tests use fake models, and 91 guides plus 372 examples outweigh the eval numbers, which are missing.
Where would you trust a resumable agent today?

## Reply

LangChain team, langchain-ai/langgraphjs (2026).

## Media

none

## Why this angle

The source's core idea is durable, inspectable agents via explicit state graphs with checkpointed resume, carried by the post's line "Steps save state, so runs pause, inspect, resume."
The take ("trial for gated agents, not a platform bet") rests on the verdict's "trial" call, and the evidence pairs the real persistence story (4 backends) against the harness-grade perf numbers, which is the caveat that changes how the claim should be weighed.
