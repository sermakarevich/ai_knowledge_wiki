> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# temporalio/temporal — X post
## Post
Interesting read on Temporal from the Temporal server team (Cadence fork), suggesting crashes need not lose work.
Steps saved as history; retries resume the run.
My take: move retries into the platform, accept deterministic code.
Worth it for agents?
https://github.com/temporalio/temporal
## Long version
Interesting read on Temporal from the Temporal server team (Cadence fork), suggesting crashes need not lose work. My take: move retries into the platform, accept deterministic code.

Every step is saved as event history, so a crash, deploy, or network cut resumes where it stopped instead of starting over. Shard routing redirects lost shards, and a dead-letter queue catches what will not clear.

What is new is CHASM, a framework for durable state parts beyond plain workflows. The price is real: code must be deterministic, and you run 4 stateful services with search on Elasticsearch.

Caveat from my notes: the repo shows the design, no speed or uptime numbers, so read the reliability claim as architecture, not proof. My verdict is trial: start the local dev server and port one pipeline.

Would you trade deterministic code for crash-proof agent runs?
https://github.com/temporalio/temporal
## Reply
Temporal Technologies, 2026 (github.com/temporalio/temporal)
## Media
none
## Why this angle
Core idea: Temporal's server lets long-running code survive crashes by saving each step as replayable history — carried by the post's line "suggesting crashes need not lose work".
Chose the move-retries-into-the-platform take, from critical_thinking.md ("push orchestration state into a system whose job is surviving failure — if the team accepts the determinism contract and the operational cost"), over CHASM internals or setup details, because it is the decision the reader faces; evidence is the retry/resume plus shard-reroute and dead-letter-queue structure from summary.md. The no-benchmarks caveat went to the long version for space.
