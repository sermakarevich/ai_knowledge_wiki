> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# PrefectHQ/ControlFlow — X post
## Post
Interesting read on agents from PrefectHQ, the Prefect workflow team, suggesting typed tasks beat loops.
Tasks set typed results, Flow holds history.
I'd copy stop rules AnyComplete | MaxLLMCalls(15), not the package: archived into Marvin.
Copy dead repos?
https://github.com/PrefectHQ/ControlFlow
## Long version
Interesting read on agents from PrefectHQ, the Prefect workflow team, suggesting typed tasks beat loops.
Tasks set typed results, Flow holds history.
I'd copy stop rules AnyComplete | MaxLLMCalls(15), not the package: archived into Marvin.

Tasks are contracts with typed outputs.
Flow is a thread with shared history and private scopes.
Pydantic checks, automatic type checks, keep output usable in code.
Only the Slackbot demo, a support-bot pipeline, looks like production; most of 28 examples are poems and debates.
Copy dead repos?
https://github.com/PrefectHQ/ControlFlow
## Reply
PrefectHQ ControlFlow GitHub repo (archived, engine merged into Marvin)
## Media
none
## Why this angle
Core idea: typed tasks with stop rules tame agents better than raw prompts, carried by "suggesting typed tasks beat loops".
Take copies design not package because verdict says task/flow/end-condition pattern is worth stealing but repo is dead-end with no fixes.
Evidence uses AnyComplete | MaxLLMCalls(15) plus Slackbot vs 28 poem/debate examples over provider and memory details, since budgets carry the take.
