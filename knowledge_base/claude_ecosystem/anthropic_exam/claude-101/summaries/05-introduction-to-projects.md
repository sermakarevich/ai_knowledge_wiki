# Lesson 5 — Introduction to projects

**Video:** [Getting started with projects in Claude.ai](https://www.youtube.com/watch?v=GJ5jTgcbRHA) · 7:08 · [transcript](../transcripts/05-introduction-to-projects.txt)
[Lesson text](../lessons/05-introduction-to-projects.md)

## What a project is

A **self-contained workspace**: its own chat history, knowledge base, memory and custom instructions.
A dedicated environment for one work stream, rather than one endless chat.

## When to make one

Projects pay off for **ongoing** work, not one-off questions. Three signals:

- **Reference materials you reuse** — meeting notes, survey results, reports, historical data.
- **Consistent requirements** — "always formal", "always cite sources", "always use our template".
- **Team collaboration** — several people working from the same foundation.

## Setup, in three steps

**1. Create it.** Sidebar → Projects (or `claude.ai/projects`) → + New Project → descriptive name →
short description → visibility (private, or shared with your organisation).

The description is for *humans*, not Claude — Claude doesn't read it.

**2. Write instructions.** These apply to every chat in the project. Good ones cover:

- **Context** — "this project is for marketing content for our B2B product"
- **Process** — "first propose a blog structure for this audience, then write the draft"
- **Tone** — "professional but conversational, avoid jargon"
- **Requirements** — "always end marketing copy with a call to action"

You can also automate: "when I upload a meeting transcript, produce a summary in this template."
The course's framing: **project instructions are programming Claude's behaviour for this project.**

**3. Build the knowledge base.** Upload PDF, DOCX, CSV, TXT, HTML and more, or connect Google Drive.

Worth uploading: brand guidelines, style guides, templates, research reports, requirements docs,
examples of work to emulate, technical specs.

**Name files descriptively** — Claude uses filenames to retrieve the right material.
`Q4-2024-Brand-Guidelines.pdf` beats `document1.pdf`.

## How it scales (the bit people don't expect)

When the knowledge base approaches the context limit, Claude switches to **RAG** (Retrieval Augmented
Generation): instead of loading everything, it searches the project files and pulls in only what's
relevant. The course claims this expands capacity **up to 10x** with no change in how you work — you
just see an indicator that the project is RAG-enabled.

## Collaboration (Team and Enterprise)

- **Can view** — read and chat, no changes.
- **Can edit** — modify instructions, knowledge, members.
- **Owner** — controls everything including visibility.

Share via "Share project", by name/email or bulk-pasted list, or with "Everyone at [org]". People get
an email notification and find it under "Shared with me".

## Project ideas from the course

Q4 product launch · research support · client account hub · event planning workspace · job description
generator.

## Best practices

- **Start focused, then expand** — one project per use case, not one for everything.
- **Keep knowledge current** — stale documents produce stale answers.
- **Write clear instructions** — vague in, inconsistent out.
- **Name documents descriptively**, and keep related files together so Claude can connect them.
- **Reference documents by name** in your prompts to focus retrieval ("based on our Q3 report…").

## Reflection

What ongoing work deserves a project? What are you re-explaining or re-uploading every week? If
you're on a team, which projects should be shared?

## If you remember one thing

A project is where **persistent context** lives. If you've explained the same background twice, you
should have made one.
