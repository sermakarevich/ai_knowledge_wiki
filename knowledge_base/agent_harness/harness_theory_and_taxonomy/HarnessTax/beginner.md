> [[index|Wiki]] | [[summary|Summary]]

# HarnessTax: How Much Does the Harness Matter for Coding Agents? — Beginner

## What is this about?

A model is a program that writes text and code.
A harness is the software that connects the model to tools.
A tool is an action the program can use.
A task is one job to do.
A run is one try at one task.
Success rate is the share of tries that pass checks.
Cost is the money paid for the computer work.
A benchmark is a fixed set of tasks for testing.
This paper keeps the model the same.
This paper changes only the harness.
It tests three harnesses.
The three harnesses are Claude Code and Codex CLI and Pi.
It tests eight models.
It tests four benchmarks.
The four benchmarks are bug fixes and longer computer tasks.
It uses 7,092 main runs.
It uses 11,887 scored runs in total.
It asks how cost changes.
It asks how success rate changes.
Harness tax is extra cost from the harness choice.
Success rate stays almost the same across harnesses.
Cost often changes a lot across harnesses.

## Why does it matter?

Many people use these tools to write code.
Small cost differences add up over many runs.
A wrong choice can double the bill.
Success rate alone hides the cost difference.
Teams need both numbers to choose well.
Simple software can save money.
Simple software can still pass checks.
Makers need to know which parts cost money.
Makers need to know which parts help pass checks.
This study gives clear numbers.
The numbers come from the same tasks.
The numbers come from the same models.

## How does it work (in plain steps)?

1. Pick one model.
2. Pick one task.
3. Run the task in the first harness.
4. Run the same task in the second harness.
5. Record pass or fail.
6. Record cost in money.
7. Repeat for many tasks.
8. Repeat for many models.
9. Compare pass shares across harnesses.
10. Compare mean cost across harnesses.
11. Keep only pairs with close pass shares.
12. Divide high cost by low cost.
13. Call the result harness tax.
14. Check if gaps pass a sign test.
15. A sign test checks wins and losses by task.
16. Repeat one part changed at a time.
17. One test adds helper copies.
18. One test limits output size.
19. One test shortens tool text.
20. One test changes summary timing.
21. Read full logs for rare pass gaps.
22. Count image size problems.
23. Count hung commands.
24. Count retried requests.

## Where can this be used?

A team can pick a low cost harness.
A team can keep the same pass share.
A team can set limits on output size.
A team can remove unused tools.
A team can avoid many helper copies.
A team can resize large images.
A team can stop hung commands early.
A school can teach cost checks with pass checks.
A buyer can ask sellers for cost per task.
A maker can test one change at a time.

## Conclusions & takeaways

Cost gaps were found in 51 of 72 pairs.
Success gaps were found in only 2 of 72 pairs.
Median harness tax was 1.33 times.
Largest harness tax was 5.1 times.
Pi uses only four tools.
Pi stays low cost on every benchmark.
No maker harness leads in a clear way.
Maker harness often costs more than Pi.
Extra cost comes from long instructions.
Extra cost comes from unused tools.
Extra cost comes from old text sent again.
Extra cost comes from helper copies.
A 2,000 token cap cut cost by 14 to 26 percent.
Early summaries raised cost and lowered pass share.
Rare pass gaps came from fixable limits.
Teams should report cost with pass share.

## Jargon decoder

| Term | Plain definition |
| --- | --- |
| Model | A program that writes text and code from input |
| Harness | Software that links the model to tools and tasks |
| Run | One try by one model on one task |
| Success rate | Share of tries that pass the checks |
| Cost | Money paid for the computer work in a run |
| Benchmark | A fixed set of tasks used for testing |
| Tool | An action the model can ask the computer to do |
| Subagent | An extra copy started to help with part of a task |
| Token | A small piece of text counted for billing |
| Context | Old text that is sent again with each new request |
| Compaction | Replacing old text with a short summary to save space |
| Sign test | A check that counts task wins and losses between two setups |
