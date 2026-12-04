> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# apache/burr — X post
## Post
Interesting read on agents from Apache Burr, a Python framework for agents, suggesting functions as a state machine.
Reads/writes per step, SQLite to Postgres, resume.
Take: best debug loop for approvals; incubating, no retries.
Trade a managed bus for it?
https://github.com/apache/burr
## Long version
Interesting read on agents from Apache Burr, a Python framework for agents, suggesting functions as a state machine.
Reads/writes per step, SQLite to Postgres, resume.
Take: best debug loop for approvals; incubating, no retries.
Trade a managed bus for it?

Each step is a plain Python function with declared reads/writes and when/expr/default transitions, so bad writes fail fast. State is immutable, persists via loader/saver in SQLite/Postgres/Redis/Mongo, resumes after restart, pauses with halt_before/halt_after for human approval, with a local tracking UI per step. Bare core has zero deps.
Trial it for one approval flow before standardizing?
## Reply
Apache Burr team, GitHub, 2026 (v0.43.0 analyzed).
## Media
examples/hello-world-counter statemachine.png — counter state machine graph
## Why this angle
Core idea: Burr models agent apps as explicit state machines of plain Python functions; carried by "suggesting functions as a state machine."
Chose the auditability/debug-loop take over a persisters/UI list because the verdict names the local debug loop the genuinely new part. Evidence SQLite to Postgres plus resume carries the replay win; caveat incubating plus no retries sets the trial scope.
