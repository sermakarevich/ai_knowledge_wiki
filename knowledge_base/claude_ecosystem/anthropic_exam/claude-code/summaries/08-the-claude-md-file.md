# Lesson 8 — The CLAUDE.md file

**Video:** [The CLAUDE.md file](https://www.youtube.com/watch?v=O0FGCxkHM-U) · 3:01 · [transcript](../transcripts/08-the-claude-md-file.txt)

## What this lesson does

Introduces persistent project memory: the file that stops Claude re-discovering your codebase on every
session.

## The problem it solves

Open Claude Code without a `CLAUDE.md` and every session starts fresh. It must re-explore the codebase,
work out which dependencies are needed and which features already exist, and it sometimes makes
assumptions — which makes it harder to steer.

`CLAUDE.md` is a **Markdown file at the root of your project** that Claude Code reads automatically every
time you start a session. The lesson's metaphor is an onboarding script for your codebase; mechanically,
its contents are **appended to your prompt**.

## The example

```markdown
# Project
This is a Next.js 15 app using the App Router, Tailwind, and Drizzle ORM.

# Commands
- Dev server: `pnpm dev`
- Run tests: `pnpm test`
- Lint: `pnpm lint`

# Code Style
- Use 2-space indentation
- Prefer named exports
- All API routes go in app/api/
- Use server actions instead of API routes where possible
```

With that in place, "create a React component" already knows to use Tailwind and to follow your
conventions — the improvement the video shows is that Claude does a better job *right off the bat*
instead of first working out where everything is.

## Two levels of memory

| Level | Location | Who it is for |
|---|---|---|
| **Project-level** | Root directory of the project | The team — commit it to version control |
| **User-level** | Your configuration folder | Just you, across **all** projects (personal preferences, e.g. how you write code comments) |

## Three tips

1. **Save corrections to memory.** If you keep telling Claude the same thing (say, "always use server
   actions instead of API routes"), explicitly ask it to save that rule to memory. Next session it
   already knows.
2. **Reference project docs** with `@` and a file path:
   ```markdown
   ## README.md
   Please read if you need more info: @README.md
   ```
3. **Start without one.** Recommended: begin a project with no `CLAUDE.md` so you can see where you
   constantly course-correct. That keeps the file compact and limited to what is necessary. When you are
   ready, run **`/init`** and Claude generates one from your codebase.

## Exercise

The lesson's implied exercise is the third tip: on a project without `CLAUDE.md`, note every correction
you make, then run `/init` and prune the generated file to those items. The point is a *small* memory
file — every line costs context in every session.

## If you remember one thing

The difference between a frustrating and a productive session usually comes down to **context**, and
`CLAUDE.md` is how you provide the context that does not change: stack, commands, preferences — then
build from there as you go.
