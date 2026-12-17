# Claude Code 101 — the course in one document

**Scope.** Anthropic's *Claude Code 101* is a 12-lesson, ~34-minute-video introductory course on
Claude Code, the agentic coding tool. It is aimed at developers entering software engineering who want
AI-assisted workflows, and at experienced engineers who have not yet used a coding agent. Prerequisites:
basic familiarity with a code editor and the command line, plus a Claude account (Pro, Max, Team or
Enterprise) or an API key. It is not a course on writing code, and it is not a course on git — it is a
course on **how to drive an agent that edits your repository**. Version covered: the Skilljar / Claude
Academy release as published in October 2026.

---

## 1. The thesis, before the vocabulary

Most people use an AI coding tool like a chat window: paste in the problem, take the code it hands
back. That works for snippets and fails for real work, because the model never sees your repository,
never runs anything, and never checks whether it was right.

Claude Code closes that loop. It sits **in your terminal, in your project directory**, with permission
to read files, edit them, and run commands. So the skill being taught changes: it is no longer "write a
good prompt and copy the result", it is **manage an agent** — give it the right context, keep it on a
leash you are comfortable with, and review what it produced before you keep it. Every lesson is an
instance of one of those three jobs.

The course states its single most important takeaway explicitly: if you remember one process, remember
**explore → plan → code → commit**. Jumping straight to "write the code" is what produces the endless
course-correcting people associate with AI coding.

---

## 2. What Claude Code is

**Claude Code** is an agentic coding tool that understands your codebase, edits files, runs commands and
integrates with your developer tools. It is the same underlying model as Claude.ai in a different body:
Claude.ai cannot reach your files, so you copy and paste; Claude Code has direct access, so it does the
work itself.

The defining property is that it is an **AI agent**: software that can interact with its environment
and perform actions to reach a defined goal — mechanically, a large language model running in a loop in
real time, with access to tools, external services, and other agents. A chat assistant takes text and
returns text. An agent takes text, **decides to act**, and uses the result to decide what to do next.

### The agentic loop

The mental model everything else rests on. Five steps, repeated:

1. You enter a prompt.
2. Claude gathers the context it needs by talking to the model, which returns text or a **tool call**
   Claude Code can execute.
3. It takes action — edits a file, runs a command, searches the web.
4. It **verifies** the result and judges whether it achieves what your prompt asked for.
5. If yes, it stops and waits for your next prompt. If no, it loops — gather, act, verify — until the
   result is complete and verifiable.

At any point you can interrupt, steer, or add context. The loop, not the message, is the unit of work.

### The four ingredients

| Ingredient | What it is | Why it matters |
|---|---|---|
| **The loop** | Gather → act → verify, repeated | Work continues without you typing; you supervise instead of dictating |
| **Context window** | How much conversation, file content and command output Claude can hold | Finite; how you fill it decides quality |
| **Tools** | Capabilities the model can invoke: read a file, search the web, run a command | What turns "text out" into "work done" |
| **Permissions** | Modes controlling what Claude may do without asking | Your safety dial — the course's most practical lesson |

Tools matter because Claude uses semantic understanding to decide *when* to call one and how to read
its output. That is the difference between an assistant that suggests a `grep` and one that runs it,
reads the hits, and opens the right file.

---

## 3. Where you run it, and which surface to choose

| Surface | How to get it | Best for |
|---|---|---|
| **Terminal** (macOS, Linux, WSL) | `curl` install, or `brew install` (no auto-update) | Staying on the cutting edge — **features ship here first** |
| **Terminal** (Windows) | PowerShell `Invoke-RestMethod`, CMD `curl`, or `winget` (no auto-update) | The same, on Windows |
| **VS Code** | Extensions panel → "Claude Code" by Anthropic (blue check); restart; `Cmd/Ctrl+Shift+P` → "Claude Code: Open in New Tab" | Claude intertwined with your editor; can opt out of the UI for the terminal experience |
| **JetBrains IDEs** | JetBrains Marketplace → Claude Code plugin → restart → click the Claude logo | The same, for JetBrains |
| **Claude Desktop** | The **Code** tab | Letting Claude run in the background; target a folder, change permissions, use a cloud environment |
| **Web** | `claude.ai/code`, or "Code" in the sidebar | Working remotely — **GitHub repositories only** |

