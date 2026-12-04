> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]

# Models, Tools and Permissions (frontmatter fields, skipped files, model choice)

**In one sentence:** This chunk finishes the subagent frontmatter field table (maxTurns through experimental), lists the five frontmatter problems that make Claude Code silently skip an agent file, and explains how the subagent's model is resolved (per-invocation parameter, frontmatter, `CLAUDE_CODE_SUBAGENT_MODEL`, main model) and forced, before starting the list of tools removed from every subagent.

## Key points

- `maxTurns` caps agentic turns; when the limit is hit, Claude Code returns the output marked as partial and Claude can resume the subagent (the partial marking needs v2.1.246+).
- `skills` injects the full skill content at startup, not just the description; `memory` takes scope `user`, `project` or `local` for cross-session learning; `mcpServers`, `hooks` and `initialPrompt` are ignored for plugin subagents.
- `omitClaudeMd: true` launches without user, project and local CLAUDE.md files (managed policy files still load, except for managed subagents); it needs v2.1.271+. `isolation: worktree` runs in a temporary git worktree branched by default from the default branch, cleaned up if no changes are made.
- `experimental.cacheTtl` (`5m` or `1h`) sets the prompt cache lifetime; it must be nested inside the `experimental` map, is ignored while the subscription uses usage credits (for `1h`), and needs v2.1.248+.
- A file in an agents directory is skipped silently if it has no name (treated as documentation), has an opening `---` that is not on line 1, has a name starting with `-` or containing `::`, has a name but no description, or has YAML that does not parse; use `--debug` to see the log.
- Model resolution order: per-invocation `model` parameter, then the definition's `model` frontmatter (`inherit` = main model), then `CLAUDE_CODE_SUBAGENT_MODEL`, then the main conversation's model. Before v2.1.251 the environment variable came first.
- Setting `CLAUDE_CODE_SUBAGENT_MODEL_FORCE=1` (v2.1.257+) together with `CLAUDE_CODE_SUBAGENT_MODEL` makes every subagent, teammate and workflow agent use that model, ignoring frontmatter `model` and blocking per-invocation models; forks and `model: inherit` skills still use the main model.
- If a requested model is blocked by the organization's `availableModels` allowlist, a family alias falls back to the newest allowed version of that family; anything else falls back to the inherited model, with a warning in interactive sessions.

---

## Remaining frontmatter fields

| Field | Required | Description |
|---|---|---|
| `maxTurns` | No | Maximum number of agentic turns before the subagent stops. At the limit, output is returned marked as partial and Claude can resume it. Partial marking needs v2.1.246+. |
| `skills` | No | Skills preloaded at startup; full content injected, not only the description. Subagents can still invoke unlisted project, user and plugin skills through the Skill tool. |
| `mcpServers` | No | Server name referencing a configured server (e.g. `"slack"`) or an inline definition with the server name as key and a full MCP config as value. Ignored for plugin subagents. |
| `hooks` | No | Lifecycle hooks scoped to this subagent. Ignored for plugin subagents. |
| `memory` | No | Persistent memory scope: `user`, `project` or `local`. Enables cross-session learning. |
| `background` | No | `true` keeps the subagent in the background even if Claude asks for foreground. Where fork mode is on, Claude Code already runs spawned subagents in the background. |
| `omitClaudeMd` | No | `true` launches without user, project and local CLAUDE.md; managed policy files still load, except for managed subagents. Ignored when the agent runs as the main session agent via `--agent` or the agent setting. Needs v2.1.271+. |
| `effort` | No | Overrides the session effort level; default inherits. Options: low, medium, high, xhigh, max (available levels depend on the model). |
| `isolation` | No | `worktree` runs in a temporary git worktree, an isolated copy branched by default from your default branch rather than the parent session's HEAD; auto-cleaned if no changes. |
| `color` | No | Display color in the task list and transcript: red, blue, green, yellow, purple, orange, pink, cyan. |
| `initialPrompt` | No | Auto-submitted as the first user turn when the agent runs as the main session agent (via `--agent` or the agent setting). Commands and skills are processed. Prepended to any user prompt. Ignored for plugin subagents. |
| `experimental` | No | Map of experimental options. `cacheTtl` = `5m` or `1h` chooses prompt cache lifetime for this subagent's requests. Other values ignored; `1h` ignored while the subscription uses usage credits; read only from subagent files. Needs v2.1.248+. |

"Write cacheTtl inside the experimental map, not at the top level of the frontmatter." Example:

```
---
name: repo-auditor
description: Audits a large repository and reports what it finds
experimental:
  cacheTtl: 1h
---
```

## Subagent files Claude Code skips

Claude Code skips a file in a project, user or managed agents directory (or one under a directory added with `--add-dir`), without reporting it in the session, when the frontmatter has any of these problems:

| Problem | Result |
|---|---|
| No `name` | Treated as documentation kept beside your agents. |
| Opening `---` is not the file's first line | Read as having no frontmatter; treated as documentation. |
| `name` starts with `-` or contains `::` | Skipped; error written to the debug log. |
| `name` but no `description` | Skipped; reason written to the debug log. |
| YAML that does not parse | No fields read; skipped; parse error written to the debug log. |

