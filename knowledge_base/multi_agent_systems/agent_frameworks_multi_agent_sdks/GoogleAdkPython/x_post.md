> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# google/adk-python — X post

## Post

Interesting read on agents from Google, the Gemini team, suggesting agents + graph in one Python kit.
Workflow routes with retry/pauses, state: app:/user:/temp:.
My take: determinism + state rules are table stakes.
Gemini-first, so borrow or go all in?
https://github.com/google/adk-python

## Long version

Interesting read on agents from Google, the Gemini team, suggesting agents + graph in one Python kit.
Workflow routes with retry/pauses, state: app:/user:/temp:.
My take: determinism + state rules are table stakes.
State prefixes spell out sharing rules; routing adds determinism.

Agent holds instructions/tools, Workflow, the graph scheduler, adds fan-out/join, loops and human pauses.
Runs via adk run/web/eval, deploys to Docker/Cloud Run.
Caveat: Gemini/Vertex-first with Google tools leading, so check model and session swap before committing.

Borrow the patterns first, or go all in?

## Reply

Google ADK Python team, 2026 (v2.11.0)

## Media

none

## Why this angle

Core idea: ADK is a code-first Python kit combining LLM agents with a deterministic graph Workflow plus explicit state scoping; carried by "suggesting agents + graph in one Python kit".
Take rests on "agent frameworks should ship graph determinism, state contracts, eval harness, and debug traces together" — chose determinism + state rules with the app:/user:/temp: prefixes as the one concrete evidence over eval/A2A breadth.
Left out release churn, api_server limits and MCP/OpenAPI catalog to fit; author can swap in the adk run-to-Cloud-Run path or the portability caveat instead.