Two consequences of the install model are easy to miss. Whatever directory you start `claude` in, **it
has access to that directory and every subfolder** — start at the project root, not your home folder.
And the login step asks you to choose a subscription (Pro, Max, Team, Enterprise) or an API key; if
your organisation has Enterprise, select that rather than a personal login.

There is no wrong answer — the course says so explicitly: terminal for newest features and least
abstraction; IDE for work inside the editor; desktop for background work; web for remote GitHub work.

---

## 4. Permissions: the control dial

Permission mode decides how much supervision the agent has. Cycle modes with **`Shift + Tab`**; the
current mode shows in the status bar.

| Mode                           | Edits files without asking?           | Runs commands without asking?                                                                                                | Use when                                                                             |
| ------------------------------ | ------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------ |
| **Manual** (default behaviour) | No — asks per edit                    | No — asks per command                                                                                                        | Learning, or the change is risky/irreversible                                        |
| **Auto-accept**                | Yes                                   | Yes for common filesystem commands (`mkdir`, `mv`, `rm`); other commands still need approval                                 | A well-scoped task where you want speed but a gate on shell work                     |
| **Plan mode**                  | **Never** — read-only on source files | Yes, for exploration                                                                                                         | Complex or multi-step changes; safe code review; agreeing on the approach first      |
| **Auto mode**                  | Yes                                   | Yes, while a **background classifier** screens most actions, targeting irreversible, destructive, or out-of-environment ones | Long routine work; blocked actions usually become a safer route or a question to you |

Which mode a session *starts* in depends on your version and settings; all of it is configurable in
`settings.json`. The course's warning is blunt: skipping permissions means a mistake is harder to catch
**before it happens**. Plan mode is the safe way to be fast, because it separates deciding from doing.

---

## 5. The core workflow: explore → plan → code → commit

Plan mode is the fastest way to do the first two steps, because with edits disabled the agent can only
look and think.

1. **Explore.** Start `claude` in the project root, press `Shift + Tab` until the status bar reads
   `plan mode on`, and ask for the investigation you need rather than the code: *"I need to add WebP
   conversion to our image upload pipeline. Figure out where in the pipeline it should happen, whether
   we need new dependencies, and how to approach it."* Claude reads files, runs searches, reports back.
   You can also ask for an explore pass without plan mode when you only want a codebase summary.
2. **Plan.** Claude returns a plan of action. **Review it and say what is wrong.** This is the cheapest
   place to course-correct because no code exists yet; revise specific areas rather than accepting and
   fixing later.
3. **Code.** Approve the plan and let Claude work through its list items; your permission mode decides
   whether it checks in at each step. Three things make this phase dramatically smoother:
   - **Define success criteria** — Claude can only be confident if "correct" is explicit, so put it in
     the plan.
   - **Add tools** — for web UIs, install the Claude in Chrome extension so Claude can drive a browser
     tab and test the UI instead of guessing.
   - **Include a test suite** Claude can validate against continuously, and make sure those tests are a
     trustworthy source of truth first, or you get confident false positives. Claude can write them too.
4. **Commit.** Test the change yourself first, then run a **subagent code reviewer** for a fresh pair of
   eyes, and have Claude write the commit message in your style.

**One maintenance habit:** if Claude keeps hitting the same problem, ask it to save the resolution to
`CLAUDE.md`. Otherwise you re-teach it every session.

---

## 6. Context: the resource you manage

The **context window** is Claude's working memory. Every prompt, file read, tool call and tool result
is added to it, and the space is finite. Approaching the limit, Claude Code **compacts** automatically:
it summarises what matters and drops unnecessary tool results. Compaction can lose detail, which is why
you compact deliberately rather than be surprised by it.

