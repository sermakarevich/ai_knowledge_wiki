> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# steveyegge/beads — In Plain Language

## What is this about?

Beads is a tool for keeping a to-do list that AI coding assistants can actually use.
Its command is `bd`, and the project calls itself a "distributed graph issue tracker for AI agents".

Let's unpack that in simple words:

- **Issue tracker:** a list of tasks (like Jira or GitHub Issues). Each task is called a "bead".
- **Graph:** tasks can depend on each other. "Write the tests" cannot start until "build the feature" is done.
- **Distributed:** the list lives on your machine and can be shared between machines, much like git code.
- **For AI agents:** the main user is not a person but a coding agent such as Claude Code.

Without a tool like this, agents usually keep their plans in loose markdown files.
Those files get messy, go stale, and are forgotten when the agent's conversation ends.
Beads replaces them with a proper, structured list that survives between sessions.

## Why does it matter?

AI agents have a short memory. Each chat has a size limit, and when it fills up, old details are lost.
On a big job that takes hours or days, an agent can forget what it already did and what is still left.

Beads gives the agent a long-term memory outside the chat:

- **Nothing is lost.** Tasks and their links are stored on disk, not in the conversation.
- **The agent knows what to do next.** It can ask "what is ready?" and get only tasks with no unfinished blockers.
- **Many agents can work together.** Task IDs are random-looking hashes (like `bd-a1b2`), so two agents creating tasks at the same time do not clash.
- **Notes persist too.** `bd remember` and `bd recall` store small facts that are fed back into each new session.
- **It is safe to share.** Because the data is versioned, changes can be pushed, pulled and merged, with a history.

## How does it work?

**The daily loop** is short:

1. `bd create` makes a task and you link it to others it depends on.
2. `bd ready` lists the tasks that are not blocked.
3. `bd update --claim` lets an agent say "this one is mine".
4. `bd close` finishes the task. This frees any tasks that were waiting on it, so they become "ready".

**Storage** uses Dolt, a database that works like git: you can commit, branch, push and pull rows of data.
There are two modes:

- *Embedded* (the default): the database sits inside your project folder and one process writes to it.
- *Server*: a separate Dolt server lets several writers work at once.

To share work between machines you run `bd dolt push` and `bd dolt pull`.
A file called `.beads/issues.jsonl` is only an export. It is not the real data and not a backup.

**IDs** are hashes, so they do not collide. Big jobs nest: `bd-a3f8` is an epic, `bd-a3f8.1` a task, `bd-a3f8.1.1` a sub-task.

**How agents learn about it:**

- A plugin for Claude, Codex and Copilot runs `bd prime` at the start of a session. This hands the agent the rules and the current memory.
- There is also an MCP server for Claude Desktop and an npm package (`@beads/bd`) that downloads the real program.
- Small safety hooks stop agents from hanging, for example on `rm` prompts that wait for a "y/n" answer.

**Under the hood** the code is written in Go, in layers:

- The `bd` command-line program turns commands into store operations.
- Small "contract" packages (`issueops`, `journalops`, `memoryops`) describe exactly what any storage must do.
- A public `backend` package plus a conformance test suite lets others write their own storage and prove it behaves correctly.

**Safety checks** are heavy. Tests compare the tool against a reference Dolt database, against its own previous build, and against an old pinned release.
Written "release gate" notes explain why each change was allowed to ship.
A schema guard also stops `bd` from running if the database is newer than the program.

## Where can this be used?

- **Solo developers with a coding agent:** keep a running plan so the agent can resume tomorrow where it stopped.
- **Long, multi-step jobs:** break a large feature into dependent tasks and let the agent walk through them in order.
- **Several agents in parallel:** each one claims a different ready task, so they do not do the same work twice.
- **Teams:** share the task graph through the git remote, using Dolt push and pull.
- **Offline or no-git setups:** `BEADS_DIR` with `--stealth` turns off all git hooks and operations.
- **Tool builders:** use the Go library, the `format` package or the `backend` interfaces to build on top of Beads.
- **Other trackers:** adapters exist for connecting `bd` to outside issue trackers.
- **Windows, macOS, Linux and FreeBSD:** installs come through winget, npm, release builds and Nix.

## Conclusions & takeaways

- Beads treats an agent's plan as **data in a database**, not as prose in a file. That is its core idea.
- The **dependency graph** is what makes it useful. "Ready" work is found by a query, not by the agent re-reading a long plan.
- Using **Dolt** gives git-like sharing, history and merging for structured data. That is a good fit for many agents working at once.
- The project is large and carefully tested (over a thousand CLI source files, several test harnesses). Expect a serious tool, not a toy.
- There is a cost: you must run Dolt, keep the schema in sync, and teach the agent to use `bd` (the plugin helps).
- Worth trying if your agent keeps losing track of long tasks. Probably overkill for a quick one-off edit.
- A lesson for anyone building agents: **memory should live outside the chat**, in a structured form the agent can query.

## Jargon decoder

| Term | Plain meaning |
|---|---|
| Bead | One task or issue in the tracker. |
| Dependency graph | A map of which tasks must finish before others can start. |
| Dolt | A database that works like git: you can commit, branch, push and pull data. |
| Embedded vs server mode | One process owns the database (embedded), or a separate server lets many writers connect (server). |
| `bd ready` | A command that lists tasks with no unfinished blockers. |
| Claim | An agent marking a task as its own so no one else takes it. |
| `bd prime` | A command that loads the rules and saved memory into an agent's new session. |
| Hash-based ID | A random-looking task ID such as `bd-a1b2`, so IDs from different machines do not collide. |
| MCP server | A small helper program that lets an AI app such as Claude Desktop call a tool. |
| Conformance suite | A set of tests any storage backend must pass to count as correct. |
| Release gate | A written verdict on whether a change may merge or ship. |
