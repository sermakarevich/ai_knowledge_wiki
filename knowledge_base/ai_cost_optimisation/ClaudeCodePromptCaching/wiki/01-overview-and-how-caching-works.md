> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Overview and How Prompt Caching Works in Claude Code

**In one sentence:** Claude Code re-sends the full context every turn and relies on exact prefix matching so the API bills the unchanged start of each request at the cached rate, which means anything that changes the prefix (model, effort, fast mode, tool definitions, and so on) forces a slower, costlier full re-read.

## Key points
- Without caching the API would reprocess the full history on every turn; with caching it reuses processed content, bills the re-read at the cached token rate, and fully processes only what changed.
- The model remembers nothing between requests, so each request re-sends the system prompt, project context, every prior message and tool result, and the new message.
- The match is exact on the prefix: a change anywhere recomputes everything after it. There is no per-file or per-segment caching.
- Requests are ordered by stability: system prompt (core instructions, tool definitions), then project context (CLAUDE.md, auto memory, unscoped rules), then conversation (changes every turn). A system prompt change invalidates everything.
- Each model has its own cache, so switching models recomputes the whole request. On most models each effort level also has its own cache; on Opus 5.5, Sonnet 5.5 and Fable 5.1 with an API key or subscription, effort changes keep the cache.
- Turning on fast mode adds a header that is part of the cache key, so the first fast request has no cache hits; the cost is paid once per conversation, and later toggles keep the cache.
- Where the cache lives depends on authentication; a gateway that strips `cache_control` markers while returning success makes the entire conversation bill as uncached input on every turn.
- Advice: pick model and effort level at the top of a session and save `/compact` for natural breaks between tasks.

---

## Introduction
"Prompt caching makes Claude Code faster and more cost-efficient." Claude Code handles it unless you disable it. Some actions invalidate the cache and make the next response slower and more expensive while it rebuilds. The page covers which actions those are, why some settings wait for a restart to apply, and how to check cache performance when usage looks high.

## How the cache is organized
The API caches by matching the start of each request (the prefix) against recently processed content. On a normal turn the prefix is the entire previous request and only the latest exchange is new.

| Layer | Content | Changes when |
|---|---|---|
| System prompt | Core instructions, tool definitions | The set of loaded tool definitions changes |
| Project context | CLAUDE.md, auto memory, unscoped rules | Session starts, or after /clear or /compact |
| Conversation | Your messages, Claude's responses, tool results | Every turn |

- A conversation change leaves system prompt and project context cached.
- Plan mode and skill loading append instructions as conversation messages, so the cached prefix stays intact.
- The third column lists common triggers, not an exhaustive set.

Two settings outside the table also affect caching:
- **Model:** each model has its own cache; switching recomputes the entire request even with identical content.
- **Effort level:** on most models each level has its own cache. On Opus 5.5, Sonnet 5.5 and Fable 5.1 with an API key or Claude subscription the cache stays intact by default.

> "Pick your model and effort level at the top of a session, then save /compact for natural breaks between tasks. The fewer changes you make mid-task, the higher your cache hit rate."

### Where the cache lives
| Access route | Cache location |
|---|---|
| API key, Claude subscription, Claude Platform on AWS | Anthropic's infrastructure, via the Claude API |
| Amazon Bedrock or Google Cloud's Agent Platform | The cloud provider's serving infrastructure |
| Microsoft Foundry | Depends on hosting: Hosted on Azure = Azure infrastructure; Hosted on Anthropic = Anthropic's infrastructure |
| Custom ANTHROPIC_BASE_URL or LLM gateway | Wherever requests are forwarded; works only if the gateway supports it |

Claude Code also appends system context mid-conversation (such as file-change notices) and marks that block for caching on every provider unless `CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS` is set, in which case it is sent uncached. Bedrock (and its Mantle endpoint), Google Cloud's Agent Platform and Foundry cache it like the Claude API at the provider's own endpoint.

