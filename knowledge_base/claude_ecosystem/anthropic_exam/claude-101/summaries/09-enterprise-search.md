# Lesson 9 — Enterprise search

**No video.** [Lesson text](../lessons/09-enterprise-search.md)

> **Plan availability:** Team and Enterprise only, and must be enabled by a workspace admin. On
> Free/Pro/Max you can skip this lesson.

## What it is

Enterprise Search adds a dedicated **"Ask {Your Org Name}"** option to the sidebar, built specifically
for finding and synthesising knowledge buried across your company's tools and data.

The framing that makes it click: **it's a pre-built project for your entire organisation** — the
company knowledge base is already loaded, so you skip setup and get context-aware answers. Unlike a
normal chat with connectors enabled, it's tuned for *information gathering*, using custom instructions
configured by Anthropic.

## What you'd ask it

Five categories from the lesson, each with sample questions:

**Getting up to speed** — "What happened yesterday while I was out?" · "Summarise key updates from the
last week" · "What are the current blockers on the Platform project?"

**Policy and process** — "What is our remote work policy?" · "How do I submit an expense report?" ·
"What's the process for requesting time off?"

**Research and analysis** — "What are the main reasons customers cite for choosing competitors?" ·
"Summarise discussions about the Q4 roadmap" · "Find information about our customer onboarding process"

**Onboarding** — "How does our authentication system work?" · "Who should I talk to about learning the
billing system?" · "What tools does engineering use for deployment?"

**Performance and project tracking** — "Find discussions and documents related to the marketing
campaign" · "What were the key decisions from last week's leadership meetings?"

When you ask, Claude searches across connected tools — SharePoint, Slack, Gmail, Google Drive — and
synthesises one answer, **always citing its sources**.

## Setup — two steps, two people

**Admin / Owner:** the project is enabled by default for all Team and Enterprise orgs, but an Owner
must complete initial setup:

1. Click "Ask Your Org" in the sidebar.
2. "Set up for your org" (or "Disable").
3. Connect tools — **Documents** (Google Drive or SharePoint) and **Chat** (Slack or Teams) are
   required; **Email** is recommended but optional.
4. "+ Add more" for anything else.
5. Name the project — whatever you type becomes "Ask [Name]" in everyone's sidebar.
6. Add a description → "Finish set up."

**User:** click the starred project → follow onboarding → authenticate each service you want to search
→ start asking. "Connect" in the project's Instructions section adds more sources later.

## The safety answer

> "Enterprise Search only shows what you already have permission to access in the original connected
> tool. Your conversations remain private, and your connected data isn't indexed or stored separately."

That first clause is the important one: **permissions are inherited, not extended**. Search doesn't
become a way to see documents you couldn't already open.

## If you remember one thing

It's organisational memory with your existing access controls — not a new data store, and not a
backdoor around permissions.
