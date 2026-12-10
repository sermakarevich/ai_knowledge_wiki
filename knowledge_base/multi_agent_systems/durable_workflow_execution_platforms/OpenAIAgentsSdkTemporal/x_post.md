> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Production-ready agents with the OpenAI Agents SDK + Temporal | Temporal — X post

## Post

Interesting read on crash-proof agents from Temporal, the workflow folks: same OpenAI SDK code, run in a Workflow.
Each Runner.run is an Activity, so crashes resume, not restart. No recovery numbers yet.
Neat seam, but you still operate Temporal. Worth it?
https://temporal.io/blog/announcing-openai-agents-sdk-integration

## Long version

Interesting read on crash-proof agents from Temporal, the workflow folks: same OpenAI SDK code, run in a Workflow.
Each Runner.run becomes an implicit Activity, so rate limits wait, failures retry, and crashes resume instead of restarting.
Proven on a deep-research pipeline demo.
Python SDK reached GA in March 2026, and handoffs work unchanged.
Neat seam, but you still operate Temporal: workers, versioning, determinism rules. Sound layer, oversold as free.
Would you adopt Temporal just to harden agents, or only if it is already in your stack?
https://temporal.io/blog/announcing-openai-agents-sdk-integration

## Reply

Cornelia Davis on the Temporal blog, 2025, joint work with OpenAI.

## Media

Temporal UI screenshot of implicit Activity invocations from the deep-research demo, as named in the digest.

## Why this angle

The source's core idea is that a subclassed Runner turns each Agents SDK call into an implicit Temporal Activity, carried by the post's line "Each Runner.run is an Activity, so crashes resume, not restart."
That seam is the genuinely new part per the critical thinking, so the take praises the seam but prices the omitted ops cost ("you still operate Temporal"), instead of rehashing the haiku hello-world or the four SDK primitives.
"No recovery numbers yet" carries the verdict's main caveat (mechanism shown, nothing quantified), which is why the evidence is the deep-research demo plus the Python GA date rather than a scoreboard.
