> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# receptron/graphai — X post
## Post
Interesting read on GraphAI from Receptron, a TypeScript workflow team, suggesting agent apps as YAML graphs not await chains.
Nodes link via :node.prop, cycle-checked, run 8 at once with per-API caps.
Copy patterns, don't adopt yet.
Graph or code for you?
https://github.com/receptron/graphai
## Long version
Interesting read on GraphAI from Receptron, a TypeScript workflow team, suggesting agent apps as YAML graphs not await chains.
Nodes link via :node.prop refs, checked against unknown refs and cycles, run through TaskManager, its scheduler, 8 at once with per-API caps and priority.
LLM calls go through one shape per provider plus filter middleware, small wrappers for cache, validation, streaming.
I take this as patterns to copy, not a runtime to adopt yet: no scale, cost or failure numbers, only Mulmocast, its podcast/video demo, as proof.
Trial it for low-risk visible flows; keep secrets in config, never inputs.
Would you run agents as graphs, or keep plain code?
https://github.com/receptron/graphai
## Reply
Receptron GraphAI repo, v2.0.18 analysed Oct 2026.
## Media
none
## Why this angle
The source's core idea is agent workflows as declarative YAML graphs of pure node functions plus middleware, carried by "suggesting agent apps as YAML graphs not await chains".
Chose validator plus TaskManager per-API caps as evidence because they are the strongly evidenced, distinctive details; chose "copy patterns, don't adopt yet" from the trial verdict because Mulmocast has no scale numbers and loop, streaming and secret handling stay open.