- To see the debug log, run Claude Code with `--debug`.
- A plugin subagent whose frontmatter has no name or does not parse still loads, under its filename.
- To find files whose frontmatter does not parse, run `claude plugin validate` against the directory (e.g. `.claude/agents` or `~/.claude/agents`). It checks only the named directory and does not flag a file that parses but has no name. Needs v2.1.233+.

## Choose a model

The `model` field accepts:

- **Model alias:** `sonnet`, `opus`, `haiku` or `fable`.
- **Full model ID:** such as `claude-opus-5-5` or `claude-sonnet-5`; same values as the `--model` flag.
- **`inherit`:** the same model as the main conversation.

Claude can also pass a `model` parameter for a specific invocation. Resolution order:

1. The per-invocation `model` parameter
2. The definition's `model` frontmatter (`inherit` selects the main conversation's model)
3. The `CLAUDE_CODE_SUBAGENT_MODEL` environment variable (alias or model ID)
4. The main conversation's model

Family alias exception: in two cases an alias such as `opus` resolves to the main conversation's model instead of the version the alias points to:

- The main model belongs to that family: the subagent runs on the main model's exact version, including any `[1m]` suffix, so it gets the same extended context window.
- Claude Code cannot tell the main model's family on a non-Anthropic-API provider (e.g. an unresolved application inference profile ARN on Amazon Bedrock). This covers only the `opus` alias and does not apply when `ANTHROPIC_DEFAULT_OPUS_MODEL` is set.

Other notes:

- An alias in `CLAUDE_CODE_SUBAGENT_MODEL` always resolves to the version the alias points to, even when it names the main model's family.
- `CLAUDE_CODE_SUBAGENT_MODEL` by itself does not change the model of the built-in Explore and Plan subagents (see "Run every subagent on one model").
- Before v2.1.251, `CLAUDE_CODE_SUBAGENT_MODEL` came first and overrode both the per-invocation parameter and frontmatter, including `model: inherit`.
- Setting the variable to `inherit` equals leaving it unset. Before v2.1.196 that value forced the main model and ignored other sources.

### Allowlist substitution

Values are checked against the organization's `availableModels` allowlist. For a blocked value:

- A family alias such as `opus` runs on the newest version of that family the allowlist permits, following the same rules and provider scope as `/model`. Before v2.1.222, a blocked family alias ran on the inherited model.
- Any other blocked value, a provider where substitution does not operate, or an allowlist permitting no version of the family: the subagent runs on the inherited model. If `CLAUDE_CODE_SUBAGENT_MODEL` is set, that model is tried first under the same rules.
- Interactive sessions show a warning naming the requested model and the model actually used.

### Checking and inheriting

- Run `/tasks` to see which model a subagent runs on; the row also shows effort when the definition (or the skill it forked from) sets it. Needs v2.1.242+.
- A per-invocation `model` also applies when the subagent is resumed or sent a follow-up (before v2.1.211, resuming reverted to the definition's model or the main model).
- As of v2.1.198 subagents inherit the main conversation's extended thinking configuration (on stays on, off stays off). There is no per-subagent thinking setting. Before v2.1.198 thinking was disabled for subagents.

## Run every subagent on one model

`CLAUDE_CODE_SUBAGENT_MODEL` is only a default, so a definition's model or a model Claude passes still wins. To apply one model to every subagent, teammate and workflow agent, also set `CLAUDE_CODE_SUBAGENT_MODEL_FORCE` to `1` (v2.1.257+).

- Both set: subagents run on the model in `CLAUDE_CODE_SUBAGENT_MODEL`.
- Only `_FORCE` set: subagents run on the main model, except the built-in Explore subagent, which runs on the model listed for it under Built-in subagents.

Example (every subagent on Haiku), in the `env` block of a settings file:

```json
{
  "env": {
    "CLAUDE_CODE_SUBAGENT_MODEL": "haiku",
    "CLAUDE_CODE_SUBAGENT_MODEL_FORCE": "1"
  }
}
```

Check with `/tasks` while a subagent runs. While `_FORCE` is on, the `model` field in definitions is ignored and Claude cannot pass a model when starting a subagent. These still run on the main model: a fork, and a skill that runs in a subagent with `model: inherit`.

## Control subagent capabilities

Capabilities are controlled through tool access, permission modes and conditional rules.

### Available tools

Subagents inherit the built-in and MCP tools of the main conversation, narrowed by two filters: the first removes a short list of tools from every subagent; the second reduces the built-in tool set for background subagents (the default). On macOS, Linux and WSL a subagent can also receive Glob and Grep when the main conversation lacks them (see Glob tool behavior). Forks skip both filters and get the main conversation's exact tool pool.

The first filter removes these tools, even when listed in the `tools` field:

- `Agent`, when the subagent is at the depth limit (in a fork the tool stays listed but returns an error instead of spawning)
- `AskUserQuestion`
- `EndConversation` (can end only the main conversation)
- `EnterPlanMode`
- `ExitPlanMode`, unless the subagent's `permissionMode` is `plan`
- `ScheduleWakeup`
- `WaitForMcpServers`
- `Workflow`

**Covers:** the `maxTurns` field row through the first-filter tool list (frontmatter fields, skipped files, Choose a model, Run every subagent on one model, Available tools)
