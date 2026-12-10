> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# crewAIInc/crewAI — X post
## Post
Interesting read on agent teams from CrewAI, Python agent framework, suggesting crews inside flows.
Roles do tasks, flows order steps with @start/@listen plus checkpoints.
I buy flow-controls-path. No latency or cost numbers.
Free agents or inside a flow?
https://github.com/crewAIInc/crewAI
## Long version
Interesting read on agent teams from CrewAI, Python agent framework, suggesting crews inside flows.

Roles with tools do tasks, flows order steps with @start/@listen and local checkpoints.

I buy flow-controls-path with crew-as-step as the prod shape. Crews run sequential or hierarchical only, consensus still a TODO, and crews stay JSON-first in agents/*.jsonc plus crew.jsonc with replay from ./.checkpoints.db.

But prod-ready is claimed with no latency, cost or replay numbers, so trial one flow wrapping one crew with telemetry off first.

Free agents or agents inside a flow?
https://github.com/crewAIInc/crewAI
## Reply
CrewAI team, crewAIInc/crewAI repo (2026)
## Media
none
## Why this angle
Core idea: autonomous role-based Crews should run as steps inside deterministic event-driven Flows, carried by the post's line "suggesting crews inside flows".
Chose the flow-controls-path take over CLI, AMP and docs detail because critical_thinking marks Crews-governed-by-Flows as the one genuinely new idea with a trial verdict.
Chose no-latency-or-cost-numbers plus sequential-only with consensus-TODO as evidence because it grounds the prod-ready caution and points to a bounded pilot.
