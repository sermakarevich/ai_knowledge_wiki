> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# deerwork-ai/deer-workflow — X post
## Post
Interesting read on deer-workflow from deerwork-ai, the DeerFlow team: control flow in code, agents per step.
Phases and failures in code; Codex/Claude/Pi do each node.
Generator skill to steal. No retries, 1-level nesting: trial it.
Which job first?
https://github.com/deerwork-ai/deer-workflow
## Long version
Interesting read on deer-workflow from deerwork-ai, the DeerFlow team: control flow in code, agents per step.
The generator skill is worth stealing; the runtime itself is trial-only.
Workflows are plain TypeScript; phases, fan-out, failures stay reviewable while Codex, Claude or Pi CLIs do each node.
Every run is logged as sequenced events, live TUI or JSONL, and a creator skill scaffolds new modules from plain words.
No retries, no concurrency cap, 1-level nesting, one process per agent call: trial it on bounded research or report jobs, not hot paths.
Which repeatable job would you hand it first?
https://github.com/deerwork-ai/deer-workflow
## Reply
deerwork-ai/deer-workflow, 2026, GitHub
## Media
none
## Why this angle
The source's core idea is code-owned orchestration with node-scoped agent loops, carried by the post's line "control flow in code, agents per step."
The take (generator skill worth stealing, trial verdict) was chosen over the TUI/JSONL observability and example pipelines because critical_thinking.md names the skill-as-contract the sharpest idea and rates the runtime trial-only given no retries, no concurrency cap, and 1-level nesting.
Evidence pairs the two limits in one line so the trial verdict reads as earned, not hedged.
