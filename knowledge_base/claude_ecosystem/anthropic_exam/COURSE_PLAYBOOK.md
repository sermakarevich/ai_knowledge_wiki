# How to process an Anthropic Academy course

Reusable recipe for turning a Skilljar course into a local study pack: transcripts of every video,
the lesson text, summaries, and a one-page reference.

It was written from the **AI Fluency: Framework & Foundations** run (`ai-fluency/`), which is the
worked example — when in doubt, copy what that folder looks like.

> **The one idea that makes this fast:** most Anthropic Academy courses are also published as
> **open educational resources** or on **Anthropic's own YouTube channel**. Check for those before
> fighting a login wall. The whole AI Fluency family is CC BY-NC-SA.

---

## 0. Before you start

```bash
cd ~/ai/knowledge/research/anthropic_exam
mkdir -p <slug>/{transcripts,lessons,summaries,resources}
```

Pick `<slug>` from the course name: `ai-fluency`, `teaching-ai-fluency`, `ai-fluency-for-educators`,
`ai-fluency-for-students`, `claude-code`, …

Output convention (keep it identical across courses so they stay greppable):

```
<slug>/
├── README.md            # what's here + how it was obtained + caveats
├── course-map.md        # lesson | video | length | exercise, one table
├── course.json          # machine-readable lesson/video map (drives the scripts)
├── transcripts/         # one .txt per video, header + ~140-word paragraphs
├── lessons/             # one .md per lesson, generated from the OER package
├── summaries/           # 00-course-summary, per-lesson, cheat sheet, quiz answers
├── resources/           # original package, handouts, licence
└── (tools live in ../tools, shared across courses)
```

---

## 1. Recon: is the course actually gated?

```bash
curl -sIL "https://anthropic-partners.skilljar.com/<course-slug>/<lesson-id>" | grep -i "^location"
```

- `location: /<course-slug>?next=%2F<course-slug>%2F<lesson-id>` → **gated**, you are not enrolled.
- `200` and the real lesson HTML → you already have a session (rare, cookies expire).

`curl -s https://anthropic-partners.skilljar.com/<course-slug> | grep -o 'data-url="[^"]*"'` gives the
public curriculum with lesson IDs even when gated. That's your spine: **sections, lesson names, IDs**.

Some courses put the whole curriculum inside a JS blob instead of `data-url` attributes. In that case
open the page in the browser and read the snapshot, or grep the HTML for
`/ai-fluency-framework-foundations/\d{5,6}` style links.

## 2. Look for the open version first

Try, in this order:

| Source | What you get |
|---|---|
| **`academy.claude.com/courses/<slug>`** | **The same course, open, server-rendered.** Usually the fastest route — see the note below |
| `aifluencyframework.org` | Index of the AI Fluency family of courses, with licensing and links to the OER copies |
| `opencourses.ie/opencourse/<name>/` | Moodle mirror; the page links the **HEA deployment guide** |
| HEA guide PDF (`hub.teachingandlearning.ie/…/AIFluency_Course_Deployment_Resource_Guide.pdf`) | Contains **direct download URLs** for the full course package |
| `youtube.com/@anthropic-ai/playlists` | Official video playlists |
| `claude.com/courses` | Course catalogue with lecture/video/quiz counts (useful sanity check) |

### Claude Academy is the best-kept secret here

Anthropic moved most courses to **Claude Academy** (`academy.claude.com`). It needs no login, and each
lesson page is **server-rendered**, so `curl` is enough — no browser, no scraper stack:

```bash
curl -s "https://academy.claude.com/courses/claude-101/what-is-claude" | grep -c "<article"
```

Check whether the Skilljar course and the Academy course are the same thing before assuming:

```bash
curl -s https://anthropic-partners.skilljar.com/<slug> | grep -oE 'data-url="[^"]*"'
grep -oE '/courses/<slug>/[a-z0-9-]+' /tmp/academy-course-page.html | sort -u
```

Compare lesson counts and names. Claude 101 was Skilljar 14 / Academy 13, with one lesson renamed for
the 2026 Cowork rebrand — close enough, and the Academy copy was more current. Claude Code 101 was
**identical**: Skilljar 12 lessons in 5 sections, Academy the same 12 names in the same order, with the
quiz promoted to its own page and a badge replacing the certificate lesson.

If they match, scrape Academy with `tools/scrape_academy.py` (see step 5b) and skip everything below
about OER packages.

