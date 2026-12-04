> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Manage costs effectively - Claude Code Docs — In Plain Language

## What is this about?

Claude Code is an AI assistant that works inside your code project. It reads files, runs commands and writes code for you. Every time it does something, it reads and writes "tokens" (small chunks of text), and you pay for those tokens.

This documentation page is Anthropic's guide to three things:

- **Seeing** what Claude Code costs you.
- **Capping** the spend, for a person or a whole company.
- **Cutting** the bill without losing quality.

The headline numbers:

| Measure | Typical value |
|---|---|
| Average per developer per active day | about $13 |
| Average per developer per month | $150–250 |
| Per active day for 90% of users | under $30 |

The page's own advice is to start with a small pilot group to find your baseline before rolling out to everyone.

## Why does it matter?

An AI agent is not like a normal software license with a flat fee. The bill grows with how much text the agent processes. Two people on the same team can have very different bills.

The cost depends on:

- Which model you use (Opus costs more than Sonnet).
- How big your codebase is.
- How long you leave sessions open.
- Whether you run several copies, automations or agent teams.

The page says that unexpectedly high spend usually has one of two causes:

1. Long sessions that were never cleared.
2. Opus left as the default model for everything.

Both are easy to fix once you know about them. Without measuring, you only find out at the end of the month.

## How does it work?

### The core idea: context is re-sent every time

The page puts it this way: "Token costs scale with context size." Claude does not remember your chat the way a person does. With every request, the **whole conversation so far** is sent again. A one-line question at the end of an all-day session still pays for everything that came before it.

Two built-in helpers soften this:

- **Prompt caching** makes repeated content (like the system instructions) cheaper to re-read.
- **Auto-compaction** summarizes old history when the conversation gets near its size limit.

### Step 1: Measure

- `/usage` shows a dollar estimate for your session. It is computed on your machine at list price, so it is an estimate. The Claude Console is the authoritative number.
- Newer versions add a "Prompt cache" line. It shows how much of your input came cheaply from cache and how many "misses" happened.
- On subscription plans, `/usage` also shows which skills, subagents, plugins and MCP servers used the most, and flags habits like long context.
- `/insights` writes a report about how you work.
- For per-person numbers across a company, OpenTelemetry works on every setup.

### Step 2: Cap

How you cap spending depends on how you pay:

| Your setup | Main cap |
|---|---|
| Claude Teams or Enterprise | Seat allowance (resets every five hours and weekly), plus optional usage-credit limits |
| Claude Console (API) | Workspace spend limits |
| Amazon Bedrock, Google Cloud, Microsoft Foundry | Your cloud's own budget tools |

For API teams, the page recommends rate limits per user that shrink as the team grows. A team of 1–5 users gets 200k–300k tokens per minute each. A team of 500 or more gets 10k–15k each. The reason is that in big organizations, fewer people use it at the same moment.

### Step 3: Cut

The habits that save the most:

- **Clear between tasks.** `/clear` costs nothing and drops stale context. Use `/rename` first if you want to come back with `/resume`.
- **Pick the right model.** Sonnet handles most coding. Save Opus for hard design and multi-step reasoning. Simple helper agents can use Haiku.
- **Keep the starting context small.** Disable unused MCP servers. Prefer command-line tools like `gh` or `aws`. Keep CLAUDE.md under 200 lines and move special instructions into skills, which load only when needed.
- **Filter noise before Claude sees it.** A hook can shrink a 10,000-line log to the few lines that matter, "from tens of thousands of tokens to hundreds."
- **Delegate noisy work to subagents.** The mess stays in their context and only a summary comes back.
- **Turn down thinking for easy tasks.** Thinking is billed like output text and can reach tens of thousands of tokens per request. Use `/effort`. Some models (Opus 5.5, Sonnet 5.5, Fable) cannot switch it off.
- **Be specific.** "Add input validation to the login function in auth.ts" beats "improve this codebase."
- **Plan first.** Plan mode, early course-correction (Escape, `/rewind`) and verification targets like tests prevent expensive rework.

### Why long sessions climb

The page lists hidden causes:

- **Cache expiry.** The cache lives one hour on a subscription, but five minutes by default on an API key or once you draw on usage credits. After a longer break, the whole context is reprocessed.
- **Idle triggers.** Scheduled tasks, messages from other sessions and goal check-ins each send the full context again, even when you are away.
- **Subagents and teammates.** Each makes its own requests on top of yours.
- **Compaction itself.** `/compact` reads the whole conversation, so compacting a big one is a big request.
- **Agent teams.** They use about 7 times more tokens than a normal session, because each teammate has its own context window.

Background activity, such as summaries for `--resume`, is small, usually under $0.04 per session.

## Where can this be used?

- **Solo developers on Pro or Max:** use `/usage` to see activity and plan bars, and the clearing and model habits to stay within limits.
- **API users:** the dollar estimate in `/usage` is meant mainly for you.
- **Engineering managers and admins:** use the spend reports, workspace limits and rate-limit table to plan budgets. The page advises budgeting more for a coding seat than a chat seat, since one debugging session can use more than a day of chat.
- **Companies with a negotiated contract:** the `modelPricing` managed setting makes Claude Code report spend at your contracted rates. It changes what is shown, not what Anthropic charges.
- **Cloud customers (Bedrock, Google Cloud, Foundry):** the Anthropic dashboards do not cover you, so use OpenTelemetry or an LLM gateway such as LiteLLM for per-user numbers.
- **Teams using agent teams or scheduled loops:** these are the places where costs multiply quietly, so watch them most closely.

## Conclusions & takeaways

1. Cost is measurable. Baseline it with a small pilot, then watch it.
2. The biggest driver is context size. Keep it small and you save on every later message.
3. The two cheapest habits are clearing between unrelated tasks and matching the model to the job.
4. Many costs are hidden: thinking tokens, idle triggers, subagents, cache expiry and agent teams.
5. `/usage` is a local estimate. The Console or your cloud bill is the real number.
6. Caps live at the organization level, and the right tool depends on how you pay.
7. Good working habits (specific prompts, planning, tests) keep sessions short, and short sessions keep the bill low.

Worth checking: the page documents many version-specific features (for example, cache stats need v2.1.251 or newer), so confirm your version with `claude --version`.

## Jargon decoder

| Term | Plain meaning |
|---|---|
| Token | A small chunk of text, roughly a word fragment. It is the unit you are billed in. |
| Context | Everything Claude is holding in mind right now: the conversation, files read, instructions and tool results. |
| Prompt cache | A short-term memory that makes re-reading unchanged context cheaper. It expires (one hour or five minutes). |
| Cache miss | A request where the cache was gone or changed, so everything is processed again at full price. |
| Compaction (`/compact`) | Summarizing old conversation to free space. It reads the whole history first, so it is not free. |
| `/clear` | Starts a fresh conversation. It costs nothing. |
| Extended thinking | Claude's hidden reasoning before it answers. It is billed like output text. |
| MCP server | A plug-in connection to an outside tool. Each one can add to the starting context. |
| Subagent | A helper Claude instance with its own context, used for noisy side jobs. |
| Hook | A small script that runs automatically, for example to filter test output before Claude sees it. |
| TPM / RPM | Tokens per minute and requests per minute: rate limits per user. |
| OpenTelemetry | An open standard for streaming usage and cost numbers into your own monitoring tools. |
