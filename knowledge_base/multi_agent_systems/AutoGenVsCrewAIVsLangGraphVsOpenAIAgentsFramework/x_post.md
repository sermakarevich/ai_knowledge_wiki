> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# AutoGen vs. CrewAI vs. LangGraph vs. OpenAI AI Agents Framework | Galileo — X post

## Post

Interesting read on agents from Galileo, which tests AI, suggesting pick by recovery, not features.
LangGraph, a checkpointed graph, replays failed steps; others retry.
Prototype light, ship what replays. Vendor piece, no numbers.
What runs your prod?
https://galileo.ai/blog/autogen-vs-crewai-vs-langgraph-vs-openai-agents-framework

## Long version

Interesting read on agents from Galileo, which tests AI, suggesting pick by recovery, not features.
LangGraph, a checkpointed graph, replays failed steps; others retry.
Prototype light, ship what replays. Vendor piece, no numbers.
What runs your prod?

The other options differ.

AutoGen, a chat loop where writer, critic and executor debate, refines code well but can spiral without turn caps. CrewAI, a manager delegating to specialists, restarts one task not the whole crew, good for content pipelines. OpenAI Agents SDK, a thin tool-calling layer, prototypes in hours but brings lock-in and no rollback.
My rule: decide memory, recovery and logging before code, and budget step-level checks from day one.
Which tradeoff bit you in prod?
https://galileo.ai/blog/autogen-vs-crewai-vs-langgraph-vs-openai-agents-framework

## Reply

Galileo, 2025.

## Media

none

## Why this angle

The source's core idea is that framework choice is a guardrails decision about how agents remember, recover, and show their work, carried by the post's line "suggesting pick by recovery, not features". I centered the LangGraph checkpoint-and-replay mechanism over the other three because critical_thinking.md rates it the strongest evidence and the verdict's "prototype light, productionize in the most replayable state machine" gives the clearest author take. The vendor-pitch caveat with no benchmarks was kept because it changes how much weight a reader should give the ranking.
