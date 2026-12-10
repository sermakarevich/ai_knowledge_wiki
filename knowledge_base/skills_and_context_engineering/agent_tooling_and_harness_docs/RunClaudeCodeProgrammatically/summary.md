# Run Claude Code programmatically - Claude Code Docs

**Article:** [Run Claude Code programmatically - Claude Code Docs](https://code.claude.com/docs/en/headless) — Anthropic, Claude Code Docs, 2026-10-05

## Human Readable TL;DR

Normally you chat with Claude Code like you chat with a colleague across a desk. This page explains how to turn Claude into a machine in a factory line instead: you feed it a request through a command (`claude -p`), and it hands back an answer that other programs can read. Think of "bare mode" as sending a worker in with only a sealed toolbox, so they behave the same on every machine, and of the permission flags as a pre-signed checklist that says what the worker may do when nobody is around to approve. You can also keep one conversation going across many calls by saving a "ticket number" (the session ID) and showing it later.

## TL;DR

The Claude Code docs page on headless use describes how to run Claude Code non-interactively with `claude -p`, using the same tools, agent loop and context management as the Agent SDK. Output can be plain text, JSON (with `.result` or schema-validated `.structured_output`), or a live `stream-json` event stream. `--bare` makes runs reproducible by skipping hooks, skills, plugins, MCP servers, memory and CLAUDE.md, but it requires `ANTHROPIC_API_KEY`. Unattended runs are controlled with `--allowedTools`, `--permission-mode` (`auto`, `dontAsk`, `acceptEdits`) and `--permission-prompts none`. Conversations continue with `--continue` or `--resume <session_id | .jsonl path>`.

---

## Problem & Motivation

Claude Code is built for interactive use, but teams want it inside scripts, build steps and CI/CD pipelines, where nobody can answer a prompt, read a terminal, or trust that a teammate's local setup matches the server. Without care, a non-interactive run inherits whatever hooks, MCP servers and settings happen to exist in the working directory or home folder, and it may even run project hooks in a folder that was never trusted. The page tackles this by giving scripters a predictable command-line surface: clear exit codes, parseable output, explicit permissions, and well-defined behavior at shutdown.

## Main Original Ideas

1. **Print mode (`claude -p`).** Adding `-p` turns any `claude` command into a one-shot, non-interactive call that can take piped input (capped at 10MB), be wired into an npm script as a "typo linter" over `git diff`, or be chained in shell pipelines. The Agent SDK exposes the same engine as a CLI and as Python and TypeScript packages, which add tool approval callbacks and native message objects.

2. **Bare mode for reproducibility.** `--bare` skips auto-discovery of hooks, skills, commands, subagents, plugins, MCP servers, auto memory and CLAUDE.md, and also drops system reminders and background tasks. Context is then added only through explicit flags such as `--append-system-prompt`, `--settings`, `--mcp-config`, `--agents` and `--plugin-dir`. It never reads OAuth or keychain credentials, so an API key is required. The docs call it the recommended mode for scripts and say it will become the default for `-p`.

3. **Three output formats.** `text` is the default, `json` returns the result plus session ID and cost metadata, and `stream-json` emits newline-delimited events for live streaming. Adding `--json-schema` puts validated data in `structured_output`; the `format` keyword in a schema is accepted but not enforced.

4. **Event-based observability.** The stream carries `system/init` (model, tools, plugins, MCP servers), `system/api_retry` (attempt, delay, error category) and `system/plugin_install` events. Subagent messages are tagged with `parent_tool_use_id`, so the nesting tree can be rebuilt, and `--forward-subagent-text` also shows their text and thinking.

5. **Fail-safe CI gates.** Plugins or MCP servers that fail to load do not stop the run, so the init event reports them in `plugin_errors` and `mcp_server_errors`. A CI job can fail when either array is non-empty, because the keys are omitted when everything loaded.

6. **Layered permission control for unattended runs.** `--allowedTools` uses permission-rule syntax with prefix matching (`Bash(git diff *)`; the space before `*` matters). The permission modes set a baseline: `auto` uses a classifier, `dontAsk` denies anything that would prompt, and `acceptEdits` allows file edits and basic filesystem commands. `--permission-prompts none` denies unresolved requests, tells Claude not to retry, removes tools that need a person, and lists denials in `permission_denials`.

7. **Session continuity.** `--continue` picks up the most recent conversation, while `--resume` takes a session ID (found in any project on the machine since v2.1.223) or the absolute path of a `.jsonl` transcript.

## Key Findings

The page is documentation, so its findings are behaviors rather than experiments. A zero exit code means success, but failures inside a run, such as missing authentication, show up as the result on stdout, and invalid flags are reported on stderr. A background Bash task is killed about five seconds after the final result, while a background subagent keeps `-p` open up to a 10-minute idle-wait cap (`CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS`). SIGTERM gives exit code 143 and records no result for the unfinished turn, so SIGINT or the SDK's `interrupt()` is the clean way to stop. Cost figures in JSON output are client-side estimates that may differ from the real bill. Invalid MCP config entries are skipped silently when stderr is captured, so only `mcp_server_errors` reveals them. Many details are version-gated (for example `--permission-prompts none` needs v2.1.259+, `mcp_server_errors` needs v2.1.219+), and several earlier bugs are noted as fixed, such as invalid schemas being ignored before v2.1.205.

## Suggestions & Future Directions

The docs advise using `--bare` in CI and scripts and passing an explicit permission mode instead of relying on the built-in starting mode, which may be `auto`. For stricter pipelines they suggest `dontAsk` or `--permission-prompts none`, plus gating on init-event error fields. Inputs larger than 10MB should be written to a file and referenced by path. Stated future direction: `--bare` will become the default for `-p`. Next steps point to the Agent SDK quickstart, the CLI reference, GitHub Actions and GitLab CI/CD.

## Authors & Institutions

Published by Anthropic as part of the official Claude Code documentation (code.claude.com). No individual authors are named in the source.
