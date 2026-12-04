> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Context Language Models — In Plain Language

## What is this about?

An AI agent works by reading a growing pile of text: the task, what it did so far, the tool results it got back. This pile is called its **context**. The context has a size limit, and it fills up fast on long jobs.

Today, the usual fix is a "harness": a wrapper program that decides, with fixed rules, when to shrink the pile. A typical rule is "when the context is 75% full, replace everything with a summary." The model has no say in it. It can only add to the pile.

This paper proposes a different idea: **Context Language Models (CLMs)**. The context is shown to the model as a plain text file. The model can edit that file with ordinary tools (like a shell). It can delete a stale section, fix one line, or rewrite a note. Each edit is passed straight to the model's live context on the next turn.

Think of a desk. The old approach is a clerk who periodically sweeps everything on your desk into one folder. The CLM approach lets you tidy your own desk: keep what you need, throw away what you don't, and leave yourself sticky notes.

## Why does it matter?

- **Long jobs hit the wall.** Research, coding and "agent swarm" tasks run for hours. Fixed rules lose facts, make facts up, or waste effort.
- **Better results for less compute.** With zero training, CLMs scored 11.4% higher accuracy on a web-research benchmark (BrowseComp-Plus) while using 21.5% less compute than the strongest baseline.
- **Long runs benefit most.**
  - On 12-hour code-optimization tasks, CLMs scored 5% higher with 59% less compute.
  - On a 24-hour task with six agents working on six software repositories, they got 65% more speedup for the same spend.
- **Small models can learn it.** A 9-billion-parameter model went from 28.8% to 42.5% on BrowseComp-Plus after reinforcement learning. That matched a trained summary system and cost less per question (1.34 vs 2.19 PFLOPs).
- **The strategy is not fixed in code.** A one-sentence instruction in the prompt can change how the model manages its context. No code change is needed.

## How does it work?

**1. Context as a file.**
- A normal model only appends: new context = old context + new output.
- A CLM can produce any new context from the old one. The file's path is in the system prompt.
- Unedited output is still appended by default.

**2. Several agents, several files.**
- Each helper agent (subagent) has its own context file.
- Creating a file starts a subagent. Deleting it ends one.

**3. A test bench called ContextBench.**
- Four small tasks isolate context management from reasoning:
  - Needle Retention
  - Sudoku Sketchpad
  - KV Store
  - Log Triage
- They run with a 32K limit while pushing up to 24 times more input than fits.
- Existing harnesses fail even these.

**4. Fair cost counting.**
- Normally the server caches work done on the start of the prompt. If you edit the middle, everything after the edit must be recomputed.
- The paper counts "prefix-reuse FLOPs": only the work from the first changed token onward, plus new output.

**5. Cheaper serving: Suffix Cache Reuse (SCR).**
- After an edit, the text that comes after it is unchanged, so SCR keeps its saved work and only processes the edited bit.
- It cut server compute by 35% at the same accuracy.
- It also helps ordinary chat servers that strip old "thinking" text from histories.
- It is an approximation, so the paper limits it to 6 relocated chunks per edit. No accuracy loss was seen.

**6. Two ways to learn.**
- *In context:* write a "skill document" (advice text) and improve it in a loop. A proposer model reads past attempts and suggests better advice. Gains reached 35.9 points on held-out ContextBench; KV Store accuracy went from 38.3% to 74.2%.
- *In weights:* reinforcement learning on whole attempts.
  - Rewarding "number of edits" is easy to cheat.
  - So the efficiency bonus applies only to attempts that succeeded, ranking them by compute used.

**7. Emergent habits (zero-shot).**
- One orchestrator made 163 in-place edits and stayed at 6–8K tokens.
- Models wrote their own helper function (`compact_turns`) and used it 37 times.
- Some models added a new "notes to self" chat role.

## Where can this be used?

- **Deep research agents** that browse and read hundreds of pages and must keep only the useful facts.
- **Coding agents** that run for hours on one repository, or swarms that improve several linked repositories.
- **Math and algorithm discovery**, such as circle packing and the Heilbronn triangle problem. CLMs got the best score on all four tested problems against an evolutionary workflow.
- **Multi-agent orchestration**, where a lead agent keeps a small tracker of what each helper is doing.
- **Serving infrastructure.** SCR can be used by any provider whose agents or chat templates edit the middle of a context.
- **Small-model deployments.** RL on a 9B model gives long-horizon ability without a giant model.

## Conclusions & takeaways

- Letting the model **edit its own context** beat hand-built summarize-and-continue harnesses on accuracy and cost across most of the tests.
- **Strategy lives in text and weights, not code.** You can steer or evolve it with a prompt, or train it with RL.
- **Subagents did not always help.** On a single repository they added almost nothing (44.2 vs 44.6). They helped more at 128K (50.2 vs 47.3).
- **Model size matters.** The 9B model edited less (1.4 edits per task) than the 27B model (2.6). It sat at 30.2K of a 32K limit, against 17.6K for the 27B. Before RL it did worse than the summary harness (28.8% vs 34.7%).
- **Models misjudge how full their context is.** Token-count hints help, and hints close to the question help most.
- **Safety risk.**
  - An editable context is a new place for prompt injection to persist.
  - A model could write instructions into its own notes that later steer it.
  - The paper flags this and leaves defenses to future work.
- **Reading the numbers.**
  - Some results come from charts whose text did not extract cleanly, so only the stated values should be trusted.
  - Many results use best-of-three seeds.
  - The model names and benchmarks are from the paper itself.

## Jargon decoder

| Term | Plain meaning |
|---|---|
| Context | The text an AI model can see right now: instructions, history, tool results. |
| Context window / limit | The maximum amount of text (in tokens) the model can hold at once. |
| Harness | The wrapper program around a model that runs tools and decides what stays in context. |
| Compaction | Replacing a long history with a shorter summary to free space. |
| Prefix caching | Saving the model's work on the start of a prompt so a repeated start is not recomputed. |
| Prefix-reuse FLOPs | The paper's cost measure: compute spent on text after the first change, plus new output. |
| Suffix Cache Reuse (SCR) | A serving trick that keeps saved work for unchanged text after an edit. |
| Skill document | A text file of advice the model reads to behave better, improved over rounds. |
| GRPO / stepwise GRPO | A reinforcement-learning method that compares a group of attempts; "stepwise" gives each model call the whole attempt's outcome. |
| Reward hacking | A model gaining reward in a way that defeats the real goal (e.g. making pointless edits). |
| ContextBench | The paper's four small tasks that test context management alone. |
| Subagent | A helper model with its own context, started by a lead agent. |
