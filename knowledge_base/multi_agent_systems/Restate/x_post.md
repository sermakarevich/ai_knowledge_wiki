> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# restatedev/restate — X post
## Post
Interesting read on resilient apps from Restate team, makers of a Rust runtime, suggesting crash resumes not restarts.
It journals steps + state, skips done work on retry.
I see ops as inspect-pause-resume.
Price: 1092 files to run.
Worth it for long runs?
https://github.com/restatedev/restate
## Long version
Interesting read on resilient apps from Restate team, makers of a Rust runtime, suggesting crash resumes not restarts.
It journals steps + state, skips done work on retry.
I see ops as inspect-pause-resume.
Full run: steps plus keyed state live in RocksDB storage behind its Bifrost durable log, await suspends and resume fires on promise or timer. One runtime, one protocol, one admin surface across 5 SDKs: TypeScript, Java/Kotlin, Python, Go, Rust.
Price is real: 1092-file core to run, v1.6-1.8 cut old SDKs with RT0020 and dropped protocol v3, benches cover only Counter/add so no SLOs yet. Trial over commit for long failure-prone flows.
Where would you trust it first?
https://github.com/restatedev/restate
## Reply
Restate team, restatedev/restate v1.8.0, 2026
## Media
none
## Why this angle
Core idea is Restate journals steps plus keyed state so crashes resume instead of restart, carried by the post line "suggesting crash resumes not restarts".
Chose the inspect-pause-resume take from critical_thinking.md What this changes over protocol V1-V7 detail because it is the user-visible change for agent and workflow builders.
Evidence pairs 1092-file core with v1.6-1.8 SDK cuts and Counter/add-only benches to carry the trial verdict with weight, churn, and thin benchmarks in one line.
