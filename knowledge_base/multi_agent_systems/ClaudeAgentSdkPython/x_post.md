> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# anthropics/claude-agent-sdk-python — X post
## Post
Interesting read on Claude Agent SDK from Anthropic, the Claude lab, suggesting run Claude Code, its coder, in Python.
query() for jobs, ClaudeSDKClient for sessions, tools, S3 stores.
Leaf worker not framework - trial if you use it. Needs CLI - worth it?
https://github.com/anthropics/claude-agent-sdk-python
## Long version
Interesting read on Claude Agent SDK from Anthropic, the Claude lab, suggesting run Claude Code, its coder, in Python.
query() for jobs, ClaudeSDKClient for sessions, @tool for in-process tools.
I see it as leaf worker not framework - trial where you already use Claude Code now.
Sessions persist to S3/Redis/Postgres stores checked by a conformance suite, so resume is config not a project.
Hooks gate each Bash call, but every turn still crosses the CLI subprocess.
Still needs its CLI and API key, e2e fails without one. Worth that lock-in for durable Python sessions?
https://github.com/anthropics/claude-agent-sdk-python
## Reply
Anthropic, anthropics/claude-agent-sdk-python on GitHub, 2026 (v0.2.165)
## Media
none
## Why this angle
The source's core idea is a thin Python wrapper that runs the Claude Code CLI from Python via query() and ClaudeSDKClient, carried by the post's line "suggesting run Claude Code, its coder, in Python."
Chose the leaf-worker-not-framework verdict with stores plus CLI lock-in over CI hardening and option details because durability vs coupling is what decides a trial; kept hooks and the e2e-needs-key caveat as the weighing fact.
