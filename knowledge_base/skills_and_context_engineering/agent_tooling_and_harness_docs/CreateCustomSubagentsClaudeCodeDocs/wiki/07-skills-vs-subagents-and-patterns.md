> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Skills vs Subagents, Nesting, Limits, and Context
**In one sentence:** Use Skills for reusable workflows in the main context, and otherwise tune subagents through nesting depth (default three layers), a 20-subagent concurrency cap, a fresh isolated startup context, and resume via SendMessage.

## Key points
- Skills are for reusable prompts or workflows that run in the main conversation context; subagents run in isolated context. For a question about something already in the conversation, `/btw` sees the full context but has no tool access, and its answer isn't added to history.
- Subagents can spawn subagents by default, up to three layers below the main conversation. At the depth limit, the Agent tool is withheld from every subagent except a fork, whose Agent tool returns an error instead of spawning. `CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH` changes the limit (`2` caps at two layers, `1` turns nesting off).
- Concurrency is limited separately: by default, with 20 subagents running, spawning another fails with `Concurrent subagent limit reached` (Claude is told not to retry). `CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS` changes it (v2.1.217+); ultracode sessions are exempt; there is no cap on total subagents per session.
- A non-fork subagent starts with a fresh context: its system prompt, the delegation task message, CLAUDE.md files, git status, preloaded skills, and (v2.1.206+) a sibling roster. It does not get your conversation history, invoked skills, or files already read.
- Not passed to a non-fork subagent: output style, the main conversation's auto memory, and the parent's context window size (the window is sized by the subagent's own model).
- Each invocation creates a new instance; to continue work, Claude resumes the subagent via SendMessage (with agent ID or name), and the resumed subagent keeps its full conversation history. Built-in Explore and Plan are one-shot and can't be resumed.
- Agent messages never count as your approval of a permission prompt and can't change a subagent's permissions, CLAUDE.md, or configuration.
- Transcripts live at `~/.claude/projects/{project}/{sessionId}/subagents/agent-{agentId}.jsonl`, survive main-conversation compaction, and are deleted after `cleanupPeriodDays` (30 by default).

---

## Consider Skills instead when you want
Skills suit "reusable prompts or workflows that run in the main conversation context rather than isolated subagent context." For a question about something already in your conversation, use `/btw`: "It sees your full context but has no tool access, and the answer isn't added to history."

## Let subagents spawn their own subagents
- Default: a subagent can spawn subagents, up to three layers below the main conversation.
- At the depth limit, Claude Code withholds the Agent tool from every subagent except a fork, so the subagent does its delegated work itself and returns one summary. A fork at the limit keeps Agent in its inherited tool list, but the tool errors instead of spawning.
- Good fit: a delegated task that itself splits into parallel subtasks, e.g. a reviewer subagent that dispatches a verifier per finding.
- Interactive session: only the top-level subagent's summary returns to you; a subagent that launches background subagents waits for their results. Non-interactive mode and the Agent SDK: the launcher doesn't wait, so a nested background subagent finishing after its launcher ended reports to the main conversation.
- Setting, in `settings.json`:

```json
{ "env": { "CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH": "2" } }
```

With `2`, subagents can delegate to a second layer, which can't delegate further. `1` turns nesting off.
- A nested subagent is configured like a top-level one and resolves from the same scopes. To stop one from spawning (e.g. a read-only reviewer), omit Agent from its tools list or add it to `disallowedTools`.
- The terminal subagent panel shows nested subagents as a tree, marking rows with descendants with a `(+N)` count; opening a row shows siblings and direct children with a path back to main.

| Versions | Nesting default |
|---|---|
| v2.1.172 – v2.1.216 | Nest by default, up to five layers; limit couldn't be changed |
| v2.1.217 – v2.1.218 | Default limit one (no nesting unless raised) |
| v2.1.219+ | Default raised to three |

## Concurrent subagent limit
- Two separate limits, each with its own variable: concurrency (this one) and nesting depth.
- Default: at 20 running subagents, spawning another with the Agent tool fails with `Concurrent subagent limit reached`; spawning works again once the count drops below the limit. Set `CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS` to any positive whole number. Requires v2.1.217+.
- The limit blocks only subagents Claude spawns with the Agent tool, but other runs use the same slots:
  - An in-session fork started with `/subtask` takes a slot while running and is never blocked.
  - Resuming a finished subagent takes a fresh slot without checking the limit, so resumes can push the count past it.
  - Workflow agents and agent team teammates follow their own limits.

## Manage subagent context
### What loads at startup
A non-fork subagent has a fresh, isolated context window; a fork inherits the parent conversation instead.

| Item | Detail |
|---|---|
| System prompt | The agent's own prompt plus environment details; not the Claude Code system prompt |
| Task message | The delegation prompt Claude writes |
| CLAUDE.md files | Whole hierarchy (`~/.claude/CLAUDE.md`, project rules, `CLAUDE.local.md`, managed policy, AGENTS.md). Explore and Plan skip it. `omitClaudeMd` loads only managed policy files (or none if the definition comes from managed settings) |
| Git status | Snapshot at start; absent outside a Git repo or if turned off (`includeGitInstructions`). Explore and Plan always skip it |
| Preloaded skills | Full content of skills in the agent's `skills` field; built-ins preload none |
| Sibling roster | Reminder listing main and other named agents (valid `to` values for SendMessage); v2.1.206+; only if the subagent has SendMessage and another agent is named; snapshot at start |

- Set `omitClaudeMd: true` in frontmatter or `--agents` JSON to skip user/project/local CLAUDE.md. The main conversation still has full CLAUDE.md when reading results; a must-have rule (e.g. "ignore the vendor/ directory") should be restated in the delegation prompt.
- You can't change which subagents receive git status; only Explore and Plan skip it.
- Never reaches a non-fork subagent: output style (except in a fork), auto memory (use the `memory` field for its own), and the parent's context window size.

### Resume subagents
- Each invocation is a new instance; ask Claude to resume to continue. Resumed subagents keep full history, including tool calls, results, reasoning, and results from background subagents they spawned.
- Completion gives Claude an agent ID. Explore and Plan are one-shot with no ID. At `maxTurns`, output is marked partial and (if an ID exists) the result notes Claude can message the subagent to continue.
- Claude resumes via SendMessage (`to` = agent ID or name). SendMessage doesn't need agent teams (only structured messages like `shutdown_request` and `plan_approval_response` do), and can also message your other Claude Code sessions when cross-session messaging is enabled.

Example from the docs:

```
Use the code-reviewer subagent to review the authentication module
[Agent completes]
Continue that code review and now analyze the authorization logic
[Claude resumes the subagent with full context from previous conversation]
```

- Messaging a completed (or TaskStop-stopped, once exited) subagent resumes it in the background, keeps the original tool set, and can reuse the warmed prompt cache. If a subagent resumes its launcher, the resumed agent reports back to that subagent, which waits for it.
- A subagent you stopped yourself (`x` in `/tasks`, or SDK `stop_task`) doesn't auto-resume; Claude's message is refused as cancelled. While its row is in the panel, typing into its transcript resumes it, after which Claude's messages can auto-resume it again.
- Resuming starts a new run under the same ID, so it shows as running again (before v2.1.205 it kept the old failed/completed status).
- SendMessage refuses a name now held by a newer agent and reports who has it; Claude can use the agent ID instead. The check is per conversation and resets on `/clear`.
- Messages from the launching agent are normal task direction, including mid-task corrections, but no agent message counts as approval for a permission prompt or can change permissions, CLAUDE.md, or configuration.
- Transcripts: `~/.claude/projects/{project}/{sessionId}/subagents/agent-{agentId}.jsonl`. They are unaffected by main-conversation compaction, persist within a session (resumable after restart by resuming the session), and are deleted after `cleanupPeriodDays` (30 days default).

### Auto-compaction
The chunk ends at this heading; its body appears in the next chunk.

**Covers:** "Consider Skills instead when you want" through the start of the "Auto-compaction" heading (nesting, concurrency limit, startup context, resume).