Gateway behaviour with `cache_control` markers:
- **Forwards unchanged:** block and conversation cache as at the provider endpoint.
- **Rejects with a 400 naming cache_control:** Claude Code re-sends with the marker moved onto the last conversation message and keeps it there; the block bills as uncached, the conversation stays cached.
- **Removes markers while returning success:** the entire conversation history bills as uncached input every turn. A gateway converting block-form system content to a plain string drops the marker the same way.

Entries expire after inactivity; the TTL is covered in a later section.

## Actions that invalidate the cache
Each causes a one-time slower, more expensive turn, after which the new prefix is cached. Most are avoidable mid-task. Listed actions:
- Switching models
- Changing effort level
- Turning on fast mode
- Connecting or removing an MCP server
- Enabling or disabling a plugin
- Denying an entire tool
- Compacting the conversation
- Accumulating many images
- Upgrading Claude Code

### Switching models
- `/model` means the next request reads the whole history with no cache hits, even with identical content.
- At the terminal Claude Code asks for confirmation only while the cache is warm and the new model isn't the one that produced the last response. The cache stays warm for one cache TTL after the last request or response; after that it switches without asking. Before v2.1.238 it asked even after expiry.
- A `PreModelSwitch` hook can require or skip the confirmation.
- `opusplan` resolves to Opus in plan mode and Sonnet during execution, so each plan-mode toggle is a model switch with a fresh cache.
- Automatic model fallback on Fable models, Opus 5.5, Sonnet 5.5 and Opus 5 (when a safety classifier flags a request with a fallback category) is also a model switch.
- A skill or command whose frontmatter names a different model makes that turn a model switch; the session model resumes on the next prompt. A `context: fork` skill sets the forked subagent's model instead.

### Changing effort level
- On most models, changing effort mid-session means no cache hits on the next request; Claude Code asks to confirm while the cache is warm.
- On Opus 5.5, Sonnet 5.5 and Fable 5.1 with an API key or Claude subscription the cache is kept and the level applies without asking. Exceptions: Amazon Bedrock, Google Cloud's Agent Platform, a Claude apps gateway, `CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS` set, or an organization with a HIPAA configuration.
- Before v2.1.260, changing effort on Fable 5.1 with an API key or subscription also invalidated the cache.

### Turning on fast mode
- Fast mode adds a request header that is part of the cache key, so the first request with it on has no cache hits.
- The header is set once at turn start and kept for the whole turn; turning it on mid-work causes the miss on the first request of the next turn.
- Those uncached input tokens are billed at fast mode rates, so enabling it at session start costs less than deep into a long one.
- If the current model doesn't support fast mode, enabling it also switches the model, starting a fresh cache from the next request in the running turn.
- The cost applies once per conversation: afterwards Claude Code keeps sending the header and varies only the speed setting, which is not in the cache key. Turning fast mode off, automatic fallback to standard speed after a rate limit, turning it on again, and standard-speed retries after running out of usage credits all keep the cache.
- `/clear` and `/compact` reset this, since they rebuild the cache anyway.

### Connecting or removing an MCP server
Tool definitions sit in the system prompt layer, so the cache invalidates when the set of definitions changes between turns. Exception: toggling `/advisor` keeps the prefix intact because its definition sits after the cache breakpoint.

- **Tools deferred (tool search, default on supported models):** Claude Code keeps the first request's tool list for the whole conversation, so connecting or disconnecting a server mid-session disturbs nothing cached. A server finishing connection after the first request supplies deferred definitions that Claude loads on demand.
- **Tools loaded upfront:** adding a definition invalidates the cache, and so does removing one on purpose. Applies when tool search is below its auto threshold, disabled, or unavailable (e.g. Google Cloud's Agent Platform models earlier than Claude 4.5, a custom ANTHROPIC_BASE_URL gateway, or a Foundry deployment hosted on Azure once Claude Code detects it rejects tool search).

Without tool search:

| Mid-session change | Cache | Tool definitions in next request |
|---|---|---|
| A server connects, or a dynamic tool update adds tools | Invalidated | The new definitions are added |
| A server drops out with no action on your part (e.g. stdio process exits) | Kept | The server's definitions stay unchanged; a call to one of its tools returns an error instead of running |

**Covers:** Documentation Index through the start of the MCP server mid-session change table (chunk 1/3; page continues in the next chunk)
