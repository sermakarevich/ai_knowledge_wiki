# Lesson 7 — Working with skills

**Video:** [Claude works with you on slides, spreadsheets and contract redlines](https://www.youtube.com/watch?v=LpGpwhORWr0) · 1:39 — **no spoken narration** (screen demo, background audio; captions unavailable)
[Lesson text](../lessons/07-working-with-skills.md)

## What a Skill is

> "Skills are folders of instructions, scripts and resources that Claude loads dynamically to improve
> performance on specialised tasks."

Think **expertise packages**: they teach Claude *how* to do a specific task the same way every time.
You've already used them if you've asked Claude for an Excel file, a PowerPoint, a Word document or a
PDF — those file-creation abilities are Skills running behind the scenes. Custom Skills go further:
they codify a whole workflow (a quarterly variance analysis, a brand-voice review, a compliance
checklist).

## Two kinds

- **Anthropic Skills** — built and maintained by Anthropic (Excel, Word, PowerPoint, PDF). Invoked
  automatically when relevant.
- **Custom Skills** — yours or your org's: brand guidelines applied to decks, meeting notes in your
  format, your analysis methodology.

## Turning them on

1. Your name (lower left) → **Settings → Capabilities**.
2. Ensure **Code execution and file creation** is on. (On Team/Enterprise an Owner controls it, so you
   may not see the toggle.)
3. **Customize → Skills**, open a skill, use the switch.

Enterprise Owners must enable both code execution and Skills at org level; Team plans have it on by
default.

## Using them

You mostly don't. Claude picks the skill from your request:

- "Create an Excel spreadsheet tracking monthly expenses with formulas for totals"
- "Turn this meeting notes document into a PowerPoint presentation"
- "Generate a PDF report summarising this data"
- "Build a financial model in Excel with scenario analysis"

You'll see the skill named in Claude's chain of thought. The result is a downloadable file (or, if
Slides/Docs are enabled, an artifact you keep editing).

## File execution — the important part

This is Skills applied to **your actual files**. Upload .xlsx, .pptx, .docx or .pdf and Claude
produces **updated versions** — it does not edit your original in place. It can build slides, run
analyses, and add suggested edits (the video is a contract-redline demo).

You'll need to allow **limited network access** when prompted, for the sandbox to reach external data
sources.

## Security

Skills can contain executable code, so:

- install custom Skills only from **trusted sources**;
- Anthropic's built-ins are tested and maintained;
- custom Skills you upload aren't visible to colleagues until you share them;
- review the contents of any externally sourced Skill before use.

## Creating a custom Skill (no code)

1. **Start a chat** and say what you want: "I want to create a skill for writing quarterly business
   reviews."
2. **Answer Claude's interview** — what should it do, what does good output look like, when would you
   use it.
3. **Upload reference material** — templates, style guides, examples you're proud of.
4. **Save skill** on the generated file. It then appears in Customize alongside Anthropic's, and fires
   automatically when relevant.

Missing from the list? Download the file and **Customize → Skills → Add → Upload skill**. Improve it
later by asking Claude to edit the skill.

## Skills vs Projects — the distinction to memorise

> **Projects store knowledge. Skills perform tasks.**

| | Projects | Skills |
|---|---|---|
| **Purpose** | Store knowledge Claude references | Define processes Claude executes |
| **Best for** | Long-term context, reference material, team collaboration | Repeatable workflows, multi-step tasks, consistent methodology |
| **Example** | Customer hub, research buddy, feedback generator | Brand/legal guidelines, blog drafting, PDF creation |
| **Persistence** | Knowledge available across all chats in the project | Instructions applied when the skill is invoked |

They compose: a "customer call prep" skill can pull from customer profiles stored in a project. The
project provides the **what**; the skill provides the **how**.

## If you remember one thing

If you've explained a process to Claude more than twice, it should be a Skill — not a saved prompt.
