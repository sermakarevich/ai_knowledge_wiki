# Claude Code 101 — complete course pack

Anthropic's [**Claude Code 101**](https://anthropic-partners.skilljar.com/claude-code-101) — the
introductory course on Claude Code, the agentic coding tool — collected into one folder: every video
transcript, the full lesson text, and my summaries.

Built on 22 Oct 2026.

---

## What's in here

| Folder | What it holds |
|---|---|
| `transcripts/` | **11 transcripts** — one for every video (only "Code review" has none) |
| `lessons/` | **13 lesson files** — the full lesson text as published, with video headers |
| `summaries/` | `00-course-summary.md` (the course as one standalone document), **13 per-lesson summaries**, and `quick-reference.md` (decision tables for drills) |
| `resources/pages/` | Raw HTML snapshots of each Academy lesson, kept for provenance |
| `course.json` | The lesson → video → transcript map that generates `lessons/` and the transcript headers |

The scripts that build this live one level up, in [`../tools`](../tools). To process another course,
follow [`../COURSE_PLAYBOOK.md`](../COURSE_PLAYBOOK.md).

---

## The course in one paragraph

Claude Code is the same Claude as Claude.ai **with hands**: it sits in your project directory and can
read your files, edit them and run commands. That makes it an **agent** — it works in a loop of gather
context, take action, verify the result — and it changes the skill you need. The job is no longer writing
one perfect prompt; it is **managing an agent**: keep its context small and specific (`/compact`,
`/clear`, subagents), keep it on a leash you are comfortable with (four permission modes, with plan mode
as the safe fast lane), and review what it produced before you keep it (`/diff`, then `/code-review` from
a clean context). The process that ties it together is **explore → plan → code → commit**. Everything in
the second half of the course is about extending it: `CLAUDE.md` for always-on project memory, skills for
task-specific know-how, subagents for delegation, MCP for data outside the repo, and hooks when something
must happen every single time.

---

## How I got the material (investigation trail)

1. **Recon.** `curl -sIL` on the lesson URL you gave (`/claude-code-101/469788`) returns
   `302 → /claude-code-101?next=%2Fclaude-code-101%2F469788`: **gated**, not enrolled. The public landing
   page still carries the whole curriculum, so I parsed `<li class="section">` / `lesson-modular` out of
   it: **12 lessons in 5 sections** (the fifth being the Quiz), plus lesson IDs.
2. **Open version.** The same course is published on **Claude Academy**
   (`academy.claude.com/courses/claude-code-101`) with **the same 12 lesson names in the same order**.
   Differences: Academy makes the quiz its own page and has a completion badge instead of a certificate
   lesson. Lesson counts and names matched, so the Academy copy became the source.
3. **Lesson text.** Every Academy lesson page is server-rendered, so plain HTTP was enough: fetched each
   page, extracted `<article>`, converted with `tools/html2md.py`, and generated files with
   `tools/scrape_academy.py`.
4. **Videos.** The embeds are injected client-side (the HTML shows a skeleton loader, not an iframe), so
   a static fetch sees zero. I loaded all 12 lessons in the headless browser and read the live DOM: **11
   videos**, one YouTube-nocookie iframe each. `code-review` has **no video** — confirmed after
   scrolling, with no video widget in the DOM at all, not merely an unmounted one.
5. **Transcripts.** Pulled all 11 with `yt transcript --format txt --lang en`, then formatted with
   `tools/format_transcripts.py`. Every ID was verified against its watch page for title and duration;
   the durations sum to **2015 s ≈ 33.6 min**.
6. **Quiz.** Not reproduced. On Academy it requires a Claude sign-in ("Sign in to take the quiz"), and
   taking it would change your account's progress and badge, so I stopped at the lesson content.

Net effect: the gated course's content plus transcripts, without an account.

---

## Caveats

- **Transcripts are auto-captions**, lightly repaired for proper names ("Claude" is often heard as
  "Cloud", `CLAUDE.md` as "claw.md"). Faithful in substance; punctuation and some wording belong to
  YouTube's recogniser. Do not quote them as exact wording.
- **Code review (Lesson 7) is text-only and partly interactive.** Its two widgets — an interactive diff
  viewer and a "sort the four findings" drag-and-drop exercise — are client-rendered, so the prose is
  complete but the four findings themselves are **not in the page source** and are not reproduced here.
- **One inconsistency inside the course.** Lesson 6's video says MCP servers "load all of the tools
  available into context by default"; its own written text and Lesson 11 say tool names and instructions
  load, with full tool definitions loaded on demand through tool search. `quick-reference.md` follows the
  written lessons.
- **Permission modes are the fastest-moving part.** The four modes (manual, auto-accept, plan, auto) and
  "auto mode" in particular are as taught in October 2026; which mode a new session starts in already
  depends on version and settings. Check the current docs before relying on behaviour.
- **The bedrocks are versioned too**: `/code-review` with `low`/`high` effort, `/rewind`, `/context` and
  tool search are recent additions, not long-standing features.
- **Git is assumed** for `/diff` and `/code-review`. The course says so but does not teach git.
- **Licensing:** unlike the AI Fluency family (CC BY-NC-SA), this course carries no open licence on
  Skilljar or Academy. This folder is a private study copy — do not redistribute the lesson text.
