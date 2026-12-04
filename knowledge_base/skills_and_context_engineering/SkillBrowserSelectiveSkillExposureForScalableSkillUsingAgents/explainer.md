> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# SkillBrowser: Selective Skill Exposure for Scalable Skill-Using Agents — In Plain Language

## What is this about?

Imagine an AI assistant that has a giant library of how-to guides — over 26,000 of them.
Each guide, called a skill, tells it how to do one job: apply a math theorem,
use a medical formula, follow a logic rule, or call a software library.

The problem: how does the assistant pick the right guide without getting overwhelmed?

This paper proposes an idea called Selective Skill Exposure.
The rule is simple: show the assistant only the procedural help it needs right now,
and keep everything else out of its working memory so it does not get distracted.

Its system is called SkillBrowser. Instead of dumping a huge catalog in front of the agent,
or guessing upfront which guides might help, the agent itself asks for help only when
it feels stuck, using a reusable helper called a Meta-Skill.

That helper lets the agent say, in effect: "Here is what I am trying to do,
here is the context so far, and here is the capability I am missing — find me that."

A search engine called SkillGrep then finds a handful of matching guides
and loads only those into the conversation.

## Why does it matter?

Older approaches fail in two opposite ways, and the paper measures both.

The first is progressive disclosure: show a short list of all skill names
and descriptions, then load details on demand. It sounds efficient,
but the short list itself grows with the library.
On a medical task, showing 4 descriptions gave 76% success at loading the right skill,
but showing 32 dropped that to 49% and lowered accuracy from 69% to 59%.
On a theorem task, showing 512 descriptions dropped success from 71% to 7%.
More metadata means more noise, more context used up, and a worse choice.

The second is static retrieval: guess the needed skills once from the user's first message,
then paste them in before solving starts. That fails when the first message is messy
or when the real need only appears halfway through reasoning.
From the original query alone, retrieval found the right skill in the top 5
only about 32 times out of 100 on logic and math tasks,
even though the agent could pick it almost perfectly when shown the candidates directly.

Worse, pasting in unneeded guides can break answers the agent already had right.
Blindly injecting skills hurts the easy cases it could have solved alone.
Selective exposure is meant to fix both problems: no giant catalog, no premature guess.

## How does it work?

SkillBrowser splits the job into two parts: offline preparation and online asking.

Offline, SkillGrep prepares the library. Each skill is split into searchable metadata
and full instructions. The metadata includes a description, what it can do,
when to use it, example questions, tags, and input and output types.
The full instructions are kept intact but hidden until needed.

Warning-like sections — "do not use this when..." — are kept aside as negative evidence,
so they can veto a bad match rather than attract one.

Online, the agent works normally. There is no separate "should I search?" checkpoint.
Whenever it senses it lacks a capability, it uses the Meta-Skill to write
a structured request. That request has plain parts: a short capability description,
task context, required and nice-to-have abilities, input and output hints,
positive and negative signals, and hard constraints.

SkillGrep matches that request three ways and combines the results:

- Exact-word matching catches names of formulas, methods, libraries, and tools.
- Sparse multi-view matching compares word patterns separately per view,
  giving extra weight to capability, usage, examples, and schema.
- Dense multi-view matching uses an embedding model to catch paraphrases,
  so "kidney filtration estimate" can still find the CKD-EPI equation.

The ranked lists are merged, candidates that match required abilities or types are added back
so strict requirements are not lost, and penalties are subtracted for contraindications,
excluded signals, and hard conflicts such as missing abilities or wrong input types.

Low-scoring candidates are dropped. The top few skill cards are returned with IDs,
descriptions, matched signals, and scores. If nothing passes the bar,
the tool abstains and injects nothing. Only the selected skills enter the agent's context.

The paper tests this on six task groups — theorems, logic patterns, math concepts,
medical calculators, code libraries, and multi-step tool use — with five different models
and a fixed pool of 26,262 candidate skills including distractors.

## Where can this be used?

Any assistant that must choose from a large, growing collection of procedures can use this pattern.

- Medical or scientific helpers that pick among hundreds of calculators and equations
  from a noisy patient note or lab report.
- Coding assistants that need one library usage pattern among thousands,
  where the need only becomes clear after reading the code stub.
- Math tutoring or theorem-proving tools that map a word problem
  to the right theorem or counting principle mid-solution.
- Multi-step tool agents that interleave reasoning, searching, and tool calls,
  such as the ToolQA tasks where SkillBrowser searched in 77% of cases,
  made about 0.77 searches per task, and found the gold skill in 73% of searches.
- Any platform where new skills are added over time, because the agent interface
  stays the same while the offline index can be rebuilt — though continual updating
  itself was not tested here.

The key requirement is that the agent can recognize, even imperfectly,
when it needs help and describe what is missing.

## Conclusions & takeaways

SkillBrowser beats static guessing in aggregate: about 78.6% versus 74.6% accuracy pooled
across tasks, and it also beats picking from a fixed shortlist.
It shines on theorem, medical-calculation, and tool-use tasks, including jumps
from roughly 17–39% to 43–61% on ToolQA.

Its clearest win is restraint. On tasks the model could already solve,
it cut unnecessary exposure from 100% to about 71% overall
while raising accuracy from about 93% to 98%.
Leaving a good reasoning path alone is often the best help.

But the gains are uneven. On logic-like tasks that feel like ordinary thinking,
models often fail to ask for help, sometimes exposing the right skill
in under 10% of the cases where it would have helped.
Combining better search with selective asking works best, yet search alone
and selective asking alone each help on their own.

There is a cost: extra query writing, retrieval, and loading steps make answers slower
on all six benchmarks, and token savings vary by task. Under-invocation,
task-dependent losses, and added latency remain the main limits.
Future work points to training agents to better notice when they need a skill.

## Jargon decoder

| Term | Plain definition |
|---|---|
| Skill | A reusable how-to guide with instructions and helpers like scripts or references. |
| Selective Skill Exposure (SSE) | The rule that only currently needed skill content should enter working memory. |
| Progressive disclosure | Showing short skill summaries first, then loading details — noisy at large scale. |
| Static retrieval | Picking skills once from the first user message before solving starts. |
| Meta-Skill | A reusable helper that teaches the agent how to ask the skill library for help. |
| SkillGrep | The search engine that matches a structured capability request to skills. |
| Gold Skill / Gold Load | The correct skill for a task, and how often the agent loads it. |
| Beneficial / Unnecessary Exposure Rate (BER / UER) | Share of needy tasks that got skill content, and share of already-solvable tasks that got it anyway. |
| Reciprocal rank fusion | A way to merge several ranked lists by rewarding skills that rank well in many of them. |
| Abstention | Choosing to return no skill when nothing passes the quality bar. |
