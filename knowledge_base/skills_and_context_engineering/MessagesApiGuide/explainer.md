> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Using the Messages API - Claude Platform Docs — In Plain Language

## What is this about?

This is a how-to page from Anthropic's documentation. It explains the most basic way to talk to Claude from your own code: the **Messages API**.

Think of the Messages API as a text chat with a very smart assistant, but done through a program instead of a chat window. Your program sends a list of messages. Claude sends one reply back.

The page shows five simple patterns:

- A **basic request**: you say "Hello, Claude" and get "Hello!" back.
- A **multi-turn conversation**: a back-and-forth with several messages.
- **System messages in the middle** of a conversation, to give new instructions later.
- **Prefilling**: starting Claude's answer for it, so it continues from there.
- **Images**: sending a picture and asking what is in it.

The page also names a second option, **Claude Managed Agents**. We cover the difference below.

## Why does it matter?

If you want to build anything on top of Claude (a support bot, a document reader, an automated worker), you start here. Every other feature builds on this one.

Three reasons the guide is useful:

- **It shows the simplest working shape.** One request needs just a model name, a limit on reply length, and a list of messages. You can have something running in minutes.
- **It explains a key rule.** The API has no memory (it is "stateless"). If you forget this, your bot will seem to forget what you said a minute ago.
- **It shows ways to steer Claude cheaply and precisely.** The mid-conversation system message and prefilling help you control answers without rewriting everything.

It also helps you choose between two routes. Use the Messages API when you want full control. Use Managed Agents when you want a ready-made setup.

## How does it work?

### Two ways to build

| | Messages API | Claude Managed Agents |
|---|---|---|
| What it is | Direct access to the model | A ready-made agent that runs on Anthropic's infrastructure |
| Best for | Building your own agent loop, fine control | Long tasks and work that runs in the background |

An "agent loop" just means: ask the model, do what it says, ask again, repeat. With the Messages API, you write that loop yourself.

### The basic request

You send three things: which model to use, the maximum length of the reply (`max_tokens`), and the list of messages. In the guide's example, the user message is "Hello, Claude".

The reply contains:

- an `id` for the message,
- the `content` (the text, here "Hello!"),
- a `stop_reason` that says why Claude stopped (here `end_turn`, meaning it finished naturally),
- `usage`, which counts the tokens used (12 in, 6 out in the example).

If Claude declines a request, the stop reason is `refusal`. A `stop_details` field then names the policy category. This works on every model.

### Conversations have no memory

The guide puts it plainly: "The Messages API is stateless, which means that you always send the full conversational history to the API."

So for a follow-up question, you send everything again: your first message, Claude's reply, and your new question. In the guide's example the input grows from 12 to 30 tokens for this reason.

A useful side effect: earlier "assistant" turns do not have to come from Claude. You can write them yourself.

### System messages in the middle

Normally, you give standing instructions in the top-level `system` field. Newer models also let you add a `"role": "system"` message after a user turn. Use it for instructions that only matter later in the conversation.

Rules to remember:

- It cannot be the first message. Use the top-level `system` field for that.
- It has the same authority as the top-level one.
- It is added at the end, so it does not break the **cache** (the saved copy of the earlier part of the conversation that makes repeat requests cheaper and faster).

The guide lists eight models that support this, including Opus 5.5 and Sonnet 5.5.

### Prefilling

You put the start of Claude's answer in the last message. Claude carries on from there.

In the example, the question is a multiple-choice quiz. The prefill is "The answer is (" and the limit is one token. Claude replies with just "C". The stop reason is `max_tokens` because the limit was hit on purpose.

### Images

You can give Claude an image in three ways:

- **base64**: the image data is included in the request,
- **url**: you give a web address,
- **file**: you point to a file uploaded earlier through the Files API.

Supported types are JPEG, PNG, GIF and WebP. In the example, Claude describes a sunset illustration. That request used 1,030 input tokens, which shows that images are not free.

## Where can this be used?

- **Chatbots and assistants.** Resend the history each turn to keep a conversation going.
- **Custom agents.** Build your own loop that calls tools and decides what to do next.
- **Quick classification.** Use prefilling with a one-token limit to get a single letter or label back. This is fast and cheap.
- **Changing rules mid-chat.** A later system message can say "from now on, answer only in French" without touching the cached start.
- **Reading images.** Describe photos, read screenshots, or check diagrams.
- **Long background jobs.** The guide points to Managed Agents for these instead.

Next steps the page suggests: handling stop reasons, tool use, computer use, browser use, structured outputs (guaranteed valid JSON), and task budgets (a soft token limit across a loop).

## Conclusions & takeaways

- The Messages API is the **direct, do-it-yourself route**. Managed Agents is the ready-made route.
- It is **stateless**: you own the conversation history and must send all of it every time.
- **Mid-conversation system messages** add instructions later and keep the cache valid.
- **Prefilling** lets you start Claude's answer to force a format or a short reply.
- **Images** can be sent as base64, URL or uploaded file.
- Always check `stop_reason` and `usage`. They tell you why Claude stopped and what it cost.

A note on reading the source: the "Cookie settings" heading in the page text is just a site banner, not part of the guide.

## Jargon decoder

| Term | Plain meaning |
|---|---|
| Messages API | The way your code sends a list of messages to Claude and gets a reply. |
| Stateless | The server remembers nothing between requests, so you send the whole history each time. |
| Agent loop | A cycle of asking the model, acting on its answer, and asking again. |
| Managed Agents | A ready-made agent setup that Anthropic runs for you. |
| System message | Instructions to Claude about how to behave, as opposed to what the user says. |
| Prefill | Starting Claude's reply yourself so it continues from your text. |
| `max_tokens` | The maximum length of the reply. A token is roughly a word piece. |
| `stop_reason` | The reason Claude stopped: finished (`end_turn`), hit the limit (`max_tokens`), or declined (`refusal`). |
| Cache | A saved copy of the early part of a conversation, so repeat requests are cheaper and faster. |
| base64 | A way of writing a file, such as an image, as plain text so it fits inside a request. |
