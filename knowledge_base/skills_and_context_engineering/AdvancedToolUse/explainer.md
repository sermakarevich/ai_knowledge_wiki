> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Introducing advanced tool use on the Claude Developer Platform \ Anthropic — In Plain Language

## What is this about?

AI assistants like Claude get useful by using "tools": small programs they can call, such as searching GitHub, posting to Slack, or reading a spreadsheet. This article from Anthropic (published Nov 24, 2025) describes three new beta features that make tool use work better when an assistant has a lot of tools:

- **Tool Search Tool**: Claude looks up tools when it needs them, instead of carrying all of them around.
- **Programmatic Tool Calling**: Claude writes a short Python script that calls many tools, and only the final answer goes back into its memory.
- **Tool Use Examples**: you show Claude a few sample calls so it learns how a tool is really meant to be used.

Think of a new employee. Handing them a 500-page manual of every tool on day one is a bad plan. It is better to let them look things up, let them run a script for the boring repetitive work, and show them a few real examples.

## Why does it matter?

Three things go wrong as an assistant gets more tools.

**1. The manual fills the desk before work starts.** Every tool comes with a description, and the descriptions take up space in Claude's working memory (its "context window"). A setup with five common services (GitHub, Slack, Sentry, Grafana, Splunk) is 58 tools and about 55,000 tokens of descriptions. Adding Jira pushes it past 100,000. Anthropic has seen 134,000 tokens used up before any real work.

**2. Raw results clutter the memory.** If Claude checks 20 people's travel expenses, thousands of line items pile up in its context. It then has to add them up "by eye", which is slow and error-prone. Each tool call also needs a full round of model thinking.

**3. Valid is not the same as correct.** A tool's formal definition says what shape the input must have, but not the habits behind it: which date format, what an ID looks like, when to fill in optional fields. Claude can send a call that is technically valid and still wrong. It also sometimes picks the wrong tool when names look alike, such as `notification-send-user` and `notification-send-channel`.

## How does it work?

**Tool Search Tool: look things up when needed.**
- You mark rarely used tools with `defer_loading: true`. Claude starts with only a small search tool (about 500 tokens).
- When Claude needs something, it searches, and just the 3–5 matching tools are loaded (about 3K tokens).
- Total up-front cost drops from about 77K to about 8.7K tokens, roughly 85% less.
- Accuracy went up too. Opus 4 improved from 49% to 74% on tests with large tool libraries, and Opus 4.5 from 79.5% to 88.1%.
- Prompt caching (reusing the unchanged start of a prompt cheaply) keeps working, because deferred tools are not in the initial prompt.

**Programmatic Tool Calling: let a script do the legwork.**
1. You allow a tool to be called from code with `allowed_callers`, and add the code execution tool.
2. Claude writes a Python script, for example "for each team member, fetch expenses, compare to budget, collect those over".
3. The script runs in a sandbox. Each tool call is handled normally, but the results go to the script, not to Claude's memory.
4. Only the script's printed output returns to Claude. In the travel example, 200KB of raw data became about 1KB.

Reported results: 37% fewer tokens (43,588 down to 27,297 on average), 19+ fewer model passes when 20+ calls are made, and better accuracy (internal knowledge retrieval 25.6% to 28.5%, GIA benchmarks 46.5% to 51.2%).

**Tool Use Examples: show, don't just tell.** You add `input_examples` to a tool definition, ideally a full, a partial, and a minimal call. From these Claude learns that dates look like `2024-11-06`, user IDs look like `USR-12345`, and critical bugs get escalation details while small requests don't. In Anthropic's internal tests, accuracy on complex parameters rose from 72% to 90%.

**Turning it on.** Add the beta header `advanced-tool-use-2025-11-20` and include the tools you need, such as the search tool and the code execution tool.

## Where can this be used?

- **Coding assistants** that juggle git, files, package managers, tests, and deployment.
- **Operations helpers** connected to Slack, GitHub, Google Drive, Jira, and company databases through many MCP servers (a standard way to plug tools into AI).
- **Spreadsheet work.** Claude for Excel uses Programmatic Tool Calling to handle sheets with thousands of rows.
- **Data-heavy analysis**, such as sifting a 10MB log file for error counts, or checking 50 endpoints in parallel.
- **APIs with tricky conventions**, such as ticketing systems with nested fields and many optional parts.

Each feature costs something, so use it where it pays off:

| Feature | Good fit | Poor fit |
|---|---|---|
| Tool Search | More than 10K tokens of tool definitions, 10+ tools, several servers, wrong-tool problems | Fewer than 10 tools, or all used constantly |
| Programmatic calling | Big data where only a summary matters, 3+ dependent calls, parallel work | A single call, small lookups, or when Claude should see every step |
| Examples | Nested inputs, many optional fields, similar-looking tools | Simple tools, or standard formats like URLs and emails |

## Conclusions & takeaways

- Tool definitions are not free. Past a certain size they crowd out the real work and cause mistakes.
- The three features fix three different problems: **finding** the right tool (Tool Search), **running** many tools efficiently (Programmatic Tool Calling), and **calling** a tool correctly (Examples).
- Start with your biggest bottleneck, then add the others. Each adds a step or extra tokens, so skip it where the gain is small.
- Good habits help: clear tool names and descriptions (so search works), documented return formats (so Claude's script can parse them), and realistic examples, 1–5 per tool.
- Keep your 3–5 most-used tools always loaded and defer the rest.
- Caveat: the numbers come from Anthropic's own tests, and some are labelled "internal". The features are in beta, so details may change.
- Anthropic's bigger claim is that tool use is moving from simple function calling toward "intelligent orchestration", where discovery, execution, and invocation are handled smartly.

## Jargon decoder

| Term | Plain meaning |
|---|---|
| Tool | A function the AI can call to do something, such as search files or send a message. |
| Context window | The AI's working memory for one conversation. Everything it reads or writes has to fit. |
| Token | A small chunk of text (roughly three-quarters of a word). Used to measure size and cost. |
| MCP (Model Context Protocol) | A common standard for connecting tools and services to AI assistants. |
| Beta | An early version that is available to try but may change. |
| `defer_loading` | A setting that keeps a tool out of memory until Claude searches for it. |
| Sandbox | A safe, isolated place where code runs without touching anything else. |
| Inference pass | One full round of the model "thinking" to produce its next step. Each costs time and money. |
| JSON Schema | A formal description of what shape a tool's inputs must have. It says what is valid, not what is sensible. |
| Prompt caching | Reusing the unchanged start of a prompt so it is cheaper and faster to process again. |
