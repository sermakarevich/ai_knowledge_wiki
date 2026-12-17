# Claude 101 — course summary

*A standalone read: what the course teaches, why, and the decisions it asks you to make.*

---

## 1. What this course is

Claude 101 is Anthropic's onboarding course for its own product. It takes someone who has never used
Claude to confident daily use: first conversation → prompting → Projects, artifacts and Skills →
connectors, Enterprise Search and Research → role-based use cases → the wider product surface.

- **13 lessons plus a quiz**, about 2.5 hours, finishing with a shareable completion badge.
- **Prerequisites:** a Claude account on any plan and no prior AI experience. A few features (Cowork,
  Research, Enterprise Search) need paid or team plans to try hands-on.
- **Audience:** new users at work, and existing users who want a structured tour of features they've
  been ignoring.
- **Format:** mostly reading with screenshots; only 8 videos across 5 lessons, about 32 minutes total.
- **Versions:** the Skilljar edition has 14 lessons; the open Claude Academy edition has 13 plus a
  quiz. They are the same course, and the Academy copy is more current (it reflects the 2026 Cowork
  rebrand).

## 2. The thesis

Everything in the course is a variation on one sentence: **you bring the context and the judgment;
Claude brings the intelligence.** The course closes with the plain version — *"Claude is designed to
be a collaborator, not a replacement. The best results come when you bring your expertise, context,
and judgment to the conversation."*

Three consequences follow, and they explain the course's shape:

1. **Direction beats cleverness.** Claude is deliberately steerable — it takes direction on
   personality, tone and behaviour. Most disappointing results are briefing failures, not capability
   failures. That's why the first half of the course is about communication, not features.
2. **You must be able to judge the output.** Hence the emphasis on finding your own failure modes,
   testing Claude against work whose answer you already know, and knowing when to distrust fluent
   prose.
3. **Where the work happens matters more than which model.** The same intelligence is available in a
   chat window, a folder, an inbox, a spreadsheet, a codebase and a browser. Choosing the surface is
   part of the skill.

The prompting framework the course teaches is explicitly adapted from the **AI Fluency framework** by
Rick Dakan and Joseph Feller, whose four competencies — **Delegation** (what work goes to AI),
**Description** (how you ask), **Discernment** (how you judge), **Diligence** (how you stay
responsible) — map onto the course almost one-to-one. Claude 101 is applied AI Fluency for a single
product.

## 3. Talking to Claude: the prompt formula

The single most reusable idea in the course. Before you type, decide three things:

1. **Set the stage** — your role, your objective, and the context Claude needs.
2. **Define the task** — the action: research, write, analyse, build.
3. **Specify the rules** — tone, style, format, and examples of what good looks like.

A worked example that uses all three:

> "I'm the marketing lead at an indie streaming startup, and we're preparing an investor pitch deck for
> Series A investors. Can you research the current state of the independent film streaming market and
> identify key trends, competitor positioning, and growth opportunities? Use current web research with
> citations and structure it as a professional report of up to 5 pages, with an executive summary,
> market analysis, competitive landscape, and growth opportunities."

Almost none of that is "prompt cleverness". It's the brief a good colleague would want. The course's
advice on tone is equally plain: talk to Claude the way you'd talk to a coworker — naturally, concisely,
conversationally.

**Context beyond the prompt** comes from four places, in ascending order of setup cost: **uploads**
(PDF, DOCX, CSV, TXT, images — Claude reads both text and visual elements), **custom instructions**
(Settings → Account → "Instructions for Claude", applied to every conversation), **Projects** (a
workspace with persistent knowledge, below), and **connectors** (live access to your tools, below).

## 4. When the answer is wrong

The course names five recurring failures and their fixes. This table is the practical core of the
first third of the course:

| Symptom | What's really happening | Fix |
|---|---|---|
| **Too generic** | Not enough context about your situation | Add audience, role, constraints — not "write an email about the delay" but "to our enterprise client, second delay in a row, they've been patient so far, professional but apologetic" |
| **Wrong length** | It's guessing | State it: "two paragraphs", "under 100 words", "comprehensive, length isn't a concern" |
| **Wrong format** | It understood *what*, not *how to present it* | Show an example, or describe the structure: "bullet points with bold headers" |
| **Confidently wrong** | Hallucination, especially with specific facts and niche topics | Verify independently for high-stakes work; ask for sources or a confidence level; enable web search |
| **Wrong tone** | It defaults to helpful-and-professional | Describe the tone in plain words, or paste a sample of the style you want |

