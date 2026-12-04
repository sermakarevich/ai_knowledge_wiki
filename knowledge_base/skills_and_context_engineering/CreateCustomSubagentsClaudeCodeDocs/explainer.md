> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Create custom subagents - Claude Code Docs — In Plain Language

## What is this about?

Claude Code is an AI coding assistant that works in a chat-like session. This page of the docs explains **subagents**: small helper assistants that Claude can hand a job to.

Think of a busy manager with a team of assistants. The manager says, "Go read all the logs and tell me what broke." The assistant reads thousands of lines, then comes back with a short note. The manager never has to read the logs.

A subagent works like that assistant:

- It has its **own workspace** (its own "context window", the model's short-term memory).
- It has its **own instructions** (a system prompt).
- It has its **own list of allowed tools** and its own permission rules.
- When it finishes, it returns only a **summary** to the main conversation.

Claude Code comes with some built-in helpers:

- **Explore**: reads and searches code, but cannot change anything.
- **Plan**: researches before you approve a plan.
- **General-purpose**: can do multi-step work, including edits.

The page mostly teaches you to build your own. A custom subagent is just a text file (Markdown) with a short settings header (YAML "frontmatter") on top.

## Why does it matter?

- **Your main chat stays clean.** Search results, logs and file dumps stay in the helper's workspace. The model has less clutter to wade through, and that helps it stay focused.
- **Safety by design.** You can give a helper only the tools it needs. A "code reviewer" can read but not edit. A "database reader" can look but not write.
- **Repeatable teamwork.** Save a helper in a project folder and check it into version control. Everyone on the team gets the same reviewer or debugger.
- **Cost and speed.** You can run a helper on a cheaper or faster model. Helpers can also work in parallel. They are not free, though: each one uses its own tokens and counts toward the same usage limits.

## How does it work?

**1. A helper is a file.**
Put a Markdown file in `.claude/agents/` (this project only) or `~/.claude/agents/` (all your projects). The header needs just two fields: `name` and `description`. The body is the helper's instructions.

**2. Claude picks helpers by reading descriptions.**
It matches your request to each helper's `description`. Writing "use proactively" there nudges Claude to delegate more. If all descriptions together pass 15,000 tokens, you get a startup warning, so keep them short and put the detail in the body.

You can also force the choice:

1. Ask in plain language, and Claude decides.
2. @-mention a helper, which guarantees it runs for that task.
3. Start the whole session as that helper with `claude --agent <name>`.

**3. Where the file lives decides who wins.**
If two helpers share a name, the higher-priority place wins. From strongest to weakest:

1. Managed (company) settings
2. The `--agents` command-line flag
3. The project folder
4. Your user folder
5. Plugins

**4. You narrow what a helper can do.**

- `tools` is an allowlist and `disallowedTools` is a denylist.
- Whole tool servers (MCP) can be granted or blocked.
- `permissionMode` sets how it asks for approval.
- `model` picks which AI model it uses.
- Broken files are skipped **silently**, for example a missing description or a bad header. Run with `--debug` to see why.

**5. Extras you can switch on.**

- **Memory:** a folder where the helper keeps notes across sessions.
- **Skills:** preloaded know-how.
- **Hooks:** small scripts that run at set moments, such as before a tool is used.
- **Worktree isolation:** the helper works on a separate copy of the repo.

**6. A helper starts nearly blank.**
It gets its own prompt, your task message, CLAUDE.md files and git status. It does **not** get your chat history. Claude can later resume the same helper with `SendMessage`.

**7. Limits.**

- Helpers can start helpers, up to three layers deep.
- At most 20 run at once by default.
- Long jobs are compacted (summarised) automatically, just like the main chat.

**8. Forks are a special kind.**
A fork copies the whole conversation and works in the background. It reuses the parent's cached prompt, so it is cheaper than a fresh helper. Start one with `/subtask`.

**9. Guardrails beyond the prompt.**
The docs' example is a read-only database helper. Its prompt says "never write." A tiny hook script also blocks words like `INSERT`, `DROP` and `DELETE`, and exits with code 2 to stop the action. The prompt is a request. The hook enforces it.

## Where can this be used?

- **Code review:** a read-only reviewer that checks each change.
- **Debugging:** a helper that reads logs and tests and reports only the cause.
- **Data work:** a helper that runs queries and summarises results, with a hook that blocks writes.
- **Big research:** several helpers study separate areas of a codebase in parallel, and each returns a short report.
- **Team standards:** project-level helpers in version control, so everyone works the same way.
- **Company control:** managed settings can force or block certain helpers, and deny rules can switch built-in ones off.
- **Automation:** non-interactive runs and the Agent SDK can define helpers on the fly with `--agents`.

**When not to use a subagent:**

- Back-and-forth work where you keep refining the result.
- Tasks that share a lot of context with the main chat.
- Quick, small edits.
- Anything where waiting for a helper would slow you down.

In those cases, stay in the main conversation. For a reusable prompt or workflow that should run inside the main chat, use a Skill instead.

## Conclusions & takeaways

1. A subagent is a helper with its own memory, instructions and permissions. It returns only a summary.
2. Making one is easy: a Markdown file with a name, a description and instructions.
3. The **description** is how Claude decides when to use it. Write it clearly and keep it short.
4. Give each helper the minimum tools it needs. This is the main safety lever.
5. Do not rely on a prompt alone for safety. Back it up with hooks or permission rules.
6. Helpers are not free. Parallel runs cost tokens, and their results still land in your main context.
7. Expect quiet failures. A file with a bad header is skipped without any error, and a brand-new agents folder needs a restart.
8. Use the main chat for iterative work, Skills for reusable workflows, subagents for noisy or self-contained jobs, and forks when the helper needs your full context.
9. Many features depend on the Claude Code version, so check the version notes when something does not work.

## Jargon decoder

| Term | Plain meaning |
|---|---|
| Subagent | A helper assistant with its own workspace, instructions and tools that reports back a summary. |
| Context window | The model's short-term memory for one conversation. When it fills up with clutter, quality drops. |
| System prompt | The standing instructions that tell the helper who it is and how to behave. |
| Frontmatter | The short settings block at the top of the file (name, description, tools, model). |
| MCP server | An add-on that gives the AI extra tools, such as a database or a web service. |
| Hook | A small script that runs at a set moment, such as before a tool is used, and can block the action. |
| Exit code 2 | The signal a hook sends to say "stop, this is not allowed." |
| Fork | A helper that starts with a copy of your whole conversation and works in the background. |
| Compaction | Automatic summarising of a long conversation so it fits in memory again. |
| Worktree | A separate checked-out copy of your repository, so a helper can edit safely. |
| Prompt cache | Stored, already-processed instructions that make repeat requests cheaper and faster. |
| Skill | A reusable set of instructions that runs in the main chat, not in an isolated helper. |
