> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# VRSEN/agency-swarm — X post

## Post

Interesting read on agent teams from VRSEN, author of agency-swarm for OpenAI apps: agents as an org chart, ceo > dev.
Org chart as code: 242 test files back the production claim; LiteLLM loses hosted tools.
Enforce structure, or let agents chat freely?
https://github.com/VRSEN/agency-swarm

## Long version

Interesting read on agent teams from VRSEN, author of agency-swarm for OpenAI apps: agents as an org chart, ceo > dev.
You define Agent roles, declare who may call whom, agents delegate via send_message, shared state stays outside of chat.
Org chart as code is worth a real trial.
Backed by 242 test files and 42 runnable examples, so the production claim is tested, not marketed. Trial it on OpenAI work first: LiteLLM models lose hosted tools and some handoffs, and handoffs skip input guardrails.
Enforce structure, or let agents chat freely?
https://github.com/VRSEN/agency-swarm

## Reply

Arsenii Shatokhin (VRSEN), agency-swarm repo, 2026.

## Media

agency_visualization.html — ReactFlow org-chart graph from examples/agency_visualization.py.

## Why this angle

Core idea: agent teams work best modeled as an org chart with enforced directional flows — carried by the post's line "agents as an org chart, ceo > dev".
I chose the org-chart-as-code take over serving and tooling detail because critical_thinking marks directional flows and MasterContext as the genuinely new part, with a trial verdict for OpenAI-centered teams.
I chose 242 test files as evidence because it grounds the production-ready claim, and the LiteLLM caveat because it changes how non-OpenAI readers should weigh the post.
