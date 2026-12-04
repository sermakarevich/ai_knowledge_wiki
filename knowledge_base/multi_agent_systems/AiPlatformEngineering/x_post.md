> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# caipe-io/ai-platform-engineering — X post
## Post
Interesting read on platform agents from caipe-io, an open-source team: enforce at the proxy, not the prompt.
Gateway checks each tool call in OpenFGA, a permissions store, denies 403 on fail.
Copy the seam, not the 16-MCP-server stack. Pilot one bot?
https://github.com/caipe-io/ai-platform-engineering
## Long version
Interesting read on platform agents from caipe-io, an open-source team: enforce at the proxy, not the prompt.
Tool calls run UI to agents to gateway, checked in OpenFGA, a permissions store, denied 403 on fail.
This says governance is a data-plane problem. Copy the seam - gateway checks, RBAC matrix tested in CI, audit sink - not the full 16-server MCP fleet, MCP the tool plugs, plus RAG knowledge search and bots.
Caveat: deploys are example-grade and the runner is single-replica, so treat it as a pattern library plus a fenced pilot.
Would you pilot one read-only incident bot before trusting write actions?
## Reply
CAIPE repo, caipe-io, 2026
## Media
none
## Why this angle
Core idea: CAIPE governs platform agents at the gateway proxy with per-call permissions checks and audit. Carried by "enforce at the proxy, not the prompt".
Chose the fail-closed 403 OpenFGA check over the 14-component tour because it carries the verdict; chose the 16-MCP-server weight plus single-replica caveat as the evidence for copying the seam, not the stack.