Grep the deployment guide for download links — there are usually several, and they are not equal:

```bash
curl -sL -o /tmp/guide.pdf "<guide-url>"
python3 - <<'EOF'
import re
d = open('/tmp/guide.pdf', 'rb').read()
urls = {u.decode() for u in re.findall(rb'https?://[^)\s<>]{20,200}', d)}
print('\n'.join(sorted(urls)))
EOF
```

**Download the `.zip`, not the `.imscc`.** On the AI Fluency course the `.imscc` was 204 MB and still
downloading after three minutes; the plain `AI-Fluency-Framework-Foundations.zip` was 9 MB and
complete. Both hold the same `.docx` lesson files and PDF handouts.

```bash
cd <slug>/resources
curl -sL --max-time 120 -o course_assets.zip "<zip-url>"
unzip -t course_assets.zip | tail -2          # verify before extracting
unzip -q -o course_assets.zip -x "__MACOSX/*"
find . -name ".DS_Store" -delete
find . -name '~$*' -delete                    # Word lock files left by the authors
```

## 3. Get the video list

The OER lesson folders tell you *which* lessons have video (`N.1 Video- …docx`), but not the YouTube
IDs. Find the official playlist and parse it.

Search results and playlist pages now use `lockupViewModel` (not the old `videoRenderer`), so the
naive scrape returns nothing:

```python
import json, re, urllib.request
H = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
                   "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36"}

def yt(url):
    t = urllib.request.urlopen(urllib.request.Request(url, headers=H)).read().decode()
    d = json.loads(re.search(r'ytInitialData\s*=\s*(\{.*?\})\s*;\s*</script>', t, re.S).group(1))
    out = []
    def walk(o):
        if isinstance(o, dict):
            if "lockupViewModel" in o:
                l = o["lockupViewModel"]
                out.append((l.get("contentId"),
                            l.get("metadata", {}).get("lockupMetadataViewModel", {})
                             .get("title", {}).get("content")))
            for v in o.values():
                walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)
    walk(d)
    return out

print(yt("https://www.youtube.com/playlist?list=PLf2m23nhTg1NjL3-jL3s0qZCYzO07ZQPv"))
```

- Playlist IDs come from `https://www.youtube.com/@anthropic-ai/playlists` (also `lockupViewModel`).
- Titles arrive **localised** (Polish in this profile) — don't trust them; take English titles from
  the video page (`"videoDetails":{…"title":"…","lengthSeconds":"…"}`) and the transcript itself.
- Expect **fewer videos than lessons**. "Applying Delegation" and "The Description–Discernment Loop"
  have no video at all; don't hunt for them.
- Sanity check: sum the durations. AI Fluency came to ~71 min, matching the course's "approx. 70 mins".

## 4. Pull transcripts

```bash
yt transcript "https://www.youtube.com/watch?v=<id>" --format txt --lang en > transcripts/<name>.txt
```

Rules learned the hard way:

- **Always check the byte count.** `wc -c` of 0 means it silently failed.
- **IDs starting with `-`** must go in as a full URL (`watch?v=-UN9sNqQ0t4`) — the CLI reads the bare
  ID as a flag.
- Naming: prefix with the lesson number, add a letter for multi-video lessons —
  `02a-why-ai-fluency.txt`, `02b-4d-framework.txt`.
- **zsh does not word-split unquoted variables** (`for x in $pair; do` gives you the whole string).
  Use a function or `${pair%% *}`.
- No need for YouTube MCP tools or `yt-dlp`; `yt` is free and already installed.

## 5. Build the config, then generate

The config is the same shape either way — the only difference is whether lessons come from a `.docx`
package or from Academy pages.

### 5a. From an OER package (AI Fluency courses)

Write `<slug>/course.json` — the single source of truth for numbers, titles, video IDs, durations and
transcript names:

```json
{
  "title": "AI Fluency: Framework & Foundations",
  "source": "resources/AI Fluency Framework & Foundations",
  "extras": [
    {"title": "Course Trailer", "id": "-UN9sNqQ0t4", "len": "1:08", "transcript": "00-trailer"}
  ],
  "lessons": [
    {"num": "00", "folder": "0 Welcome", "title": "Welcome & course information", "videos": []},
    {"num": "02", "folder": "2 The AI Fluency Framework", "title": "The AI Fluency Framework",
     "videos": [
       {"title": "Lesson 2A: Why do we need AI Fluency?", "id": "4szRHy_CT7s",
        "len": "6:22", "transcript": "02a-why-ai-fluency"},
       {"title": "Lesson 2B: The 4D Framework", "id": "W4Ua6XFfX9w",
        "len": "5:20", "transcript": "02b-4d-framework"}
     ]}
  ]
}
```

