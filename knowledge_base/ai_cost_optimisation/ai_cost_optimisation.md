# AI Cost Optimisation

Token economics of LLM agents and APIs: where session cost comes from (startup context, accumulated context, turns, output, price per token), prompt caching, model and plan choice, and measured levers that cut the bill without losing quality.

## Papers

- [[distill-nature-tokenmaxxing/summary]] — Nature Machine Intelligence comment against tokenmaxxing: deploy AI sensibly instead of burning compute (distilled from navigation text only).
- [[distill-sandrog-tokens/summary]] — Cheap-vs-expensive paths to the same answer: ask the data system directly instead of an agent pipeline that passes tokens along the way.
- [[distill-waste-money/summary]] — How much of an agent's tool-calling run could be skipped without changing the result? Run recordings with marked steps quantify the wasted spend.
- [[QuadraticConversationCost/summary]] — Chat APIs re-send the whole history every turn, so session cost grows quadratically (10 turns ≈ 55x one turn); caching and trimming help but do not remove it.
- [[ContextEngineeringManus/summary]] — Manus cut agent cost by keeping prompts cache-stable (cached tokens ~10x cheaper), masking tools instead of changing them, and storing bulk content in files.
- [[ClaudeCodeCosts/summary]] — Claude Code costs about $13 per developer per day because every message re-sends the whole conversation; clear between tasks, pick cheaper models, trim instruction files.
- [[ClaudePlatformPricing/summary]] — Claude API is billed per million tokens (Fable $10/$50, Sonnet $2/$10); cache reads, batch (-50%), and US-only inference modify the price.
- [[ClaudeCodeMonitoring/summary]] — Claude Code exports usage, cost and tool activity through OpenTelemetry, so organizations can split spend by team, model and agent; cost figures are estimates.
- [[PromptCaching/summary]] — Claude can reuse a repeated prompt start at about a tenth of the input price; put stable content first and watch the cache counters.
- [[ClaudeCodePromptCaching/summary]] — Claude Code re-sends the whole conversation each turn; changing the model or tools early breaks the cache for one turn, and the cache expires after 5 minutes or 1 hour.
- [[SteeringThinking/summary]] — Claude decides how long to think; control cost with effort and a max output limit, and do not change effort mid-conversation, since that breaks the cache.

## Articles

- [[../../media/2026-10-06-ai-cost-optimisation/article]] — "Why does my AI agent session cost so much, and which five levers actually cut the bill?": one worked 40-turn example, the quadratic cost formula, and five levers (startup, accumulation, turns, output, price) with measurement, trade-offs and a checklist.
