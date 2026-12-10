> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# SkillReducer: Optimizing LLM Agent Skills for Token Efficiency — In Plain Language

## What is this about?

Think of an AI coding agent as a handy assistant that can call on "skills" — little
packets of instructions like "how to do JWT login" or "how to plan a product launch."

Each skill has a short label (a description the agent uses to pick the right skill)
and a longer body (the actual instructions), plus sometimes extra reference files.

The problem: every time the agent uses a skill, all of that text is pasted into its
working memory, called the context window. That costs money and clutters its thinking.

Researchers looked at 55,315 real public skills and found they are badly bloated.
About 26.4% have no usable description at all, so the agent cannot even find them.
Only 38.5% of the body text is real "do this" rules — the rest is background chat,
examples, and templates loaded whether needed or not.

SkillReducer is a cleanup tool that shrinks skills before they are ever used, so each
call loads far fewer tokens without breaking what the skill can do.

## Why does it matter?

Because the cost hits you on every single call, not just once.

A 10,000-token skill can cost $0.03 to $0.15 each time it runs at current API prices.
A busy team running agents all day can burn through hundreds of dollars on filler text.

Bloat also distracts the agent. Like a cook buried in stories before the recipe steps,
the model can miss the important instruction hidden among explanations and old examples.

The study shows this is not a rare edge case — it is the norm. One group of 100 curated
skills dragged along 505 reference files totaling 1.67 million tokens, often injected
even when the task needed only a small piece.

Shrinking skills once, up front, pays off within a few hundred uses. The paper reports
about $14–18 to process 600 skills, then roughly 27% lower input cost on every call after.

## How does it work?

SkillReducer works in two cleanup stages, each with safety checks that put content back if needed.

**Stage 1: fix the label.**

First it trims long descriptions down to only the words that help the agent pick correctly.
It splits the description into small ideas, then tries deleting combinations — a classic
"delta debugging" search — keeping only the smallest set that still routes correctly.

It tests routing with a fake quiz: the target skill plus four look-alike competitors and
one deliberately confusing copy, with order shuffled. The shortest text that still wins
every quiz question survives, then gets rewritten more crisply.

Then it does a real-world check: it installs the short label in the Claude Code agent
and sees if real queries still trigger the skill. If something broke, it restores up to
three deleted phrases, or falls back to the original label as a last resort.

For the 26.4% of skills with missing or tiny labels, it writes a fresh one from the body:
what the skill does, when to use it, and unique names like libraries or endpoints.

Result: about 48% shorter descriptions on average, with 100% routing preserved on working skills.

**Stage 2: split the instruction book into "always carry" and "fetch if needed."**

Next it sorts every paragraph of the body into five buckets: core rule, background,
example, template, or redundant junk. Only core rules stay in the always-loaded core,
tightened into short bullet points. The rest move into labeled side files like
`examples.md`, `templates.md`, and `background.md`, each tagged with when to open it.

It also removes overlap between the body and external reference files, drops references
under 30 tokens as redundant, and adds short "open me when..." notes plus keywords so the
agent can fetch side files with a file-read tool only when the task needs them.

Two safety gates guard this step. Gate 1 checks that every key idea from the original
is still present somewhere. Gate 2 runs five real tasks three ways — no skill, original
skill, compressed skill — and demands full retention. Failures promote the missing piece
back into the always-loaded core, up to two rounds. That loop fixed about 82% of failures.

A vivid example: the marketing-strategy skill went from 87 to 32 tokens for its label,
2,543 to 540 tokens for its core body, and 12,019 to 540 tokens per call for simple tasks.

## Where can this be used?

Anywhere agents load reusable instruction packs: coding assistants, customer-support bots,
data-analysis helpers, or teams sharing hundreds of internal skills on GitHub or a marketplace.

It is a build-time step for skill authors — clean the skill once, then every agent and
every model benefits. Tests show the shrunken skills transfer across five models from four
families (average retention 0.965) and to a different agent framework, OpenCode.

It helps most with long, messy, real-world skills: extra-large wild skills shrank by over
95% at the core. It also flags dead skills — about 10.7% never triggered even before shrinking,
so teams can retire them instead of paying to carry them forever.

Simple uniform tricks like chopping text or deleting low-surprise words perform much worse
at the same token budget, because they cut vital steps along with the fluff.

## Conclusions & takeaways

Skills were meant to save tokens by packaging knowledge, but most are packed like a suitcase
with no compartments — labels missing, rules mixed with stories, and reference binders glued on.

SkillReducer adds the compartments: a minimal label that still routes, a small always-loaded
core of real rules, and clearly labeled side files fetched on demand, all verified by routing
tests and real task runs with automatic repair.

The headline numbers: 48% shorter labels, 39% smaller bodies, ~27% lower cost per call,
with quality preserved or slightly improved (compressed skills beat originals on 86% of tests).

The deeper lesson is "less is more": removing distraction often helps agents perform better,
and careful sorting by content type beats blind truncation every time.

## Jargon decoder

| Term | What it means in plain words |
|------|-------------------------------|
| Skill | A reusable instruction pack an agent can load to do a specific job. |
| Description | The short label the agent reads to decide which skill to pick. |
| Body | The main instruction document loaded once a skill is chosen. |
| Reference file | Extra docs or templates attached to a skill, often loaded even if unneeded. |
| Context window | The agent's limited working memory that holds prompts, skills, and history. |
| Routing | Matching a user request to the right skill based on descriptions. |
| Delta debugging | A search trick that deletes pieces until only the essential ones remain. |
| Progressive disclosure | Loading a small core first and fetching extras only when needed. |
| Faithfulness check (Gate 1) | A review that confirms no key idea was lost in shrinking. |
| Task-based evaluation (Gate 2) | Testing shrunken vs. original skills on real tasks to confirm equal results. |
| Retention | A score for how much of the original skill's performance is kept after shrinking. |
| Less-is-more effect | The finding that shorter, cleaner skills sometimes perform better than long ones. |
