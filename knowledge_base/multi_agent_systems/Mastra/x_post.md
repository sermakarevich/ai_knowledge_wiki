> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# mastra-ai/mastra — X post
## Post
Interesting read on Mastra from mastra-ai, a TypeScript agent framework: agents + workflows, one server.
Loops plus .then/.branch/.parallel with pause/resume.
My take: discipline over novelty: 32 stores share one contract suite.
One-service trial?
https://github.com/mastra-ai/mastra
## Long version
Interesting read on Mastra from mastra-ai, a TypeScript agent framework: agents + workflows, one server.
Agent loops use tools until done, workflows chain .then/.branch/.parallel with pause/resume.
My take: the win is discipline over novelty - 32 stores share one contract suite.
Studio, a local dev UI at :4111, 8 server adapters, routing to 40+ providers through one interface, registry-isolated E2E and one observability bus.
Caveat: core is Apache-2.0 but ee/ needs a signed key, and Temporal runs lack resume and streaming.
If you already ship TypeScript + Postgres, would you run a one-service trial?
## Reply
mastra-ai/mastra, GitHub, 2026
## Media
none
## Why this angle
Mastra's core idea is agents plus explicit workflows behind one TypeScript server, carried by the post's line "agents + workflows, one server".
Chose the discipline take because critical_thinking.md calls contract-tested storage, registry-isolated E2E and the observability bus the best-substantiated claim, over provider counts and voice/browser breadth that the digest leaves unmeasured.
Evidence is the 32 backends under one contract suite; EE-license and Temporal gaps moved to the long version since the short post had no room.
