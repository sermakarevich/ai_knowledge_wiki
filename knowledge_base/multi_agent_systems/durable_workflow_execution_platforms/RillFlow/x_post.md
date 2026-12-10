> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# weibocom/rill-flow — X post
## Post:
Interesting read on Rill Flow from Weibo, China's X: YAML graphs run as HTTP calls.
Versioned flows, gray routing, callbacks resume async.
Value is boring ops, not two thin LLM plugins; 10M/day <100ms claim, no benchmark.
Borrow patterns, skip the stack?
https://github.com/weibocom/rill-flow
## Long version:
Interesting read on Rill Flow from Weibo, China's X: YAML graphs run as HTTP calls.
Versioned flows, gray routing, callbacks resume async.
Value is boring ops, not two thin LLM plugins. 10M/day at <100ms claimed, no benchmark shown.
Auth is off by default, all LLM keys are plain.
Parses YAML to a checked graph, schedules ready steps from Redis, dispatches to HTTP, sub-flows or plugins. Depth capped at 5, two happy-path tests.
Borrow the patterns without adopting the stack?
https://github.com/weibocom/rill-flow
## Reply:
weibocom/rill-flow, Weibo open source, 2026 (v0.1.21-SNAPSHOT)
## Media:
none
## Why this angle:
The source's core idea is a self-hosted YAML-DAG orchestrator that runs tasks as HTTP calls, carried by the post's line "YAML graphs run as HTTP calls".
Chose the ops-patterns take over the AI/perf story because critical_thinking.md finds versioning, gray routing and admission gating the real contribution and the tens-of-millions/AIGC claims unevidenced. Evidence is the <100ms/no-benchmark gap plus the two-plugin fact.
