> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# PrefectHQ/prefect — X post

## Post

Interesting read on Prefect from PrefectHQ, the Python workflow team, suggesting 2 decorators turn scripts into flows.
@flow/@task add retries, schedules, tracking.
My take: runs agent steps, no agent framework - 9 examples only.
Who runs agents on it?
https://github.com/PrefectHQ/prefect

## Long version

Interesting read on Prefect from PrefectHQ, the Python workflow team, suggesting 2 decorators turn scripts into flows.
@flow/@task add retries, schedules, caching, tracked in a server or Cloud UI.
My take: runs agent steps, no agent framework - 9 examples only.
Agent demos wrap each step in retried tasks; pause_flow_run plus RunInput forms give human gates. No plan state or messaging core ships. Trial verdict in my notes: durable shelf, but validate concurrency at scale first.
What would make you trust an orchestrator with agents?
https://github.com/PrefectHQ/prefect

## Reply

PrefectHQ/prefect repo, 2026.

## Media

none

## Why this angle

Core idea: Prefect turns plain Python functions into production workflows via @flow/@task plus a server — carried by "2 decorators turn scripts into flows".
Chose the durable-shelf-for-agents take because the verdict says to run durable work on it, not to reason about agents, and agent support is example-level only.
Evidence "9 examples only" beats ETL, dbt, or lease-model details because the take is about missing runtime agent semantics, not orchestration breadth.
