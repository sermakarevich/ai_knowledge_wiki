> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Context Engineering for AI Agents: Lessons from Building Manus — In Plain Language

## What is this about?

Manus is a company that builds an AI "agent": a program that takes a goal, then works step by step. It looks at things, clicks, runs commands and reads results until the job is done.

The team had to choose between two paths:

- Train their own AI model. This is slow. Early on, it could take weeks to test each change.
- Build on top of existing powerful models and carefully control what the model *sees* each step.

They picked the second path. The "what the model sees" part is called **context engineering**. Context is everything fed to the model on each step: instructions, tool descriptions, past actions, results, notes.

After rebuilding their agent four times, they shared what worked. They call their trial-and-error method "Stochastic Graduate Descent". It is a joke on a real training method, and it means roughly "try things, see what works".

Their image of the choice: if AI progress is a rising tide, they want to be "the boat, not the pillar stuck to the seabed."

## Why does it matter?

An agent does not answer once. A typical Manus task takes about **50 tool calls**. On every step, the whole growing history is sent to the model again. That has three consequences:

- **Cost.** The model reads about 100 tokens for every 1 it writes. Re-reading the same history is the main bill.
- **Speed.** Reading a long input takes time before the first word of the answer appears.
- **Quality.** Long, messy contexts make models lose track of the goal or copy bad habits.

So the way you shape the context decides how fast the agent runs, how well it recovers from mistakes, and how far it can scale. Better models do not remove this need. The agent still needs memory, an environment and feedback.

## How does it work?

The article gives six practical ideas.

### 1. Protect the cache (the money saver)
Models can remember work they already did on an identical beginning of a prompt. This is the "KV-cache". With Claude Sonnet, cached input costs 0.30 USD per million tokens. Uncached costs 3 USD. That is **10 times cheaper**. Manus calls the cache hit rate the single most important number for a production agent.

To keep the cache working:
- **Keep the start of the prompt identical.** One changed character breaks the cache from that point on. A classic mistake is a timestamp with seconds at the top.
- **Only add to the context, never edit old parts.** Even the order of keys in a JSON file must stay the same each time.
- **Mark cache breakpoints** where the provider does not do it automatically.

### 2. Hide tools, don't delete them
If the agent has hundreds of tools, it gets confused. The obvious fix is to load only the tools needed. But tool descriptions sit at the front of the context, so changing them breaks the cache. Old steps may also mention tools that no longer exist, which confuses the model.

Manus keeps all tools listed and instead *blocks* some choices while the model is writing its answer. A small rule-based "state machine" decides what is allowed. Tool names share prefixes like `browser_` and `shell_`, so a whole group can be allowed or blocked easily.

### 3. Use files as memory
Even a large context window (128K+ tokens) is often not enough. Web pages and PDFs are huge, models get worse on very long inputs, and long inputs cost money even when cached.

Cutting text is risky, because you cannot know which detail will matter ten steps later. So Manus lets the agent write to and read from files. Anything dropped must be recoverable: keep the URL of a page, or the path of a document.

### 4. Keep rewriting the to-do list
For long tasks the agent keeps a `todo.md` file and ticks off items. Rewriting it puts the goals at the *end* of the context, right where the model pays most attention. This stops the agent from forgetting the plan in the middle of 50 steps.

### 5. Keep the mistakes in
When something fails, it is tempting to wipe the error and retry. Manus says that is a mistake: "Erasing failure removes evidence." If the model sees the failed action and the error message, it shifts away from repeating it. Manus also notes that recovering from errors is a key sign of a real agent, yet most benchmarks only test ideal conditions.

### 6. Avoid a rut
Models copy patterns they see. If the context shows 20 similar steps (for example reviewing 20 resumes), the agent falls into a rhythm and may drift or make things up. The fix is small, controlled variety: different templates, alternate wording, slight changes in order or format. "The more uniform your context, the more brittle your agent becomes."

## Where can this be used?

These ideas apply to any agent that works over many steps:

- **Coding assistants.** Long sessions where the history is re-sent every turn, so cache-friendly prompts cut cost.
- **Research and browsing agents.** Pages are saved to files, with links kept for later.
- **Repetitive batch work.** Screening resumes, processing tickets or checking documents, where variety in the context helps.
- **Agents with many tools** (for example through MCP). Mask choices instead of changing the tool list.
- **Cost reviews.** Any team asking "why is our agent bill so high?" can check cache hit rate first.

The writers stress these are patterns "that worked for us", not universal truth.

## Conclusions & takeaways

- Context engineering lets a team improve a product in hours, not weeks, and not depend on any single model.
- The cache hit rate is the number to watch. A stable, append-only prompt is the cheapest speed-up.
- Don't change the tool list mid-task. Block options instead.
- Treat the file system as unlimited memory, but only compress in ways you can undo.
- Recite goals by rewriting a to-do file, so the plan stays fresh.
- Leave errors visible so the model can learn from them.
- Add a little variety so the agent does not copy itself into a bad habit.
- The method is experimental, and the closing line says it well: "The agentic future will be built one context at a time."

## Jargon decoder

| Term | Plain meaning |
|---|---|
| Context | Everything the model reads on a step: instructions, tools, history, results. |
| Context engineering | Deciding carefully what goes into that context and in what form. |
| Agent | An AI program that works toward a goal over many steps using tools. |
| KV-cache | Saved work from reading an unchanged start of a prompt, so it is not redone. Cheaper and faster. |
| Cache hit rate | How often the saved work can be reused. Higher means lower cost. |
| Token | A small piece of text (part of a word). Models are priced per token. |
| Prefill / decode | Prefill is the model reading the input. Decode is it writing the output. |
| Logit masking | Blocking certain choices while the model picks its next word, so it cannot choose them. |
| State machine | A simple rule set: "in this situation, these actions are allowed." |
| Recitation | Repeating the goals (via the to-do file) near the end of the context to keep focus. |
| Few-shot | Showing the model examples to copy. In agents it can lock in a repetitive pattern. |
| Lost-in-the-middle | Models tend to overlook facts buried in the middle of a very long context. |
