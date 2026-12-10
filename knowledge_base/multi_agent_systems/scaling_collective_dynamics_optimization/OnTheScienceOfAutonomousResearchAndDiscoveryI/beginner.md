> [[index|Wiki]] | [[summary|Summary]]

# On the science of autonomous research and discovery I — Beginner

## What is this about?

This paper studies computer programs that try to improve code by themselves.
It asks how a language model can write better code over many tries.
A language model is a computer system that writes text and code.
Each try produces one program.
A program is a set of written instructions for a computer.
A checker gives each program a score.
A higher score means better work on the task.
The checker is a fixed test that cannot be changed by the model.
The study looks at the simplest setup with fixed rules.
The rules control what the model sees before each try.
One setup shows the same request each time.
Each try is then separate from past tries.
Another setup shows the current program and its score each time.
The model then writes a new program after seeing that input.
A clear rule decides if the new program replaces the old one.
The study tests these setups on eight code tasks.
The tasks all have a checker with a clear score.
Tasks include packing items into few bins.
Tasks include placing circles inside a square.
Tasks include writing fast math code for a graphics chip.
Tasks include removing weak parts of an image system.
Tasks include designing a protein string with a high score.

## Why does it matter?

People now use models for long runs with large budgets.
A budget is a limit on tries or time.
There are no shared rules for how to run these searches.
There are no shared rules for how to measure success.
A single score at one budget can mislead.
One method can win early and lose later.
We need to know when to keep improving one idea.
We need to know when to try many separate ideas.
We need to know when to use many workers at once.
A worker is one running copy of the model.
Many workers can shorten waiting time.
Many workers also use more total work.
We need to know what that extra work gives.
This paper gives clear numbers for these choices.

## How does it work (in plain steps)?

Step 1. Pick a code task with a checker.
Step 2. Ask the model for many separate tries.
Step 3. This is called IID sampling.
Step 4. IID sampling means fresh tries with no memory.
Step 5. Each request is the same.
Step 6. Keep the best score from all tries.
Step 7. This best score is the baseline.
Step 8. Next, try improvement with memory.
Step 9. Show the model the current program and its score.
Step 10. Ask for a new program.
Step 11. Accept the new program by a clear rule.
Step 12. This rule is called the Metropolis rule.
Step 13. The Metropolis rule keeps good scores.
Step 14. It sometimes keeps worse scores to allow search.
Step 15. A setting called temperature controls this choice.
Step 16. Temperature is a number that sets how often worse scores are kept.
Step 17. Low temperature keeps only better scores.
Step 18. High temperature keeps many worse scores.
Step 19. Repeat for many steps.
Step 20. Track the best score seen so far.
Step 21. Compare the two setups at equal total work.
Step 22. Total work is the number of tries.
Step 23. Also compare them at equal waiting time.
Step 24. Waiting time is the number of rounds when workers run at once.
Step 25. Measure how fast scores stop rising.
Step 26. Measure how much one new program changes the score.
Step 27. Use these numbers to choose the next step.

## Where can this be used?

It can be used to pack delivery boxes with less empty space.
It can be used to place shapes with less waste.
It can be used to write faster code for math and graphics.
It can be used to shrink image systems with small loss in quality.
It can be used to search for contest code that runs fast.
It can be used to search for tile paths that form long loops.
It can be used to search for optimizer code that finds low values.
It can be used to plan how many workers to run at once.
It can be used to decide when to stop improving one idea.
It can be used to set the temperature for steady progress.

## Conclusions & takeaways

Fresh tries with no memory give higher scores at the start.
Improvement with memory needs time to give higher scores.
Improvement with memory often gives higher scores after 4 to 16 tries.
One worker with a good temperature uses total work well.
Many workers shorten waiting time.
Many workers rarely reduce total work.
Banning the most common idea can help.
A ban is an order to avoid one named approach.
This simple order can match harder methods.
Always compare against fresh tries at equal work.
Report scores over work, not one number.
Track how varied the ideas remain over time.
If ideas stop changing, progress will stop.
Fixed rules depend on the task and the model.
Future work must learn the rules during the task.

## Jargon decoder

| Term | Plain definition |
| --- | --- |
| Program | Written instructions that a computer can run. |
| Reward | A score from the checker. Higher is better. |
| Verifier | A fixed checker that gives the score. |
| Harness | Fixed rules for what the model sees each try. |
| IID sampling | Fresh tries with the same request and no memory. |
| Metropolis rule | A clear rule to accept or reject a new program. |
| Temperature | A number that sets how often worse scores are kept. |
| Compute | Total work counted as number of tries. |
| Latency | Waiting time counted as number of rounds. |
| Continual learning | Score gain that comes from seeing past feedback. |
