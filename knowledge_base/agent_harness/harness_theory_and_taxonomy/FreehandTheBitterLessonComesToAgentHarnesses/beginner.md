> [[index|Wiki]] | [[summary|Summary]]

# Freehand: The Bitter Lesson Comes to Agent Harnesses — Beginner

This guide explains the paper in plain words.
Each sentence has one idea.
A model means an AI program.
It reads text.
It writes text or commands.
A harness means an extra program around the model.
It sends information to the model.
It runs commands from the model.
It returns results to the model.
A task means a job to do on a computer.
A turn means one exchange between harness and model.
Memory means saved text from earlier turns.
Cost means money spent to run the model.

## What is this about?

Most harnesses give the model many fixed rules.
The rules say how to approach a task.
Most harnesses give the model many special tools.
Each tool does one small action.
Most harnesses manage memory with automatic rules.
The model cannot change those rules.
Freehand removes almost all of that.
It gives the model one basic way to act.
It lets the model manage its own memory.
It shows the model what it has spent.
The paper tests if this simpler setup works better.
The test uses very capable current models.
The test covers many kinds of computer tasks.

## Why does it matter?

Fixed rules are chosen before the task starts.
They do not know what errors will appear.
They do not know what test results will appear.
They do not know how long a job will take.
Fixed rules add extra text on every turn.
Extra text raises cost.
Extra text can slow down the work.
Fixed rules can stop a good choice by the model.
For very capable models this lowers scores.
The paper found higher scores with the simpler setup.
The paper found lower cost with the simpler setup.
The paper found faster completion with the simpler setup.
This matters because simpler can mean better and cheaper.
It matters only when the model is strong enough.

## How does it work (in plain steps)?

1. The harness shows a short description of the setup.
2. The description is about 200 words.
3. It does not tell the model how to solve tasks.
4. The harness gives the model one command tool.
5. The tool runs typed computer commands.
6. A timeout means a limit on waiting time.
7. The model sets the timeout for each command.
8. A long command can wait in one step.
9. The model can write its own small programs.
10. The model can combine commands into one step.
11. Past turns are saved in a file.
12. The file is called transcript dot json.
13. The model can read that file.
14. The model can delete old text from that file.
15. The model can shorten finished parts in that file.
16. A meter means a short report after each turn.
17. The meter shows memory size.
18. The meter shows used tokens.
19. A token means a small piece of text counted for price.
20. The meter shows cost so far.
21. The meter shows elapsed time.
22. The meter never tells the model what to do.
23. If the model sends no command then the run ends.
24. The saved result is then checked by tests.

## Where can this be used?

A benchmark means a set of test tasks.
Scores measure how many test tasks pass.
The paper used five groups of test tasks.
One group is terminal tasks.
Terminal tasks mean typed commands for files and programs.
One group is science computing tasks.
Science computing means math and data jobs.
One group is research tasks.
Research tasks mean reading and engineering work.
One group is desktop tasks.
Desktop tasks mean clicking and typing in apps.
One group is office workflow tasks.
Office workflow means repeated business steps.
The same Freehand setup ran all five groups.
It needed no special tool for any group.

## Conclusions & takeaways

Freehand scored highest in all 11 test settings.
Freehand had lowest cost in all 11 test settings.
It scored 63.2 percent on average.
Other setups scored 56.8 to 59.3 percent on average.
It cost 3.41 dollars per task on average.
Other setups cost 4.59 to 13.31 dollars on average.
It was also fastest on average.
Very capable models used fewer steps.
Very capable models deleted old memory when tasks were long.
Very capable models left memory alone when tasks were short.
Less capable models did not score better with Freehand.
Less capable models still scored better with detailed help.
The main point is simple.
Less fixed control can help a very capable model.
More fixed control still helps a less capable model.

## Jargon decoder

| Term | Plain definition |
| --- | --- |
| Harness | Extra program that sends text, runs commands, and returns results |
| Model | AI program that reads text and writes commands |
| Turn | One exchange between harness and model |
| Timeout | Limit on how long one command may wait |
| Transcript file | File that holds saved text from past turns |
| Meter | Short report on memory size, cost, and time |
| Token | Small piece of text counted to set price |
| Benchmark | Set of test tasks used to measure scores |
| Tool | Named action the model can ask the harness to run |
| Memory management | Choice of what old text to keep or delete |
