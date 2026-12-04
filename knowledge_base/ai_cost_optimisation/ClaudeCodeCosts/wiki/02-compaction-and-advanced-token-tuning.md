> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Compaction and Advanced Token Tuning

**In one sentence:** Claude Code costs fall when you pick cheaper models, keep context small (fewer MCP tools, lean CLAUDE.md, hooks, skills, subagents), give specific prompts with verification targets, and understand that long idle sessions keep re-sending the full context on every request.

## Key points
- Sonnet handles most coding tasks at lower cost than Opus; a switch to Opus also applies to subagents that inherit the session model, and simple subagents can use `model: haiku`.
- MCP tool definitions are deferred by default (only names and server instructions enter context); CLI tools like `gh`, `aws`, `gcloud`, `sentry-cli` are still more context-efficient because they add no per-tool listing.
- A PreToolUse hook can filter a 10,000-line log down to matching lines, cutting context "from tens of thousands of tokens to hundreds"; skills load on demand, so move specialized CLAUDE.md instructions into them and keep CLAUDE.md under 200 lines.
- Extended thinking is on by default and billed as output tokens (budget can be tens of thousands of tokens per request); lower it with `/effort`, `/model`, `/config`, or `MAX_THINKING_TOKENS=8000` on fixed-budget models. It cannot be turned off on Opus 5.5, Sonnet 5.5, or Fable models.
- Agent teams use about 7x more tokens than standard sessions when teammates run in plan mode, since each teammate has its own context window.
- Background usage is small (typically under $0.04 per session), but long sessions climb because the full conversation is sent with every request, cache misses reprocess everything, and idle triggers (scheduled tasks, cross-session messages, goal check-ins, subagents, teammates) each resend full context.
- Cache lifetime is one hour on a subscription, five minutes once drawing on usage credits, and five minutes by default on an API key or cloud provider.
- `/compact` itself reads the whole conversation it summarizes, so compacting a large context is a large request; `/clear` costs nothing.

---

## Chunk heading
"Compact instructions: When you are using compact, please focus on test output and code changes" (the heading text appears twice in the source; the chunk gives no further body for it).

## Choose the right model
Sonnet handles most coding tasks well and costs less than Opus. Reserve Opus for complex architectural decisions or multi-step reasoning. Use `/model` to switch mid-session, or set a default in `/config`. A switch to Opus also applies to the subagents that inherit your session's model. For simple subagent tasks, specify `model: haiku` in the subagent configuration.

## Reduce MCP server overhead
- MCP tool definitions are deferred by default, so only tool names and server instructions enter context until Claude uses a specific tool. Run `/context` to see what's consuming space.
- **Prefer CLI tools** (`gh`, `aws`, `gcloud`, `sentry-cli`): more context-efficient than MCP servers, no per-tool listing; Claude runs them directly.
- **Disable unused servers:** run `/mcp` to see configured servers and disable those not in use.

## Install code intelligence plugins for typed languages
Plugins give precise symbol navigation instead of text search, reducing unnecessary file reads. One "go to definition" call replaces a grep plus reading several candidate files. Language servers also report type errors automatically after edits, so Claude catches mistakes without running a compiler.

## Offload processing to hooks and skills
- Hooks preprocess data before Claude sees it: grep for ERROR in a 10,000-line log and return only matching lines.
- A skill gives domain knowledge so Claude doesn't explore, e.g. a "codebase-overview" skill describing architecture, key directories, naming conventions.
- Example: a PreToolUse hook that filters test output to failures only.

settings.json (runs the hook before every Bash command):

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Bash",
        "hooks": [
          {
            "type": "command",
            "command": "~/.claude/hooks/filter-test-output.sh"
          }
        ]
      }
    ]
  }
}
```

Script setup: `mkdir -p ~/.claude/hooks`, save as `~/.claude/hooks/filter-test-output.sh`, then `chmod +x`. It checks whether the command is a test runner and rewrites it to show only failures:

```bash
#!/bin/bash
input=$(cat)
cmd=$(echo "$input" | jq -r '.tool_input.command')
# If running tests, filter to show only failures
if [[ "$cmd" =~ ^(npm test|pytest|go test) ]]; then
  filtered_cmd="$cmd 2>&1 | grep -A 5 -E '(FAIL|ERROR|error:)' | head -100"
  echo "$input" | jq --arg filtered "$filtered_cmd" \
    '{hookSpecificOutput: {hookEventName: "PreToolUse", permissionDecision: "allow", updatedInput: (.tool_input + {command: $filtered})}}'
else
  echo "{}"
