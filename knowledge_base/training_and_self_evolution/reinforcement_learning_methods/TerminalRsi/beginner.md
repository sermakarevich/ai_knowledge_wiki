> [[index|Wiki]] | [[summary|Summary]]

# Terminal-RSI: Recursive Self-Improving Terminal Agents via Recursive Self-Rewrite and Policy-Refine — Beginner

## What is this about?

This work is about programs that fix computers by typing commands.
A terminal is a text window for typing commands to a computer.
An agent is a program that takes steps without a person typing each step.
A terminal agent is a program that types commands in that text window on its own.
Training means changing the program rules based on past work.
The work tests if the computer ends in a fixed and working state.
A check is a test that looks at the state of the computer.
The checks are hidden.
Hidden means the program does not see them while it works.
The fixed system that runs those checks is called the verifier.
Strict success means all hidden checks pass.
Partial progress means some checks pass but not all checks pass.
This work studies how to train a terminal agent to reach strict success.
The starting program is called the base program.
The final program is called Terminal-RSI-27B.
It was tested on four groups of terminal tasks.
It solved 50.58 percent of those tasks on average.
About half the tasks still failed.

## Why does it matter?

Many computer problems need many typed commands to fix.
A person can take a long time to fix them.
A program that fixes them on its own can save time.
Good explanations are not enough.
A good explanation can still leave the computer broken.
Only the final state of the computer shows true success.
Long computer logs make training hard.
A log is a written record of commands and computer replies.
A small choice early in the log can decide final success.
Points can mislead the program.
Points are numbers given to grade the work.
Points are also called reward.
Many points for partial progress can hide full failure.
This work tries to give points in a way that favors full fixes.

## How does it work (in plain steps)?

Step one collects only good past work.
Good means the final hidden checks all passed.
Step two writes those good cases in a plain and full form.
Plain means no extra helper notes are kept.
Step three copies those good cases into the program.
Copying means changing rules to repeat those commands.
The part that chooses commands is called the actor.
Rules for choice are also called policy.
The actor is the chooser part of the program.
This copying step changes only the actor.
This copying step is called self-rewrite.
Step four practices with new tasks and adjusts the actor again.
This practice step uses points to guide small rule changes.
This practice step is called policy-refine.
The part that predicts points is called the critic.
The critic is the scorer part of the program.
The critic is kept from the last step and then adjusted.
Kept means its rules are not thrown away.
Adjustment means four short updates are done.
During those updates the actor is not changed.
Then the actor and the critic are updated together.
Credit is given per turn.
A turn is one command plus the computer reply.
Long replies do not get extra weight.
Points start by counting passed checks per task group.
A group is a set of tasks that share the same kind of checks.
A group is also called a task family.
Later points change to favor strict success.
Strict success always scores at least one point.
Failure always scores less than one point.
The steps repeat for five stages.
The five stages are named Base and RSR-1 and RPR-1 and RSR-2 and RPR-2.

## Where can this be used?

It can be used to repair software setup steps.
It can be used to fix broken build tools.
It can be used to fix failed tests in a code project.
It can be used for long repair jobs with many steps.
It can be used to rebuild science programs from examples.
It can be used where hidden checks can grade the final state.
It should not be used where full checks are missing.
It should not be used where a wrong command can cause harm.

## Conclusions & takeaways

Training on only good full fixes helps.
Keeping the scorer across steps helps.
Giving credit per turn helps.
Shifting points toward full success helps.
Scores rose from 20.68 percent to 50.58 percent.
Long task scores rose from 0.21 to 0.37.
Science task scores doubled from 3.00 percent to 6.00 percent.
Then science task scores stopped rising.
Many limits remain.
Three test runs do not prove stable superiority.
Choosing steps by final test scores can mislead.
Some passed tests still missed the wanted native path.
One result used Python instead of the wanted Rust plus C path.
More matched tests are still needed.

## Jargon decoder

| Term | Plain definition |
| --- | --- |
| Terminal agent | A program that types commands on its own |
| Hidden checks | Tests the program cannot see while it works |
| Strict success | The state where all hidden checks pass |
| Reward | Points given to grade the work |
| Policy | Rules used to choose the next command |
| Actor | The part that chooses commands |
| Critic | The part that predicts points |
| Turn | One command plus one computer reply |
| Self-rewrite | Copying only good past work into the actor |
| Policy-refine | Small practice updates guided by points |
| Task family | Tasks that share the same kind of checks |
| Verifier | The fixed system that runs the hidden checks |
