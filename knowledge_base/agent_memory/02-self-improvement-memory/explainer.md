> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Self-Improvement Memory Enables Continual Recursive Self-Improvement — In Plain Language

Think of an AI agent as a driver (the language model) plus the car around them
(the harness): the tools, prompts, checks, and routines that let the driver
actually do tasks. This paper asks: when you have already tuned the car for one
driver or one road, how do you re-tune it for a new driver or a new road —
without starting from zero? Its answer is a logbook called Self-Improvement
Memory (SIM) that records *why* each tuning change was made and how it worked.

## What is this about?

- An AI agent has two parts: the model that thinks (the policy), and the
  harness around it that manages tools, commands, prompts, and completion.
- Researchers can automatically improve the harness by trying edits, testing
  them, and keeping the best ones. This loop is called recursive
  self-improvement (RSI): the system improves its own supporting machinery.
- Until now, that tuning almost always happened in one fixed setting — one
  model, one set of tasks. When the model or the tasks changed, teams had to
  decide from scratch which tuned parts to keep and which to redo.
- The paper defines Continual RSI (CRSI): keep tuning the *same* harness as it
  moves across compatible tasks or models, instead of restarting each time.
- Its proposal, SIM, is a memory for the tuning process itself. It groups past
  edits by the recurring problem each one addressed, and stores the reason for
  the edit, what it was expected to fix, what actually happened when tested,
  and the setting it was tested in (task set, model, round).
- Both halves of the tuner — the part that suggests edits and the part that
  checks and selects them — read this full logbook every round, and each
  accepted edit plus its measured result is added to the log.

## Why does it matter?

- A tuned harness does not automatically work in a new setting. A harness tuned
  for one model scored only 68.41 on a new model's tasks, below the untuned
  starting point of 73.89 — inherited tuning can hurt, not just help.
- The same happens with new tasks: a harness tuned on one text-task suite
  started the new suite at 72.92, below the plain starting harness at 75.72.
- The harness code alone cannot explain itself. It shows *what* the final setup
  is, but not why each change was made, what it was supposed to fix, or which
  guesses already failed. Without that history, the tuner repeats old mistakes
  or breaks inherited parts whose purpose it cannot see.
- The paper's headline result: across ten independent repeat runs of a coding
  task move, continuing with SIM beat continuing with the harness alone by an
  average of 2.36 points (9 wins out of 10, p = 0.003 — unlikely to be luck).
- One vivid case: from the same starting harness on workspace tasks, tuning
  with SIM reached 84.75 while tuning without it reached only 73.42.
- Keeping only a list of problem names (diagnoses without the edit history and
  test evidence) was unreliable — sometimes worse than no memory at all. The
  full story behind each fix is what helps.

## How does it work?

- Each round works like this: run the current harness on practice tasks and
  record what happens; suggest a few candidate edits (usually 5); check the
  candidates and select the best; then write the chosen edit and its measured
  result into memory under its problem heading (or open a new heading for a
  new problem). If nothing is accepted, memory stays unchanged.
- A memory entry is simple in spirit: one recurring problem, plus a dated list
  of attempts. Each attempt notes what was changed and why, which tasks it was
  predicted to fix, which it actually fixed or missed, and the setting
  (task set, model, round). Even failed or backfiring edits are kept, with
  their outcomes honestly recorded.
- When the harness moves to a new setting, the harness *and* its logbook move
  together. The tuner reads old reasons and results to judge each inherited
  piece: keep it, adjust it, replace it, or drop it — instead of guessing.
- A concrete example: the log showed an inherited "completion gate" existed to
  stop the agent from declaring victory without checking its work (problem
  P5). With SIM, the tuner kept the gate and added a new check for the new
  tasks — "a feasible answer is not necessarily a good one" (problem P8).
  Without SIM, the tuner fiddled with the same gate four times, twice fixing
  jams it had caused itself, and misremembered the gate as its own invention.
- The tests were carefully fenced: tuners only ever saw practice-task scores,
  never the final graded tasks; model weights stayed frozen; every method got
  the same budget of 10 rounds and 5 candidates per round.

## Where can this be used?

- Coding assistants that move to new task collections or new model versions —
  the paper's main test ground (one terminal-task suite to a newer one).
- Any team that maintains one agent setup serving several different models, or
  that upgrades models over time and wants the setup to carry over gracefully.
- Text-classification pipelines moving to new datasets, where retrieval and
  prompting tricks need recalibrating rather than reinventing.
- Workplace agents (document, spreadsheet, and web tasks) and engineering
  design agents, where completion checks and output handling need reshaping for
  each new task family.
- More broadly: anywhere an automated tuner, not just a person, maintains a
  system over time — the logbook lets the tuner learn across generations
  instead of forgetting everything at each handoff.

## Conclusions & takeaways

- Tuning history is an asset: carrying the *reasons and results* of past edits,
  not just the final code, makes continued tuning clearly better in every
  tested move — six task changes and four model changes, plus repeated runs.
- Diagnoses alone are not enough; the evidence (what was tried, what worked,
  what failed, where) is the part that transfers.
- The case studies give SIM four jobs: remember why an old part exists, guide
  how to rebuild it for new rules, collect new evidence under old headings,
  and preserve replaced attempts so their lessons survive.
- Limits to keep in mind: most settings were tested with a single run each
  (repeats focused on coding), the setup assumes the harness still plugs into
  the new tasks, and the tuning strategy itself was fixed — only the harness
  and memory changed.
- Bottom line for a non-specialist: when machines tune their own tooling, give
  them a lab notebook, not just the finished blueprint. The notebook is what
  lets the next round of tuning start smart instead of starting over.

## Jargon decoder

| Term | Plain meaning |
|---|---|
| Policy model | The AI "driver" that thinks and decides; the harness is everything around it. |
| Harness | The "car": prompts, tools, checks, and routines that let the model do real tasks. |
| RSI (recursive self-improvement) | Automatically improving the harness by proposing, testing, and selecting edits. |
| CRSI (continual RSI) | Continuing that tuning as the harness moves to new tasks or new models. |
| SIM (Self-Improvement Memory) | The logbook: past problems, reasons for edits, predictions, and measured results. |
| Proposer and selector | The two tuner roles: one suggests harness edits, the other tests and picks them. |
| Evolve vs held-out split | Practice tasks the tuner may learn from, vs locked-away graded tasks it never sees. |
| Rollout | One attempt at one task; scores average several rollouts to smooth out luck. |
| Completion gate | The check that stops the agent from declaring "done" before its work is verified. |
| Memory entry (e.g. P5, P8) | One problem heading in the logbook plus every dated attempt made under it. |
