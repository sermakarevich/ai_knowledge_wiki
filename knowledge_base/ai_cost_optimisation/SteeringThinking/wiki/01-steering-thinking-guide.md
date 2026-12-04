> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]

# Steering Thinking: How Claude Decides When to Think

**In one sentence:** Claude decides per request whether and how much to think; you steer that with the effort parameter first and prompt guidance second, and you keep effort and thinking configuration fixed within a conversation because changing effort invalidates the prompt cache.

## Key points

- Claude's thinking is adaptive: the model evaluates each request and decides whether to think and how much, so a simple factual question may get no thinking block at all while a multistep math or debugging task triggers deep reasoning.
- The decision is per request, so one conversation can mix turns with and without thinking; do not build logic that assumes every assistant turn starts with a thinking block.
- Effort (`output_config.effort`, not inside the `thinking` object) is the primary lever, with five levels: max, xhigh, high (default on most models), medium (default on Claude Opus 5.5), low. No level guarantees a thinking block on every request.
- In a tool-use loop the first request after new user input typically carries most of the reasoning; follow-up requests that only process tool results can skip thinking, even at xhigh and max. Thinking per request also tends to decrease as the conversation grows.
- Steer in order: set the effort level first, then add system-prompt or per-message guidance only if triggering still doesn't match. Per-message phrases ("Please think hard before responding." / "Answer directly without deliberating.") don't touch request parameters.
- Prompt-based steering is a prompt change: measure with and without it on representative traffic (thinking-block frequency, output tokens, latency, quality). Wording sensitivity is real.
- Turn validation is relaxed: assistant turns need not begin with a thinking block, so mixed-source or non-thinking history can be passed as-is. When you do have thinking blocks, pass them back unmodified, especially during tool use.
- Changing effort between requests invalidates prompt-cache breakpoints. In the demo, switching medium to low turned a full cache read (3546 tokens) into a 3546-token cache creation with 0 read. Setting effort explicitly to the model default equals omitting it and keeps the cache.

---

## How Claude decides when to think

- Thinking is optional for the model. Claude weighs input complexity and decides if deeper reasoning would improve the answer.
- "The decision happens per request. The same conversation can contain turns with and without thinking, and a turn where Claude chose not to think contains no thinking block. Don't build application logic that assumes every assistant turn starts with one."
- Primary control: the effort parameter, "soft guidance for how willing Claude should be to think and how deeply."
- "If you want Claude to think less often, lower the effort level before reaching for prompt-based steering."
- Thinking interleaves with tool use automatically (Claude can think between tool calls, reflecting on each result). No beta header or extra configuration is needed.
- Fit: workloads mixing trivial and complex requests, and long-horizon agentic workflows where the right amount of reasoning varies step to step.

## Steering how often Claude thinks

Whether Claude thinks on a turn is promptable, globally (system prompt) or per message (user turn). Use the levers in this order:

1. Set the effort level matching your workload's default balance of quality and latency.
2. Add prompt guidance only if triggering still doesn't match at that level.

### Effort levels

| Effort level | Thinking behavior |
|---|---|
| max | Thinks the most readily and at greatest depth, no constraint on thinking length. |
| xhigh | Thinks more readily and at greater depth than high; suited to extended exploration. |
| high (default on most models) | Thinks on most requests that benefit from it; deep reasoning on complex tasks. |
| medium (default on Claude Opus 5.5) | Moderate thinking; may skip thinking for simple queries. |
| low | Minimizes thinking; skips it for simple tasks where speed matters most. |

- At every level Claude decides per request. In a tool-use loop, the first request after new user input typically carries most reasoning; follow-ups that only process tool results can skip thinking, including at xhigh and max. Thinking per request tends to decrease as a conversation grows longer.
- Level availability varies by model; the effort availability table on the effort page is the authority.
- Request shape:

```json
{
  "model": "claude-opus-5-5",
  "max_tokens": 4096,
  "output_config": { "effort": "medium" },
  "messages": [{ "role": "user", "content": "..." }]
}
```

### System prompt guidance

Shifts the thinking threshold for every request in the conversation. To think less:

> Extended thinking adds latency and should only be used when it will meaningfully improve answer quality, typically for problems that require multistep reasoning. When in doubt, respond directly.

To encourage thinking:

> This task involves multistep reasoning. Think carefully before responding.

"Steering effectiveness can be sensitive to exact wording. If one phrasing doesn't produce the behavior you want, try a more direct variant."

### Per-message steering

- Append "Please think hard before responding." to encourage thinking on that turn; "Answer directly without deliberating." to suppress it.
- Useful when only some requests warrant extended reasoning. Example: an agent harness appends the encouraging phrase on planning steps and the suppressing phrase on routine confirmations, with no system-prompt or parameter changes between turns.

### Verify steering on your workload

Treat it like any prompt change: run a representative sample with and without the guidance and compare how often thinking triggers (presence of thinking blocks), output token usage, latency, and answer quality on the cases that matter.

## Mechanics

Three mechanics follow from Claude managing its own thinking: turn validation, prompt caching, and how you bound cost.

### Turn validation

- Assistant turns don't need to start with a thinking block. (Models using a legacy manual thinking budget require the final assistant turn of a thinking-enabled request to begin with one.)
- So you can: pass assistant turns without thinking as valid history; resume a conversation that began without thinking or used a different thinking configuration; use history from mixed sources without reinserting thinking blocks.
- The relaxation is about validation, not what to send: when you have thinking blocks, pass them back unmodified, particularly during tool use, where they carry the reasoning behind tool calls.

### Prompt caching

- Consecutive requests with the same thinking configuration and effort level preserve prompt caching.
- "The resolved effort value is rendered into the prompt, so changing it between requests invalidates cache breakpoints, just as changing the legacy budget_tokens parameter does on models that use it." Setting effort explicitly to the model's default is equivalent to omitting it and does not break the cache.
- Practical consequence: pick one thinking configuration and effort per conversation and keep them. For turns needing more or less thinking, use per-message prompting: guidance appended to the newest user message leaves earlier cache breakpoints intact; a configuration or effort change does not.

### Effort changes invalidate the prompt cache (demo)

Python script on `claude-opus-5-5`, `thinking={"type": "adaptive"}`, `max_tokens=16000`, a ~10,000-character text block marked `cache_control: ephemeral`, three requests (analyze tone, characters, setting). The third adds `output_config={"effort": "low"}`.

| Request | Configuration | cache_creation_input_tokens | cache_read_input_tokens | input_tokens | output_tokens |
|---|---|---|---|---|---|
| 1 | establish cache | 3546 | 0 | 15 | 1033 |
| 2 | same configuration (hit expected) | 0 | 3546 | 1062 | 1630 |
| 3 | effort low (miss expected) | 3546 | 0 | 2706 | 1468 |

"Changing effort from medium, the default on Claude Opus 5.5, to low invalidates it: the third request shows cache_creation_input_tokens=3546 and cache_read_input_tokens=0 where the second showed a full cache read." (Numbers may vary slightly between runs.)

**Covers:** Whole chunk 1/2, from the intro under "Cookie settings" through "How Claude decides when to think", "Steering how often Claude thinks" (effort levels, system prompt, per-message, verification), and "Mechanics" (turn validation, prompt caching, cache invalidation demo). The cookie banner text itself is boilerplate and omitted.
