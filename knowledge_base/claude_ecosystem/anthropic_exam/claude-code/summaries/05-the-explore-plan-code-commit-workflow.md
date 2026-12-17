# Lesson 5 — The explore → plan → code → commit workflow

**Video:** [The Explore → Plan → Code → Commit workflow in Claude Code](https://www.youtube.com/watch?v=xJQuF02NAK8) · 3:11 · [transcript](../transcripts/05-explore-plan-code-commit.txt)

## What this lesson does

Gives the course's central method. The lesson opens with the strongest claim in the whole course: if
you take one thing away, take this workflow.

## Key points

Without it, people jump straight to asking Claude to write code — which means more course-correcting
later, because the agent is guessing at context it never gathered.

### Explore and plan

The fastest way to do both at once is **plan mode**, where Claude cannot edit files. Press `Shift + Tab`
until `plan mode on` shows, then ask for the investigation, not the implementation:

> I need to add WebP conversion to our image upload pipeline. Figure out where in the pipeline it should
> happen, whether we need new dependencies, and how to approach it.

Claude reads relevant files, runs web searches, and returns a plan. **Review it against your own
criteria** and ask it to revise specific areas if not. This is the best place to course-correct, because
it is before any code exists. You can also ask Claude to explore without plan mode when you only want a
summary of the codebase.

### Code

Select "approve" to accept the plan and let Claude work through the list items. Your permission mode
decides whether it asks at each step, auto-accepts edits, or runs in auto mode. Claude troubleshoots
before calling the plan finished, but sometimes you step in — and the plan gives you the context of how
it got there, which is what makes the correction cheap.

Three tips that make this phase smoother:

| Tip | Why |
|---|---|
| **Define success criteria** | Claude can only be confident if "correct" is explicit — put it in the plan |
| **Add tools** | For web UIs, the Claude in Chrome extension lets Claude control a browser tab and test the UI itself |
| **Include a test suite** | Claude validates continuously against it, and can write tests — but make the tests a reliable source of truth first, or they produce false positives |

Quick tip from the lesson: if Claude keeps running into the same issue, ask it to save the solution to
`CLAUDE.md`.

### Commit

Test the change yourself. Then, before committing, run a **subagent code reviewer** — a subagent gets a
fresh pair of eyes, without the bias the main session accumulated. Then have Claude generate the commit
message in your style, and repeat.

## The four steps in one line each

- **Explore** — give Claude the context it needs about the project.
- **Plan** — produce the plan it will measure success against.
- **Code** — the back-and-forth that settles the actual outcome.
- **Commit** — review and push, then start the next feature.

## If you remember one thing

The workflow is not ceremony: each step exists to make the next one cheaper. **Plan mode is what turns
Explore and Plan into a single, safe pass.**
