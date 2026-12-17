# Claude Code 101 — course map

| # | Lesson | Section | Video | Length |
|---|---|---|---|---|
| 01 | What is Claude Code? | What is Claude Code? | [What is Claude Code?](https://www.youtube.com/watch?v=fl1DSmwQKKY) | 2:55 |
| 02 | How Claude Code works | What is Claude Code? | [How Claude Code Works](https://www.youtube.com/watch?v=6bs5b4FltCU) | 2:50 |
| 03 | Installing Claude Code | Your first prompt | [Installing Claude Code](https://www.youtube.com/watch?v=0kILa02vKuI) | 3:01 |
| 04 | Your first prompt | Your first prompt | [Your first Claude Code prompt](https://www.youtube.com/watch?v=gbetp6D7J_Q) | 2:27 |
| 05 | The explore → plan → code → commit workflow | Daily workflows | [The Explore → Plan → Code → Commit workflow](https://www.youtube.com/watch?v=xJQuF02NAK8) | 3:11 |
| 06 | Context management | Daily workflows | [Context Management in Claude Code](https://www.youtube.com/watch?v=eW3oTyfeWZ0) | 3:30 |
| 07 | Code review | Daily workflows | — (text only) | — |
| 08 | The CLAUDE.md file | Customizing Claude Code | [The CLAUDE.md file](https://www.youtube.com/watch?v=O0FGCxkHM-U) | 3:01 |
| 09 | Subagents | Customizing Claude Code | [What are subagents?](https://www.youtube.com/watch?v=jKErNxuxPXg) | 2:48 |
| 10 | Skills | Customizing Claude Code | [What are skills?](https://www.youtube.com/watch?v=bjdBVZa66oU) | 2:54 |
| 11 | MCP | Customizing Claude Code | [MCP in Claude Code](https://www.youtube.com/watch?v=kkBFmwkDzdo) | 3:37 |
| 12 | Hooks | Customizing Claude Code | [Hooks in Claude Code](https://www.youtube.com/watch?v=IkaPHiMDazM) | 3:21 |
| 13 | Quiz | Quiz | — (graded on the platform) | ~3 min |

**Total video: ~33.5 minutes across 11 videos in 11 lessons.** The course is video-plus-text; every
lesson except Code review has a short video, and every video has the same-named written lesson below it.

## Access map

| Platform | Status | Lessons | Notes |
|---|---|---|---|
| [Skilljar](https://anthropic-partners.skilljar.com/claude-code-101) | **login-gated** | 12 + quiz | The URL given: every lesson 302s to `/claude-code-101?next=…` unless signed in |
| [Claude Academy](https://academy.claude.com/courses/claude-code-101) | **open** | 12 + quiz + badge | Same lesson names, same order; this pack is built from it |

Academy differences: the quiz is a separate "Quiz" page rather than a lesson, and there is a completion
badge instead of a certificate lesson. The 12 teaching lessons are identical.

## Section contents

**1 · What is Claude Code?** — what the tool is, why "agent" is the defining word, and the loop it runs.

**2 · Your first prompt** — installing on all five surfaces, permission modes, plan mode, and a worked
dark-mode-toggle example.

**3 · Daily workflows** — the explore → plan → code → commit method, context management, and code review.

**4 · Customizing Claude Code** — the five extension points, in increasing order of authority:
`CLAUDE.md`, subagents, skills, MCP, hooks.

**5 · Quiz** — graded on the platform, ~3 minutes, produces the completion badge on Academy.

## Files

- `transcripts/NN-*.txt` — one per video (11 videos), auto-captions with a provenance header
- `lessons/NN-*.md` — the full lesson text, scraped from Claude Academy
- `summaries/NN-*.md` — my summary of that lesson
- `summaries/00-course-summary.md` — the whole course as one standalone document
- `summaries/quick-reference.md` — the distinctions and decision tables, for drills
- `resources/pages/` — the raw HTML snapshots the lessons were generated from
- `course.json` — the lesson → video → transcript map that drives the scripts
