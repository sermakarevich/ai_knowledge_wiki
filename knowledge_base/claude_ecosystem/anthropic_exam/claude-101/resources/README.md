# Resources — Claude 101

## `pages/`

Raw HTML snapshots of every lesson page from Claude Academy, exactly as served on 22 Oct 2026:
`what-is-claude.html`, `introduction-to-projects.html`, …, plus `course-page.html` (the course index).

Why keep them:

- **Provenance.** `lessons/*.md` is generated from these by `tools/html2md.py`; if the converter
  improves, the source is here to regenerate from.
- **Offline reference.** The lessons contain tables, callouts and screenshots that a Markdown
  conversion flattens.
- **Drift detection.** When Anthropic updates the course, diffing a new snapshot against these shows
  exactly what changed — useful for a product course that renames features often.

They are not meant to be read directly (Tailwind class soup). Use `lessons/` for that.

## What is *not* here

There is no downloadable course package for Claude 101, unlike the AI Fluency courses. The Skilljar
version is login-gated and the Academy version is web-only, so the scraped HTML is the closest thing
to a source document.

Images referenced in `lessons/*.md` point back to `https://academy.claude.com/assets/...` rather than
being downloaded — they're product screenshots that will age faster than the text.

## Licence and attribution

Course content is © Anthropic PBC. This folder is a private study copy; don't redistribute it.
The AI Fluency framework referenced in Lesson 3 is by Rick Dakan and Joseph Feller (CC BY-NC-SA 4.0) —
see `../../ai-fluency/` for that course.
