> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# inngest/inngest — X post
## Post:
Interesting read on background jobs from Inngest, who build step functions, saying retries be config not code.
step.run saves output, retries resume.
I see it as reliability layer for agents. Catch: 512KB events, 3MB max.
Worth Redis+Postgres for that?
https://github.com/inngest/inngest
## Long version:
Interesting read on background jobs from Inngest, who build step functions, saying retries be config not code.
step.run saves output, retries resume, plus sleep and waitForEvent pauses for approvals.
I see it as reliability layer for agents, pausable runs not fragile chains.
Local dev at localhost:8288 is strong, but self-host means Redis+Postgres and manual retention.
Catch: 512KB events (3MB max), 4MB step output, 2h timeout, so pass blobs by reference.
Trial it scoped for ingestion and eval jobs?
https://github.com/inngest/inngest
## Reply:
Inngest team, inngest/inngest repo, 2026.
## Media:
none
## Why this angle:
Core idea: durable step functions move retries, queues and scheduling into the platform, carried by the line "saying retries be config not code".
Chose the reliability-layer-for-agents take from the verdict (trial as reliability substrate, durability reframed as pausable runs) over CLI and API breadth. Chose the 512KB default / 3MB max event cap as the one number that forces payload discipline for agents.
