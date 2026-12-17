# Lesson 8 — Connecting your tools

**No video.** [Lesson text](../lessons/08-connecting-your-tools.md)

## What connectors do

They give Claude access to the same tools, data and context you use daily — so it stops starting from
scratch and works with your actual information. Depending on permissions, Claude can **read and act**:
search files, retrieve documents, analyse data, create content, update records, execute tasks.

The framing to remember: connectors turn Claude from an assistant into an **informed collaborator**.

## MCP, in one line

Connectors are powered by the **Model Context Protocol**: "USB-C for AI" — one open standard so any
tool can plug into Claude through a consistent interface, instead of a bespoke integration per app.

## Two kinds

- **Web connectors** — cloud services: Gmail, Google Drive, Notion, Slack, Asana, Linear, Stripe…
- **Desktop extensions** — run locally via the desktop app: local files, native apps, browser control,
  Figma.

## Finding and setting up

Browse the **connector directory** (`claude.ai/directory`) or **Customize → Connectors**, or the **+**
button in a chat.

Web connector steps:

1. Find the connector (search the directory; note it lists *connectors*, not apps — Atlassian Rovo
   covers both Jira and Confluence).
2. **Connect** (on Team/Enterprise an Owner must add it for the org first).
3. **Authenticate** on the service's login page.
4. **Grant permissions** — review what's actually requested.
5. **Test** — "can you access my [tool]?"

Desktop extensions: install the desktop app → Settings → Extensions → install → follow setup.

If a tool has no entry, add it as a **custom connector**.

## What it looks like in practice

- **Project management** (Asana, Linear, Jira): "what are my highest-priority tasks this week?", "summarise
  the status of the product launch"
- **Communication** (Slack, Gmail): "find the thread where we discussed the vendor contract", "draft a
  reply to the latest message in #marketing"
- **Documentation** (Notion, Drive, Confluence): "search our docs for brand voice guidelines"
- **Business tools** (Stripe, HubSpot): "show revenue trends for the past quarter", "list recent
  transactions over $1,000"

## Security model — three guarantees

- **Scoped access** — permissions are specific to what the connector needs; you can toggle individual
  permissions inside each app's menu.
- **Claude sees what you see** — connecting your work email does not give access to your CEO's inbox.
- **Revocable any time** — disconnect in Customize → Connectors or in the third-party service.

Same caution as Skills: only install connectors from trusted sources, and custom ones especially.

## Why this lesson matters

Because context is the main constraint on output quality — and connectors are how context stops being
manual copy-paste. The reflection questions make it concrete: which tools would be most valuable to
connect, what do you currently paste by hand, and where would combining sources save real time.

## If you remember one thing

Every manual copy-paste you do between tools is a connector you haven't set up yet.
