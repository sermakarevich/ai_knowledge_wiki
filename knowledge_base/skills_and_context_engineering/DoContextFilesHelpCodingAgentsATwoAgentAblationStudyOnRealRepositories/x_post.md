> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Do Context Files Help Coding Agents? A Two-Agent Ablation Study on Real Repositories — X post
## Post:
Interesting read on AGENTS.md from Prakhar Khatri, indie researcher: no fix gain.
Coding agents Claude + Codex, real PRs, off/on/on-demand: same 53-59% pass.
My take: short guides on demand, effort on tasks, tooling.
15-17 tasks, 3 repos - what's in yours?
https://arxiv.org/abs/2607.27250v1
## Long version:
Interesting read on AGENTS.md from Prakhar Khatri, indie researcher: no fix gain.
Coding agents Claude + Codex, real PRs, off/on/on-demand: same 53-59% pass.
My take: short guides on demand, effort on tasks, tooling.
15-17 tasks, 3 repos - what's in yours?
Mine stays short now.

Details: 15-17 real pull-request fixes from 3 Python repos, each run off, always on, on-demand, 3 repeats. Claude 53.3% off vs 55.6% on; Codex 58.8% vs 52.9-56.9%, both nulls (p=1.00/0.66), bounded under 10-15 points.
Near-misses failed on skill, not missing facts, and the real file never flipped one in a 36-cell re-run.
Process win: on-demand reads cut cache tokens and avoided full suites where the file warned 20+ min.
Small, Python-only, needs ~120 tasks for a 10-point claim.
https://arxiv.org/abs/2607.27250v1
## Reply:
Prakhar Khatri, arXiv Jul 2026
## Media:
Figure 2 — per-task pass rates for both agents
## Why this angle:
The source's core idea is that AGENTS.md injection strategy does not move correctness, carried by the post's line "same 53-59% pass."
Chose the correctness null plus skill-not-knowledge triage over token and wall-clock details because it overturns the default belief that a better guide means better fixes.
Used the paired pass rates as evidence since the near-zero gaps with bounds carry the take in one comparable number.
