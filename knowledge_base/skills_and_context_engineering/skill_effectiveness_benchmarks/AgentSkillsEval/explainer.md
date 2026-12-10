> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# darkrishabh/agent-skills-eval — In Plain Language

## What is this about?

Think of an Agent Skill as a short instruction booklet for an AI: a file
called `SKILL.md` that tells the model how to handle one kind of job,
like "summarize this CSV" or "review this code."

The problem this project solves is simple: everyone ships a skill and
*assumes* it helps. This tool *proves* it, with numbers.

It is a small TypeScript test runner — usable from the command line or as
a library — built for the open Agent Skills standard. You point it at a
folder of skills, give it a few test questions (called evals), and it runs
each question twice: once with the skill booklet in the room, and once
without it.

A second AI model, called the judge, then grades both answers against the
same checklist. The tool saves everything — prompts, answers, scores,
timings — and builds a plain HTML report that shows the difference
side by side.

In short: a fair, before-and-after exam for your AI's cheat sheet.

## Why does it matter?

Without measurement, skill-building is guesswork. A long, detailed skill
can look impressive yet change nothing — or even make the model worse by
distracting it.

This tool matters because it replaces opinions with receipts:

- It isolates the skill's contribution. Running the same prompt with and
  without the skill is the only honest way to see what the skill added.
- It makes grading repeatable. A judge model checks each answer against
  written assertions ("names February", "includes the value 18"), so
  results are comparable across runs and models.
- It fits real workflows. It talks to anything that speaks the common
  OpenAI-style API, runs many tests in parallel, plugs into CI, and emits
  portable JSON files you can diff or chart.
- It keeps evidence. Every run keeps its inputs, outputs, and scores, so
  a surprising result can be traced back to the exact prompt and answer.

That turns "I think the skill helps" into "the skill lifts pass rate from
X to Y on these tests."

## How does it work?

The loop has five steps, repeated for every test question:

1. Find the skills. The tool walks your folder, finds each `SKILL.md`,
   checks its header info, and loads its test file (`evals/evals.json`).
2. Run twice. For each question, it asks the target model once *with* the
   skill text included as a system instruction, and — if you passed the
   baseline flag — once *without* it.
3. Grade both answers. The judge model reads each answer plus the expected
   checklist and returns pass/fail per assertion, with a short quote as
   evidence. Checks about tool calls (did the agent call the right tool
   with the right arguments?) are scored locally, with plain code — no AI
   needed.
4. Save artifacts. Each run writes a folder with the answer
   (`outputs/response.txt`), the score (`grading.json`), timing and token
   counts (`timing.json`), and the exact prompts used. A summary file
   (`benchmark.json`) rolls up average pass rates, times, and token use,
   plus the delta between the two sides.
5. Report. A static HTML page collects all of this — scores first for the
   skills that failed most — so you can open it anywhere with no server.

One command starts it: give the skills folder, name the model to test and
the model to judge, and add the baseline flag to get the comparison.

## Where can this be used?

- Skill authors iterating on instructions: change the wording, re-run the
  same evals, and keep only changes that move the score.
- Teams choosing between models: run the same skill and evals against two
  targets and compare pass rates, speed, and token cost.
- CI pipelines guarding quality: fail a pull request when a skill edit
  breaks previously passing evals, just like a failing unit test.
- Agent builders testing tools: verify the agent not only writes a good
  answer but calls the right tool with the right arguments.
- Reviewers and auditors: open the HTML report and the saved JSON files
  to see exactly what was asked, answered, and graded.

The bundled example shows the pattern at its smallest: a skill that reads
a three-row revenue CSV, one test asking for the best month, and a config
that runs it against a target model with a cheaper judge.

## Conclusions & takeaways

- Test the skill, not just the model. The with-versus-without design is
  the core idea; everything else is plumbing around it.
- Write the checklist first. Clear assertions ("names February") make the
  judge's job easy and the report trustworthy.
- Use a stronger judge than target when you can. Grading is cheaper than
  answering, and a sharper judge gives steadier scores.
- Expect small deltas on easy tasks. If the baseline already knows the
  answer, the skill adds little — that is itself a useful finding.
- Keep the artifacts. Portable JSON plus the HTML report is what lets a
  one-off experiment become a repeatable benchmark.
- Treat the experimental native-agent runner as separate. The stable,
  supported path is the prompt-and-judge loop described above.

## Jargon decoder

| Term | What it means in plain words |
|---|---|
| Agent Skill | An instruction booklet (`SKILL.md`) that teaches an AI one job. |
| Eval | One test question: a prompt plus the checklist it is graded against. |
| with_skill / without_skill | The two exam conditions: skill text included vs. left out. |
| Target model | The AI being tested — the student sitting the exam. |
| Judge model | A second AI that grades answers pass/fail against the checklist. |
| Assertion | One checkable claim, e.g. "the answer names February." |
| Tool-call assertion | A deterministic check that the agent used the right tool correctly. |
| benchmark.json | The scorecard file with average pass rates, times, and token use. |
| Workspace | The output folder where all answers, scores, and reports are saved. |
| Baseline | The no-skill run that shows what the model could do on its own. |
