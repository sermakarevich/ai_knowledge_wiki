# Lesson 2 — Your first conversation with Claude

**Video:** [Getting started with Claude.ai](https://www.youtube.com/watch?v=0vZ_UVLhSQQ) · 5:19 · [transcript](../transcripts/02-first-conversation.txt)
[Lesson text](../lessons/02-your-first-conversation-with-claude.md)

## The prompt formula

This is the single most reusable thing in the course. Before you type, decide three things:

1. **Set the stage** — what's your role, what's the objective, what context does Claude need?
2. **Define the task** — what action do you want (write, analyse, build)?
3. **Specify the rules** — tone, style, format, and examples of what good looks like.

The worked example, which uses all three:

> "I'm the marketing lead at an indie streaming startup, and we're preparing an investor pitch deck
> for Series A investors. Can you research the current state of the independent film streaming market
> and identify key trends, competitor positioning, and growth opportunities? Use current web research
> with citations and structure it as a professional report of up to 5 pages, with an executive
> summary, market analysis, competitive landscape, and growth opportunities."

Notice that almost none of it is "prompt cleverness". It's the brief a good colleague would want.

The course notes this framework is adapted from the **4D Framework for AI Fluency** (Dakan & Feller) —
specifically the Description competency. Claude 101 is, in effect, the AI Fluency course applied to
one product.

## Talking to it

Speak to Claude like a coworker: naturally, concisely, conversationally. The course explicitly warns
against prompt-theatre — the goal is a normal working relationship, not incantations.

## Adding context

Three escalating ways:

- **Uploads** — PDF, DOCX, CSV, TXT, PNG/JPEG. Claude reads text *and* visual elements (charts,
  tables, screenshots). Typical uses: summarise a document, describe an image, find trends in a
  spreadsheet, explain or debug code.
- **Connectors** — live access to your tools (Lesson 8).
- **Custom instructions** — Settings → Account → "Instructions for Claude" for preferences that apply
  to *every* conversation (as opposed to project instructions, which apply within one project).

## Iterating

The course's core claim: the real power is **continued communication, not one-off prompts**. When the
first answer misses:

- **Ask follow-up questions** — more detail, another angle, clarification.
- **Give feedback** — say what worked and what didn't ("the tone is too formal, make it
  conversational").
- **Redirect** — "actually I asked about X, not Y".
- **Restart** — a fresh chat often beats dragging a derailed conversation back.

## From the video

The video adds product detail the text skips:

- The sidebar holds chats, **Projects** (persistent context + custom instructions) and **Artifacts**.
- The **model selector** sits under the input: **Opus** for the hardest work (hybrid reasoning,
  multi-step analysis), **Sonnet** as the sensible default for everyday tasks.
- **Extended thinking** is worth turning on for complex analysis; it adds latency and is overkill for
  simple questions.
- Model changes start a **new chat** — a detail that trips people up mid-conversation.

## If you remember one thing

Stage, task, rules. If an answer disappoints, the fastest fix is usually more of the first one.
