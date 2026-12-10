> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# flyteorg/flyte — X post
## Post
Interesting read on Flyte 2 from the Flyte team (LF AI), suggesting one Python model for pipelines, serving, agents.
Each step is a TaskAction, a pausable K8s record, so agents stay auditable like pipelines.
OSS backend still coming soon - worth a trial?
https://github.com/flyteorg/flyte
## Long version
Interesting read on Flyte 2 from the Flyte team (LF AI), suggesting one Python model for pipelines, serving, agents.
Each step is a TaskAction, a pausable K8s record, so agents stay auditable like pipelines.
Runs persist as root action a0 in Postgres, inputs hashed and offloaded. Cache fills are guarded by heartbeat reservations. Serving rides the same IDL.
Caveat: OSS backend still coming soon, prod today on Union.ai, and the chart defaults to a single replica.
One reconciler for pipelines, serving and agents - worth a bounded trial. What would you run first?
https://github.com/flyteorg/flyte
## Reply
Flyte team, flyteorg/flyte repo, 2026
## Media
none
## Why this angle
Core idea: Flyte 2 offers one Python model plus one K8s reconciler for pipelines, serving and agents, carried by the post's "one Python model for pipelines, serving, agents".
Chose the durability take over cache and serving details because the analysis marks per-action CRs with HITL signal plus reservation-guarded caching as genuinely distinctive, resting on "durability (persisted actions, replayable inputs, signalable pauses) matters more than another agent framework".
Evidence is the pausable TaskAction record and the coming-soon plus single-replica caveats, keeping the verdict at trial strength instead of a production claim.
