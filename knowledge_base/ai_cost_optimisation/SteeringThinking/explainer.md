> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Steering thinking - Claude Platform Docs — In Plain Language

## What is this about?

Claude can "think" before it answers. It writes out reasoning steps first, then gives the final reply. This page of the Claude docs explains who decides when that happens and how you, as a developer, can nudge it.

The short version:

- Claude decides for itself, on every single request, whether to think and for how long.
- A simple question ("What is the capital of France?") may get no thinking at all.
- A hard one (a multistep math problem, a tricky bug) usually gets deep thinking.
- You can't force it, but you can steer it.

The page also covers a cost side. It says how thinking is billed and what limits you can set so it doesn't surprise you on the invoice.

## Why does it matter?

Thinking is useful, but it isn't free.

- **Money:** thinking text is billed like any other output. A model that thinks a lot on easy tasks wastes money.
- **Speed:** more thinking means a slower reply. For a chat window that can feel bad.
- **Quality:** too little thinking on a hard task gives worse answers.

So the goal is to match the amount of thinking to the task. The page also warns about a hidden trap. If you change one particular setting in the middle of a conversation, you silently lose a big discount (the prompt cache, explained below).

## How does it work?

### 1. Claude chooses, per request

Every request is judged on its own. One conversation can contain turns with thinking and turns without. Because of that, don't write code that assumes every Claude reply starts with a thinking block. Some won't.

In an agent loop (Claude calls tools, reads results, calls more tools), most of the thinking usually happens on the first request after the user speaks. Follow-up steps that only digest tool results often skip it. Thinking per request also tends to shrink as the conversation grows.

### 2. Steer in a fixed order

1. **Set the effort level first.** This is the main dial. It is a setting called `effort`, with five levels: `max`, `xhigh`, `high`, `medium`, `low`. `high` is the default on most models. `medium` is the default on Claude Opus 5.5. No level guarantees thinking on every request.
2. **Only then add prompt wording**, if the behaviour still isn't right.
   - In the system prompt, for the whole conversation. For example: "When in doubt, respond directly."
   - On a single message. For example, add "Please think hard before responding." or "Answer directly without deliberating."

Wording is touchy. If one phrasing doesn't work, try a more direct one. Treat any wording change like a normal prompt change. Test it on a realistic sample, with and without it. Compare how often thinking appears, how many tokens are used, how slow it is, and how good the answers are.

### 3. Keep the settings stable (the cache trap)

Claude can remember the start of a long prompt, so you aren't charged full price to resend it each time. This is called the prompt cache. The effort value is part of what is remembered. If you change it between requests, the memory is thrown away.

The docs show a demo with a roughly 3,500-token text:

| Request | What changed | Cache result |
|---|---|---|
| 1 | Nothing, first call | Wrote 3,546 tokens to cache |
| 2 | Same settings | Read 3,546 tokens from cache (cheap) |
| 3 | Effort changed medium to low | Wrote 3,546 tokens again, read 0 |

Two practical rules follow:

- Pick one effort and thinking setup per conversation and keep it.
- If a single turn needs more or less thinking, use the per-message phrases. They sit in the newest message, so the earlier cache stays intact.

Setting effort to the model's default is the same as leaving it out, so that does not break the cache.

### 4. Controlling cost

There is no "thinking budget" to set. Two controls exist instead:

- `max_tokens` is a **hard cap**. It limits thinking and the written answer together, and Claude never goes past it. In an agent loop, each request has its own cap, so it does not limit the whole turn.
- `effort` is **soft guidance**. It shapes how much goes to thinking but doesn't promise a number.

If a reply is cut off (`stop_reason: "max_tokens"`), pick one fix:

| Fix | Use when |
|---|---|
| Raise `max_tokens` | The cut-off requests really needed the reasoning |
| Lower effort | Claude was over-thinking |

A cap sized for an answer with no thinking is often too small once Claude starts to think.

### 5. What you are billed for

- Thinking tokens are billed as **output** tokens.
- Old thinking blocks that stay in the conversation are billed as **input** tokens. Some models keep all of them. Others keep only the last turn's.
- Hiding the thinking (`display: "omitted"`) does **not** make it cheaper. You pay the same either way. Making the summary costs nothing extra.
- To see what you paid for, read `usage.output_tokens_details.thinking_tokens`. It is always at most `output_tokens`, and `output_tokens` is still the number used for billing.

## Where can this be used?

- **Apps that mix easy and hard questions**, such as support bots and assistants. Lower the effort so trivial questions are fast and cheap, and let hard ones think.
- **Agents that run many steps.** An agent harness can add "think hard" on planning steps and "answer directly" on routine confirmations, with no setting changes.
- **Cost-sensitive batch work.** Watch `thinking_tokens` to see where money goes, then tune effort.
- **Long conversations with cached context.** Keep effort fixed to protect the cache discount.
- **Mixed histories.** Assistant turns no longer need to begin with a thinking block. You can resume a conversation that started without thinking or with different settings. When you do have thinking blocks, pass them back unchanged, especially during tool use.

## Conclusions & takeaways

- Claude decides when to think. You steer, you don't command.
- **Effort first, wording second.** Lower effort before you rewrite prompts.
- **Test wording changes** like any prompt change. Small differences in phrasing can matter.
- **Don't change effort mid-conversation.** It silently breaks the cache and raises cost.
- **Size `max_tokens` for thinking plus answer.** It is the only hard limit on spend, and it applies per request.
- **Hiding thinking saves nothing.** Check `thinking_tokens` to see the real cost.
- The page does not give exact prices. It points to the Pricing page for rates.
- The cache demo is one example run, and the numbers can vary slightly between runs.

## Jargon decoder

| Term | Plain meaning |
|---|---|
| Adaptive thinking | Claude decides on its own, per request, whether to think and how much. |
| Thinking block | The piece of a reply that holds Claude's reasoning, written before the answer. |
| Effort | A setting (`max` to `low`) that tells Claude how willing it should be to think. Soft guidance, not a promise. |
| `max_tokens` | A hard limit on how long one reply can be, thinking included. |
| Token | A small chunk of text (roughly a word fragment). Billing is counted in tokens. |
| Output tokens | Tokens Claude writes. They cost more, and thinking counts here. |
| Input tokens | Tokens you send in, including kept old thinking blocks. |
| Prompt cache | Claude's memory of the start of your prompt, so repeated parts are cheap to resend. |
| Cache breakpoint | The marked spot up to which the prompt is remembered. Changing effort invalidates it. |
| Tool-use loop | An agent cycle: Claude calls a tool, reads the result, then continues. |
| `stop_reason: "max_tokens"` | A flag meaning Claude was cut off because it hit the cap. |
| Display (`summarized` / `omitted`) | Whether you see a short summary of the thinking or nothing. Billing is the same. |
