> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# kyegomez/swarms — X post
## Post
Interesting read on Swarms from Kye Gomez, open agent-framework author, suggesting SwarmRouter picks the team from one string.
Chain steps or fan out to 32, serve as tools over MCP.
Good for prototypes: 866 examples, no benchmarks.
Chain or fan-out first?
https://github.com/kyegomez/swarms
## Long version
Interesting read on Swarms from Kye Gomez, open agent-framework author, suggesting SwarmRouter picks the team from one string.
Good for prototypes: 866 examples, no benchmarks.
Agent, an LLM plus tools plus memory, chains steps or fans out to 32.
SequentialWorkflow chains outputs, ConcurrentWorkflow fans out, AgentRearrange uses arrows for sequence and commas for parallel.
Takes tools over MCP, the open tool protocol, and serves back via MCPDeployer.
No cost or latency behind enterprise-ready, and auto loops can run long, so trial one chain plus one fan-out and measure.
Chain or fan-out first?
https://github.com/kyegomez/swarms
## Reply
Kye Gomez / kyegomez/swarms repo, 2026
## Media
none
## Why this angle
Core idea: one Agent primitive plus a string-dispatched router selects among ~15 prebuilt team patterns, carried by "suggesting SwarmRouter picks the team from one string."
Chose the trial-for-prototypes take with 866-examples-vs-no-benchmarks evidence because critical_thinking.md's verdict is trial and its main caution is ungrounded "most reliable" claims; the alternative was an MCP-both-ways angle via MCPDeployer.
