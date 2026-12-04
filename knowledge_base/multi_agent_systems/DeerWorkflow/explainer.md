> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# deerwork-ai/deer-workflow — In Plain Language

## What is this about?

Imagine you want an AI helper to do a big, multi-step job for you —
research a topic, draft sections, review them, and assemble a finished report.

If you just chat with the AI, the plan lives inside the conversation:
it is hard to review, hard to repeat, and hard to trust.

deer-workflow flips that around. You write the plan as ordinary TypeScript code:
do this first, then split into parallel tasks, then combine the results.
The AI does the thinking inside each step, but the code owns the route.

In short, it is a small toolkit and command-line program for building
repeatable AI workflows that you can read, rerun, and watch as they run.

## Why does it matter?

Three simple ideas make this useful.

First, the plan is visible. Anyone can open the workflow file and see
the phases, the inputs, and what happens when something fails.
There is no hidden magic inside a long chat transcript.

Second, the AI helpers are replaceable. It works with Codex by default,
but Claude and Pi work too, behind one shared interface.
You are not locked into a single provider.

Third, every run is watchable. On your screen you get a live dashboard
with phases and progress messages. On a server or in automation you get
a steady stream of events, one per line, that tools can record or react to.

There is also a generator: describe the workflow you want in plain words,
and it drafts a ready-to-run TypeScript module for you to edit.

## How does it work?

A workflow is just a TypeScript file with two parts: a label and a handler.

The label says the workflow's name, a one-line description, the list
of phases it will go through, and an example input.
The handler is an async function that receives your input and runs the steps.

Inside the handler you use a handful of building blocks.

You call `phase()` to announce where you are, such as "Research" or "Draft".
You call `agent()` to ask the AI to do a thinking task, like summarizing
or planning, optionally asking for the answer in a strict shape.
You call `parallel()` to run several independent tasks at once and keep
going even if one of them fails. You call `pipeline()` to move each item
through a chain of stages, where each item succeeds or fails on its own.
You call `log()` to leave progress notes along the way.
You can call `workflow()` to reuse another workflow file as a sub-step,
one level deep.

When you run it, the command looks like this: `create` drafts a workflow
from your description, and `run` executes a workflow file with your input,
which you can pass directly, from a file, or through standard input.
Results go to standard output; progress and events go to the side channel,
so logs never corrupt the final answer.

Safety is built in. The AI runs with a permission level you choose,
from read-only up to full access. Big results are saved as files —
articles, reports, data — with automatic renaming so nothing is overwritten.
Failed branches become empty slots you filter out, so partial success is normal.

## Where can this be used?

Two ready-made examples show the pattern.

A blog writer takes a topic and an audience, outlines an article,
drafts and reviews each section independently, then assembles the result.
If one section fails, the rest still finish.

A deep researcher takes a question, does a quick scoping search,
plans several angles, researches them in parallel, checks the findings,
and produces a polished report file with sources and sections.

The same shape fits many repeatable team chores: comparing options,
auditing files, drafting changelogs, verifying claims with a second
AI opinion, or turning a pile of notes into a structured document.

Because runs can be watched as events or driven from code, the same
workflow works on a laptop, in continuous integration, or inside a server.

## Conclusions & takeaways

The core lesson is a split of duties: keep decisions about order,
filtering, counting, and file handling in plain code, and let the AI
handle language, judgment, and research inside clearly bounded steps.

That makes AI work repeatable like software and readable like a recipe:
declare the phases up front, fan out for speed, tolerate partial failure,
save durable files instead of giant chat answers, and log as you go.

If you remember one sentence, remember this: code draws the map,
AI helpers walk each street, and you watch the whole trip live.

## Jargon decoder

| Term | What it means in plain words |
|---|---|
| Workflow | A reusable recipe file: a label plus a function that runs the steps. |
| Phase | A named stage like "Research" so watchers know where the run is. |
| Agent loop | One full AI turn: read the prompt, use tools, return an answer. |
| Parallel | Running several independent tasks at the same time. |
| Pipeline | Moving each item through a chain of stages, one after another. |
| Schema | A strict shape for the AI's answer so code can safely parse it. |
| Sandbox | The permission level: read-only, workspace edits, or full access. |
| Event stream | A line-by-line diary of the run for tools and dashboards. |
| Runner | The engine that starts a workflow and collects its events and logs. |
| Artifact | The durable file a workflow produces, such as a report or article. |
