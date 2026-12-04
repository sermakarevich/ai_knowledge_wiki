> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Using the Messages API - Claude Platform Docs — In Plain Language

## What is this about?

This is Anthropic's guide to the most basic way of talking to Claude from your own code. It is called the **Messages API**.

Think of it like sending a letter to a very smart pen pal. You write down the whole conversation so far, put it in an envelope, and send it. Claude reads it and writes back the next reply.

The guide covers four everyday patterns:

- **A basic request**: you name the model, set a length limit, and send one message.
- **Multi-turn conversations**: how to keep a back-and-forth chat going.
- **Prefilling**: starting Claude's answer for it, so it continues in the direction you want.
- **Vision**: sending pictures along with text.

It also says there are two ways to build with Claude. The Messages API is the "do it yourself" way. Claude Managed Agents is the "ready-made" way.

## Why does it matter?

Nearly everything built on Claude sits on top of this. Chatbots, coding helpers, and agents that use tools all send messages in this same format.

If you understand it, a few things stop being surprising:

- Why Claude "forgets" things you did not resend.
- Why long chats cost more over time.
- Why you can control tone and format so precisely.

Two choices in the guide have a direct effect on cost and control:

- **Keeping cached text valid.** A new kind of mid-chat instruction can be added without breaking saved work (see below). That can save money and time.
- **Pre-written replies.** Prefilling lets you force a very short answer, such as a single letter. That is handy for quizzes, sorting, and yes/no decisions.

## How does it work?

### Two ways to build

| | Messages API | Claude Managed Agents |
|---|---|---|
| What it is | Direct access to the model | A ready-made agent set-up that runs on managed infrastructure |
| Best for | Custom agent loops, fine control | Long jobs and work that runs in the background |

### A basic request and response

You send three things: the model name, a maximum length for the reply (`max_tokens`), and a list of messages. The simplest message is `"Hello, Claude"`.

You get back a reply that includes:

- the text itself (`"Hello!"`),
- a **stop reason** that says why Claude stopped (for example `end_turn`, meaning it finished naturally),
- a **usage** count showing how many tokens went in and out. In the guide's example, 12 went in and 6 came out.

If Claude declines a request, the stop reason is `refusal`. A `stop_details` note then names which policy rule was triggered. This works on every model.

### Stateless: you resend everything

The API has no memory between calls. As the docs put it, you "always send the full conversational history to the API."

So for a second question, you send:

1. your first message,
2. Claude's first answer,
3. your new question.

The earlier turns do not have to be real. You can write fake "assistant" messages yourself to set up a scene.

### System messages in the middle of a chat

Normally, standing instructions go in a top-level `system` field at the start. On newer models you can also insert a message with `"role": "system"` later in the conversation.

- It has the same authority as the top-level one.
- It can't be the very first message.
- It goes at the end of the history. That means text already saved in the cache stays valid and does not need to be reprocessed.

Use the top-level field for rules that apply from the start. Use a mid-chat one for instructions that only matter later.

### Prefilling Claude's answer

You can put the beginning of Claude's reply in the last message slot. Claude then carries on from there.

In the guide's example, the question was a multiple-choice quiz about the Latin word for "ant". The prefill was `"The answer is ("`. With the length set to 1 token, Claude replied just `C`. The stop reason was `max_tokens`, because the limit was hit on purpose.

### Vision

Claude can read images as well as text. You can supply an image three ways:

- **base64**: the picture's data pasted straight into the request,
- **url**: a link to the picture,
- **file**: a picture you uploaded earlier through the Files API.

Supported types are JPEG, PNG, GIF and WebP. In the example, Claude described a flat-design sunset with mountains, birds and water.

## Where can this be used?

- **Customer-support bots** that need to keep a conversation going while following changing rules.
- **Quick classifiers**: sort emails or tickets into A, B or C using a one-token prefilled answer.
- **Document and screenshot reading**: describe, check or pull facts from images.
- **Custom agents** where you write the loop yourself and decide when to call tools.
- **Long, cost-sensitive chats** where saved (cached) text keeps repeated work cheap.
- **Testing and role-play setups** where you invent earlier turns to put Claude in a given situation.

If you would rather not build the loop yourself, the guide points to Managed Agents for long-running or background work.

## Conclusions & takeaways

1. **The Messages API is the plain, direct way to use Claude.** You get full control, and you do more of the work.
2. **It has no memory.** Your code must resend the full history on every call.
3. **History can be edited or invented.** Earlier turns need not come from Claude.
4. **Mid-chat system messages are cache-friendly.** They are added at the end, so saved text before them stays valid.
5. **Prefilling steers the reply.** Combined with a tiny length limit, it gives clean one-letter answers.
6. **Images use the same message format** as text. You pick how to deliver them.
7. **Check the stop reason every time.** It tells you whether Claude finished, was cut off, or refused.
8. **This page is a starting point.** It points on to guides about stop reasons, tool use, computer use, browser use, structured JSON output, and task budgets.

One caution: the mid-chat system role works only on a list of named models. Check that your model is on it before relying on it.

## Jargon decoder

| Term | Plain meaning |
|---|---|
| Messages API | The standard way for your code to send a conversation to Claude and get a reply. |
| Stateless | The service remembers nothing between calls, so you resend everything each time. |
| Token | A small chunk of text (roughly a word or part of one) used to measure length and cost. |
| `max_tokens` | The cap on how long Claude's reply can be. |
| Stop reason | A label saying why Claude stopped writing, such as finished, hit the limit, or refused. |
| System message | A behind-the-scenes instruction that sets rules or tone for Claude. |
| Prefill | Starting Claude's reply yourself so it continues from your text. |
| Prompt caching | Saving already-processed text so repeat requests are cheaper and faster. |
| Base64 | A way of writing an image's data as plain text so it can travel inside a request. |
| Files API | A service for uploading a file once and then pointing to it in later requests. |
| Managed Agents | Anthropic's ready-made, hosted agent set-up for long or background tasks. |
