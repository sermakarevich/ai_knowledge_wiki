> [[index|Wiki]] | [[summary|Summary]]
# DejaVuBench: Do Agents Learn from Experience over Ultra-Long Horizons? — Beginner

## What is this about?
An agent is a computer program that does work tasks step by step.
A model is a program that reads text and produces text or actions.
A horizon is the length of the work over time.
An ultra-long horizon means work that continues for very many tasks.
A benchmark is a test with many set tasks and fixed scoring.
DejaVuBench is a benchmark.
The paper asks if agents learn from earlier work.
The paper also asks if notes help over very long work.
Notes mean information kept after one task ends.
Memory means kept information that can be used later.
The notes can then be used in later tasks.
The researchers tested nine models.
The test used six groups of tasks.
A token is a unit used to count text a model reads or writes.
One long run used 6 to 35 million tokens.
A context window is the text a model can hold at one time.
These long task sequences were much longer than 1 million tokens.

## Why does it matter?
Agents often work over many separate periods of work.
Old information may no longer fit in the context window.
An agent may need to keep useful lessons.
An agent may also need to drop lessons that stop being correct.
People who used agents reported problems with kept notes.
A survey asked 102 experienced agent users at NVIDIA.
The paper says the survey is motivation only.
The survey is not a fair sample of all users.
Compaction means replacing long history with a short summary.
The most reported problem was loss of quality after compaction.
Stale means a note was correct before a rule change.
Stale also means the note is no longer correct.
Other reported problems were bringing back wrong notes and stale notes.
Users also reported ignoring rules and repeating mistakes.
Earlier tests were shorter.
Earlier tests often checked recall of facts.
Earlier tests rarely checked learning during real work.

## How does it work (in plain steps)?
1. The researchers made two kinds of test.
2. The first kind is cross-task work.
3. Cross-task means many different tasks in one fixed order.
4. The tasks were related but not the same.
5. The tasks used the same data, tools, or skills.
6. Small details changed from task to task.
7. This stopped simple copying from being enough.
8. Rules changed during some long task sequences.
9. Unrelated tasks were also placed in the sequences.
10. These unrelated tasks tested whether unrelated information affected later work.
11. The second kind is cross-attempt work.
12. Cross-attempt means the same task is tried again.
13. A task could be tried up to ten times.
14. A verifier is a program that checks if work passed.
15. A verifier checked each attempt.
16. Feedback could say only pass or fail.
17. Feedback could also explain what went wrong in detail.
18. One group had no memory.
19. Each task in that group started fresh.
20. One group carried history in the context window.
21. History was shortened by compaction at 75 percent full.
22. One group kept notes in files.
23. The agent chose what to write in those files.
24. One group used Mem0.
25. Mem0 is a system that extracts facts after each task.
26. Mem0 then gave the ten most relevant notes to later tasks.
27. The researchers checked over 10,000 note reads and writes.
28. A judge program sorted them as helpful, neutral, or harmful.
29. A seed is a run setting that changes small choices.
30. Each full test was repeated with different seeds.
31. Results were compared across tasks, models, and seeds.

## Where can this be used?
The benchmark can test memory systems for long-running agents.
It can test coding agents over many related tasks.
It can test agents that repeat one hard task.
It can test data work over shared files.
It can test support work with changing rules.
It can test finance operations through computer tools.
It can show if notes save text-processing cost.
It can show if notes raise or lower success.
It can show if results stay stable across seeds.
It can show if old rules are dropped after a change.
It can show if notes made for one task are used on other tasks.
It can help set rules for checking notes before reuse.
It can help set rules for deleting or replacing old notes.

## Conclusions & takeaways
Notes often reduced repeated checking.
Agents often did not need to rediscover the same facts.
This saved tokens in many runs.
Pass rate is the share of tasks fully solved.
Notes did not always raise the pass rate.
A cheaper run could still fail the tasks.
Standard deviation is a measure of spread around an average.
With memory, standard deviation reached 41 points.
Without memory, standard deviation was at most 5 points.
Results with notes varied much more across seeds.
One early wrong note could affect many later tasks.
Agents often kept wrong conclusions in notes.
Agents often kept notes for one task only.
Agents then used those notes on other tasks.
Agents often did not check if a note was still correct.
Agents also kept old rules after rules changed.
Unrelated tasks caused no observed failures on main tasks.
Fresh retries means trying again with no kept notes.
Keeping notes did not always beat fresh retries.
Some strong models gained from kept notes.
Some models gained nothing.
One model did worse with kept notes.
Detailed feedback helped much more than pass-or-fail feedback.
On one hard coding test, detailed feedback gave 80.0 percent.
The same test gave 46.7 percent with pass-or-fail feedback.
On that test, another model reached 93.3 percent with detail.
The same model reached 60.0 percent with pass-or-fail feedback.
Most helpful reads restored earlier work.
They did not mainly explain why an attempt failed.
Many runs used compaction more than 15 times.
Pass rates did not fall near the end of those runs.
Using a stronger model to extract facts gave no clear gain.
The main answer is yes, but not reliably.
Agents reuse experience.
Current reuse is not yet dependable over ultra-long work.
Future systems must check notes before reuse.
Future systems must separate general rules from one-task facts.
Future systems must replace rules that no longer hold.
Tests should report cost, success, and spread together.

## Jargon decoder
| Term | Plain meaning |
|---|---|
| Agent | A program that does work tasks step by step. |
| Benchmark | A set test with fixed tasks and fixed scoring. |
| Token | A unit used to count text a model reads or writes. |
| Context window | The text a model can hold at one time. |
| Compaction | Replacing long history with a short summary. |
| Verifier | A program that checks if work passed. |
| Seed | A run setting that changes small choices in a repeat run. |
| Pass rate | The share of tasks fully solved. |
| Standard deviation | A measure of spread around an average result. |
| Stale note | A note that is no longer correct after a rule change. |
| Cross-task | Reusing lessons from different tasks in a sequence. |
| Cross-attempt | Reusing lessons from earlier tries at the same task. |