| Command | What it does | When to use it |
|---|---|---|
| `/compact` | Summarises everything so far, keeping a memory of the work | Mid-feature, near the limit, but you must continue in the same context |
| `/clear` | Removes everything; a genuinely fresh start | Starting a **new** feature, so the old conversation cannot bias it |
| `/context` | Context size, the categories using most space, and a visual breakdown | When results degrade and you suspect context bloat |

Four levers for spending less context:

- **Be specific.** Counter-intuitive but stated plainly: a vague prompt *costs more* context, because
  Claude must explore and reason its way to what you meant.
- **Prune MCP servers.** Each connected server adds tool names and instructions even when unused.
- **Delegate to subagents.** When you only need the answer, a subagent burns its own context.
- **Put durable facts in `CLAUDE.md`** so they need not be rediscovered every session.

---

## 7. The customization stack

Five features are often confused because they all "customize" Claude Code. They differ in **when they
load** and **whether they are guaranteed to run** — exactly the distinction the course drills.

| Feature | What it is | When it enters context | Trigger | Guarantee |
|---|---|---|---|---|
| **CLAUDE.md** | Markdown memory file at the project root, plus a user-level one | **Every** session, appended to your prompt | Always | Advisory — usually followed |
| **Skills** | Folder with a `SKILL.md` (description + instructions, scripts, resources) | Only the **name and description**; full body on demand | Claude matches your request to the description, automatically | Advisory, but task-specific |
| **Subagents** | A separate agent with its own window, system prompt and a task description from the parent | Its own window; only a **summary** returns | Claude delegates, or you ask by name | Isolated; main context stays clean |
| **Hooks** | Commands run by Claude Code itself at lifecycle events | Not context at all | A lifecycle event fires | **Deterministic — always runs** |
| **MCP** | Open standard connecting Claude Code to external tools and data | Server's tool **names/instructions**; full definition on demand | Claude decides it needs the tool | Advisory |

### CLAUDE.md — persistent memory

