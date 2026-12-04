> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Critical Analysis: How Claude Code uses prompt caching - Claude Code Docs

Source type: vendor documentation. It describes how Claude Code behaves today, written by the team that builds it. It is not a benchmark or a study. That shapes everything below: it is precise about mechanics and silent about measured outcomes.

## Claims vs. evidence

| Claim | Evidence offered | My read |
|---|---|---|
| Caching makes re-sending the full context every turn affordable | Mechanism description only (cached tokens are billed below the standard input rate) | Plausible and consistent with the API design. No numbers: no cached-rate multiplier, no example bill. |
| Prefix match is exact; a change early in the prefix recomputes everything after it | Layer table (system prompt, project context, conversation) | Sound. This is how prefix caching works. |
| Switching model, effort or fast mode costs one slow, expensive turn | Per-action explanations | Direction is clear. Size is never given ("slower, more expensive"). |
| Most everyday actions (file edits, plugins, skills, `/rewind`) keep the cache | Per-action table with reasons | Credible, because each row gives a mechanism (content is appended, not rewritten). It is a long list of special cases that depend on version, provider and settings. |
| A mid-session `/compact` on a warm cache "costs a fraction of what the context size suggests" | Single assertion | Unquantified. "A fraction" could be 10% or 60%. |
| Cache health can be read from `cache_read_input_tokens` vs `cache_creation_input_tokens` | Field definitions, `/usage` line | Verifiable by the reader. This is the strongest, most testable part of the page. |
| "Pick model and effort at the top of a session" | Follows from the mechanism | Good default, but the page never weighs it against the benefit of switching to a cheaper model mid-task. |

Overall: the mechanics are well supported by internal logic. The economic claims have no figures at all.

## Genuinely new vs. repackaged

**Repackaged (known from API docs):**
- Prefix matching, five-minute vs one-hour TTL, higher write rate for one hour, `cache_control` markers, the two usage fields.
- The "stable first, volatile last" ordering rule.

**Genuinely new or hard to find elsewhere:**
- The Claude Code specifics: which of its own actions append and which rebuild the prefix (deny rules with and without tool search, plugin component types, `opusplan` toggles being model switches, skills naming a model).
- TTL defaults by billing route: one hour only on a subscription within plan usage, five minutes otherwise, and the drop to five minutes once usage credits are drawn.
- Subagents get their own prefix and a five-minute TTL even on a subscription. Forks and `/fork` copies read the parent's cache.
- Cache scope is effectively one machine and one directory, because the system prompt embeds memory paths and the conversation opens with cwd, OS and shell.
- Gateway behaviour with stripped `cache_control` (silent full-price billing every turn).
- Controls: TTL settings and the precedence list, `FORCE_PROMPT_CACHING_5M`, `/usage` miss-cause line.

Net: the concepts are not new. The operational detail is, and that is the value of the page.

## Weaknesses and blind spots

- **No numbers.** No cached-vs-uncached price ratio, no typical hit rate, no cost of a miss in dollars or seconds. Readers cannot tell which of the nine invalidating actions matter most.
- **No ranking.** Switching model and a single image trim sit in the same format. Cost depends on context size, and the page does not say that a miss at 20k tokens is cheap while one at 400k is not.
- **Version drift.** Behaviours are tied to version numbers (v2.1.238, 242, 248, 251, 260, 265, 283) and model names. The page will age quickly, and the same action behaves differently on different models (effort on Opus 5.5 vs others).
- **Vendor-side incentives.** The page is silent on cases where the product's own design costs the user (subagents default to five minutes on a subscription; the cache is not shared across directories or machines).
- **Self-reported accuracy.** "Listed as cache-safe; no further detail" for subagents shows gaps. No independent measurement confirms the table.
- **The trade-off is not explored.** The advice to avoid mid-task changes ignores that a cheaper model or lower effort can save more than one cache miss costs. The page gives no break-even.
- **Enterprise gaps.** Little on multi-user fleets beyond a pointer for Agent SDK; no guidance on gateway monitoring beyond "forward headers unchanged".
- **The 1h vs 5m choice is left to the reader.** No break-even idle time or burst pattern is given.

## Applicability

Useful to anyone who runs long Claude Code sessions, builds agents on the Claude API, or pays per token. Less useful if you only use short chats. Most settings apply to Claude Code; the principles (stable prefix, append-only history, watch the read/creation ratio) apply to any provider with prefix caching.

**Relevance to my work**
- **AI/ML engineering:**
  - Design prompts with static content first and volatile content last; never put timestamps or per-request IDs at the top.
  - Log the read/creation token ratio in every LLM pipeline as a basic health metric.
  - Do not swap models mid-conversation in evaluation or chat loops without counting the miss.
- **Agentic systems (af, subagents, workflows):**
  - Subagents do not share the parent's cache and default to five minutes. Many short subagents each pay a cold start, so fewer, longer-lived workers or forks that inherit the prefix can be cheaper.
  - Set `subagentPromptCacheTtl` and `promptCacheTtl` explicitly for unattended runs on an API key (default is five minutes).
  - The 5-second hold for same-prefix fan-outs is a pattern to copy in `af`: launch one worker, then the rest.
  - Keep a shared system prompt and tool set across jobs so they can read the same cache.
- **Elisity data platform:**
  - For LLM features over the data lake (Athena query summarisation, analyst assistants), keep schema and instructions in a fixed prefix and append the question.
  - If requests go through a gateway or proxy, verify that `cache_control` survives. A gateway that silently strips it bills everything uncached.
  - Cache scope is organisation-level on the API, so multi-tenant data must stay out of the shared prefix.
  - Per-user cache metrics from the OpenTelemetry exporter can feed cost reporting.

## What this changes

- Start sessions with model and effort chosen. Use `/compact` between tasks, not mid-task, and `/rewind` instead of fixing a bad path in place.
- Check `/usage` ("Prompt cache (main)") a few times to learn what a normal hit ratio looks like for my work.
- Run `claude -p "hello" --output-format json` to confirm which TTL my setups actually use, especially in automation on an API key.
- Treat gateways as suspect until a test shows non-zero cache reads.
- Do not treat the "keeps cache" list as a guarantee. Re-check after upgrades.
- Pair this page with the pricing page: without the cached-rate multiplier the cost of a miss cannot be computed.

## Verdict

A careful, accurate operations manual for Claude Code's cache behaviour, with strong mechanism and almost no measured numbers. The principles are well known; the Claude Code specifics (TTL by billing route, subagent isolation, scope, gateways) are new and directly actionable, and several can be tested in minutes. The cost is that the details will go stale with versions. Read once, apply the three or four settings that matter (TTL, subagent TTL, gateway check, session discipline), and re-check on upgrades.

**trial**