`folder` must match the directory name inside the OER package **exactly** (they contain spaces,
hyphens and question marks). `num` and `title` are yours — use the course's own numbering.

### 5b. From Claude Academy (product courses)

Same config, with `slug` instead of `folder` and an `academy_course` key:

```json
{
  "title": "Claude 101",
  "academy_course": "claude-101",
  "lessons": [
    {"num": "02", "slug": "your-first-conversation-with-claude",
     "title": "Your first conversation with Claude",
     "videos": [{"title": "Getting started with Claude.ai", "id": "0vZ_UVLhSQQ",
                 "len": "5:19", "transcript": "02-first-conversation"}]},
    {"num": "14", "slug": "certificate-of-completion", "title": "Certificate of completion",
     "videos": [], "note": "Graded quiz on the platform — not reproduced here."}
  ]
}
```

### Then run

```bash
cd ~/ai/knowledge/research/anthropic_exam
python3 tools/build_lessons.py     <slug>/course.json    # docx -> lessons/*.md
python3 tools/scrape_academy.py    <slug>/course.json    # Academy -> lessons/*.md
python3 tools/format_transcripts.py <slug>/course.json   # headers + paragraphs
python3 tools/check_links.py       <slug> --skip resources
```

Use `build_lessons.py` **or** `scrape_academy.py`, not both — they write the same files.

