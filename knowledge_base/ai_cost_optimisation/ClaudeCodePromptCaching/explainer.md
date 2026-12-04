> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# How Claude Code uses prompt caching - Claude Code Docs — In Plain Language

## What is this about?

This page from the Claude Code docs explains one hidden mechanism: **prompt caching**. It decides how much each message you send in Claude Code actually costs, and how fast the answer comes back.

The key fact: the AI model remembers nothing between requests. So on every turn, Claude Code sends the whole conversation again. That means the instructions, the tool list, your project notes (CLAUDE.md), every earlier message and the new one.

Prompt caching makes this affordable. The system keeps the already-processed beginning of the conversation. If the beginning is the same as last time, it is billed at a cheaper "cached" rate. Only the new part is processed in full.

The page then covers three things:
- how the cache works,
- which of your actions keep it and which break it,
- how long it lives, how to check it, and how to tune it.

## Why does it matter?

- **Money.** A long session re-reads a huge amount of text every turn. Cached reading is cheaper than normal reading. If the cache keeps breaking, the whole conversation is billed at the full rate again and again.
- **Speed.** A cache miss means the model must re-read everything. That is the "why was this one turn so slow?" moment.
- **Usage limits.** Cheaper turns mean your plan lasts longer.
- **Hidden traps.** Some habits quietly wipe the cache: switching models mid-session, upgrading Claude Code, or a gateway that strips the cache markers. Others that sound risky are harmless. The page tells you which is which.

## How does it work?

### 1. Only the exact start is reused

The cache matches the **prefix** of the request: the beginning, character for character. If anything changes, everything after that point is re-read.

The request is ordered from the most stable part to the most changeable:
1. System prompt (core instructions and tool definitions)
2. Project context (CLAUDE.md, auto memory, rules)
3. The conversation (changes every turn)

A change at the top invalidates everything below it. A change at the bottom costs almost nothing.

### 2. What keeps the cache (cheap)

These actions add text to the end of the conversation, so the start stays the same:
- editing files in your repo (a small reminder note is appended),
- editing CLAUDE.md (it just won't apply until `/clear`, `/compact` or a restart),
- changing permission mode or output style,
- using skills, commands, `/recap`, and `/rewind`,
- plugin skills, agents and hooks,
- an MCP server reconnecting after a drop (usually).

### 3. What breaks the cache (costly)

| Action | What happens |
|---|---|
| Switching model | Each model has its own cache, so the whole request is re-read |
| Changing effort level | Breaks it on most models. On Opus 5.5, Sonnet 5.5 and Fable 5.1 it keeps the cache |
| Turning on fast mode | The first fast request has no cache hits, paid once per conversation |
| Removing a tool (deny rule, disabling an MCP server) | The tool list changes, so the cache is rebuilt |
| `/compact` | Deliberately rebuilds the conversation part. Cheap if the cache is warm, costly after a long break |
| Many images or PDFs | Old ones are dropped in batches, causing one slower turn per batch |
| Upgrading Claude Code | The first conversation afterwards builds the cache from scratch |

### 4. The cache expires

The cache is dropped after inactivity, and each hit resets the timer.
- **One hour** is the default only on a Claude subscription, within included plan usage.
- **Five minutes** applies with an API key, a cloud provider, or usage credits.
- If your subscription runs over its limit and starts using credits, the main conversation drops to five minutes.
- The one-hour option charges more to write the cache. It pays off if you go idle and come back, but not if you work in short bursts.

You can set the TTL yourself with `promptCacheTtl` or `CLAUDE_CODE_PROMPT_CACHE_TTL`. Subagents have their own pair of settings.

### 5. Where the cache lives

- In practice it is tied to one **machine and directory**, because the system prompt contains paths and the conversation opens with the working directory, OS and shell.
- Parallel sessions in the same folder share it.
- Subagents start their own prefix, so they do not read the parent's cache. Forks do read it.

### 6. How to check it

Each response reports two numbers:
- `cache_creation_input_tokens`: text written to the cache (pricier).
- `cache_read_input_tokens`: text served from the cache (cheaper).

Many reads and few writes is healthy. Constant writes mean the start of your request keeps changing. In `/usage`, a "Prompt cache (main)" line shows the hit ratio and the likely cause of the last miss.

## Where can this be used?

- **Daily Claude Code work.** Choose model and effort at the start of a session. Compact between tasks, not in the middle of one.
- **Coming back after a break.** Expect a slower, costlier first turn once the cache has expired. Pro and Max plans offer to resume from a summary instead.
- **Teams and cost control.** Set TTLs in managed settings, and watch cache tokens through OpenTelemetry per user and session.
- **Gateways and cloud providers.** Make sure your proxy forwards the cache markers and the `anthropic-beta` header. A gateway that strips them still returns success, but every turn is billed uncached. On Bedrock, support varies by model and region.
- **Agent SDK and automation.** Fleets can share cache entries by moving the auto-memory path out of the system prompt. Workflow fan-outs hold back same-prefix agents for up to 5 seconds so they can read the first one's cache.
- **Debugging.** `FORCE_PROMPT_CACHING_5M=1` or `DISABLE_PROMPT_CACHING` helps isolate cache problems. Leave caching on for normal use.

## Conclusions & takeaways

1. **Stable start, changing end.** Anything that touches the beginning of the request is expensive. Anything appended at the end is cheap.
2. **Decide model, effort and fast mode early.** Switching them mid-session is the most common avoidable cost.
3. **Most everyday actions are safe.** You do not need to fear editing files, switching modes, using plugins or skills.
4. **Compact on purpose.** Do it at a natural break, while the cache is warm. Use `/rewind` to abandon a dead-end path instead.
5. **Idle time is a cost.** Five minutes versus one hour decides whether coming back is cheap. Check your TTL, especially on API keys.
6. **Measure, don't guess.** Read `/usage` and the cache read and creation numbers.
7. **Control upgrade timing** with `DISABLE_AUTOUPDATER=1` if you want to avoid a surprise cold start.

One caveat: this is the vendor's own documentation. It gives rules and mechanisms but no measured savings, so test the effect on your own bills.

## Jargon decoder

| Term | Plain meaning |
|---|---|
| Prompt caching | Reusing the already-processed start of a request instead of re-reading it, at a lower price |
| Prefix | The beginning of the request, which must match exactly for the cache to be reused |
| Cache hit / miss | Hit: the start was found in the cache. Miss: it had to be processed again in full |
| TTL (time to live) | How long a cached start survives without being used (5 minutes or 1 hour) |
| Cache write vs. read | Write: saving text into the cache (pricier). Read: loading it back (cheaper) |
| Compaction (`/compact`) | Replacing the long history with a short summary, which rebuilds the conversation part of the cache |
| MCP server | An add-on service that gives Claude extra tools |
| Tool definitions | The list and descriptions of tools Claude may call, part of the stable start of every request |
| Effort level | A setting for how hard the model "thinks". On some models it has its own cache |
| Subagent | A helper Claude with its own separate conversation and its own cache |
| Gateway | A proxy server between Claude Code and the API. If it drops cache markers, caching silently stops |