fi
```

(Line breaks restored from the flattened source.) Verify: run `/hooks` and check it appears under PreToolUse, or start `claude --debug-file ./claude-debug.txt`, ask Claude to run `npm test`, and look for a "modified tool input keys" line listing `command` and the other Bash input fields.

## Move instructions from CLAUDE.md to skills
CLAUDE.md loads at session start, so detailed workflow instructions (PR reviews, database migrations) cost tokens even during unrelated work. Skills load only when invoked. Aim to keep CLAUDE.md under 200 lines, essentials only.

## Adjust extended thinking
- Enabled by default because it significantly improves complex planning and reasoning. Thinking tokens are billed as output tokens; the default budget can be tens of thousands of tokens per request depending on the model.
- For simpler tasks: lower effort with `/effort` or in `/model`, or disable thinking in `/config`.
- You can't turn off thinking on Opus 5.5, Sonnet 5.5, or the Fable models, which always use extended thinking.
- On fixed-budget models, set `MAX_THINKING_TOKENS`, e.g. `MAX_THINKING_TOKENS=8000`. Adaptive-reasoning models ignore nonzero budgets, so use effort levels there.

## Delegate verbose operations to subagents
Running tests, fetching docs, or processing logs can consume significant context. Delegate them so verbose output stays in the subagent's context and only a summary returns. The subagent's own requests still draw on your usage; to spend less, choose a smaller model for a subagent or run every subagent on one model.

## Manage agent team costs
Agent teams use approximately 7x more tokens than standard sessions when teammates run in plan mode, because each teammate keeps its own context window and runs as a separate Claude instance. Keep team tasks small and self-contained.

## Write specific prompts
Vague requests like "improve this codebase" trigger broad scanning. Specific ones like "add input validation to the login function in auth.ts" let Claude work with minimal file reads.

## Work efficiently on complex tasks
- **Use plan mode:** Shift+Tab to cycle to plan mode; Claude explores and proposes an approach for approval, preventing expensive re-work.
- **Course-correct early:** press Escape to stop; use `/rewind` or double-tap Escape to restore conversation and code to a checkpoint.
- **Give verification targets:** test cases, screenshots, expected output; Claude catches issues before you ask for fixes.
- **Test incrementally:** write one file, test it, continue.

## Background token usage
- Conversation summarization: background jobs summarizing previous conversations for `claude --resume`.
- Command processing: some commands like `/usage` may generate status-check requests.
- These consume a small amount (typically under $0.04 per session) even when idle.
- With prompt suggestions on, Claude Code sends a short request to the session's model after each response. It reuses the prompt cache (mostly cache reads plus a few output tokens) and is skipped when the account is close to or at its usage limit. Turn prompt suggestions off to stop it.

## Why usage climbs in a long session
A session open for hours can use far more plan limit than activity suggests, usually for one of these reasons:

| Cause | Mechanism |
|---|---|
| Long context | Full conversation sent with every request; each tool use sends another request with that batch of tool results. Cached history is re-read at the cached token rate, so a one-line question in an all-day session still draws usage for the whole conversation. |
| Cache misses | First message after a break longer than the cache lifetime reprocesses full context. Lifetime: one hour on a subscription, five minutes once drawing on usage credits; five minutes by default on an API key or cloud provider. Choose the TTL yourself to keep one hour on usage credits. On Pro and Max, resuming a large session after a long break offers to resume from a summary. |
| Scheduled tasks | Fire on their interval even while idle, sending full context each time. |
| Cross-session messages | Delivered as a new turn when this session is idle, sending full context. Set `crossSessionInbound` to `hold` to hold them. |
| Goal check-ins | While background work keeps a goal waiting, Claude Code starts idle turns sending full context. At most three idle check-ins per goal between your prompts (uncapped before v2.1.246). Turn off with `CLAUDE_CODE_GOAL_CHECKIN_MINUTES=0`. Requires v2.1.236+. |
| Subagents and workflows | Each subagent and each workflow-spawned agent sends its own requests on top of the main conversation's; the attribution breakdown shows the share. |
| Agent teammates | Each active teammate keeps consuming tokens until it exits. |
| Compaction | `/compact` reads the conversation it summarizes, so compacting a large context is itself a large request. `/clear` costs nothing for a fresh start. |

On Pro, Max, Team, or Enterprise, the `/usage` breakdown flags behaviors accounting for 10% or more of recent usage (e.g. long context, cache misses), each with a tip.

## Understanding changes in Claude Code behavior
Updates may change how features work, including cost reporting; run `claude --version`. For billing questions, contact Anthropic support via the in-product messenger:
- Subscription plans (Pro, Max, Team, Enterprise): sign in at claude.ai, click your initials (lower left), select Get help.
- Console (API) billing: sign in at platform.claude.com, click your initials, select Get help.

**Covers:** From the "Compact instructions" heading through "Choose the right model", MCP overhead, code intelligence plugins, hooks and skills, CLAUDE.md, extended thinking, subagents, agent teams, specific prompts, complex-task habits, background usage, long-session usage growth, and behavior changes/support (end of page).
