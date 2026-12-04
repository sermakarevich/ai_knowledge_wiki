> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# BUPT-GAMMA/MASFactory — In Plain Language

## What is this about?

MASFactory is a toolkit for building teams of AI agents that work together.

Instead of one chatbot answering one question, you get several
specialized agents — a planner, a coder, a reviewer, a tester —
passing work to each other like an assembly line.

The core idea is simple: describe what you want in plain words,
and the system sketches a teamwork plan as a diagram of boxes and arrows.

You can then look at that diagram, fix it, and run it.
Every step is visible, so you can see who did what and why.

In short: you describe the goal, MASFactory designs the team,
and you watch the team do the work.

## Why does it matter?

Building multi-agent systems is normally hard, fiddly work.

Code-first tools are powerful but demand a lot of wiring:
you must connect every agent, message, and tool by hand.

Drag-and-drop workflow tools are easier, but you still have
to place every box and arrow yourself.

MASFactory tries a third path, called Vibe Graphing:
you state your intent in natural language, the AI drafts
the whole collaboration structure, and you refine it by talking back.

That shifts your effort from plumbing to real design:
what roles the team needs, how they check each other,
and where a human should step in.

It also keeps everything in one place — code, visual editing,
and language-driven design all produce the same runnable diagram.

## How does it work?

It helps to think of MASFactory in five everyday moves.

First, you start from intent. You write something like
"build me a small game with two characters." The system drafts
a teamwork plan, saves it as a reusable design file, and lets
you iterate until it looks right.

Second, you compose the team as a graph. Each worker is a box
(a Node), each handoff is an arrow (an Edge). Boxes can hold
single agents, whole sub-teams, repeat-until-done loops,
or forks in the road that route work one way or another.

Third, you plug in brains and knowledge. Any major language model
(OpenAI, Anthropic, Gemini, and others) can power an agent through
one common adapter. A shared context pipeline feeds each agent
conversation history, search results, files, and tools,
so agents do not have to hunt for information themselves.

Fourth, you preview, trace, and step in. A Visualizer extension
for VS Code draws the team as a live diagram. When the team runs,
you see messages flow along the arrows, inspect each step,
pause for approval, or edit a file mid-run.

Fifth, you reuse proven patterns and ship. The toolkit ships with
eleven ready-made team shapes — pipelines, debates, brainstorms,
teacher-student pairs — plus install guides, bilingual docs,
and automatic publishing for the docs site, the extension, and the package.

A tiny example: one agent analyzes your question, then a second
agent writes the final answer from that analysis. Two boxes,
three arrows, and you can watch it run.

## Where can this be used?

Anywhere a job is too big or too fiddly for one prompt.

Software teams are the flagship case: virtual analysts, coders,
reviewers, and testers that write a game or an app step by step,
in the style of the ChatDev examples.

Debate and review setups work well too: several agents argue
different answers over a few rounds, then vote or merge,
which helps on tricky science or vision questions.

Role-play worlds are another fit: an AI user talks to an AI assistant
for dozens of turns, or classroom and game simulations play out
dialogues between characters.

Planning and search tasks benefit as well: planners propose several
plans, coders try them, testers score them, and the loop repeats
until something passes.

Finally, there are practical pipelines: daily digests from PDFs,
outline-to-slides-to-presentation builders, browser-game builders,
and imports of existing Dify, ChatDev, or LangFlow workflows
so old projects can run inside the new graph.

## Conclusions & takeaways

MASFactory treats teamwork itself as the main building block.

Describe the outcome, get an editable team diagram, refine it
in plain language or in code, then run and trace it in the same view.

The big win is lower busywork: less hand-wiring, more designing,
with humans kept in the loop for approvals and fixes.

If you remember one sentence: it turns "here is what I want"
into "here is the team that will build it, and here is the replay."

## Jargon decoder

| Term | What it really means |
| --- | --- |
| Multi-agent system | Several AI helpers, each with a role, working on one job together |
| Vibe Graphing | Describing the team you want in words and letting AI draw the plan |
| Node | One worker box in the diagram, such as an agent or a question step |
| Edge | An arrow between boxes showing what gets passed along |
| Graph / Loop / Switch | A full plan; a repeat-until-done section; a fork that picks a path |
| Agent | A box powered by a language model, with instructions, tools, and memory |
| Context / Memory / RAG | Background material fed to agents: chat history, files, or search hits |
| Human-in-the-loop | A planned pause where a person approves, chats, or edits before continuing |
| AML | The save-file format for a team design, so it can be reused and shared |
| Visualizer | The VS Code side panel that draws the diagram and replays each run |
