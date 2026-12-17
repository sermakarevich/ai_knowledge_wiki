# AI Fluency: Framework & Foundations — complete course pack

Everything from Anthropic's free course [**AI Fluency: Framework & Foundations**](https://anthropic-partners.skilljar.com/ai-fluency-framework-foundations/291863),
collected into one folder: full video transcripts, the lesson readings, and my summaries.

Built on 20 Oct 2026.

---

## What's in here

| Folder | What it holds |
|---|---|
| `transcripts/` | **12 transcripts** — one for every video in the course (+ the trailer), with video link and duration in the header |
| `lessons/` | **13 lesson files** — the actual course text: learning objectives, video summaries, key takeaways, exercises, resources (converted from the official course package) |
| `summaries/` | `00-course-summary.md` (whole course in 2 pages), **12 per-lesson summaries**, `4d-quick-reference.md` (one-page cheat sheet), and the final assessment with answers |
| `resources/` | Original handouts (PDF), the raw `.docx` lesson files, and the full course package — see `resources/README.md` |
| `course.json` | The lesson → video → transcript map that generates `lessons/` and the transcript headers |

The scripts that build this live one level up, in [`../tools`](../tools) — they're shared with the
other courses. To process another course, follow [`../COURSE_PLAYBOOK.md`](../COURSE_PLAYBOOK.md).

Start with **`summaries/00-course-summary.md`**, then `course-map.md` to see the whole structure at a glance.

---

## The course in one paragraph

AI fluency is the ability to work with AI **effectively, efficiently, ethically and safely**.
Anthropic and two academics (Prof. Rick Dakan, Ringling College; Prof. Joseph Feller, University
College Cork) argue that prompt "tricks" go stale, but four durable competencies do not — the
**4Ds**: **Delegation** (what work goes to AI and what stays with you), **Description** (how you
tell AI what you want), **Discernment** (how you judge what comes back) and **Diligence** (how you
stay responsible, transparent and accountable). These apply across three ways of working —
**automation**, **augmentation** and **agency**.

---

## Course at a glance

- **12 lessons**, ~70 minutes of video, 3–4 hours including exercises.
- **11 videos** on the official [Anthropic YouTube playlist](https://www.youtube.com/playlist?list=PLf2m23nhTg1NjL3-jL3s0qZCYzO07ZQPv)
  (two lessons — "Applying Delegation" and "The Description–Discernment Loop" — are exercise-only).
- **Free, no prerequisites.** Exercises use Claude but work with any assistant.
- Ends with a **10-question final assessment** and a certificate of completion.

---

## How I got the material (investigation trail)

The Skilljar page itself is gated: every lesson URL redirects to
`…/ai-fluency-framework-foundations?next=…` unless you are signed in, and nothing was logged in.
Rather than stop there, I used the fact that this course is published as **open educational
resources (CC BY-NC-SA 4.0)** by its authors:

1. **Course index** — scraped the public Skilljar landing page, which lists all 17 enrolled lessons
   (13 sections/lessons + quiz + certificate) with their lesson IDs.
2. **Videos** — found the official *AI Fluency Course* playlist on Anthropic's own YouTube channel.
   Videos are public, so transcripts were pulled with the `yt` CLI (auto-captions, English).
3. **Lesson text** — the authors publish the full course at [aifluencyframework.org](https://aifluencyframework.org/)
   and on [opencourses.ie](https://opencourses.ie/opencourse/ai-fluency-framework-foundations/).
   The HEA deployment guide links a downloadable course package
   (`AI-Fluency-Framework-Foundations.zip`) containing every lesson as a `.docx`, plus all handout
   PDFs. That package is the source of `lessons/` and `resources/`.
4. **Conversion** — `.docx` → Markdown with a small dependency-free script (`tools/docx2md.py`),
   then assembled per lesson (`tools/build_lessons.py`).

Net effect: the same content the enrolled course serves, including the readings and exercises,
without needing an account.

---

## Caveats

- **Transcripts are auto-captions.** They are faithful in substance but the punctuation and some
  wording belong to YouTube's speech recogniser, not the speakers. I fixed obvious name errors
  ("Enthropic", "Dacon"). Do not quote them as exact wording.
- **Video hosting differs.** Skilljar embeds the videos from Vimeo; the copies transcribed here are
  the same videos on YouTube (linked in each transcript header).
- **Handout PDFs are image-based** (several are OCR'd slides), so they are stored as-is rather than
  converted to text. The substance of each is covered in the corresponding lesson file and summary.
