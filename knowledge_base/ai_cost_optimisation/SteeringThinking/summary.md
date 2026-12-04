# Steering thinking - Claude Platform Docs

**Article:** [Steering thinking - Claude Platform Docs](https://platform.claude.com/docs/en/build-with-claude/thinking-steering-and-cost) — Claude Platform Docs (Anthropic), 2026

## Human Readable TL;DR

Claude decides for itself, on every request, whether to think before answering and how long to think. You can nudge that decision with a setting called effort, and if that is not enough, with a sentence in the prompt. You should not change the effort setting in the middle of a conversation, because doing so throws away the saved (cached) copy of the earlier conversation and you pay full price to process it again. Thinking is charged at the same rate as normal output, even if you hide it from the screen, so you control cost with a maximum output limit and the effort setting.

## TL;DR

Claude's thinking is adaptive: per request, the model decides whether to think and how deeply, so one conversation can mix turns with and without thinking blocks. The primary steering lever is `output_config.effort` (max, xhigh, high, medium, low; high is the default on most models, medium on Claude Opus 5.5), and prompt guidance (system prompt or per-message phrases) comes second. Effort and thinking configuration should stay fixed within a conversation, since changing effort invalidates prompt-cache breakpoints; the demo shows a 3546-token cache read turning into a 3546-token cache write after switching medium to low. Cost is bounded by `max_tokens` (hard cap, thinking plus answer) and `effort` (soft guidance). Thinking is billed as output tokens, identically for summarized and omitted display, and `usage.output_tokens_details.thinking_tokens` reports the raw reasoning part.

---

## Problem & Motivation

Developers who use Claude with thinking enabled face two practical questions: how to get the model to reason more on hard requests and less on easy ones, and how to keep that reasoning from producing unpredictable bills or broken caching. Because Claude now decides per request whether to think, a workload that mixes trivial and complex questions, or a long agentic loop where the right amount of reasoning changes step to step, needs a way to shift that decision without hand-managing a token budget for thinking. The page addresses both the steering side and the cost side, and warns about one non-obvious interaction: steering by changing parameters mid-conversation silently costs you the prompt cache.

## Main Original Ideas

1. **Adaptive, per-request thinking.** Thinking is optional for the model. It weighs input complexity and may produce no thinking block on a simple factual question while reasoning deeply on multistep math or debugging. Application code must therefore not assume every assistant turn starts with a thinking block. In tool-use loops the first request after new user input usually carries most of the reasoning, follow-up requests that only process tool results can skip thinking even at xhigh and max, and thinking per request tends to fall as a conversation grows. Thinking also interleaves with tool calls automatically, with no beta header.

2. **Effort first, prompts second.** Effort is soft guidance on how willing Claude is to think and how deeply. It has five levels, and none guarantees a thinking block. The documented order is to set effort to match your quality and latency balance, and only then add prompt guidance. If you want less thinking, lower effort before reaching for prompts.

3. **Two prompt-level steering layers.** A system-prompt instruction shifts the thinking threshold for every request in the conversation, for example telling Claude that thinking adds latency and should be reserved for multistep reasoning, or that a task needs careful thought. Per-message phrases such as "Please think hard before responding." or "Answer directly without deliberating." act on a single turn, for instance an agent harness encouraging thought on planning steps and suppressing it on routine confirmations, without touching any request parameter. The docs note that effectiveness is sensitive to exact wording.

4. **Relaxed turn validation.** Assistant turns no longer need to begin with a thinking block (legacy manual-budget models still require it on the final assistant turn). Histories without thinking, with a different thinking configuration, or from mixed sources are valid as-is. When thinking blocks do exist, they should be passed back unmodified, especially during tool use, where they carry the reasoning behind tool calls.

5. **Effort is part of the cache key.** The resolved effort value is rendered into the prompt, so changing it between requests invalidates cache breakpoints, as changing the legacy `budget_tokens` does. Setting effort explicitly to the model default is equivalent to omitting it and keeps the cache. The recommended pattern is one thinking configuration and effort per conversation, with per-message prompting for turns needing more or less thought, because text appended to the newest user message leaves earlier breakpoints intact.

6. **No thinking budget; two cost controls.** `max_tokens` is a hard cap on thinking plus response text combined, and `effort` is soft guidance on how much of that output goes to thinking. In a tool-use loop each request has its own `max_tokens`, so it does not bound the whole turn.

## Key Findings

The cache demo uses `claude-opus-5-5` with adaptive thinking, a roughly 10,000-character block marked ephemeral, and three requests. The first creates the cache (3546 creation tokens, 0 read). The second, with the same configuration, reads it (0 created, 3546 read). The third, with effort set to low (the model default being medium), creates 3546 tokens again and reads 0, which shows the invalidation directly. The numbers may vary slightly between runs.

On billing, thinking is charged as output tokens, and thinking blocks from earlier turns that stay in context are charged as input tokens (all turns on keep-all models, only the last turn elsewhere), on top of ordinary output tokens. Billing is the same whether `display` is "summarized" or "omitted"; only what you see changes, and summary generation is not charged. A `max_tokens` sized for a no-thinking answer is often too small once Claude starts thinking on hard requests. If `stop_reason: "max_tokens"` appears, which is more likely at high effort and above, raise `max_tokens` when the truncated requests needed their reasoning, or lower effort when they were over-thought. `usage.output_tokens_details.thinking_tokens` gives the raw reasoning tokens (never more than `output_tokens`); when streaming it appears only on the final `message_delta` event. `output_tokens` stays the authoritative billing total.

## Suggestions & Future Directions

The page recommends treating prompt steering like any other prompt change: run a representative sample with and without the guidance and compare thinking-block frequency, output tokens, latency, and answer quality on the cases that matter. If one phrasing does not work, try a more direct variant. Choose one effort level and thinking configuration per conversation, use per-message phrases for exceptions, and give `max_tokens` generous room for both reasoning and answer. Effort availability varies by model, so the effort page's availability table is the authority. The page points onward to the Thinking, Thinking in tool and multi-turn workflows, Effort, and Pricing pages for turning thinking on, preserving blocks across tool calls, and full rates including cache writes and hits. The source does not give guidance on choosing effort per workload beyond the level descriptions.

## Authors & Institutions

Anthropic, published as part of the Claude Platform documentation (Build with Claude section). No individual authors are named in the source material.
