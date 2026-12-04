> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Do Context Files Help Coding Agents? A Two-Agent Ablation Study on Real Repositories — In Plain Language

## What is this about?

Many coding teams keep a short guide at the root of their repository.

It is usually called `AGENTS.md` or `CLAUDE.md` and it tells an AI
coding assistant how the project builds, tests, styles code, and where
things live.

Everyone assumes these files help. But earlier studies disagreed:
one study on Codex-style agents found efficiency gains, while another
study on Claude-style agents found no benefit for completing tasks.

This paper asks a simple question: do these context files actually help
coding agents write correct code?

To answer it, the authors run the same tasks with and without the file,
on two different agents — Claude Code and Codex — so the result does
not depend on just one kind of assistant.

## Why does it matter?

Teams spend real time writing and maintaining these guide files.

If the files improve results, that effort is worth it. If they do not,
the same effort might be better spent on clearer tasks, better tools,
or concrete examples.

The disagreement in past work also matters for research. The two older
studies used different agents, different tasks, and different ways of
measuring success, so nobody could tell which conclusion to trust.

A fair test needs the same tasks, the same grading, and more than one
agent family. Without that, every new team result is hard to compare.

## How does it work?

The study uses 17 real coding tasks taken from merged pull requests in
three Python projects: pdm, firebase-admin-python, and opshin.

Each task works like this: the pull-request description becomes the
instruction, the code before the fix becomes the starting point, and
the pull request's own tests become the hidden grading tests.

Every task is tried under three setups:

- NONE: the guide file is removed, so the agent sees only the code.
- ALWAYS ON: the full guide file is pasted into the prompt every turn.
- SELECTIVE: the guide is split into small topic pages the agent can
  read only when it wants to, after a short hint in the prompt.

Each combination is repeated 3 times on each agent, giving 291 runs in
total (288 with valid grades). The main grade is simple: did all the
hidden tests pass?

The result on correctness is a null: Claude scores about 53–56% no
matter the setup, and Codex scores about 53–59%. Statistical tests find
no meaningful difference, bounded to under about 10 points for Claude
and 15 points for Codex.

There are only two small efficiency effects, not correctness effects.
Claude with SELECTIVE uses fewer cache tokens because it carries a
short hint instead of the whole file. On one slow project, opshin, the
warning "the full test suite takes >20 minutes" helps Claude avoid
wasteful full test runs and finish about 24% faster.

The authors then check why tasks fail. The near-miss failures are not
missing facts like "which command builds the project." They are design
and precision problems: picking the wrong fix pattern, wiring a check
incorrectly, or mishandling types.

To prove the file is not simply being ignored, they re-run the two most
promising near-miss tasks with the real guide file, 36 runs in total.
The file changes behavior slightly, but it never turns a failure into
a pass.

One more finding explains the old disagreement: difficulty is
agent-specific. A task that is borderline for Claude may be trivial or
impossible for Codex, and vice versa. So each older study may have just
tested tasks that happened to favor its own agent.

## Where can this be used?

For everyday developers, the lesson is practical: a generic style guide
alone is unlikely to make an AI assistant write correct code more
often.

It can still save time and money. A warning about slow tests, or a
small on-demand wiki, can stop the agent from running expensive commands
blindly.

For team leads, the advice is to weigh guide files against other work:
splitting tasks into smaller steps, improving tests and tooling, or
giving concrete code examples may pay off more.

For researchers, the design is reusable: test each task under every
setup, grade with hidden tests, check failures by hand, and screen for
borderline tasks separately for each agent. The study also shows that
about 120–200 tasks are needed to reliably detect a 10-point gain, far
more than the 17 used here.

## Conclusions & takeaways

- Generic context files did not measurably improve correctness on
  either agent in this sample of real Python tasks.
- Failures came from implementation skill — design choices, precise
  wiring, type reasoning — not from missing project facts.
- Even a larger on-demand wiki and Good/Excellent-rated guide files
  never flipped a near-miss failure into a pass.
- Context can still help with process: fewer cached tokens and fewer
  wasted full test runs on the slow repository.
- Task difficulty depends on the agent, so future studies should find
  borderline tasks separately for each agent they test.
- The safe reading is narrow: this covers style-guide-type context in
  three Python projects, not every language or every kind of helper
  text. Task-specific facts might still help.

## Jargon decoder

| Term | Plain definition |
|---|---|
| Context file | A short project guide, like `AGENTS.md`, that tells an AI assistant how to build, test, and style code. |
| Ablation study | An experiment that removes or changes one ingredient at a time to see whether it matters. |
| Gold tests | The hidden tests from the original fix, used as the final pass-or-fail grade. |
| ALWAYS ON | A setup where the whole guide file is pasted into the prompt on every step. |
| SELECTIVE | A setup where the agent gets a short hint and reads small help pages only when needed. |
| Near-miss failure | A run that fails only 1–4 tests, close to passing and most likely to benefit from one more hint. |
| Borderline task | A task the agent sometimes passes and sometimes fails, where differences are easiest to detect. |
| Floor/ceiling effect | A situation where tasks are so hard or so easy that no hint can change the score. |
| Equivalence bound | A range that says: if there is any effect, it is probably smaller than this many points. |
| Injection mechanics | The extra cost of carrying instructions in the prompt, such as more tokens or slower runs. |
