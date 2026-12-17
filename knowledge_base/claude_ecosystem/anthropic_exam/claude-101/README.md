# Claude 101 — complete course pack

Anthropic's [**Claude 101**](https://anthropic-partners.skilljar.com/claude-101) — the product course
that takes you from a blank chat window to confident daily use — collected into one folder: every
video transcript, the full lesson text, and my summaries.

Built on 22 Oct 2026.

---

## What's in here

| Folder | What it holds |
|---|---|
| `transcripts/` | **8 transcripts** — one for every video in the course (5 lessons have video, 8 don't) |
| `lessons/` | **14 lesson files** — the full lesson text: key takeaways, walkthroughs, tables, reflections |
| `summaries/` | `00-course-summary.md` (2 pages), **14 per-lesson summaries**, and `quick-reference.md` (the decision tables) |
| `resources/pages/` | Raw HTML snapshots of each lesson, kept for provenance |
| `course.json` | The lesson → video → transcript map that generates `lessons/` and the transcript headers |

The scripts that build this live one level up, in [`../tools`](../tools). To process another course,
follow [`../COURSE_PLAYBOOK.md`](../COURSE_PLAYBOOK.md).

---

## The course in one paragraph

Claude is a **steerable thinking partner**, not a magic answer machine: you bring context and
judgment, it brings intelligence. Get good at three things and the rest is product detail — **brief
properly** (set the stage, define the task, specify rules), **iterate deliberately** (first drafts are
starting points; give specific feedback; restart rather than patch), and **pick the right shape of
work** (turn-by-turn Chat for thinking, Cowork for handing off multi-step jobs, Code for software).
Everything else is about where context lives — Projects hold knowledge, Skills hold processes,
Connectors reach your tools, Artifacts hold the outputs.

---

## How I got the material (investigation trail)

Claude 101 is **login-gated on Skilljar**: every lesson URL 302s to
`/claude-101?next=%2Fclaude-101%2F<id>` for an anonymous visitor, and no Skilljar session existed in
the browser profile.

1. **Curriculum** — scraped the public Skilljar landing page: 14 lessons in 5 sections, all marked
   "Text Lesson" except the certificate (quiz), with a `videoHours` stat of 0.25 — i.e. the course is
   mostly reading, with a little video.
2. **Open version** — the same course is published on **Claude Academy**
   (`academy.claude.com/courses/claude-101`), openly and server-rendered: 13 lessons + quiz, updated
   for the 2026 Cowork rebrand. That became the source.
3. **Lesson text** — fetched each Academy page over plain HTTP, extracted the `<article>`, dropped the
   "Course roadmap" boilerplate, and converted to Markdown with a new `tools/html2md.py`.
4. **Videos** — the Academy pages inject YouTube embeds client-side, so a static fetch sees none. I
   loaded each lesson in the headless browser and read the live iframes: **8 videos across 5 lessons**
   (one lesson, "Other ways to work with Claude", has four).
5. **Transcripts** — pulled with the `yt` CLI. Two exceptions: the Skills video has captions disabled,
   and the Claude Code teaser has music-only captions.

Net effect: the enrolled course's content, plus transcripts, without needing an account.

---

## Caveats

- **Two videos have no usable transcript.** "Slides, spreadsheets and contract redlines" (Lesson 7)
  has **no narration** — the Academy page says so ("screen demonstration with background audio only")
  and YouTube has captions disabled. "Claude Code on the web" (Lesson 12) returns music-only
  captions. Both are noted in place; the surrounding lesson text covers the substance.
- **Transcripts are auto-captions.** Faithful in substance, but punctuation and some wording belong to
  YouTube's recogniser. Don't quote them as exact wording.
- **The quiz is not included.** It's graded on the platform and unlocking the badge is the point;
  `summaries/14-certificate-of-completion.md` lists what it tests.
- **Product courses age.** Lessons 4, 6, 7 and 12 describe features Anthropic is actively renaming
  (Cowork folding into Claude, Claude Tag, Claude Design, Microsoft 365 add-ins). `quick-reference.md`
  records availability as the course stated it in October 2026.
- **The Academy version is 13 lessons, Skilljar 14** — Academy treats the certificate as a quiz +
  badge rather than a lesson.
