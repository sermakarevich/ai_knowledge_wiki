# Claude 101 — one-page reference

*The distinctions the course and its quiz turn on.*

---

## The prompt formula

```
SET THE STAGE   →  your role, the objective, the context
DEFINE THE TASK →  the action: write / analyse / build
SPECIFY RULES   →  tone, format, style, examples
```

Adapted from the **Description** competency of the 4D AI Fluency framework.

---

## Three shapes of work

| Shape | Signals | Lives in |
|---|---|---|
| **Turn by turn** | The next question depends on the answer; you want to stay in the loop; it's quick | **Chat** |
| **Hand off** | Multi-step; finished files in a folder; spans tools; runs on a schedule | **Cowork** |
| **Build software** | Code in a codebase; diffs, tests, commits | **Code tab** (Local / Cloud) |

---

## Four "context" features — don't confuse them

| Feature | Holds | One-liner | Persists |
|---|---|---|---|
| **Project** | Documents, reference material, instructions, memory | Stores **knowledge** | Across all chats in the project |
| **Skill** | Instructions + scripts + resources for a process | Performs **tasks** | Applied whenever invoked |
| **Artifact** | The deliverable itself — doc, deck, design, code | Where work **lives** | In the Artifacts tab, shareable by link |
| **Connector** | Live access to a tool (Drive, Slack, Jira…) | Where context **comes from** | Until revoked |

**Projects + Skills compose:** a skill can pull knowledge from a project. Project = *what*, Skill = *how*.

---

## Artifact vs file

| | Artifact | File creation (Skill) |
|---|---|---|
| **Where it lives** | Inside Claude, in the Artifacts tab | Downloads to your machine |
| **How you share** | Link / org sharing | Send the file |
| **Editing** | Direct edit, comment, or ask | Re-upload, regenerate |
| **Good for** | Living docs, decks, designs, prototypes, dashboards | .docx / .xlsx / .pptx / .pdf for other tools |

---

## Research vs web search vs Thinking vs Enterprise Search

| Use | When | Sources |
|---|---|---|
| **Research** | Comprehensive multi-source report; hours of manual work; comparative analysis; needs citations | Web **+** your integrations |
| **Web search** | One quick fact; one or two sources; speed matters | Web |
| **Thinking** | Deep reasoning with no external information — maths, debugging, logic | None |
| **Enterprise Search** | Your organisation's policies, decisions, threads, docs | Your company's tools |

Research takes **minutes**; it is agentic (plans → many searches → synthesises → cites).

---

## Plan availability (as the course states it, Oct 2026)

| Feature | Free | Pro / Max | Team / Enterprise |
|---|---|---|---|
| Claude.ai, Projects, Artifacts | ✅ | ✅ | ✅ (admin can disable artifacts) |
| Claude Design / Slides / Docs | ✅ | ✅ | ✅ (admin controls) |
| Skills | ✅ (needs code execution on) | ✅ | ✅ (Owner enables org-wide) |
| Connectors | ✅ | ✅ | ✅ (Owner adds for org) |
| **Cowork** | ❌ | ✅ | ✅ |
| **Research** | ❌ | ✅ | ✅ |
| **Enterprise Search** | ❌ | ❌ | ✅ (admin setup) |
| **Claude in Chrome** | ❌ | ✅ | ✅ (admin can restrict sites) |
| Claude for Outlook | — | — | beta, separate install |

---

## The 4Ds, mapped to the product

| Competency | What it looks like in Claude 101 |
|---|---|
| **Delegation** | Chat vs Cowork vs Code; what to hand off at all; the "test on known data" method |
| **Description** | Stage / task / rules; uploads; project instructions; skill definitions |
| **Discernment** | The troubleshooting table; evaluating product, process, performance; small evals |
| **Diligence** | Scoped connector permissions; "Claude sees what you see"; verifying facts; disclosure |

---

## Troubleshooting, condensed

| Symptom | Fix |
|---|---|
| Generic | More context: role, audience, constraints |
| Wrong length | State it: "two paragraphs", "under 100 words" |
| Wrong format | Show an example, or describe the structure |
| Confidently wrong | Verify; ask for sources/confidence; enable web search |
| Wrong tone | Describe the tone; supply a sample |
| Conversation derailed | Start a fresh chat |

---

## Common confusions

| Confusion | Resolution |
|---|---|
| "Projects and Skills are the same thing" | Projects = knowledge, Skills = process |
| "Artifacts are just formatted chat" | They're saved, editable, shareable objects outside the conversation |
| "Research is web search with extra steps" | It's agentic and multi-source, and it cites |
| "Enterprise Search can find anything" | It inherits your permissions — no widening of access |
| "MCP is an Anthropic product" | It's an open standard for connectors ("USB-C for AI") |
| "A bigger model fixes a bad brief" | Change the shape (Chat/Cowork/Code) or the context first |

---

## Vocabulary

**MCP** — Model Context Protocol, the open standard behind connectors.
**RAG** — Retrieval Augmented Generation: when a knowledge base outgrows the context window, Claude
searches it and pulls only the relevant parts (up to ~10x capacity).
**Constitutional AI** — the principles-based training approach behind Claude's behaviour.
**Thinking** — extended reasoning before answering; more latency, better on hard problems.
**Subagents** — parallel background workers used in Cowork.
**Plugins** — prebuilt bundles of skills + connectors + agents for a role.
