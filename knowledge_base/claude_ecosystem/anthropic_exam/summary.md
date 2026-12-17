# anthropic_exam — Anthropic Academy courses, collected whole

Three free Anthropic Academy courses collected into complete course packs (built 20–22 Oct 2026): every video transcript, the full lesson text as published, per-lesson summaries plus a standalone course summary and quick-reference, course maps, and raw HTML snapshots of each lesson page kept for provenance. The scripts that scrape and build the packs (scrape_academy, html2md, format_transcripts, build_lessons, check_links) live in `tools/`; each course folder carries its own README, course.json lesson→video→transcript map and course-map.md.

## TL;DR

- **Claude Code 101** (`claude-code/`): Anthropic's introductory course on Claude Code, the agentic coding tool — 11 video transcripts and 13 lesson files covering the loop of gather context, take action, verify, from install through subagents, skills, hooks and MCP.
- **AI Fluency: Framework & Foundations** (`ai-fluency/`): Anthropic's free course on working with AI — 12 transcripts and 13 lessons organised around the AI Fluency framework (delegation, description, discernment, diligence), with a final assessment.
- **Claude 101** (`claude-101/`): Anthropic's product course on using Claude day to day, from a blank chat window to confident daily use — 6 transcripts and 14 lessons.

## Contents

| Folder | Holds |
|---|---|
| `<course>/transcripts/` | One transcript per video lesson |
| `<course>/lessons/` | Full lesson text as published, with video headers |
| `<course>/summaries/` | `00-course-summary.md`, per-lesson summaries, quick-reference |
| `<course>/resources/pages/` | Raw HTML snapshots of the Academy pages |
| `<course>/course.json`, `course-map.md` | Lesson → video → transcript map |
| `tools/` | The scrape/build scripts |
