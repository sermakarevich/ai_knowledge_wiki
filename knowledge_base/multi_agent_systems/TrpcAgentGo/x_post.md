> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# trpc-group/trpc-agent-go — X post

## Post

Interesting read on Go agents from trpc-group, the Go RPC team, suggesting agents ship as a Go binary.
Streams turns, keeps memory, learns skills.
Deploy better, not smarter.
Skills evolve via gated revisions with rollback.
Trial one service - would you?
https://github.com/trpc-group/trpc-agent-go

## Long version

Interesting read on Go agents from trpc-group, the Go RPC team, suggesting agents ship as a Go binary.
Each turn streams with cancellation, keeps durable session/memory, learns reusable skills.
Serves frontends and peer agents over open protocols.
They deploy better, not smarter.
Speaks A2A (agent-to-agent chat), AG-UI (frontend chat) and an OpenAI-compatible chat endpoint.
Best evidence is the learning loop: skill revisions move pending to active through Spec/Safety/Effectiveness/Human gates, with approval plus rollback.
CI even budgets the agent loop with hard alloc caps.
Caveat: the 90% caching saving is an unmeasured provider best-case, not a framework result.
Trial one Go service with measured latency, cost and eval trend - would you?
https://github.com/trpc-group/trpc-agent-go

## Reply

tRPC-Agent-Go by trpc-group, 2026

## Media

none

## Why this angle

The source's core idea is that the full production agent loop can ship as one deployable Go binary, carried by the post's line "suggesting agents ship as a Go binary".
Chose the deploy-better-not-smarter take from the verdict (deploy and integrate better, no evidence Go agents reason better) with the gated-revisions-plus-rollback loop as evidence, over protocol lists and the unmeasured 90% caching claim.
Dropped LangGraph-equivalence and enterprise-grade magnitude claims because the evidence supports breadth of packages but not those magnitudes, leaving a concrete one-service trial.
