> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# receptron/graphai — In Plain Language

## What is this about?

GraphAI is a toolkit for building AI apps out of small, connected steps.

Instead of writing one long program where step A calls step B calls step C,
you draw a map of steps and the connections between them.

Each step is called a node. Each node does one job: call a language model,
fetch a web page, merge data, ask the user a question, or run a calculation.

You describe the whole map in a simple list format called YAML or JSON.
No special programming language is needed to describe the workflow itself.

A central runner, the GraphAI engine, reads your map and runs it for you.
It figures out which steps are ready, runs them, and passes results along.

The project also ships a large box of ready-made steps called agents.
There are agents for text, lists, files, web requests, timers, and chat models.

There are ready-made connectors for popular AI models: OpenAI, Anthropic,
Google Gemini, Groq, Replicate, and others. They all speak the same language
to the rest of the system, so you can swap one model for another easily.

In short: you describe *what should happen and in what order*, and GraphAI
handles *when and how each piece actually runs*.

## Why does it matter?

AI apps are messy. One request may need a chat model, a web search,
a file read, a retry, and a second model call to combine the answers.

If you write that as normal code, it turns into nested callbacks, manual
waiting, error handling, and fragile glue. Small changes break everything.

GraphAI solves this by separating the plan from the plumbing.
The plan is visible in one place: the graph file. Anyone can read it,
review it, or rearrange it without digging through program logic.

It also runs independent steps at the same time, up to 8 by default.
That makes apps faster without you writing any parallel-processing code.

It checks your map before running it. Missing connections, unknown steps,
loops that can never start, and circular dependencies are caught early
with a clear error instead of a mysterious crash halfway through.

Finally, it is reusable. The same small steps can be recombined into a
chatbot today, a podcast generator tomorrow, and a research assistant
next week. That is the idea behind its showcase app, Mulmocast, which
turns written scripts into audio, images, and video automatically.

## How does it work?

Think of it like a kitchen with many cooks and a head chef.

1. You write the recipe. The recipe lists dishes (nodes), ingredients
   (inputs), and who makes each dish (the agent). Some ingredients are
   fixed values; others say "use whatever the salad station produced."

2. The head chef checks the recipe. This is validation. Are all stations
   named? Do all ingredients come from somewhere? Is there at least one
   dish that can start right away? Is there a circular wait where A waits
   for B and B waits for A? Bad recipes are rejected up front.

3. Cooking begins. Steps with no waiting start immediately. When a step
   finishes, its result is handed to every step that was waiting for it.
   Steps that are still missing ingredients keep waiting quietly.

4. A task manager controls the crowd. It limits how many steps run at
   once, picks higher-priority steps first, and can set separate limits
   per group — for example, "at most 3 calls to this expensive model
   at once." Nested workflows get a spare slot so they cannot deadlock.

5. Loops and repetition are built in. A map can say "repeat while there
   are still fruits in the basket" or "run this over every row in a list."
   Counters and update rules carry values from one round to the next.

6. Language-model steps share one simple contract. You give them a prompt,
   a system instruction, and past messages. You get back text plus any
   tool requests in the same shape, no matter which provider you used.
   Secrets like API keys live outside the map, in app settings, so maps
   stay safe to share.

7. Add-ons wrap every step. These wrappers are called agent filters. They
   add caching (remember past answers), input checking, live streaming
   of partial answers, step-by-step debugging pauses, and the ability to
   run a step on a remote server instead of locally.

8. Results are collected at the end. You ask for just the marked final
   answers, or for everything. Errors, timings, and a full log of what
   ran are available for inspection and testing.

## Where can this be used?

Anywhere a job breaks into connected steps, especially with AI in the mix.

A chatbot with memory: ask the user for input, send history to a model,
check for a goodbye command, append the reply, and loop until done.

Content pipelines: turn one script into narration audio, illustrations,
captions, and translations, each as its own node running when ready.

Research assistants: search Wikipedia, fetch pages, pack the best chunks
under a token budget, ask a model to summarize, and merge the answers.

Tool-using assistants: let the model request actions ("toggle the light"),
route each request to the right agent, feed results back, and ask again.

Batch work: run the same small graph over every row in a spreadsheet —
summarize each review, score each ticket — with controlled parallelism.

Demos and debugging: run a graph from the command line, print a diagram
of it, stream tokens to the console, pause after each step, or inject
a test value into any node to see what happens downstream.

## Conclusions & takeaways

GraphAI trades hidden program logic for a visible map of steps.

The big ideas are: describe work as data, not code; run independent work
in parallel automatically; validate early; reuse small steps everywhere;
and keep model providers interchangeable behind one interface.

The trade-off is learning the map format: nodes, inputs, static versus
computed values, loops, and wrappers. For tiny one-shot scripts that may
feel like overhead. For anything with branching, retries, loops, or many
models, the map pays for itself quickly.

If you remember one sentence: GraphAI is a recipe runner for AI work —
you write the recipe, it manages the kitchen.

## Jargon decoder

| Term | What it really means |
|------|----------------------|
| Graph | The whole recipe: the list of steps and their connections. |
| Node | One step in the recipe, for example "ask the model" or "fetch a page." |
| Agent | The worker who performs a node; a small reusable function. |
| Static node | A node that just holds a value, like a basket of fruit. |
| Computed node | A node that does work and produces a new result. |
| Inputs | The ingredients a node needs, often results from other nodes. |
| Agent filter | A wrapper around a worker that adds extras like caching or streaming. |
| Task manager | The head chef; decides which ready steps run now and how many at once. |
| Validation | Checking the recipe for mistakes before cooking starts. |
| Loop | Repeating part of the recipe until a condition is met or a count is reached. |
