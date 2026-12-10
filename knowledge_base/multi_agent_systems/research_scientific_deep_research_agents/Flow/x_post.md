> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# lmnr-ai/flow — X post

## Post
Interesting read on Flow from Laminar (LLM tracing): any site becomes an API you prompt.
Numbered screenshot in, one click out, up to 100 steps.
Copy the JSON-repair ladder, not the runtime: 6 JSON fixes, 3 lookups, no site-task score.
Trust it logged in?
https://github.com/lmnr-ai/flow

## Long version
Interesting read on Flow from Laminar (LLM tracing): any site becomes an API you prompt.
Each step sends a screenshot with numbered clickable elements plus a list to a vision model (Gemini 2.5 Pro, Claude 3.7 Sonnet and others), which returns one JSON action. Playwright runs it, repeat to 100 steps, typed JSON out via a Pydantic schema.
Copy the JSON-repair ladder and the one-decorator tool setup, not the runtime: evals are 6 hand-made JSON fixes and 3 country lookups scored by exact match, with no site-task benchmark behind the state-of-the-art tag. Every step costs one vision-model call, and the CLI reuses your logged-in browser session.
Good for prototype extraction with review, not production ingestion. Would you let it browse logged in?
https://github.com/lmnr-ai/flow

## Reply
lmnr-ai (Laminar team), Flow/Index open-source browser agent repo, 2026.

## Media
none

## Why this angle
The source's core idea is an open-source vision-grounded browser agent that turns any website into a prompted API, carried by the post's opening line "any site becomes an API you prompt".
The take copies the hardened patterns (validate_json repair ladder, @controller.action decorator) while quarantining the logged-in runtime, because the critical thinking finds no site-task benchmark behind the state-of-the-art tag, only 6 JSON-repair and 3 country cases, plus per-step vision cost and session-reuse risk.
A cost-per-step or grounding-detail angle was dropped since the eval gap is what changes how a reader should weigh the claim.
