> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Representation Affects Retrieval: A Case Study of Skill Discovery and Routing in a Multimodal Agent Harness — In Plain Language

## What is this about?

This paper asks a simple question: when an AI agent has many skills to choose from, does it matter how those skills are shown to it?

The case study uses Tinycloud, a video helper agent that works with meetings and clips.
It has 13 skills, such as transcribing speech, searching videos, or building a finished report.

At this small size there is no separate search engine for skills.
The planner — a large language model — simply reads the skills listed in its system prompt and picks one.

The authors compare three ways of showing skills:

- **All-on:** every skill shown in full detail, with instructions and file paths.
- **Default:** everyday setup — basic tool-skills shown in full, bigger report-skills shown as one-line names only.
- **All-off:** every skill shown as a one-line name only; details must be fetched or found on disk.

They test six example tasks, such as "summarize this meeting," "coach the salesperson,"
"analyze this ad," "describe this clip," "find pricing mentions," and "make a video player."

The headline result is surprising: partial information did not land in the middle.
Full detail got 6 out of 6 right, the default got 5 out of 6, and minimal detail got 4 out of 6.
One task failed only in the middle setting — more context everywhere else helped, but half-help hurt.

## Why does it matter?

Most builders assume a tidy trade-off: put more in the prompt and the agent gets smarter, but pays more tokens.
Put less in the prompt and it gets cheaper, but a bit dumber.

This study shows the trade-off is not a straight line.
How you describe a skill can steer the agent toward the wrong skill, even when the right skill is listed.

That matters because:

- Agents are growing from a handful of tools to libraries of hundreds or thousands of skills.
- Every extra skill competes for the planner's attention.
- A badly worded one-line summary can hide the best skill behind a louder, less suitable one.

The paper also connects a small-harness lesson to large-scale work.
A separate study over roughly 80,000 skills found a 31–44 point drop in routing accuracy when skill bodies were hidden.
The same pattern — thin descriptions route worse — shows up here with only 13 skills.

Finally, the authors are honest about limits: six tasks and one harness cannot prove a universal rule.
Their value is the concrete failure story, not a benchmark score.

## How does it work?

Tinycloud skills come in two flavors.

**Tool-skills** are atomic helpers: transcribe audio, search past videos, fetch files, extract facts, edit media.
There are 7 of them. They are always loaded in full because they are short and combine freely, like vocabulary words.

**Workflow-skills** are finished recipes: meeting breakdown, sales-coaching dashboard, ad analysis, blog post, YouTube package.
There are 5 of them. Each one calls several tool-skills, reasons over the results, then fills in a page template.
They stay collapsed to one line until needed, because each is long and only fires for its own deliverable.

You can tell them apart by templates: every workflow-skill ships exactly two scripts plus one page template.
Tool-skills ship scripts but no finished-page template, except one shared media library with seven reusable pieces.

The token math is revealing. Showing everything costs 8,168 tokens; the default costs 7,790; showing almost nothing costs 6,836.
About 6,379 of those tokens are fixed harness rules that never change.
The whole workflow bundle adds only about 378 tokens.

In other words, hiding the big skills barely saves context.
Its main effect is on behavior — which skill the planner notices — not on cost.

The six-task test then measures three things per run: did it call the right skill, how many seconds did it take, and how many tool calls did it make?

- Default averaged 201 seconds and 10.2 calls.
- All-on averaged 200 seconds and 10.7 calls — basically tied.
- All-off averaged 357 seconds and 25.0 calls — about 1.8 times slower and far chattier.

When nothing is preloaded, the agent wastes time hunting the disk for scripts.
One task took 1,038 seconds and 83 calls after it delegated to subagents and read raw cache files.
Another gave up and asked the user to type a manual load command.

The most telling case is task q3, the ad analysis.
Under the default it picked the wrong helper and failed.
With full detail it succeeded, and with almost no detail it also succeeded.
The authors call this lexical competition: the short summary for ad analysis sounded like video analysis, and the fully visible video-analysis tool shouted louder than the quietly listed workflow.

With only six tasks per setting, the 6/6 versus 5/6 gap is not statistically firm on its own.
The argument rests on that q3 mechanism plus the matching large-scale result, not on the bare score.

## Where can this be used?

Anyone building an agent with a skill library can reuse the pattern:

- Audit your listing lines. A one-line description is a retrieval signal, not just a label. Test whether similar-sounding skills steal each other's traffic.
- Separate vocabulary from deliverables. Keep small composable tools always visible; keep long narrow recipes collapsed but make their summaries distinctive.
- Count template fingerprints. If every recipe has the same shape — orchestrate, synthesize, render — that shape can guide authors writing new skills.
- Measure routing, not just tokens. Here the token saving was tiny while the routing and time cost was large. Track correct-skill rate, wall-clock time, and call count per task.
- Plan for growth. The authors ask whether this word-collision problem persists at hundreds or thousands of skills, whether real user prompts trigger it more often, and whether the loader could learn per-request what to preload.
- Treat exposure as design. The choice is not only "which retriever to train" but "which surface to show each skill on" for in-context choice.

## Conclusions & takeaways

- Showing skills to the planner is a representation choice, not just a budget choice.
- Partial exposure can route worse than full or no exposure because a loud tool description can drown out a quiet recipe.
- In this harness, hiding five workflow-skills saved only ~378 tokens against ~6.4k fixed tokens, yet changed which skill won.
- Removing all preloads did not just lower accuracy to 4/6 — it raised average time ~1.8x and caused two hard failures, including one ask-the-user fallback.
- Correct routing meant success: every run that called the right skill produced the expected page, and no wrong-skill run did.
- This is one harness, thirteen skills, six tasks. Take it as a cautionary mechanism plus a testable fix — clearer listings or smarter per-prompt preloading — rather than a universal law.

## Jargon decoder

| Term | Plain meaning |
|---|---|
| Skill | A reusable capability folder with instructions, helper scripts, and optional page layouts. |
| Tool-skill | A small atomic helper, like transcribe or search, always visible so the agent can combine it freely. |
| Workflow-skill | A full recipe that chains helpers plus a template to deliver one named page, loaded only when requested. |
| Autoload | A flag deciding whether a skill appears in full in the system prompt or only as a one-line name. |
| In-context selection | The planner picking a skill by reading the prompt, with no separate search engine involved. |
| Lexical competition | When similar wording makes the wrong skill look like a better match and pulls attention away. |
| Gold skill | The correct skill the test designer expected for a given task. |
| System prompt | The hidden instruction block the agent reads every turn, including rules and skill listings. |
| Wall-clock cost | Real elapsed seconds to finish a task, including hunting, reasoning, and rendering. |
