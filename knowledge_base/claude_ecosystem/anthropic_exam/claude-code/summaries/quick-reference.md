# Claude Code 101 — one-page reference

*The distinctions the course and its quiz turn on. For understanding, read
[`00-course-summary.md`](00-course-summary.md); this page is for retrieval drills.*

---

## Claude Code vs Claude.ai

| | Claude.ai | Claude Code |
|---|---|---|
| Access | No access to your files or terminal | Files, terminal, whole codebase |
| Mode | Text in, text out | **Agent**: acts, verifies, loops |
| Your job | Prompt and copy | **Manage**: context, permissions, review |

**Agent** = software that interacts with its environment and takes actions to reach a defined goal;
mechanically an LLM in a loop with access to tools.

---

## The agentic loop

```
prompt → gather context → take action → verify result → done? → next prompt
             ↑                                  ↓ no
             └────────────── loop ──────────────┘
```

You can interrupt, steer, or add context at any point.

---

## Permission modes (`Shift + Tab` cycles)

| Mode | Edits files | Runs commands | Use when |
|---|---|---|---|
| **Manual** (default) | asks each time | asks each time | learning / risky work |
| **Auto-accept** | auto | auto for `mkdir`/`mv`/`rm`; **others still ask** | scoped task, want speed + a shell gate |
| **Plan mode** | **never** | yes, for exploration | complex change, safe review, agree first |
| **Auto mode** | auto | auto, while a **background classifier** screens for irreversible/destructive/out-of-scope actions | long routine work |

Starting mode depends on version + settings. All configurable in `settings.json`.

---

## Context commands — the classic confusion

| Command | Keeps | Use when |
|---|---|---|
| `/compact` | A **summary** of the work so far | Mid-feature, near the limit, must continue |
| `/clear` | **Nothing** | Starting a **new** feature (avoid bias) |
| `/context` | — (diagnostic) | Something feels bloated; see what dominates |

Compaction happens **automatically** at the limit and can lose detail. Be specific: a vague prompt costs
**more** context than a clear one.

---

## The five customization features — the other classic confusion

| Feature | What it is | Loads | Trigger | Guarantee |
|---|---|---|---|---|
| **CLAUDE.md** | Project/user memory file | **Always**, appended to prompt | automatic | advisory |
| **Skill** | Folder + `SKILL.md` (description = trigger) | name + description only; body on demand | automatic on match | advisory |
| **Subagent** | Separate agent, own window + system prompt | only a **summary** returns | Claude delegates / you ask | isolated |
| **Hook** | Command at a lifecycle event | not context | event fires | **deterministic** |
| **MCP** | Open standard → external tools/data | tool names/instructions; full defs on demand | Claude decides | advisory |

**Choose by question:**

- Always true about the project? → **CLAUDE.md**
- Task-specific know-how, applied automatically? → **Skill**
- Need the answer, not the journey? → **Subagent**
- Must happen every time, no exceptions? → **Hook**
- Need data/tools outside the repo? → **MCP**
- You want to type a command to run it? → **Slash command**

---

## Where CLAUDE.md and skills live

| | Project-level | User-level |
|---|---|---|
| **CLAUDE.md** | repo root — commit it, team shares it | config folder — you, all projects |
| **Skills** | `.claude/skills` in repo — anyone who clones gets them | `~/.claude/skills` — your preferences |
| **Subagents** | `.claude/agents/` | `~/.claude/agents/` |
| **MCP** | `.mcp.json` (project scope, committed) | user scope | 

Local scope = this project, just you. Restart Claude Code after adding an agents folder or a hook.

---

## Hooks cheat sheet

`settings.json` → event + optional matcher + command.

| Event | Fires |
|---|---|
| `PreToolUse` | before a tool call |
| `PostToolUse` | after a tool call completes |
| `UserPromptSubmit` | on prompt submit, before Claude processes it |
| `Notification` | when Claude notifies |
| `Stop` | when Claude finishes responding |

| Exit code | Effect |
|---|---|
| `0` | proceed |
| `2` | **block**; stderr fed back to Claude as feedback |
| other | non-blocking error, shown to you |

Common: `PostToolUse` + matcher `"Edit|Write"` → run the formatter by file extension. `/hooks` is
**read-only** (view only). Team sharing: `.claude/settings.json` + `CLAUDE_PROJECT_DIR`.

---

## Reviewing a change

| Command | Gives you | Needs |
|---|---|---|
| `/diff` | Interactive diff of uncommitted changes, per turn | **git** |
| `/code-review` | A review from a **clean context**; reports, edits nothing | **git** |
| `/rewind` (`Esc` `Esc`) | Restore code **and** conversation to a chosen prompt | — |

Effort: `/code-review low` (high-confidence only) vs `/code-review high` (wider, may include uncertain);
remembered until changed. **Not** rolled back by `/rewind`: files changed by shell commands Claude ran.

**Look for:** changes you didn't ask for · tests that got weaker · new packages / hard-coded values.

**Triage:** **fix now** (ask for the fix *and* evidence) · **ask why** (quote it back) · **leave it** (batch).

---

## MCP scopes

| Scope | Reach | Shared |
|---|---|---|
| Local | this project, you | no |
| User | all your projects | no |
| Project | `.mcp.json` in repo | **yes** |

Add: `claude mcp add`. Types: **HTTP** (remote) vs **stdio** (local). Inspect/disable: `/mcp`.
Context savers: prefer a CLI (`gh`, `aws`) · pair the server with a Skill · tool search is on by default.

---

## Surfaces

| Surface | Best for | Constraint |
|---|---|---|
| **Terminal** | newest features (ship first) | — |
| **VS Code / JetBrains** | Claude inside the editor | — |
| **Desktop** ("Code" tab) | background work, cloud env | — |
| **Web** (`claude.ai/code`) | remote work | **GitHub repos only** |

Installs: `curl` (macOS/Linux/WSL) or PowerShell/CMD `curl` (Windows) **auto-update**; **Homebrew and
winget do not**. Access = the directory you launch in **and all subfolders**.

---

## The four-step workflow

```
EXPLORE → PLAN → CODE → COMMIT
   (plan mode does the first two)
```

Make **success criteria** explicit · add tools (Claude in Chrome for UI) · give it a trustworthy **test
suite** · then a **subagent reviewer** and a commit message in your style.
