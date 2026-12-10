> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Context windows - Claude Platform Docs — In Plain Language

## What is this about?

When you talk to Claude, it does not "remember" you the way a person does. Each time you send a message, the whole conversation so far is handed back to it, and it reads everything again before answering. The **context window** is the size of that pile of text. Think of it as a desk. Everything the model needs to look at has to fit on the desk, and so does the answer it writes.

This documentation page explains:

- what counts toward the desk space,
- how big the desk is for different Claude models,
- what happens when you run out of room,
- and what to do when a conversation gets very long.

It is written for developers who use the Claude API, but the ideas are simple enough for anyone.

## Why does it matter?

- **Bigger is not always better.** Newer Claude models have a desk of 1 million tokens (roughly 750,000 words). But the page warns about "context rot": the more text you pile up, the worse the model gets at finding and using the details. A clean desk beats a huge messy one.
- **Many things quietly take up space.** It is not only your question. The instructions you give the model, the descriptions of tools it can use, the results those tools return, images, documents and the model's own "thinking" all count.
- **Cost and errors.** If you go over the limit, your request fails or the answer is cut short. Knowing the rules lets you avoid surprises.
- **Long jobs need a plan.** Agents that work for hours (writing code, researching) will fill any window eventually. You need a way to keep going.

## How does it work?

### Turn by turn

1. You send a message. The model reads the full history plus your new message (the "input").
2. It writes a reply (the "output"). That reply is added to the history.
3. Next turn, the history is longer. Nothing is thrown away unless you choose to.

Every reply tells you how many tokens were used, and a separate counting tool lets you check the size *before* you send.

### How big is the desk?

| Models | Window |
|---|---|
| Newer ones (Fable 5.x, Mythos 5.x, Opus 4.6 and later, Sonnet 4.6 and later) | 1M tokens, up to 128k tokens of answer |
| Others, such as Sonnet 4.5 | 200k tokens |

The 1M size is the default. You need no special setting and pay the standard price. A single request can also hold up to 600 images or PDF pages (100 for the 200k models).

### Thinking takes room too

Some Claude models "think" before answering. Those thinking tokens:

- count toward the window and the answer limit,
- are billed like output,
- are kept or dropped depending on the model. Newer models keep earlier thinking. Older Opus and Sonnet models, and all Haiku models, drop it automatically.

One strict rule: when you send back the result of a tool, you must return the model's thinking block **exactly as it was**, signature included. If you change it, the API refuses the request. The signature is how the system checks the thinking is genuine.

### Does the model know how much room is left?

Some models (Sonnet 5, Sonnet 4.6, Sonnet 4.5, Haiku 4.5) are told their budget automatically. The API slips in small notes such as "35000 of 200000 used". Newer models (Opus 4.7+, Sonnet 5.5, Fable, Mythos) do not get these notes. They can use "task budgets" instead, which are still in beta.

### What if you go over?

- **Input alone is too big:** the request is rejected with a 400 error, "prompt is too long".
- **Input plus the room reserved for the answer is too big** (Claude 4.5 and newer): the request is accepted, and the model simply stops when the window is full. The stop reason says `model_context_window_exceeded`.

### Keeping long conversations healthy

- **Compaction:** the server summarizes older parts of the chat so you can carry on. This is the main recommended method for long agent jobs. It is in beta for Claude 4.6 and later.
- **Context editing:** you remove old tool results or old thinking blocks.
- **Token counting:** check the size before sending.
- **A caching caveat:** prompt caching makes repeated text cheaper, but cached text still sits on the desk. It changes the price, not the space.

## Where can this be used?

- **Chat assistants and support bots** that keep a long conversation going. Chat apps like claude.ai can also drop the oldest messages first.
- **Coding and research agents** that read many files and run many tools. Their tool results pile up fast, so clearing old results helps.
- **Document analysis**, where you feed in large files, many PDF pages or images.
- **Cost and capacity planning:** estimate tokens, pick a 1M or 200k model, and set how much room to reserve for answers.
- **Debugging:** if you get a "prompt is too long" error or a reply that stops early, this page tells you why.

## Conclusions & takeaways

1. The context window is the model's working memory. Your input and its output both live there.
2. A large window does not guarantee good answers. Accuracy and recall fall as the pile grows, so keep only what is useful.
3. Count the hidden items: tool definitions, tool results, thinking blocks and cached text.
4. Never edit thinking blocks you send back, or the API will return an error.
5. Different models behave differently (token notes, thinking handling, overflow rules), so check the model's row before you rely on a behavior.
6. For anything long-running, plan to manage the window actively. Use compaction, context editing, and token counting before you send.

## Jargon decoder

| Term | Plain meaning |
|---|---|
| Context window | The total amount of text the model can look at in one go, including its own answer. Like a desk. |
| Token | A small chunk of text, a bit less than one word on average. Models count in tokens. |
| Context rot | The model getting worse at using details as the pile of text grows. |
| Compaction | Automatically summarizing old parts of the conversation to free up room. |
| Context editing | Manually removing old tool results or thinking so they stop taking space. |
| Thinking block | The model's reasoning notes before the answer. They count as output tokens. |
| Signature | A hidden stamp on a thinking block that proves it was not changed. |
| Tool result | What a tool (search, calculator, file reader) sends back to the model. |
| Prompt caching | A way to pay less for text you send again and again. It still uses window space. |
| `max_tokens` | The limit you set on how long the answer can be. |
| Task budget | A beta feature that gives newer models a limit to work within, in place of injected token notes. |
