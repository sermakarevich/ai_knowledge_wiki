> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# triggerdotdev/trigger.dev — X post
## Post
Interesting read on jobs from Trigger.dev, a TypeScript jobs platform, suggesting durable tasks as code.
task({id, run}), waits skip compute, approvals built in.
Durable is real, effortless is not - needs Postgres, Redis, ClickHouse.
Self-host or cloud?
https://github.com/triggerdotdev/trigger.dev
## Long version
Interesting read on jobs from Trigger.dev, a TypeScript jobs platform, suggesting durable tasks as code.
task({id, run}), waits skip compute, approvals built in.
Durable is real, effortless is not - needs Postgres, Redis, ClickHouse.
Waits over 5s pause without burning compute, batch caps at 1,000 items of 3MB each, no timeouts bounded by maxDuration.
Worth a trial for agent jobs - self-host or cloud?
https://github.com/triggerdotdev/trigger.dev
## Reply
Trigger.dev team, 2026 - triggerdotdev/trigger.dev v4.3.0
## Media
none
## Why this angle
Core idea: Trigger.dev makes long TypeScript background jobs durable tasks with retries and checkpoints as plain code, carried by the line "suggesting durable tasks as code".
Chose the durability-vs-effort take from the verdict (power is real, operational price is real, trial) with the self-host stack as evidence, over batch caps and router-patch details, because self-host vs cloud is the decision most readers face.
