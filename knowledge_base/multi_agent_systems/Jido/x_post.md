> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# agentjido/jido — X post
## Post
Interesting read on Elixir agents from agentjido, Jido makers, suggesting pure decisions + runtime effects.
cmd/2 returns agent + directives, AgentServer runtime runs them.
My take: supervised software, not LLM scripts; no LLM in core.
Copy it in Python?
https://github.com/agentjido/jido
## Long version
Interesting read on Elixir agents from agentjido, Jido makers, suggesting pure decisions + runtime effects.
cmd/2 returns agent + directives, AgentServer runtime runs them.
My take: supervised software, not LLM scripts; no LLM in core.
Effects run in runtime, state stays inside.
Signals, event envelopes, route to Actions; Emit, Spawn, Schedule, Cron and Stop run in a drain loop.
Completion reads status completed/failed, not process death; Pods reconcile durable groups.
Elixir-only on OTP 27+, AI lives in jido_ai, so borrow the contract in Python first.
Copy the split before adopting the runtime?
https://github.com/agentjido/jido
## Reply
agentjido/jido on GitHub, v2.3.3 (2026)
## Media
none
## Why this angle
Core idea is pure cmd/2 decisions plus runtime-owned directives, carried by "suggesting pure decisions + runtime effects".
Chose the supervised-software take over pods/sensors detail because critical thinking marks the Action/StateOp/Directive split as genuinely new and portable to Python.
Evidence "no LLM in core" plus Elixir-only OTP 27+ caveat sets the weight: borrow the contract first, trial the runtime second.
