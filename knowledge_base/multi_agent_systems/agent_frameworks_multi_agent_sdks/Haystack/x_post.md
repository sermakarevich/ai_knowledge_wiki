> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# deepset-ai/haystack — X post

## Post

Interesting read on Haystack from deepset, an LLM team, suggesting typed RAG pipelines.
Parts wire socket to socket, agents share State with merge rules.
Discipline, not new retrieval, wins — evals compare 2 vs 4 retrieved docs.
Trade speed for that audit?
https://github.com/deepset-ai/haystack

## Long version

Interesting read on Haystack from deepset, an LLM team, suggesting typed RAG pipelines.
Parts wire socket to socket, agents share State with merge rules and hooks for guardrails.
Discipline, not new retrieval, wins — evals compare 2 vs 4 retrieved docs with faithfulness checks.

Vendors swap without rewrite, sub-pipelines reuse as one node.
Caveat: YAML loads run code and injection filtering is app-side, so guard trust bounds before untrusted input.
Worth it where audit and vendor choice matter — would you trade speed for that structure?
https://github.com/deepset-ai/haystack

## Reply

deepset-ai Haystack repo, 2026 (v3.4.0-rc0)

## Media

none

## Why this angle

Core idea: Haystack is a typed pipeline plus agent-State composition layer for production RAG, carried by "Discipline, not new retrieval, wins — evals compare 2 vs 4 retrieved docs."
Take rests on critical_thinking.md: "Net: Haystack's contribution is a disciplined composition layer plus agent-state machinery, not new retrieval, ranking, or generation science."
Chose socket wiring plus State merge plus the 2-vs-4 eval over the converter and provider catalog because they prove the auditability take; left the YAML-runs-code caveat and vendor-churn detail for the long version.
