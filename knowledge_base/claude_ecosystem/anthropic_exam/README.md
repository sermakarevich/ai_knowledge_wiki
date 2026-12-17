# Anthropic Academy — course study packs

Local copies of Anthropic Academy (Skilljar) courses, turned into study material: **transcripts of
every video**, the **lesson text and exercises**, and **summaries** written for humans rather than
for the platform.

## How to process a new course

→ **[`COURSE_PLAYBOOK.md`](COURSE_PLAYBOOK.md)** — the full recipe, end to end, including what to do
when the course is behind a login.

Short version:

```bash
mkdir -p <slug>/{transcripts,lessons,summaries,resources}
# 1. recon the Skilljar curriculum, 2. find the OER package / YouTube playlist,
# 3. write <slug>/course.json, 4. run:
python3 tools/build_lessons.py     <slug>/course.json
python3 tools/format_transcripts.py <slug>/course.json
python3 tools/check_links.py       <slug> --skip resources
```

## Courses so far

| Course | Folder | Lessons | Videos | Notes |
|---|---|---|---|---|
| AI Fluency: Framework & Foundations | [`ai-fluency/`](ai-fluency/README.md) | 12 (+welcome, additional) | 11 + trailer, ~71 min | OER package; full summaries + quiz answers |
| Claude 101 | [`claude-101/`](claude-101/README.md) | 13 + quiz | 8, ~32 min | Gated on Skilljar, open on Claude Academy; text-first course |
| Claude Code 101 | [`claude-code/`](claude-code/README.md) | 12 + quiz | 11, ~33.5 min | Gated on Skilljar, open on Claude Academy; one text-only lesson (Code review) |

## Shared tooling

| Tool | What it does |
|---|---|
| `tools/docx2md.py` | Dependency-free `.docx` → Markdown (headings, nested lists, bold, tables). No pandoc needed. |
| `tools/html2md.py` | Dependency-free HTML → Markdown, for Academy lesson pages (semantic tags, drops icons/nav) |
| `tools/build_lessons.py` | Turns an unpacked OER course package into `lessons/*.md` using a `course.json` |
| `tools/scrape_academy.py` | Turns Claude Academy lesson pages into `lessons/*.md` using the same `course.json` |
| `tools/format_transcripts.py` | Adds a provenance header and readable paragraphs to raw `yt` transcripts; safe to re-run |
| `tools/check_links.py` | Verifies every relative Markdown link in a course folder resolves |

## Licensing note

Course content belongs to its authors. The AI Fluency courses are **© 2025 Rick Dakan, Joseph Feller
and Anthropic PBC**, released under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)
— free to reuse with attribution, non-commercially, share-alike. Check the licence of each new course
before redistributing anything from this folder.