All scripts are **re-runnable**: the two lesson builders clear `lessons/*.md` first (so a renamed
lesson doesn't leave an orphan), and `format_transcripts.py` strips its own header before rewriting, so
you can tune `NAME_FIXES` and rerun freely. If you change the config, rerun everything.

There is no `pandoc` or `python-docx` on this machine and no `pdftotext`, so `tools/docx2md.py` reads
`word/document.xml` straight out of the zip, and `tools/html2md.py` parses HTML with the standard
library. If a course package ever contains `.pptx`, that's the missing converter.

## 5c. Finding videos on Academy pages
Academy lesson pages are server-rendered **except for video embeds** — the YouTube iframes are
injected client-side, so `curl` sees zero. The Skills lesson even has captions disabled and says so in
its own text ("no spoken narration — screen demonstration with background audio only"), which is your
hint that no transcript will exist.

So: one browser pass, reading the live DOM.

```javascript
// per lesson URL, after navigate + ~2s wait
[...document.querySelectorAll('iframe')].map(x => x.src).filter(s => /youtu/.test(s))
```

Notes:

- The `browser_evaluate` tool **returns a formatted string**, not a JS value. Parse between
  `### Result` and `### Ran Playwright code`.
- Some embeds only mount after the video scrolls into view: if the result is empty, `window.scrollTo(0,
  document.body.scrollHeight)`, wait 2–3 seconds, re-check.
- Lessons genuinely without video are common (Claude 101: 8 of 13 lessons have none; Claude Code 101: 1
  of 12). Don't keep retrying one you've confirmed empty after a scroll.
- **Newer Academy pages wrap the iframe in a "living video" card** (`<div data-living-video
  data-title="…">` with Summary / Transcript tabs). The card is a good signal, but the iframe is what you
  need — select `[data-living-video] iframe`. The transcript tab is client-side and does not replace a
  real `yt` transcript.
- **Exercise widgets are a separate gap.** Interactive components (diff viewers, drag-and-drop sorting
  exercises) render client-side, so their content is absent from the `article` HTML. Expect prose that
  refers to something you cannot see ("the review came back with four findings"), and say so in the
  lesson note.
- Verify the ID is real before transcribing: fetch the watch page and read
  `"videoDetails":{…"title":"…","lengthSeconds":"…"}`.

## 6. Write the summaries

This is the part the scripts cannot do. Budget most of the time here. Read the transcripts
(`read` the files; ~60 KB total for AI Fluency, comfortable in one pass) and skim `lessons/*.md` for
the exercises and the official "key takeaways" wording.

### The 00 summary is a standalone document, not an index

This is the rule that matters. **`summaries/00-course-summary.md` must be readable on its own.** Someone
who has never opened the course — or this folder — should finish it understanding what the course
teaches and why, without needing any other file.

**The test:** hand only `00-course-summary.md` to a competent person who hasn't taken the course. Can
they explain the core concepts, make the same distinctions the course makes, choose correctly between
the options it presents, and answer a quiz on it? If they need to open `quick-reference.md` or a lesson
summary to fill a gap, the summary is not finished.

**The level:** one step *above* the per-lesson summaries. Per-lesson files are the detail — every
example, every step of an exercise, every quote. The 00 file is the course as a coherent argument:
mechanisms instead of procedures, distinctions instead of inventories, and only the examples that
carry a concept.

Concretely, it must contain:

- **Scope** — what the course is, how long, who it's for, prerequisites, and which version this is.
- **The thesis in plain language**, before any vocabulary. Why does this course exist?
- **Every named concept, defined in place.** Not "artifacts exist" but what an artifact *is* and how it
  differs from the nearest thing it's confused with. A term that only appears in the glossary of
  another file is a gap.
- **Every decision the course teaches someone to make**, as a table or a short rule: which mode, which
  feature, which model, when to use X instead of Y. These are the parts readers actually come back for.
- **The concrete methods**, compressed but complete: the prompt formula, the iteration loop, the eval
  procedure, any numbered process. A reader should be able to *do* the central technique after reading.
- **Constraints that change the answer** — plan availability, admin toggles, beta features.
- **Caveats** — what is dated, deprecated, or likely to change, stated once and plainly.
- **A self-test** — 6–10 questions answerable from the page itself.

Do **not** include: pointers to other files as a substitute for content ("see `quick-reference.md` for
these"), bare name-drops of features without explanation, course-admin trivia (quiz mechanics, badge
rules) beyond a line, or a "where to go next" section that exists only to describe the folder layout.

Length: **1,500–3,000 words** (4–6 pages; tables and a self-test inflate the word count without
inflating reading time), 8–12 headed sections. Tables are encouraged — they compress distinctions
better than prose. Written for a smart non-expert, per my standing instruction. A 00 file that comes
out *shorter* than the first per-lesson summary is almost certainly too thin.

### The other summary artefacts

**`summaries/NN-<lesson>.md`**, one per lesson, same skeleton every time. These carry the detail the 00
file abstracts away:

```markdown
# Lesson N — Title
**Video:** [title](url) · length · [transcript](../transcripts/xx.txt)

## What this lesson does
## Key points            (the substance — bullets, with the course's own examples)
## <the framework table / definition list for this lesson>
## Exercise              (what it asks you to do, and why it's designed that way)
## If you remember one thing
```

**`summaries/<topic>-quick-reference.md`** — one page of exact definitions and distinctions for recall
drills and exam prep. It duplicates the 00 summary's tables deliberately: the 00 file is for
*understanding*, the quick reference is for *retrieval practice*. If the two disagree, the 00 file is
wrong.

**`summaries/final-assessment-answers.md`** — if the course has a quiz, reproduce the questions with
answers **and reasoning**. Distractors are usually neighbouring terms (product *description* vs
product *discernment*), so the reasoning is the value. If the quiz sits behind a sign-in (Claude Academy
asks you to sign in to take it), do **not** take it on the user's behalf — their progress and badge
depend on it. Write `summaries/NN-quiz.md` instead: what the quiz covers and how to prepare.

**`README.md`** and **`course-map.md`** — copy the structure from `ai-fluency/`, replace the numbers.
Always include the *investigation trail* section: where the material came from, what was gated, what
is inferred. Future-you will not remember.

---

## 7. If the course really is walled

Only when steps 2–3 come up empty. This is browsing-as-Sergii; read
`ai show browsing/headless_browser` first.

```bash
~/ai/skills/browsing/headless-browser.sh status    # start | status | refresh | stop
~/ai/skills/browsing/headless-browser.sh start     # headless Chrome on :9222, your cookies
```

Use the `browser` tools (they attach over CDP to :9222). Notes:

- The helper is at `~/ai/skills/browsing/headless-browser.sh`. The `~/.browser/headless-browser.sh`
  symlink is **broken** (points at the old `knowledge/setup/` path) — use the real path.
- If Skilljar shows "Sign In", Sergii is not logged in and the cookie copy is stale. Ask him to log in
  in normal Chrome, then `headless-browser.sh refresh`. **Never register an account for him.**
- Skilljar may serve lesson text only after enrolment; scrape lesson by lesson, and stop at
  anything that looks like payment or an email-confirmation step.
- `browser_navigate` on a gated lesson redirecting to `?next=…` is the tell that the session is dead.
- Clean up: `stop` the browser and `rm -rf .playwright-mcp` (it drops snapshots/logs in the cwd).

---

## Gotchas index

| Symptom | Cause / fix |
|---|---|
| Lesson URL 302s to `?next=` | Not enrolled. Try `academy.claude.com/courses/<slug>`, an OER package, or log in via the browser. |
| Academy page has no `<article>` after `curl` | The lesson is client-rendered (e.g. the certificate page). Note it as a stub instead of scraping. |
| Academy lesson shows no video | Embeds are injected client-side, or the lesson simply has none (common). Check with the browser, after a scroll. |
| Video widget is a `data-living-video` div with a skeleton | Since late 2026 Academy wraps one youtube-nocookie iframe in a "living video" card (Summary / Transcript tabs). Query `[data-living-video] iframe` in the live DOM; the transcript tab is client-side too, so use `yt` for captions. |
| Interactive exercise text is missing ("the review came back with four findings" with nothing after) | Lesson widgets (diff viewers, drag-and-drop quizzes) are client-rendered and their data never appears in the HTML. Note it in the lesson header and README; do not try to reconstruct it. |
| Academy quiz page says "Sign in to take the quiz" | Quizzes are account-graded on Academy too, not just Skilljar. Stop at the lesson content — taking it changes the user's progress/badge. |
| Lesson text starts by repeating the lesson title | It is the video widget caption. `scrape_academy.py` now drops a leading line equal to the title. |
| Stray `Summary` / `Transcript` lines in scraped text | Segmented-control labels. In `PLACEHOLDER` in `scrape_academy.py`. |
| `browser_evaluate` returns a string, not data | The tool wraps output. Parse between `### Result` and `### Ran Playwright code`. |
| Academy links broken in `lessons/*.md` | Root-relative hrefs (`/courses/…`) must be prefixed with `https://academy.claude.com` in `clean()`. |
| Link text ends in "(opens in new tab)" | Screen-reader span inside the anchor; `clean()` strips it. |
| YouTube scrape returns an empty list | Page uses `lockupViewModel`, not `videoRenderer`. |
| Transcript file is 0 bytes | Bad/unknown ID, or ID starting with `-`. Pass the full URL. |
| `yt` says "transcripts are disabled" | The uploader turned captions off. Note it on the lesson; don't fake one. |
| Transcript is music lyrics or `[music]` | The video has no narration. Say so in the lesson header. |
| `for x in $pair` yields one iteration | zsh doesn't word-split. Use a function or `${pair%% *}`. |
| `.imscc` download never ends | Use the `.zip` from the same directory. |
| `pandoc: command not found` | Use `tools/docx2md.py`. |
| PDFs give no text | Handouts are image scans (`*Slide-OCR.pdf`); read them as images or rely on the docx text. |
| Nested bullets flattened | Check `w:ilvl` handling in `docx2md.py`. |
| Table rows merged into one line | Markdown table lines need `\n` between them — check the `table` branch in `html2md.py`. |
| Duplicate headings in `lessons/*.md` | `tidy()` drops a heading that repeats the file label; extend if a course differs. |
| `wc -w` changed after a rerun | Non-idempotent formatting. Rerun `format_transcripts.py` twice — it must be a no-op the second time. |

## Checklist

- [ ] Curriculum captured (sections, lessons, IDs) — in `README.md`
- [ ] Source chosen and justified: Academy scrape, OER package, or gated browser session
- [ ] OER route: package downloaded, `unzip -t` clean, `.DS_Store` and `~$*` removed
- [ ] Academy route: HTML snapshots saved under `resources/pages/`; lesson builders re-run cleanly and the
      lesson text has no widget artefacts (stray `Summary` / `Transcript`, duplicated title)
- [ ] `course.json` lists every lesson, including exercise-only ones and the quiz stub
- [ ] Every video has a transcript or an explicit "no captions / no narration" note
- [ ] Both lesson builders and `format_transcripts.py` re-run cleanly
- [ ] `check_links.py` passes
- [ ] Summaries: course summary, per-lesson, quick reference, quiz answers where a quiz exists
- [ ] **00 summary passes the standalone test** — no pointers to other files, every term defined in place
- [ ] `README.md` states sources, licence, and caveats (auto-captions, gated pages, dated product names)
- [ ] No stray junk: no `.playwright-mcp/`, no `transcripts/.txt`, browser stopped
