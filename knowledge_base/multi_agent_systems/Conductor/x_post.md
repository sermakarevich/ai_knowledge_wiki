> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# conductor-oss/conductor — X post
## Post
Interesting read on Conductor from Orkes, maintainers of Netflix Conductor, suggesting agents run as durable graphs, not scripts.
Steps persist, resume on crash, so guardrails + approvals ship agents.
94 mock playbacks, not live calls.
Pilot one workflow?
https://github.com/conductor-oss/conductor
## Long version
Interesting read on Conductor from Orkes, maintainers of Netflix Conductor, suggesting agents run as durable graphs, not scripts.
Steps persist as JSON, workers resume after crash, so guardrails + approvals make agents shippable.
Evidence: 13 LLM providers and 94 mock playbacks.
The 3 vector databases put document search in the same graph as MCP tool calls, a standard way for models to use tools, with a guardrail-aware CI gate. Caveat: playbacks are mocks, not live calls, and rate caps vary by backend.
My verdict is trial: one approval-gated workflow on Postgres or SQLite, measure recovery and cost first.
What would you pilot first?
https://github.com/conductor-oss/conductor
## Reply
Orkes Conductor repo and docs, 2026
## Media
none
## Why this angle
Conductor's core idea is that long service and agent workflows should run as durable versioned graphs that survive crashes — carried by the post's line "agents run as durable graphs, not scripts".
I chose the governance take (guardrails + approvals) with the 94-playback evidence because critical_thinking.md puts the genuine novelty in guardrails + playback + MCP tool tasks, not in the backend matrix.
I cut the provider, language, and backend counts from the short post per cut-rather-than-list, keeping the mock-vs-live caveat since it changes how much weight the claim gets.
