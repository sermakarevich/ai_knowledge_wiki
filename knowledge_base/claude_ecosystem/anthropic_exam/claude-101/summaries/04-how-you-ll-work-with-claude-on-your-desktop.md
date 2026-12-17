# Lesson 4 — How you'll work with Claude on your desktop

**No video.** [Lesson text](../lessons/04-how-you-ll-work-with-claude-on-your-desktop.md)

> This is the lesson most likely to be out of date in any summary — it describes product surfaces that
> Anthropic has been renaming (Cowork is now folded into Claude). Everything below reflects the course
> as published in October 2026.

## The one idea

The desktop app sorts work into **three shapes**, and knowing which one you're in *is* the skill:

| You're about to… | The shape | Where it lives |
|---|---|---|
| Ask, brainstorm, draft, think something through, turn by turn | **Working with Claude, turn by turn** | **Chat** |
| Hand off a multi-step task that ends in a finished deliverable, spans your tools, or runs on a schedule | **Handing work off** | **Cowork** |
| Write, test, run and ship code in a codebase | **Building software** | **Code tab** (Local or Cloud) |

You don't pick a tab first. You notice what kind of work is in front of you and the tab follows.

## Turn by turn (Chat)

The value is in the exchange. Reach for it when **the answer changes what you ask next**, when you
want to **stay in the loop** on every turn, or when it's **quick** enough that setup would be
overhead.

Examples from the lesson:

- Screenshot an unfamiliar dashboard: "what do these metrics mean?" then "which should I actually
  worry about?"
- Talk through a presentation outline by voice between meetings; push back on section three; revise.
  Four turns, done.
- Ask Claude to pull together weeks of scattered product-launch notes, find what you left unfinished,
  then work the gaps together.

What the desktop app adds over the browser: **quick entry** (double-tap Option on Mac), **screenshots
and window sharing**, **dictation**, and **desktop connectors** for local tools.

## Handing work off (Cowork)

You describe an **outcome**, not a question: gather the context, do the analysis, produce the finished
thing. Reach for it when:

- the task has **several steps you'd normally do in sequence** (pull figures → compare → draft →
  format),
- the output is **finished files in the right place** (a deck or doc alone doesn't need a hand-off —
  make those as artifacts),
- the work **spans your tools**,
- it should happen **on a schedule** or while you're doing something else.

Control is preserved: Claude may ask scoping questions, shows you the **plan**, lets you watch the
sources and files forming, and (when set to ask) **stops for approval** before actions that matter,
like sending an email or sharing a file.

What it gives you:

- **Local folder access** — reads a folder, saves finished work back into it (vs. Chat, which hands
  back downloads)
- **Scheduled tasks** — run remotely, so they run while your machine is asleep (but if the task needs
  local files, the desktop app must be open)
- **Subagents** — parallel background workers, each with its own context, delivering one result
- **Projects** — workspaces with files, instructions and memory, built around tasks
- **Browser use** — Claude in Chrome pulling data from sites with no API
- **Computer use** — clicking and typing across apps, asking permission per app, with a blocklist
  (research preview, Pro/Max)
- **Plugins** — prebuilt bundles of skills, connectors and agents for a role (sales, finance, legal)

Available on Pro, Max, Team and Enterprise.

## Building software (Code tab)

For developers: reads the codebase, writes and modifies code, runs commands, shows **visual diffs**, a
built-in terminal and git history. **Local** (pick a folder, run a dev server) or **Cloud** (connect
GitHub; sessions keep running when you close the app).

Autonomy is a setting: **manually approve** every change, **accept edits** automatically, or have
Claude **plan** before touching anything.

## Why this lesson exists

Because the most common failure with AI at work is **shape mismatch** — asking a question when you
should have handed off a task, or setting up an elaborate task for something that needed four turns
of conversation. The course's reflection makes it personal:

> Take the task you'd most like off your plate. Is it multi-step, does it need files saved and
> organised, does it span your tools? If yes to any, it's a hand-off — write the **outcome** you'd
> describe to Claude, not the first question you'd ask.

## If you remember one thing

Chat is for thinking, Cowork is for delegating, Code is for shipping. Pick the shape before you pick
the prompt.