Without it, every session starts fresh: Claude re-explores the codebase, re-infers dependencies, makes
assumptions. `CLAUDE.md` is a Markdown file in the project root that Claude Code reads automatically at
session start; its contents are appended to your prompt — an onboarding script for your codebase. A
minimal file has three blocks: the stack ("Next.js 15, App Router, Tailwind, Drizzle ORM"), the commands
(`pnpm dev`, `pnpm test`, `pnpm lint`), and the code style ("2-space indent, named exports, API routes in
`app/api/`, prefer server actions"). With that in place, asking for a React component gets Tailwind and
your conventions, first try.

Two levels: **project-level**, in the repo root, committed so the team benefits; and **user-level**, in
your configuration folder, applying to **all** your projects — personal preferences live here.

Three habits: when you correct Claude about the same thing twice, **explicitly ask it to save the rule
to memory**; reference project docs with `@` (`Please read if you need more info: @README.md`); and
**start without a CLAUDE.md**, so you see where you keep course-correcting, then run `/init` and let
Claude generate a compact one from that evidence. A bloated memory file taxes every session.

### Subagents — delegation with a clean window

A subagent gets two inputs: a **custom system prompt** from your configuration file, and a **task
description** written by the parent from your request. It works autonomously in its own context window;
everything it reads and tries stays there, only a summary comes back, and its conversation is
discarded. The stated trade-off: you get the answer without the journey, but the main window **loses
visibility** into how it concluded. Right trade for "which service handles refunds?"; wrong trade for a
decision you must audit.

Built-ins: **general-purpose** (multi-step tasks needing exploration *and* action), **explore** (fast
codebase search), **plan** (inside plan mode, research before presenting a plan). Custom ones are
Markdown with YAML frontmatter (name, description, prompt) in `.claude/agents/` for this project or
`~/.claude/agents/` for all projects; if you create the folder mid-session, restart Claude Code. Two
upgrades: **persistent memory** across conversations, and **preloading skills** via a `skills` key —
where, unlike the main conversation, the *entire* skill is loaded into the subagent's context.

### Skills — teaching a task once

A skill teaches Claude how to do something once, after which Claude applies it automatically when
relevant: a PR-review checklist, your commit-message format, brand guidelines. It is a folder of
instructions, scripts and resources with a `SKILL.md` whose **`description` is the trigger** — Claude
compares your request against all available descriptions and activates the matches. **Personal** skills
in `~/.claude/skills` follow you across projects; **project** skills in `.claude/skills` are picked up
by anyone who clones the repo (team standards, brand fonts and colours).

| | Loads | Trigger |
|---|---|---|
| **CLAUDE.md** | Every conversation | Always |
| **Skills** | Name + description only; full body on demand | Claude recognises a matching request |
| **Slash commands** | — | You type them |

If you keep explaining the same thing, that is a skill waiting to be written. If it must apply *every*
time without exception (TypeScript strict mode), it belongs in `CLAUDE.md` — or better, a hook.

### MCP — reaching outside the repository

The **Model Context Protocol** is an open standard that lets Claude Code connect to external tools and
data sources — issue trackers, databases, current documentation. Much of the context you need lives
outside the repo, and MCP bridges the gap: a **Linear** server to pull issue details, **Context7** for
current library docs. Add servers with **`claude mcp add`**; two types:

- **HTTP servers** — remote, hosted by the provider, reached over the network.
- **Stdio servers** — local processes running on your machine.

Manage them with **`/mcp`** in a session: what is connected, its status, disable what you do not need.

| Scope | Availability | Shared with team? |
|---|---|---|
| **Local** | This project, just you | No |
| **User** | All your projects | No |
| **Project** | Via `.mcp.json` committed to the repo | **Yes** — everyone gets the same servers |

Watch the cost: servers add tool names and instructions **even when idle**. Prefer a **CLI** when one
exists (`gh` for GitHub, `aws` for AWS) because it adds no per-tool listing; and pair a server with a
**skill** that teaches Claude to use its tools well. Tool search is on by default, so full MCP tool
definitions stay out of context until needed.

### Hooks — the deterministic layer

Hooks run commands at points in Claude Code's lifecycle. The stressed distinction: hooks are
**deterministic — they always run**, unlike a `CLAUDE.md` instruction Claude follows "most of the
time". If something must happen every single time, do not put it in a prompt.

Configuration lives in `settings.json`: an **event**, optionally a **matcher** (which tool it applies
to), and a **command**.

| Event | Fires |
|---|---|
| `PreToolUse` | Before a tool call |
| `PostToolUse` | After a tool call completes |
| `UserPromptSubmit` | When you submit a prompt, before Claude processes it |
| `Notification` | When Claude sends a notification |
| `Stop` | When Claude finishes responding |

(Many more exist — the course points to the hooks reference.) Typical uses: auto-format after edits, log
every executed command for compliance, block dangerous operations, notify you when a task finishes. The
canonical example is a `PostToolUse` hook with matcher `"Edit|Write"` that checks the file extension and
runs Prettier / `gofmt` / `ruff`.

`PreToolUse` hooks can **block**. The hook receives tool name and input as JSON on stdin; the exit code
decides:

| Exit code | Meaning |
|---|---|
| `0` | Proceed normally |
| `2` | **Block.** stderr is fed back to Claude as feedback, so it knows why and can adjust |
| other | Non-blocking error, shown to you; nothing stopped |

That is how hard rules are enforced: block writes to a production config directory, block `rm -rf`, block
commits to `main`. Hooks in `.claude/settings.json` are project-level and can be committed so the whole
team gets them; use `CLAUDE_PROJECT_DIR` in commands so scripts resolve regardless of the current
directory. `/hooks` opens a **read-only** list inside a session — useful to confirm a new hook registered.

---

## 8. Reviewing what the agent produced

The session that wrote a change is not its best judge, and a succinct summary is not evidence. Two
complementary moves: look at the **diff** yourself, then get a **clean-context second opinion**.

**See the change.** `/diff` opens an interactive viewer of your uncommitted changes — removed and added
lines, file by file — and can show what each of Claude's turns changed. Arrow keys move between files,
`Enter` opens one. Three things deserve a look every time:

- **Changes you did not ask for** — an edited config value, a rewritten helper you never mentioned.
- **Tests that got weaker** — skipped, deleted, or loosened until they passed.
- **New packages and hard-coded values** — a dependency added for one function, a URL or key inlined.

**Undo it.** If the whole change is wrong, `/rewind` (or `Esc` twice on an empty prompt) lets you pick the
prompt that produced it and choose **Restore code and conversation**. Limit: files changed by shell
commands Claude ran — a package install — are **not** rolled back.

**Get a second opinion.** `/code-review` reviews the change in a **clean context**, with none of your
session's history — exactly the history you do not want in a reviewer. It edits nothing unless asked,
runs in the background, and consumes usage like any task, so spend it on changes that deserve it.
`/code-review low` reports only high-confidence findings (fewer false alarms); `/code-review high` casts
wider and may include uncertain ones. The level is remembered until you change it.

**Triage each finding:**

| Pile | Meaning | What to do |
|---|---|---|
| **Fix now** | Real, material, must be fixed | Ask for the fix **and** for evidence |
| **Ask why** | You cannot verify it, or it seems off | Quote the finding back and ask Claude to check again |
| **Leave it** | Real but small or inconsequential | Batch into a future session |

If a fix grows into a large change of its own, run the review again. When the reviewer flags the same
issue repeatedly, write a rule into `CLAUDE.md` so it stops recurring.

**When to review closely:** when the change is bigger than you can hold in your head, when it touches
something sensitive or destructive, and before handing work to a teammate. A one-line change needs a
glance at the diff and nothing more. Note that `/diff` and `/code-review` read **git's** record, so the
project must be a git repository; on another version-control system, read the change in your own tool
and ask Claude in plain words to review the files it touched (`/rewind` still works, because Claude
tracks its own edits). *Claude Code Review* — a separate team product that comments on GitHub pull
requests — is not needed for any of this.

---

## 9. Constraints and caveats

Constraints that change the answer:

- **Account required:** Pro, Max, Team or Enterprise subscription, or an API key (pick Enterprise if
  your organisation has it).
- **The web version is GitHub-only**; terminal, IDE and desktop work on local folders.
- **Homebrew and winget installs do not auto-update**; the `curl`/PowerShell installers do.
- **`/diff` and `/code-review` require git**, because they read git's record of what changed.
- **Plan mode cannot edit files** — that is what makes it safe.
- **Auto mode's classifier is a safety net, not a guarantee**; it targets "most" risky actions.
- **Starting permission mode varies** by version and settings; never assume.
- **Restart Claude Code** after adding a subagent folder or hook; **`/hooks` is read-only**, so hooks are
  configured by editing `settings.json`.

Caveats:

- **This is an October 2026 snapshot.** Permission modes, auto mode and the surfaces are all areas
  Anthropic is actively changing; treat specifics as "as taught", not as current product truth.
- **Transcripts are auto-captions**, lightly repaired for names — faithful in substance, not quotable.
- **The graded quiz is not reproduced.** It sits behind a Claude sign-in and taking it changes your
  account's progress, so this pack stops at the lesson content.
- **Git is assumed.** The course is deliberately shallow on version control and language tooling;
  nothing here replaces them.

---

## 10. Self-test

Answer from this page only.

1. What five steps make up the agentic loop, and what happens at verification when the result is wrong?
2. You are about to make a multi-file change you are unsure about. Which permission mode, and what
   exactly can Claude do in it?
3. Auto-accept and auto mode both stop asking for file edits. What still differs between them?
4. Why does a vague prompt consume **more** context than a specific one?
5. `/compact` or `/clear` — which when you move from finishing a feature to starting a new one, and why?
6. Name the five customization features and say, for each, whether it is loaded always, on demand, or
   not context at all.
7. Which of those five is deterministic, and what mechanism makes it so?
8. A `PreToolUse` hook exits with code 2. What does Claude see, and what does the user see?
9. What is the difference between what `/diff` shows and what `/code-review` gives you?
10. A reviewer returns four findings. What are the three piles, and what do you do with a finding you
    cannot verify?
