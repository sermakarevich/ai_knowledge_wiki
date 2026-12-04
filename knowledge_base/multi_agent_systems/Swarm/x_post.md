> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# openai/swarm — X post

## Post
Interesting read on agents from OpenAI's Swarm, an educational kit: multi-agent is tool calls, handoff returns another agent, active prompt only.
Steal the idiom, skip the dependency: demos use fixed strings like "Refund initiated".
Still worth forking?
https://github.com/openai/swarm

## Long version
Interesting read on agents from OpenAI's Swarm, an educational kit: multi-agent is tool calls, handoff returns another agent, active prompt only.
One loop: only the active prompt is used, and you keep the history yourself.
My take: steal the handoff idiom, so skip the dependency.
The repo itself marks Swarm experimental and points production to the Agents SDK. The demos prove wiring, not competence: airline tools return fixed strings like "Refund initiated", and evals only check the tool name.
Would you still fork Swarm today, or start on the Agents SDK?
https://github.com/openai/swarm

## Reply
OpenAI's Swarm repo (experimental, superseded by the Agents SDK)

## Media
none

## Why this angle
The source's core idea is that multi-agent routing needs no extra machinery beyond single-agent tool use, carried by the post's line "handoff returns another agent". The take (steal the idiom, don't depend on it) was chosen over demo details because critical_thinking.md earns "testable and readable" but contradicts any production claim, and the fixed-string demo evidence carries that verdict in one concrete fact.
