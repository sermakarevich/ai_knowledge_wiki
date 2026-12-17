# Lesson 6 — Context management

**Video:** [Context Management in Claude Code](https://www.youtube.com/watch?v=eW3oTyfeWZ0) · 3:30 · [transcript](../transcripts/06-context-management.txt)

## What this lesson does

Treats the context window as a budget and gives you the three commands and four habits for staying
inside it. The lesson's framing: context is Claude's working memory, and every file read, command and
message spends some.

## Key points

- Every prompt, file read, tool call and tool result is **added to the context window**, which is finite
  — so optimisation is a first-class concern, not a micro-optimisation.
- At the limit, Claude Code **compacts automatically**: it summarises important details and removes
  unnecessary tool results. It **can lose details**, which is why you should manage context before the
  system does it for you.

## The three commands

| Command | What it does | When to use it |
|---|---|---|
| `/compact` | Compacts everything up to that point, keeping a memory of what you worked on | You are on a specific feature, near the limit, and need to continue — keep the context relevant to *this* feature |
| `/clear` | Removes everything; start from scratch with no memory | You finished a feature and are starting a **new** one — you do not want the previous conversation biasing the new work |
| `/context` | Shows context size, the categories taking the most space, and a visual breakdown | You want to know what is eating the window before you decide what to do |

## Four tips for saving context

1. **Be specific.** The counter-intuitive point: a smaller-sounding, vaguer prompt costs *more* context
   overall, because Claude must explore the codebase and reason its way to your intent. A clear sentence
   or two is cheaper than an open one.
2. **Manage MCP servers.** Each connected server adds its tools and instructions to context; turn off
   servers unrelated to the current project. (The video says they load all their tools by default; the
   written lesson notes that tool search is on by default — see the caveat below.)
3. **Use subagents.** They run in parallel with their own context window, so a question like "where are
   the authentication endpoints?" costs you a summary instead of the whole search.
4. **Put durable facts in `CLAUDE.md`.** Anything Claude should remember across sessions goes there, so
   it does not rediscover it every time.

## Caveat worth noticing

The video and the written lesson differ slightly on MCP: the video says servers "load all of the tools
available into context by default", while the written lesson (and Lesson 11) says servers load tool
names and instructions, with full tool details loaded on demand via tool search. The written lesson is
the more current statement; the advice is identical either way — prune unused servers.

## If you remember one thing

**`/compact` to continue, `/clear` to move on.** And write the prompt you would want to receive: being
specific is the cheapest context optimisation available.
