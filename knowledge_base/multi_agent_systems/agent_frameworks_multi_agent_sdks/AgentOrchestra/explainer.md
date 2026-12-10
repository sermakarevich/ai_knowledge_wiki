> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# AgentOrchestra: Orchestrating Multi-Agent Intelligence with the Tool-Environment-Agent(TEA) Protocol — In Plain Language

## What is this about?

Imagine hiring one assistant who tries to do everything alone: searching the web,
clicking through pages, reading PDFs, writing code, and assembling the final report.
That assistant would get overwhelmed and mix things up.

AgentOrchestra takes a different approach. It hires a manager plus a team
of specialists, and gives them a shared rulebook called TEA.

The manager is the planning agent. You give it a goal, it breaks the goal into
smaller jobs, and it hands each job to the right specialist.

The specialists are five helpers:

- A researcher that searches many search engines in parallel.
- A browser operator that clicks, scrolls, and fills in web pages.
- An analyst that reads mixed files: text, PDFs, images, audio, video, zip archives.
- A tool builder that writes small new programs when no existing tool fits.
- A reporter that collects everyone's findings into one clean, cited report.

The rulebook, TEA, stands for Tool-Environment-Agent. It says: treat tools,
workplaces (environments), and workers (agents) as named, tracked, versioned items
with clear lifecycles — created, registered, used, updated, retired.

On a hard assistant-skills test called GAIA, this team scores 89.04% on the
hidden test set and 93.33% on the validation set. Those are top-tier results.

## Why does it matter?

Older rulebooks each covered only part of the problem.

One popular standard (MCP) is good at describing tools, but treats them as fixed
items with no history, no versions, and no memory of what happened.

Another standard (A2A) lets agents talk to each other, but has no shared plan for
tracking tools, workplaces, or improvement over time.

Three gaps hurt in practice:

1. Context gets scattered across prompts and logs, so long tasks lose track.
2. Nothing improves by itself — prompts and tools stay frozen even when they fail.
3. Workplaces like browsers, file systems, and code runners are glued on by hand,
   so moving a task from one workplace to another is fragile.

TEA matters because it manages all three — tools, workplaces, workers — in one
system with versions, history, and a built-in way to learn from mistakes.

The payoff shows up in the numbers. The learning version beats the frozen version
by about 4% on GAIA validation and about 8% on the expert-level HLE test,
reaching 59.6 there. Each added specialist also lifts the score step by step.

## How does it work?

Think of a kitchen with a head chef and station cooks.

Step 1: Plan. The head chef (planning agent) reads your order, splits it into
steps, and writes a checklist. It watches progress and rewrites the plan when
something fails or finishes early.

Step 2: Look and remember. Each cook works in a loop: look at the current
situation, check notes from memory, decide what to do, do it, then write down
what happened. Memory is kept separate per task so cooks do not overwrite
each other.

Step 3: Use the three drawers. TEA keeps three organized drawers:

- TCP, the tool drawer: every tool has a name, a description, and a version.
- ECP, the workplace drawer: every workplace (browser, computer, file system)
  has clear rules about what you can see and what actions are allowed.
- ACP, the worker drawer: every agent has a card listing its role, skills,
  and goals, plus how it relates to other agents.

Step 4: Reshape roles when handy. Six allowed reshapes let one kind of thing
act as another. A skilled worker can be packaged as a simple tool. A bundle of
tools can become a workplace. A workplace can be wrapped as a tool, and so on.

Step 5: Build missing tools. When nothing in the drawer fits, the tool builder
follows five steps: figure out what is needed, search for something similar,
write new code, test it, then register it with a version number. During testing
it created over 50 such tools, and about 30% got reused later.

Step 6: Learn and keep history. A self-improvement module reviews past runs,
rewrites prompts or code, keeps the change only if it works better, and saves
every version so you can roll back. That is why the "Evolved" system beats
the plain "Vanilla" one.

Simple jobs finish in about 30 seconds; medium jobs take a few minutes;
hard multimodal jobs can take around 10 minutes.

## Where can this be used?

Anywhere a task needs searching, clicking, reading, computing, and reporting
in one flow.

- Deep research: gather answers from six search engines instead of one, then
  merge them with sources cited.
- Web chores: navigate pages, fill forms, handle pop-ups and redirects, and
  save a visual trace of what was clicked.
- File detective work: open a zip containing a spreadsheet plus other files,
  match 99 food names into synonym pairs, find the one leftover ("turtle soup"),
  and map it to the right category ("Soups and Stews").
- Audio and video questions: transcribe a professor's announcement into a sorted
  page list (132, 133, 134, 197, 245), or read a phrase off a video frame
  ("EPISODE SELECT") and count a letter correctly even when the first attempt
  miscounts.
- Code puzzles: pull code from an image, run the Python part to get a link,
  fetch the C++ part, recognize it as quicksort, and reason out the answer (47)
  even without a C++ runner.
- Software chores: create folders and files, commit them, push to a repository,
  and recover from push errors.
- Team debates: let a finance expert and a math expert argue under a moderator,
  with every turn tracked.

In short: research assistants, browser automation, multimodal analysis, on-demand
tooling, and any long task where the plan must survive surprises.

## Conclusions & takeaways

- One manager plus specialists beats one do-everything assistant on long,
  messy tasks.
- Managing tools, workplaces, and workers together — with versions and history —
  is the core idea, not just a nicer chat prompt.
- The biggest wins come from teamwork plus learning: each new specialist adds
  points, and the tool builder adds the most on the hardest questions.
- Learning helps weaker starting models the most, but even strong models improve.
- The system is transparent by design: it logs steps, saves visual traces,
  and produces reports with numbered, deduplicated references.
- Limits remain: very fine visual details are still hard, and coordinating many
  agents adds time and token cost on complex jobs.

## Jargon decoder

| Term | What it means in plain words |
|---|---|
| TEA protocol | The shared rulebook that tracks tools, workplaces, and workers together |
| AgentOrchestra | The team built with that rulebook: one planner plus five specialists |
| Planning agent | The head chef: splits the goal, assigns jobs, rewrites the plan |
| TCP (Tool Context Protocol) | The labeled tool drawer with versions and search |
| ECP (Environment Context Protocol) | The workplace rules: what you can see and touch where |
| ACP (Agent Context Protocol) | The worker cards: who does what and how they team up |
| Self-evolution | Reviewing past runs and saving improved prompts or code as new versions |
| Version manager and tracer | The history book: every change numbered, every step logged, easy rollback |
| GAIA / HLE / GPQA / AIME | Standard hard exams for assistants, science questions, and math contests |
| Vanilla vs Evolved | The same team frozen (Vanilla) versus allowed to learn (Evolved) |
