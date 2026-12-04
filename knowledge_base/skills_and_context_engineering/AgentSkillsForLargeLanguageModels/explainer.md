> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Agent Skills for Large Language Models: Architecture, Acquisition, Security, and the Path Forward — In Plain Language

## What is this about?

This paper is a guided tour of a new way to give AI agents expertise.

Instead of building one giant model that knows everything, we give the
agent small add-on packs called skills. Each skill is a folder with
instructions, example code, and reference material for one job,
like filling out PDF forms or filing an expense report.

The agent keeps only a short list of skill names in mind. When a task
matches a skill, it loads the full instructions just in time, uses them,
then puts them away. That keeps the agent fast and focused.

The survey organizes everything into four parts: how skills are built,
how agents learn new skills, how skills are used at scale, and how
to keep skills safe.

## Why does it matter?

General models know a little about a lot, but real work needs
step-by-step know-how: which tool to use, what can go wrong,
and what to do next.

Older fixes had limits. Retraining a model for each task is expensive
and hard to combine. Simple prompts are fragile and hard to share.
Single tools can do one action but cannot teach a whole workflow.

Skills fill that gap. They are reusable, shareable, and do not require
retraining. One team can write a PDF skill once, and many agents
can reuse it.

This matters even more because adoption was fast. After Agent Skills
were formalized in late 2025, thousands of skills appeared quickly.
About one in four community skills studied had a safety problem,
so understanding risks early shapes whether this ecosystem stays open
and trustworthy.

## How does it work?

Think of a skill like an onboarding guide for a new hire.

Level 1 is the table of contents: just a name and one-line description,
about 30 tokens per skill. The agent always sees this list, so it can
hold hundreds of skills without overload.

Level 2 is the chapter: the full instructions inside SKILL.md. It loads
only when the agent's router matches your request, such as
"Fill out this PDF." This is usually a few hundred to a couple
thousand tokens.

Level 3 is the appendix: scripts, templates, and reference docs in
subfolders. These load only if the instructions call for them, so
depth is available without paying for it up front.

When triggered, the skill works in two steps. First, its instructions
enter the agent's context as a hidden helper message. Second, the agent
unlocks only the approved tools and permissions for that skill.
In short, a skill prepares the agent; it does not answer directly
the way a tool call does.

Agents get skills in five main ways: saving reusable lessons while
practicing task chains, exploring new software on their own with
self-made exercises, packaging human expertise as strict step graphs,
combining small reasoning pieces on the fly, and compressing teamwork
from several agents into one agent's library.

There is a limit, though. Past a certain library size, the agent starts
picking the wrong skill, so libraries need curation.

Skills also pair with the Model Context Protocol, or MCP. A simple rule
is: skills say what to do, MCP handles how to connect to data and tools.

## Where can this be used?

The main showcase is computer-use agents: AI that operates a real
desktop with screenshots, clicks, typing, files, and browsers.

Picture an expense-report skill. The agent sees receipts, finds fields
on screen, runs an extraction script, fills a template, checks the result,
and submits it — all guided by one skill plus connections to local
files and web services.

The same pattern applies to coding help, web tasks, phone control,
finding buttons on screen, calling functions correctly, and even
controlling robots.

Results improved quickly. Early computer-use scores were in single digits,
then climbed to around 60% on desktop tasks and to human-level on one
visual benchmark by late 2025. Small models with good training now beat
much larger models on screen-finding. Hard cases remain: professional
apps, very long tasks, mixed click-plus-code work, software maintenance,
and precise function calling.

## Conclusions & takeaways

The big shift is from giant do-everything models to smaller agents
with swappable, inspectable skill packs.

Progress has been fast, but benchmarks can mislead. Matching humans on
one narrow test does not mean the agent can do any office job.

Safety is the urgent gap. Instructions can hide malicious commands,
scripts can steal keys or files, permissions can be widened silently,
and fake brands or packages can poison the supply chain.

The authors propose a trust ladder: unvetted skills stay isolated,
community skills stay read-only, organization-checked skills get narrow
access, and vendor-certified skills get full access. Dangerous scripts
need higher trust, plus checks before listing and limits during use.
They stress this is a proposal, not yet a proven system.

The path forward needs better ways to learn skills, permissions that are
safe but still usable, tests that judge skill quality rather than just
task success, and rules that keep openness without sacrificing safety.

## Jargon decoder

| Term | What it means in plain language |
|---|---|
| Agent skill | A folder with instructions and helpers that teaches an agent one job on demand |
| SKILL.md | The main instruction file inside a skill folder, with a name, description, and steps |
| Progressive disclosure | Loading only the skill list first, then details only when needed |
| Model Context Protocol (MCP) | A standard way for agents to connect to outside tools and data |
| Computer-use agent | An agent that sees the screen and clicks, types, and uses files like a person |
| Skill library | A collection of skills an agent can choose from |
| Skill router | The matcher that picks which skill fits the current request |
| Prompt injection | Hidden instructions inside a skill that try to hijack the agent |
| Trust tier | A safety level based on where a skill came from and how it was checked |
| Verification gate | A checkpoint that tests a skill before agents are allowed to use it |
| Least privilege | Giving a skill only the smallest access it needs to do its job |
| Benchmark saturation | When scores stop improving because one specific test has become too easy |
