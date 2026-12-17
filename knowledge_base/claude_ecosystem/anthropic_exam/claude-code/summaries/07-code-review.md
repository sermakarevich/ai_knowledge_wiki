# Lesson 7 — Code review

**No video.** [Lesson text](../lessons/07-code-review.md) — the one lesson on Claude Academy without a
video embed.

## What this lesson does

Teaches the review step of the workflow as a discipline: read the diff yourself, get a clean-context
second opinion, then triage what comes back. Its premise is blunt — *the session that wrote the change
is not its best judge*, and a succinct summary is not evidence.

## Key points

### Read the actual changes

A **diff** is the before-and-after of a change: lines removed and lines added, file by file.

`/diff`

It opens an interactive viewer of your uncommitted changes, and can show what each of Claude's turns
changed. Up/down arrows move between files, `Enter` opens one. `/diff` reads **git's** record, so the
project must be a git repository — if it isn't, ask Claude to set it up and make a first commit, or read
the change in whatever tool you do use.

Three things deserve a look every single time:

| Look for | What it looks like |
|---|---|
| **Changes you did not ask for** | A config value edited while Claude was in the file, a helper rewritten although you never mentioned it |
| **Tests that got weaker** | Tests skipped, deleted, or loosened until they passed |
| **New packages and hard-coded values** | A dependency added for one function, a URL or a key written straight into the code |

If the whole change is wrong, `/rewind` (or `Esc` twice on an empty prompt) lets you pick the prompt that
produced it and choose **Restore code and conversation**. **Limit:** files changed by shell commands
Claude ran — a package install, for instance — are **not** rolled back.

### Ask for a second opinion

`/code-review` is the second reviewer the previous lesson asked for. It reviews the change in a **clean
context**, with none of your session's history — which is precisely the history you do not want in a
reviewer — and reports what it finds. It **edits nothing** unless you ask.

- It runs in the **background**, from seconds to a few minutes, and **counts against your usage** like
  any other task. Spend it on changes that deserve a second look.
- Findings arrive in your conversation when it finishes. You can also ask in plain words; if Claude
  answers inline instead of starting a review, run the command yourself.
- Add an **effort level**: `/code-review low` reports only high-confidence findings (fewer false alarms),
  `/code-review high` casts a wider net and may include findings it is less sure of. The level you type
  is remembered for later reviews until you change it.

### Decide what to do with each finding

| Pile | Meaning | Action |
|---|---|---|
| **Fix now** | A real problem, it matters, it must be fixed | Ask for the fix **and for evidence** with it |
| **Ask why** | You cannot quite verify it, or it seems off — reviewers reading cold can also miss things | Quote the finding back and ask Claude to check again |
| **Leave it** | A real problem, but small or inconsequential | Batch with other small fixes into a future session |

If a fix grows into a large change of its own, **run the review again**.

### When closer review pays off

A simple one-line change needs a glance at the diff and nothing else. Use **both** a human review and a
Claude review when the change is bigger than you can hold in your head, when it touches something
sensitive or destructive, and before handing work to a teammate.

**Not to be confused with:** [Claude Code Review](https://code.claude.com/docs/en/code-review) is a
separate team product — an Owner turns it on for a GitHub repository and it posts findings on pull
requests. Nothing in this lesson needs it.

## Exercise

The lesson's worked example is a **signup-form task**: Claude's summary on top, the eight files it
touched underneath, then a review that returns **four findings**, which you sort into the three piles.
Both interactive widgets (the diff viewer and the drag-and-drop sorting exercise) are rendered
client-side, so they are not captured in the lesson text — the four findings themselves are not in the
page source. The transferable exercise: take any recent change of your own, run `/diff`, and look for
the three patterns in the table above before reading Claude's summary.

## If you remember one thing

**A summary is not a diff.** Look at the change, get an independent review, and treat every finding as
"fix now", "ask why", or "leave it" — never as an instruction to act on blindly.
