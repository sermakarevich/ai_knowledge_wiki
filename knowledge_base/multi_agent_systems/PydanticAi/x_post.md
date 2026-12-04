> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# pydantic/pydantic-ai — X post
## Post
Interesting read on Pydantic AI from Pydantic, validation makers: typed agents, model is one string.
Same Agent web to queue, checks outputs.
Typing+evals win, not parity; same Evaluator in Dataset and @evaluate. Docs only.
One pilot: one loop everywhere?
https://github.com/pydantic/pydantic-ai
## Long version
Interesting read on Pydantic AI from Pydantic, validation makers: typed agents, model is one string.
Same Agent runs behind web, terminal, voice call, durable queue or plain run(), with Pydantic checks on its tools and outputs.
Typing plus evals is the win, not full model parity. The same Evaluator scores offline Dataset runs and online @evaluate traffic, and the Coder harness splits into memory, guardrails, sub-agents instead of one black box.
String swap still leaks: thinking effort, caching, voice differ per model. Vendor docs plus recorded cassettes, no independent scale numbers.
So trial it scoped: one extraction or repo agent with Dataset gates, then decide. One pilot: one loop everywhere?
https://github.com/pydantic/pydantic-ai
## Reply
Pydantic team, 2026 — GitHub repo and docs.
## Media
none
## Why this angle
Core idea: Pydantic AI is a typed Python agent loop where the model is a string swap and the same agent runs on any interface; the post carries it in "typed agents, model is one string".
Chose typing+evals over provider breadth because the critical thinking marks coherence and offline/online Evaluator reuse as genuinely new, while string-swap parity leaks across profiles and settings.
Evidence "same Evaluator in Dataset and @evaluate" beats a scoreboard: it names the reuse mechanism, and "Docs only" keeps the vendor-docs caveat in view.
