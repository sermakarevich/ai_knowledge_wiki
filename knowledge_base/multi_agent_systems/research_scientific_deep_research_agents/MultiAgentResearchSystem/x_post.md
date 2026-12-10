> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# How we built our multi-agent research system \ Anthropic — X post

## Post

Interesting read on research agents from Anthropic, the Claude makers, suggesting plan, fan out, condense, cite.
Tokens buy results: ~15x chat cost for +90.2% vs single agent (own eval, not reproduced). Only breadth work pays.
When is 15x worth it?
https://www.anthropic.com/engineering/multi-agent-research-system

## Long version

Interesting read on research agents from Anthropic, the Claude makers, suggesting plan, fan out, condense, cite.
Tokens buy results: ~15x chat cost for +90.2% vs single agent (own eval, not reproduced). Only breadth work pays. I read it as ops manual, not proof. For breadth only.

80% of the gain on BrowseComp, a hard web-search test, came from token use alone, and a newer Sonnet model beat doubling tokens on the older model. One prompt fix moved success 30% to 80% in their tests.
When is 15x worth it for you?
https://www.anthropic.com/engineering/multi-agent-research-system

## Reply

Anthropic engineering, 2025: How we built our multi-agent research system

## Media

none

## Why this angle

Core idea: orchestrator-worker research where a lead plans, parallel subagents search and condense, then synthesize and cite; carried by "suggesting plan, fan out, condense, cite" and "Tokens buy results".
Chose token-cost take with 15x cost vs +90.2% gain plus 80% variance from tokens over prompt/production detail, because critical_thinking.md verdict says performance is bought so route by query value, and the self-reported eval caveat changes how to weigh the win.
