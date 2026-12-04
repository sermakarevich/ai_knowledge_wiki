> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# julep-ai/julep — X post

## Post

Interesting read on agents from Julep, agent infra, suggesting frozen flows that crash and resume.
@flow freezes to hashed IR file, tools pinned, Temporal replays it.
Docker moment for agents: golden hashes pin every change. Still RC.
Pilot one flow?
https://github.com/julep-ai/julep

## Long version

Interesting read on agents from Julep, agent infra, suggesting frozen flows that crash and resume.
@flow freezes to hashed IR file, tools pinned, Temporal replays it.
Docker moment for agents: golden hashes pin every change. Still RC.
Pilot one flow?

More: deploy freezes the tool surface, dry_run runs keyless with fake reasoners, so 34 examples run with no key. Signed bundles ship to one generic worker, no per-flow docker. Drift fails terminally, secrets resolve only at injection.
Catch: v3 is RC, prod needs Temporal/K8s weight, and DBOS, the Postgres path, rejects races and agent loops. So trial it on one batch approval-gated flow and steal the golden/replay/redaction pattern either way. What flow would you trust to a frozen build first?
https://github.com/julep-ai/julep

## Reply

Julep team, julep-ai/julep on GitHub, 2026 (v3.0.0rc4).

## Media

none

## Why this angle

Core idea: agents as compiled, versioned, content-addressed flows with deterministic replay; carried by "Docker moment for agents: golden hashes pin every change."
Chose the freeze/replay spine over the MCP-vault, KEDA/Terraform ops and WASM/DBOS gaps because the verdict's novelty is the frozen IR plus golden/replay gates, and the evidence that carries it is the golden-hash pin plus keyless dry-runs.
Kept the RC-and-heavy caveat in one line since pre-final wire format and platform weight change how to weigh the claim, and closed with the trial verdict (pilot one flow).
