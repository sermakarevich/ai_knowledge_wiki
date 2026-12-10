> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# LLMOps in Production: Another 419 Case Studies of What Actually Works - ZenML Blog — X post

## Post:
Interesting read on AI in production from ZenML, a production-AI tracker, suggesting setup beats bigger models.
Search over docs, small checked agents.
Take: fix context and evals first. Skai cut latency 136s to 44s, self-reported.
What would you trial?
https://zenml.io/blog/llmops-in-production-another-419-case-studies-of-what-actually-works

## Long version:
Interesting read on AI in production from ZenML, a production-AI tracker, suggesting setup beats bigger models.
They distilled 7.3M tokens into 1,182 production cases, 419 new here.
Pattern: search over company docs plus small agents with human checks, tiered models and caching.
Take: fix context and evals before autonomy. Skai cut latency 136s to 44s; Rocket tripled loan conversion with 85% fewer transfers.
Caveat: vendor-reported wins, almost no failures, and under 2% use autonomous agents per Jellyfish.
So trial one retrieval loop and one agent loop with evals. What would you fix first?
https://zenml.io/blog/llmops-in-production-another-419-case-studies-of-what-actually-works

## Reply:
ZenML Blog, Alex Strick van Linschoten, 2025

## Media:
none

## Why this angle:
The source's core idea is that production wins come from grounded retrieval plus supervised agents with evals and tiering, not bigger models — carried by the post's line "suggesting setup beats bigger models".
Chose context-engineering and eval-first take from critical_thinking over listing wins, with Skai 136s-to-44s as the operational number that survives scrutiny.
Kept survivorship-bias caveat since 419 wins with no failures changes how to weigh the 3x and 90% claims.
