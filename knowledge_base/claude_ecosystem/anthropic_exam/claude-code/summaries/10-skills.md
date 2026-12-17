# Lesson 10 — Skills

**Video:** [What are skills?](https://www.youtube.com/watch?v=bjdBVZa66oU) · 2:54 · [transcript](../transcripts/10-skills.txt)

## What this lesson does

Covers the last piece of the context puzzle: how to teach Claude a repeated task **once**, so it loads
that knowledge only when relevant.

## Key points

The opening observation: every time you explain your team's coding standards you are repeating yourself.
Every PR review, you re-describe how you want feedback structured. Every commit message, you remind
Claude of your format. Skills fix that.

A **skill** is a Markdown file that teaches Claude how to do something, which Claude then applies
automatically whenever relevant. More precisely, agent skills are **folders of instructions, scripts and
resources** that agents can discover and use to do things more accurately and efficiently. In Claude Code
the entry point is **`SKILL.md`**.

**The description is the trigger.** When you ask Claude to review a PR, it compares your request against
all available skill descriptions and activates the ones that match. You do not invoke anything.

## Where skills live

| Location | Who gets it | What belongs there |
|---|---|---|
| `~/.claude/skills` (personal) | You, across all projects | Your preferences, commit-message style, documentation format, how you like code explained |
| `.claude/skills` in the repo root (project) | Anyone who clones the repo | Team standards, brand guidelines, preferred fonts and colours for web design |

## How a skill differs from the other customization features

| Feature | Loads | Trigger |
|---|---|---|
| **CLAUDE.md** | Into every conversation | Always |
| **Skills** | Only name + description; full content on demand | Claude recognises a matching request |
| **Slash commands** | — | You must type them |

That on-demand loading is the point: your PR-review checklist does not sit in context while you are
debugging; it loads when you ask for a review.

**What to put where:** if Claude should *always* behave a certain way — TypeScript strict mode, say —
that is `CLAUDE.md`. If it is specialised knowledge for a specific kind of task, that is a skill.

## Exercise

The lesson's test is a diagnostic rather than a task: if you find yourself explaining the same thing to
Claude repeatedly, that is a skill waiting to be written. Try it on the most repetitive thing in your
week — a review checklist is the canonical first skill.

## If you remember one thing

**Skills are automatic and task-specific; CLAUDE.md is always-on and general.** Explain it twice, and
write a skill.
