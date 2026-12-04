> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Are AI Companies Deliberately Teaching Us to Spend More Tokens? - DEV CommunityNavigation menuSearchSearchCloseMore...Copy link — In Plain Language

## What is this about?

This article starts with one simple, surprising number.

Asking an AI assistant a routine business question — like "is this customer safe to give credit to?" or "where is this order?" — can cost about **27,000 tokens** in a typical AI-agent setup.

Asking the same question directly, as a short and precise request to the computer system that already holds the answer, costs about **700 tokens**. Sometimes even less.

That is the whole story in one line: the same answer, with the same correctness, for about 2.6% of the price.

So where do the other ~26,300 tokens go? The article says they go to paperwork, not thinking. They are spent on coordination noise: instructions, tool descriptions, old messages sent again and again, extra rounds of tool calls, and extra "thinking" text on every step.

In short: we pay a lot for shuffling papers, not for answers.

## Why does it matter?

It matters for three simple reasons: money, quality, and incentives.

**1. Money: you pay for noise the same as for answers.**

To the bill, useful text and filler text look the same. The invoice cannot tell "smart thinking" from "straining to hear." So ~26,300 extra tokens are billed just like real work.

For one question that is small. For thousands of credit checks, order checks, or compliance flags every day, it becomes a large and avoidable cost.

**2. Quality: more text does not mean smarter work.**

A big pile of context is like a packed bar. The AI is not thinking harder about your question. It is straining to hear your question through the noise.

Effort goes to filtering — "what is relevant here?" — instead of understanding — "what is the right answer?"

**3. Incentives: waste can become a business model.**

If the seller earns money per token, then extra tokens mean extra income for the seller. The article's sharp point is this:

> To the invoice, signal and noise are indistinguishable. That is not a technical limitation. That is a business model.

In plain words: when waste pays, there is less reason to remove it.

## How does it work?

Imagine you ask: "Can we give this customer credit?" Here is what happens in a typical AI-agent setup:

**Step 1. The system instructions are attached.** Every request carries a large system prompt: who the assistant is, what rules to follow, how to behave, how to call tools. You pay for this text every time, even if it never changes.

**Step 2. The descriptions of all tools are attached.** The AI gets the manuals for every tool it *could* use: credit checks, order lookup, compliance flags, and more. Even if your question needs only one tool, you pay for the manuals of all the others.

**Step 3. The whole conversation history is re-sent.** The AI service is stateless, which means it remembers nothing between turns by itself. So your program re-sends the full history each time. Old questions, old answers, old tool results — all billed again.

**Step 4. The AI works in rounds.** It thinks, calls a tool, reads the result, thinks again, maybe calls another tool. Each round adds new text and new thinking tokens. A simple routing choice — "which tool should answer this?" — can cost a full round of reasoning.

**Step 5. The direct path skips all of that.** A precise structured query goes straight to the system that owns the data and asks only for what is needed. No manuals. No repeated history. No extra rounds. About 700 tokens, same answer, same correctness.

That gap — ~27,000 versus ~700 — is the article's main proof that most of the cost is coordination, not intelligence.

## Where can this be used?

You can use this idea anywhere you pay for routine AI answers:

- **Routine business checks:** credit checks, order status, compliance flags, account lookups. Send a short direct query to the data owner first, before waking up a full AI agent.
- **Tool routing:** when the question is "which tool knows this?", use a simple fixed directory or rule instead of asking the AI to reason about it. A directory is cheaper and more predictable.
- **Prompt slimming:** attach only the one tool manual you need, not the whole toolbox. Remove history the current step does not actually use.
- **Cost reviews:** when a task always costs ~27,000 tokens, ask: "could a ~700-token direct query give the same answer?" If yes, you found ~26,300 tokens of pure overhead.
- **Design rule:** use AI agents for unclear, messy, new problems. Use direct queries for clear, repeated, known problems.

## Conclusions & takeaways

- A routine answer can cost ~27,000 tokens as an agent task or ~700 tokens as a direct query — same answer, same correctness.
- The ~26,300-token gap is mostly coordination noise, not deeper thinking.
- Noise comes from five places: system prompt, tool manuals, re-sent history, tool-call rounds, and per-turn thinking tokens.
- A full context window is like a packed bar: the model strains to hear instead of thinking harder.
- The bill treats signal and noise the same, so waste is profitable unless the buyer actively removes it.
- Simple fix: ask the system that owns the data directly, and save agents for problems that truly need judgment.

## Jargon decoder

| Term | What it means in plain words |
|---|---|
| Token | A small chunk of text the AI reads or writes. The bill counts these chunks. |
| Agentic setup | An AI assistant that can think in steps and call tools to find answers. |
| System prompt | The standing instructions sent with every request, like an employee handbook. |
| Tool schema | The manual that describes one tool: what it does and what inputs it needs. |
| Stateless API | A service that remembers nothing by itself, so you must re-send history each time. |
| Conversation history | All previous messages and tool results, re-sent on every new step. |
| Tool-call round | One cycle of thinking, calling a tool, and reading its result. |
| Thinking tokens | The AI's private draft text before it answers or acts. You still pay for it. |
| Context window | All the text the AI sees at once. Bigger is not always better. |
| Structured query | A short, exact request sent straight to the database or system that holds the answer. |
