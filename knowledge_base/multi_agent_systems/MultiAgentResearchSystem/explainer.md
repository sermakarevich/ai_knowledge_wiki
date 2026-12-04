> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# How we built our multi-agent research system \ Anthropic — In Plain Language

## What is this about?

This is a plain-language retelling of how Anthropic built the Research feature in Claude.

In short: instead of one AI assistant doing all the research alone, a "lead" assistant
breaks a hard question into pieces and hands them to several "helper" assistants
that search at the same time. The lead then combines what they found.

Think of it like a newsroom. One editor gets a big assignment, sends reporters out
in different directions, then writes the final story from their notes.

The original write-up focuses on three hard parts of this approach:

- getting many assistants to work together without chaos,
- judging whether their answers are actually good,
- making the whole thing reliable enough for real users.

## Why does it matter?

Hard research questions are messy. You cannot plan every step in advance.

A single assistant searches one thing at a time, gets stuck on dead ends, and forgets
earlier clues because everything must fit in one short-term memory. That works for
simple facts but fails on broad questions like "find every board member of every
tech company in this stock list."

The multi-assistant approach matters because it:

- covers more ground faster by searching in parallel,
- reads far more material than fits in one assistant's memory,
- lets different helpers try different angles instead of following one fixed path,
- improves accuracy a lot on wide, open-ended questions.

On Anthropic's own research test, the team of assistants beat a single strong
assistant by about 90%. The catch is cost: a team uses roughly 15 times as many
tokens as a normal chat, so it only makes sense for valuable, difficult work.

## How does it work?

Here is the everyday version of the production workflow:

1. You ask a question.
2. A lead researcher assistant makes a plan and writes it down in a notebook
   (called Memory), so it does not lose the plan if its memory fills up.
3. The lead creates several helper assistants, each with a clear assignment.
4. Each helper searches the web, reads results, thinks about what is missing,
   searches again, and returns a short summary.
5. The lead reads all the summaries, decides if more digging is needed, and if so
   sends out more helpers.
6. A final checker assistant adds citations, so every claim points to its source.
7. You get a cited answer back.

Three design ideas make this work:

- Separate memories. Each helper has its own workspace, so one bad search does not
  pollute everyone else. The lead only sees the condensed findings.
- Clear instructions. Helpers get a goal, expected format, which tools to use,
  and boundaries. Vague orders cause duplicated or off-topic work.
- Right-sized effort. Simple fact: one assistant, a few searches. Comparison:
  a few helpers. Big investigation: ten or more helpers with divided roles.

The team also learned to run helpers in parallel and let helpers use several
search tools at once. For complex questions, that cut research time by up to 90%,
turning hours of sequential searching into minutes.

Getting the instructions right took iteration. Early versions spawned 50 helpers
for a simple question, chased sources that did not exist, or interrupted each other
with too many updates. The fix was better habits in the prompt: start broad, then
narrow; check source quality; match the tool to the job; stop when there is enough.

Judging quality was its own problem. There is no single "correct" search path, so
the team judges results, not steps. They start with about 20 realistic questions,
use another AI as a first-pass grader for accuracy, citations, completeness, source
quality, and efficiency, and add human review for tricky cases like biased sources
or made-up facts.

Shipping it reliably took more engineering. Assistants run for a long time, keep
state, and small errors snowball. The team added retries, regular checkpoints, the
ability to resume where it stopped, full tracing to debug failures, and gradual
rollouts so an update does not break assistants already mid-task.

## Where can this be used?

Use this pattern where the work is valuable, broad, and splittable:

- deep topic research across many websites, documents, and integrations,
- market, company, or academic literature surveys,
- comparing many options, products, people, or organizations,
- due diligence, business development, and technical troubleshooting,
- any task where the reading material is larger than one assistant can hold.

Do not use it where:

- every helper needs the exact same full context,
- steps depend tightly on each other and cannot run in parallel,
- cheap, instant answers matter more than thoroughness.

Most everyday coding tasks fall in the second group, because the pieces depend on
each other and helpers struggle to coordinate in real time.

## Conclusions & takeaways

- For open-ended research, a coordinated team of assistants beats one assistant
  working alone, especially on broad questions.
- The core trick is compression: many helpers read a huge pile of material and hand
  back only the important bits for the lead to combine.
- Performance mostly comes down to effort and tools: how much the system reads,
  how many searches it runs, and how good the underlying model is.
- Prompts are the main control knob. Clear goals, formats, boundaries, effort
  budgets, and source-quality habits prevent most teamwork failures.
- Evaluate outcomes, not exact steps. Start small with real questions, then scale up
  with automated grading plus human spot-checks.
- The last mile is the hardest. Prototypes are easy; production needs resumes,
  retries, tracing, privacy-aware monitoring, and careful rollouts.
- Use multi-assistant teams only where the value justifies roughly 15 times the
  token cost of a chat.

## Jargon decoder

| Term | What it means in plain language |
|---|---|
| Multi-agent system | Several AI assistants working together on one task |
| Orchestrator-worker | One lead assistant plans and delegates; helpers do the pieces |
| Subagent | A helper assistant created by the lead for one subtask |
| Context window | An assistant's short-term memory; text beyond the limit is lost |
| Compression | Boiling a huge pile of reading down to the key findings |
| RAG (Retrieval Augmented Generation) | The simple approach: fetch a few matching text chunks once, then answer |
| Multi-step search | Searching repeatedly, learning from each round and adjusting |
| Prompt engineering | Writing better instructions so assistants behave reliably |
| LLM-as-judge | Using another AI to grade answers against a checklist |
| Durable execution | The ability to resume work after a crash instead of starting over |
| Rainbow deployment | Rolling out an update gradually while old and new versions both run |
| Synchronous execution | The lead waits for all helpers to finish before continuing |