Two habits sit above the table. **First, iteration is the method:** treat the first response as a
starting point, give *specific* feedback ("cut the first two paragraphs, make the conclusion
action-oriented" beats "make it shorter"), and **start a fresh chat** rather than patching a derailed
one. **Second, test before you trust:** the course calls this a small *eval*. Pick a task you do
regularly, gather 5–10 examples of your own past work, write prompts that would produce them, and
compare. If Claude reproduces your quality, delegate with confidence; if it doesn't, you've learned
where human review is essential.

The course demonstrates this with a program director who analyses attendance versus job-placement data
every quarter. He gives Claude **last quarter's data, whose answer he already knows**, and compares
outputs. The first pass finds the headline correlation but misses a combined housing-assistance
programme — a context gap, fixed by a better brief. Pushing further (cohort analysis by enrolment
date) exposes a real capability gap: without enrolment dates in the data, Claude infers them, which he
doesn't want. He ends up with a validated method, a list of information he must always supply, and a
clear sense of what not to delegate. That procedure — *known answer, reproduce it, compare, refine or
decline* — generalises to almost any task.

## 5. The three shapes of work

The conceptual spine of the second half. You don't pick a tool first; you notice what kind of work is
in front of you, and the surface follows.

| Shape | Signals | Lives in |
|---|---|---|
| **Turn by turn** — the value is in the exchange | The next question depends on the answer; you want to stay in the loop on every turn; it's quick | **Chat** |
| **Hand off** — you describe an outcome, not a question | Multi-step work ending in finished files; spans your tools; should run on a schedule | **Cowork** |
| **Build software** | Reading, writing, testing and shipping code in a codebase | **Code tab** (Local or Cloud) |

**Chat** is a thinking partner: brainstorm, draft, edit, think out loud. The desktop app adds quick
entry (double-tap Option on Mac), screenshot and window sharing, dictation, and desktop connectors for
local tools.

**Cowork** is delegation. You describe the result and Claude plans it, does it and returns finished
work — with local folder access (it saves files back into your folder rather than handing you
downloads), scheduled tasks that run remotely even when your machine is asleep, parallel **subagents**
each with their own context, projects built around tasks, browser use for sites with no API, computer
use for apps with no connector, and role-specific **plugins** bundling skills, connectors and agents.
You keep control: Claude shows the plan, lets you watch progress, and stops for approval before
consequential actions like sending an email. Available on Pro, Max, Team and Enterprise.

**Code** is the developer workspace: reads the codebase, edits files, runs commands, shows visual
diffs and git history, locally or in the cloud. Autonomy is a setting — manually approve every change,
accept edits automatically, or plan first.

The common failure this prevents is **shape mismatch**: asking a question when you should have
delegated a task, or setting up an elaborate task for something that needed four turns of
conversation.

## 6. The organising layer: Projects, artifacts, Skills

Three features that all sound like "give Claude context" and are routinely confused.

**Projects store knowledge.** A project is a workspace with its own chat history, knowledge base,
instructions and memory — a dedicated environment for one work stream. Make one when you have
reference material you reuse, consistent requirements ("always formal", "always cite sources"), or
teammates who need the same foundation. Setup is three steps: create it (name, description,
visibility); write **project instructions** covering context, process, tone and requirements — these
apply to every chat in the project and amount to programming Claude's behaviour for that work; build
the **knowledge base** by uploading documents, with descriptive filenames so retrieval works. When the
knowledge base outgrows the context window, Claude switches to **RAG** (Retrieval Augmented
Generation): it searches the files and pulls in only what's relevant, expanding capacity up to about
10x without changing how you work. On Team and Enterprise plans projects can be shared with **view**,
**edit** or **owner** permissions.

**Artifacts hold the outputs.** An artifact is a standalone deliverable — document, deck, design,
dashboard, prototype, interactive tool — rendered beside the conversation and saved in the **Artifacts
tab**, so it outlives the chat and can be edited and shared. Three purpose-built formats exist:
**Claude Design** (landing pages, mockups, UI prototypes, with your design system and a direct-edit
canvas), **Claude Slides** (decks from notes or reports, editable slide by slide, exportable), and
**Claude Docs** (living documents with real-time co-editing, comments, and data pulled from connected
tools). You can change any of them three ways: edit directly, leave a comment for Claude on the exact
element, or just keep talking. Everything is private until shared; artifacts export to .pptx, .pdf,
.html, Google Docs/Slides or .docx.

The distinction worth memorising: an **artifact** lives inside Claude and is shared by link; **file
creation** (a Skill) hands you a downloadable .docx/.xlsx/.pptx to open elsewhere. Same request,
different container — pick the one that matches where the work has to go.

**Skills perform tasks.** A Skill is a folder of instructions, scripts and resources that Claude loads
dynamically so a task is done the same way every time. **Anthropic Skills** (Excel, Word, PowerPoint,
PDF creation) fire automatically; **custom Skills** encode your workflows — a brand-voice review, a
quarterly variance analysis, a compliance checklist. They need *code execution and file creation*
enabled, are managed under Customize → Skills, and can be applied to your actual uploads: Claude
produces **new versions** of your .xlsx/.pptx/.docx/.pdf rather than editing originals in place. You
create one by conversation — describe the workflow, answer Claude's interview, upload reference
material, save the generated skill. Because Skills can contain executable code, only install custom
ones from trusted sources and review them first.

The sentence to hold onto: **Projects store knowledge; Skills perform tasks.** A skill can reference
knowledge stored in a project — the project is the *what*, the skill is the *how*.

## 7. Reaching outward: connectors, Enterprise Search, Research

**Connectors** give Claude access to the tools you already use — reading, and often acting: searching
files, retrieving documents, updating records. They are powered by the **Model Context Protocol (MCP)**,
an open standard best understood as "USB-C for AI": one interface, any tool. **Web connectors** reach
cloud services (Drive, Slack, Notion, Jira, Stripe); **desktop extensions** reach local files and native
apps. Setup is find → connect → authenticate → grant permissions → test. The security model has three
guarantees worth remembering: access is **scoped** to what the connector needs, **Claude sees what you
see** (connecting your work email never grants your CEO's inbox), and access is **revocable** at any
time.

**Enterprise Search** is a pre-built project for your whole organisation, appearing as "Ask
{Your Org Name}" in the sidebar. It answers questions that span documents, chat threads and email —
"What's our remote work policy?", "What were the key decisions from last week's leadership meetings?"
— and always cites sources. An admin sets it up (Documents and Chat connectors required, email
recommended); users then authenticate their own accounts. Its safety property is the important part:
it **only surfaces what you already have permission to see** in the source tool, conversations stay
private, and the data isn't indexed or stored separately. Team and Enterprise plans only.

**Research** turns Claude into a systematic investigator. Rather than one search, it works agentically:
it **plans** the approach using Thinking, runs **many searches that build on each other**, **synthesises**
across the web and your connected integrations, and returns a report with **citations**. That takes
minutes, not seconds, and the wait is the point. Web search must be enabled for it to work. Because a
run is expensive in time, the brief matters: state the goal precisely, specify the sections you want,
include constraints, and ask Claude to help rewrite the prompt if you're unsure.

The three "reaching" features are best distinguished by **source**, not by feature name:

| You need | Use | Because |
|---|---|---|
| A comprehensive, cited report drawing on the web and your own tools | **Research** | Agentic, multi-source, verifiable, but slow |
| One quick fact, or one or two sources | **Web search** | Fast and sufficient |
| Deep reasoning with no external information — maths, debugging, logic | **Thinking** | The answer comes from reasoning, not retrieval |
| Your organisation's policies, decisions, threads and documents | **Enterprise Search** | It searches your company, with your permissions |

## 8. Beyond claude.ai

The course's closing point is that Claude is an intelligence, and claude.ai is one way to reach it.
Each surface is chosen by *where the work lives*:

- **Claude Code** — agentic coding in terminal, IDE, browser or Slack: builds features from
  descriptions, debugs from error messages, navigates unfamiliar codebases, automates lint fixes,
  merge conflicts and release notes.
- **Claude Tag** — Claude inside Slack: draft replies, summarise threads, prep for meetings from
  workspace history, onboard to a new team, or hand a bug report to Claude Code with the surrounding
  context. At Anthropic, Tag opens roughly 65% of product pull requests.
- **Claude Design** — prototypes from a brief, sketch or screenshot, on a canvas, respecting your
  design system; also at claude.ai/design and inside any conversation.
- **Claude for Microsoft 365** — sidebars in **Excel** (model comprehension, tracing #REF! and
  circular-reference errors, scenario updates), **PowerPoint** (drafting, tightening, restructuring
  while keeping your template), **Word** (drafting, revising, tracked changes and comments), and
  **Outlook** (triage, replies with thread and calendar context — currently beta and installed
  separately).
- **Claude in Chrome** — a browser sidebar that can observe and act on pages: summarising, filling
  forms, testing flows. Paid plans only, with granular permissions, prompt-injection protections,
  site restrictions, some categories blocked by default, and a confirmation step before sensitive
  actions like purchases.

Use cases by role follow the same pattern — a deliverable, not a question. General professional work
(status reports, feedback analysis, packaging brand guidelines as a skill), sales (battle cards,
deal prep, sales reports), marketing (campaign analysis, adapting content across channels), finance
(financial models, investment memos, decoding an inherited spreadsheet), HR (onboarding guides), legal
(discovery timelines and patterns), research (literature reviews, verifying statistics from raw data).

## 9. Constraints that change the answer

Availability is the most time-sensitive thing in this course, so treat it as a snapshot:

| Feature | Free | Pro / Max | Team / Enterprise |
|---|---|---|---|
| Claude.ai, Projects, Artifacts, Design/Slides/Docs | ✅ | ✅ | ✅ (admin can disable artifacts) |
| Skills | ✅ | ✅ | ✅ (Owner enables org-wide) |
| Connectors | ✅ | ✅ | ✅ (Owner adds for the org) |
| Cowork | ❌ | ✅ | ✅ |
| Research | ❌ | ✅ | ✅ |
| Enterprise Search | ❌ | ❌ | ✅ (admin setup) |
| Claude in Chrome | ❌ | ✅ | ✅ (admin can restrict sites) |

## 10. What's dated, and what to expect to change

- **Cowork has been folded into Claude** during 2026; the Academy lesson is already titled "How you'll
  work with Claude on your desktop" and treats Cowork as the hand-off surface.
- The Lesson 2 video's **"Use style" menu** has been deprecated since December 2025.
- **Plan availability moves constantly** — the table above reflects what the course claimed in October
  2026, not a promise.
- **Product names are the least stable part** of the course: Claude Tag, Claude Design, Microsoft 365
  add-ins and Chrome are all recent and still moving. The *concepts* — brief well, judge output, choose
  the shape of work, keep context where it belongs — are the durable part.

## 11. The five things worth carrying away

1. **Stage, task, rules.** Nearly every disappointing answer improves by adding the first.
2. **Iterate deliberately, and restart rather than patch.** First drafts are starting points; specific
   feedback beats vague dissatisfaction.
3. **Test on work whose answer you already know** before trusting a delegation.
4. **Pick the shape before the prompt** — Chat to think, Cowork to delegate, Code to ship.
5. **Projects store knowledge, Skills perform tasks, artifacts hold outputs, connectors reach your
   tools.** Most "which feature?" confusion dissolves once those four verbs are fixed.

## 12. Self-test

Answer these from the page alone:

1. What are the three parts of an effective prompt, and which AI Fluency competency do they come from?
2. Claude gives you a generic email. What is almost certainly missing, and what would you add?
3. Why does the course insist on testing Claude against data whose answer you already know?
4. You have a 40-page brief to turn into a finished PDF saved in a specific folder. Which shape of
   work, and why not Chat?
5. What is the difference between an artifact and a file created by a Skill?
6. When would you use Projects rather than Skills — and can you use both at once?
7. What does MCP standardise, and what are the three guarantees of the connector security model?
8. Distinguish Research, web search, Thinking and Enterprise Search by the *source* each draws on.
9. Why is "Claude sees what you see" the key safety claim for Enterprise Search?
10. Name two features that are unavailable on the Free plan.
