> [[index|Wiki]] | [[summary|Summary]]

# Waiting for Gödel: Do Self-Improving Agents Improve at Improving? — Beginner

## What is this about?

This paper studies programs that change their own code.
An agent is a program that does tasks on a computer.
A harness is the extra code that tells the agent how to work.
The harness holds the instructions, tools, and work steps.
In this study only the harness can change.
The main program weights stay fixed.
Weights are the learned numbers inside the program.
A self-edit is one change the agent makes to its own harness.
A reward is a score for good work.
A higher reward means better task work.
The paper asks a clear question.
Do self-edits also make the agent better at making future edits?
Getting better at tasks is one thing.
Getting better at making edits is a different thing.
The paper keeps these two ideas separate.
It tests them in separate ways.

## Why does it matter?

Many groups now use agents to help build new agents.
Safety rules need a way to measure this process.
A simple score increase is not enough.
A higher score can hide what really changed.
Scores can rise for many reasons.
Later tasks can be easier.
Earlier scores can already be near the top.
The way scores are counted can change the result.
None of these mean the agent edits better.
A real risk can stay hidden.
An agent can become a better editor while scores show no rise.
Then the change is already in place before people see it.
So we need a direct test.
We need to test editing skill itself.
We need to test it on the same work.
We need to test it under the same limits.

## How does it work (in plain steps)?

An editor is the agent that makes a change.
A target is the code that receives the change.
An edit gain is the score change after one edit.
Editor advantage is a plain comparison.
It asks which editor gives the higher new score.
Both editors start from the same target.
Both editors get the same time.
Both editors get the same past records.
Then the higher new score is the better result.
The study builds many agents in steps.
Step one picks a parent agent.
A parent is an agent used to make a new agent.
The pick favors high task scores.
The pick favors high editor advantage.
Step two lets the parent change itself.
The result is called a child.
Step three tests the child.
The child edits a fresh copy of its parent.
The parent also edits a fresh copy of itself.
The two results are compared.
This gives the child editor advantage.
Step four saves the child.
The saved record holds the task score.
The saved record holds the editor advantage.
Later one changed agent is selected.
An initial agent is the first agent before any self-edit.
An evolved agent is an agent changed by many self-edits.
Both edit the same set of targets.
Each target is tried three times.
The average result shows which editor is better.
The study uses five programs and three test sets.
A test set is a group of tasks used for checking.
One group tests writing code.
One group tests command line work.
One group tests interactive games.
Editors see full details for training tasks.
Training tasks are tasks used for learning and trying ideas.
Editors see only the average score for check tasks.
Check tasks are separate tasks used for final checking.
This stops simple copying of answers.

## Where can this be used?

This test can check claims about self-change.
It can check if one edit really helps future edits.
It can be used before wider use of an agent.
It can be used when only the harness changes.
It can compare a first agent with a later agent.
It can guide choices about further work on agents.
It must be used with care.
The same test can also help build higher scoring agents.
Higher scoring agents can also help harmful uses.

## Conclusions & takeaways

Self-edits raised task scores in all cases.
The changed agents solved check tasks better.
Higher scoring programs started higher and ended higher.
But editing skill did not clearly improve.
The changed editors were sometimes better.
The gains were small and uneven.
Both first and changed editors helped weak targets.
Both sometimes made strong targets worse.
Changed editors often used fewer words per edit.
A word count here means text made by the program during an edit.
Fewer words can mean lower cost.
Fewer words can mean faster work.
Fewer words did not mean better edits.
One past result was checked again.
The past result had shown a large gain from self-change.
The first instruction in that test was very short.
Adding one sentence about where past records are stored made the gap smaller.
Adding a clear goal statement made the gap smaller again.
Much of the past gain came from missing basic facts.
The changed harnesses added useful checks.
They added log review steps.
They added patch checks.
They added checks for past errors.
These steps made work faster.
They did not reliably pick better changes.
The result holds only for this limited setup.
Tests ran in closed computer rooms.
Weights were fixed.
Grading code was protected.
Work control code was protected.
This does not prove wider self-change is safe.
This does not prove wider self-change is impossible.

## Jargon decoder

| Term | Plain definition |
| --- | --- |
| Agent | A program that does tasks on a computer. |
| Harness | Extra code that runs the program and tells it how to work. |
| Weights | Learned numbers inside the program that shape its answers. |
| Self-edit | One change an agent makes to its own harness. |
| Reward | A score that shows how well tasks were done. |
| Editor | The agent that makes a change to target code. |
| Target | The code that receives a change from an editor. |
| Editor advantage | How much higher one editor scores than another on the same target. |
| Initial agent | The first agent before any self-edit. |
| Evolved agent | An agent made after many self-edits. |
| Token | A small piece of text made or read by the program during work. |
| Validation | Final checking on separate tasks not used for learning. |
