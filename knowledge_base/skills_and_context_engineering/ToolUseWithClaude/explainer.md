> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Tool use with Claude - Claude Platform Docs — In Plain Language

## What is this about?

An AI model like Claude only produces text. It cannot check the weather, open a file, or search the web by itself. **Tool use** (also called *function calling*) is the trick that fixes this.

You give Claude a menu of tools. Each tool has a name, a short description, and a list of the inputs it needs. When a user asks something, Claude reads the menu and decides: "Can I answer this myself, or should I use a tool?"

If it needs a tool, Claude does not run it. It writes a neat, structured request, such as "call `get_weather` with location = San Francisco". Something else then does the actual work.

This page of the Claude docs is the overview. It explains:

- who does the work (you or Anthropic),
- how the back-and-forth goes,
- how to nudge Claude to use tools more or less,
- what it costs.

## Why does it matter?

Without tools, Claude only knows what it learned in training plus what you paste into the chat. It can't see today's news, your database, or your files, and it can't change anything in the world.

With tools, Claude becomes an assistant that can *do* things. It can look up facts, run code, edit files, and use a computer.

Three practical reasons to care:

- **Fresh and private information.** Tools let Claude reach data it was never trained on.
- **Control.** You decide which tools exist and what they are allowed to do.
- **Cost.** Tools are not free. They add extra text to every request, and you pay for that text. Knowing the price list helps you avoid surprises.

## How does it work?

### Two kinds of tools

The main difference is *where the code runs*.

| Kind | Who runs it | Examples |
|---|---|---|
| **Client tools** | Your own application | Tools you write yourself, plus Anthropic-designed ones like `bash` and `text_editor` |
| **Server tools** | Anthropic's computers | `web_search`, `web_fetch`, `code_execution`, `tool_search` |

With server tools, you add the tool and Anthropic does everything. You just see the result, with no extra code on your side.

With client tools, you must do some work yourself. There is one catch: if Claude uses a server tool and one of your client tools in the same group of parallel calls, the server tool is no longer fully hands-off.

### The round trip for a client tool

Think of Claude as a manager who writes notes, and your code as the assistant who carries them out. Here is the weather example from the docs:

1. **You ask.** You send the question ("What's the weather in San Francisco?") together with the tool menu.
2. **Claude asks for a tool.** It replies with a stop signal (`stop_reason: "tool_use"`) and a request: `get_weather` with `{"location": "San Francisco, CA"}`.
3. **Your code does the job.** It looks up the weather. In the docs it is hard-coded as "15 degrees Celsius, partly cloudy".
4. **You send the answer back.** The result goes in a `tool_result` message, tagged with the ID of the original request so Claude knows which call it answers.
5. **Claude replies in plain language.** For example: "The current weather in San Francisco is 15 degrees Celsius with partly cloudy skies."

### When does Claude decide to use a tool?

By default (`tool_choice: auto`), Claude decides on every turn.

- It **uses a tool** when the question matches something a tool can do and the answer isn't already in the conversation.
- It **answers directly** for stable knowledge, creative writing, and chit-chat.

You can steer it with the system prompt:

- "Use the tools to investigate before responding." pushes it to use tools more.
- "Always call a tool first before responding." pushes harder.
- "Use your judgment..." keeps it cautious.

If you want a guaranteed call, set `tool_choice` to force one.

### What if information is missing?

Say the user asks "What's the weather?" with no city. Claude Opus is much more likely to ask "Where?". Claude Sonnet may ask, but it may also guess something like "New York, NY" and "fahrenheit". The docs say this behaviour is not guaranteed, especially for vague prompts and less capable models.

### What does it cost?

You pay for:

- the **input**, which includes the tool menu itself (names, descriptions, input lists),
- the tool requests and results that pass back and forth,
- the **output** Claude writes,
- a **hidden built-in instruction** that Anthropic adds whenever tools are present,
- **extra fees** for some server tools (for example, web search is charged per search).

The hidden instruction has a fixed size per model. For Claude Opus 5.5 and Sonnet 5.5 it is 286 tokens. For Haiku 4.5 it is 496 tokens, or 588 if you force a tool. If you provide no tools and set `tool_choice` to `none`, nothing is added. Client tools carry no extra fee beyond the tokens.

## Where can this be used?

The docs list tools you can plug in:

- **Your own tools**: look up a customer, query your database, send an email.
- **Memory tool**: let Claude save and recall notes across conversations, in files you control.
- **Bash tool**: run shell commands in a session that remembers its state.
- **Text editor tool**: view and change files, for example to debug code.
- **Computer use and browser use**: take screenshots and control the mouse, keyboard, or a web browser.
- **Web search and web fetch**: get current information with sources, or read a full web page or PDF.
- **Code execution**: run Python or bash in a safe sandbox to analyse data and make files.
- **Advisor tool**: a faster model asks a smarter model for help mid-answer.
- **Tool search**: work with thousands of tools by loading them only when needed.
- **MCP connector**: connect to remote servers that follow the Model Context Protocol (MCP), a shared standard for plugging tools into AI.

## Conclusions & takeaways

- Claude never runs tools on its own. It *asks*, and either your code or Anthropic's servers do the work.
- The first question to ask is "where should this code run?" That decides how much work you have to do.
- A client tool always needs a second request that carries the result back, with the matching ID.
- Tool use is steerable. The system prompt and `tool_choice` let you make Claude use tools more, less, or always.
- Do not rely on Claude to always ask for missing details. Check the inputs in your own code, particularly with smaller models.
- Tools add cost. The menu is sent every time, plus a fixed hidden prompt and any server-tool fees. Keep your tool list lean.
- Next reading in the docs: how the tool-use loop works, a tutorial on building a tool-using agent, and the tool reference.

## Jargon decoder

| Term | Plain meaning |
|---|---|
| Tool use / function calling | Claude asking for a named action to be done, instead of just writing text. |
| Client tool | A tool that runs in your own application. |
| Server tool | A tool that runs on Anthropic's computers; you just see the result. |
| `tool_use` block | Claude's structured request: which tool to call and with what inputs. |
| `tool_result` block | Your reply carrying the tool's output back to Claude, tagged with the request's ID. |
| `stop_reason` | A label saying why Claude stopped writing. `"tool_use"` means "I'm waiting for a tool". |
| `tool_choice` | A setting that controls whether Claude may, must, or must not use tools. |
| `input_schema` | The list of inputs a tool accepts, with their types. |
| Token | A small chunk of text; the unit you are billed in. |
| MCP (Model Context Protocol) | A common standard for connecting AI to outside tools and data. |
| System prompt | Standing instructions given to Claude before the conversation starts. |
