> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# hatchet-dev/hatchet — X post
## Post:
Interesting read on Hatchet from hatchet-dev, an open-source job queue: queue, cron and durable runs in one Postgres service.
Retries, sleeps, waits are declared. 10k/s tested, costlier than Redis.
Trial one pipeline — trust Postgres as your only queue?
https://github.com/hatchet-dev/hatchet
## Long version:
Interesting read on Hatchet from hatchet-dev, an open-source job queue: queue, cron and durable runs in one Postgres service.
Python, Go, TS and Ruby workers declare retries, sleeps and event waits instead of hand-built scaffolding, with a live dashboard and OTel out of the box.
The real win is ops: one Postgres, with its OLAP history tables, replaces queue plus visibility store. Load-tested to 10k tasks/s, at higher cost than Redis queues.
So: trial it on one retry-heavy pipeline and measure Postgres headroom first. Would you trust Postgres as your only queue?
https://github.com/hatchet-dev/hatchet
## Reply:
hatchet-dev team, Hatchet repo on GitHub, 2026
## Media:
none
## Why this angle:
The source's core idea is one Postgres-backed service replacing queue, cron, durable workflows and agent loops, carried by the post's line "queue, cron and durable runs in one Postgres service".
Chose the declared-primitives + OLAP-in-one-DB evidence over the CEL/auth/CLI detail because the verdict rests on ops simplicity vs unquantified Postgres scale cost, hence the "trial one pipeline" take with the 10k/s-vs-Redis caveat.
