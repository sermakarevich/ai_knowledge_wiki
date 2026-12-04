> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Effective context engineering for AI agents \ Anthropic — In Plain Language

## What is this about?

An AI model reads a limited amount of text each time it answers. That text is called its **context**. It includes the instructions you gave it, the tools it can use, any documents it has looked at, and the whole conversation so far.

This article from Anthropic says the main job when building an AI agent is no longer "write a clever prompt". The job is to decide, again and again, what goes into that limited text and what stays out. Anthropic calls this **context engineering**.

An "agent" here means a model that uses tools in a loop. It acts, looks at the result, and acts again. Every loop produces new information, so someone has to keep choosing what is worth showing the model next.

The article gives one guiding rule: use the **smallest set of high-signal tokens** that gives you the result you want. In plain words, give the model the fewest words that carry the most useful information.

## Why does it matter?

- **The model gets worse when you stuff it with text.** The article calls this *context rot*. As the amount of text grows, the model remembers details less accurately. It does not fall off a cliff. It just becomes less precise.
- **Attention is like a budget.** Every new word spends a little of it. The article compares this to human working memory.
- **There is a technical reason.** Every word in the text is compared with every other word. With n words that is n × n comparisons, so the model's focus gets spread thin. Models also saw fewer very long texts when they were trained.
- **A bigger window does not fix it.** The article says windows of every size have pollution and relevance problems.
- **Long jobs hit the limit anyway.** Migrating a large codebase or doing deep research can take hours, much more than one window holds.

So the quality of an agent depends heavily on what you feed it, not only on which model you use.

## How does it work?

The article covers two things: how to build good context, and how to keep it good as the work gets long.

### Part 1: Building good context

| Part of context | What good looks like | What goes wrong |
|---|---|---|
| System prompt (the standing instructions) | Clear, simple, direct language at the "right altitude". Split into labeled sections. | Too rigid (a pile of if-else rules that break) or too vague (assumes the model shares your background). |
| Tools | Each tool does one clear thing, does not overlap with others, and returns short, useful results. | Too many tools, or tools so alike that nobody can tell which to use. |
| Examples | A few varied, typical examples. | A long list of odd edge cases. |

The article gives a simple test for tools: if a human engineer cannot say which tool fits a situation, the agent will not do better. For prompts, start minimal on the best model you have. Then add instructions only to fix failures you actually saw in testing. "Minimal" does not mean "short". It means nothing wasted.

### Part 2: Loading information when needed

Many systems search for relevant material **before** the model starts, using embeddings. The article suggests another approach, called **just-in-time retrieval**:

- The agent keeps light references, such as file paths, saved queries, and web links.
- It opens the real data only when it needs it, using tools.
- Claude Code works with large databases this way. It writes small queries and uses commands like `head` and `tail`. It never loads the whole data set.
- File names, folder layout, and dates give hints. A `test_utils.py` in a tests folder means something different from one in `src/core_logic/`.

The cost is speed. Exploring while running is slower than looking things up in a prepared index. Without good guidance, an agent can also chase dead ends. So a **hybrid** is often best. Claude Code loads `CLAUDE.md` files up front and uses glob and grep to find other files on demand.

### Part 3: Work that outgrows the window

| Technique | Plain description | Best for |
|---|---|---|
| Compaction | Summarize the conversation when it is nearly full, then restart from the summary. | Long back-and-forth |
| Structured note-taking | Write notes to a file outside the window and read them back later. | Step-by-step work with clear milestones |
| Sub-agents | Helper agents explore in their own fresh windows and return a short summary, often 1,000–2,000 tokens. | Research with many parallel paths |

- **Compaction.** Claude Code keeps the key decisions, open bugs, and details. It drops repeated tool output. The article says to tune the summary prompt for recall first (don't lose anything important) and precision second. The safest light version is *tool result clearing*, which removes old tool outputs.
- **Notes.** Examples are a to-do list or a `NOTES.md` file. In the article's Pokémon example, Claude kept its own tallies across thousands of steps. After a reset it read its notes and carried on. Anthropic also released a memory tool in public beta for this.
- **Sub-agents.** A lead agent plans. Helpers do deep searches and hand back only the distilled result, so the lead's window stays clean.

## Where can this be used?

- **Coding agents.** Large refactors and migrations, where the agent must remember decisions over hours.
- **Research assistants.** Many searches run in parallel by sub-agents, with one agent writing the final answer.
- **Data analysis.** Querying big databases without pulling raw tables into the window.
- **Legal or finance work.** Content that changes less often, where loading some material up front works well.
- **Long-running games or tasks.** Anything where an agent must keep progress across resets.
- **Your own agent projects.** Reviewing system prompts, trimming overlapping tools, and choosing a memory approach.

## Conclusions & takeaways

1. **More context is not better context.** Each extra token costs some of the model's focus.
2. **Aim for the smallest set of high-signal tokens.** Fewer, better words beat many mediocre ones.
3. **Write prompts at the right altitude.** Avoid both brittle rules and vague hints.
4. **Keep tools few, clear, and distinct.** If a person would be confused, so will the agent.
5. **Prefer a few strong examples** over a list of edge cases.
6. **Fetch data when needed, and mix it with some up-front loading.** The right mix depends on the task.
7. **For long jobs, pick the right tool:** compaction for conversations, notes for milestones, sub-agents for parallel research.
8. **Do the simplest thing that works.** Smarter models will need less hand-holding, but context will stay precious.

## Jargon decoder

| Term | Plain meaning |
|---|---|
| Context | All the text the model sees when it answers: instructions, tools, documents, and chat history. |
| Context window | The maximum amount of text the model can hold at once. |
| Token | A small chunk of text, roughly a word or part of a word. The unit the model counts in. |
| Context rot | The model recalls and reasons less accurately as the text gets longer. |
| Attention budget | The idea that the model's focus is limited, and each added token uses some up. |
| Agent | A model that uses tools in a loop to get a task done. |
| Just-in-time retrieval | Keeping light references and loading the real data only when it is needed. |
| Progressive disclosure | Learning about a system step by step, using hints like file names and sizes, instead of reading everything. |
| Compaction | Summarizing a nearly full conversation and continuing from the summary. |
| Structured note-taking | The agent writes notes to a file outside its window and reads them back later. |
| Sub-agent | A helper agent with its own clean window that returns a short summary to the lead agent. |
| MCP (Model Context Protocol) | A standard way to connect models to outside tools and data. |
