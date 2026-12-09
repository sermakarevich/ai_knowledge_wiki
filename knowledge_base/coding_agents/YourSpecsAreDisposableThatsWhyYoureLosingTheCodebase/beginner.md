> [[index|Wiki]] | [[summary|Summary]]

# # Your Specs Are Disposable. That's Why You're Losing the Codebase. — Beginner

## What is this about?

A spec is a written description.
It says what the software should do.
Code is the set of instructions.
The computer runs those instructions.
A codebase is all the code for one project.
An agent is a program.
It reads the spec.
It writes code from the spec.
Many teams now work this way.
They write a spec first.
Then the agent builds the code.
Then they stop updating the spec.
The spec stays old.
The code keeps changing.
The reasons behind choices are lost.
This article is about that problem.
It says the spec should stay current.
It says the spec should be the main record.
The main record means the document people trust.
It should list what was decided.
It should list why it was decided.

## Why does it matter?

Old specs cause repeated work.
A new person joins the team.
She reads the old spec.
The old spec is missing facts.
She does not know the full rules.
An unusual input is one rare case.
It still needs correct handling.
A constraint is one limit.
It says what is not allowed.
Old specs often miss these details.
So the next change starts with poor facts.
The agent must guess the missing rules.
Sometimes it guesses wrong.
The team then fixes the same problem again.
Time is lost.
Errors grow.
The project becomes hard to change.

## How does it work (in plain steps)?

The article lists three levels of use.
A level means how well a team keeps the spec.

Step 1 is called spec-first.
You write the spec one time.
The agent writes the code.
After that you only change the code.
You do not update the spec.
Most teams stop here.
This is the weakest level.

Step 2 is called spec-anchored.
You write the spec first.
The agent writes the code.
When the code changes, you also change the spec.
The spec stays current.
This takes more work.
It keeps the facts in one place.

Step 3 is called spec-as-source.
You keep the spec as the main record.
You change the spec when you want a change.
The agent then makes new code from the spec.
You rarely change the code by hand.
This level is still rare.
Few teams use it every day.

The article also points to contracts.
A contract is a strict kind of spec.
It lists checks the computer can run.
It lists what must be true before a step.
It lists what must be true after a step.
It lists rules that must always hold.
It lists what to do when an error happens.
These checks can be run by tools.
That makes the contract harder to ignore.

## Where can this be used?

This can be used in new projects.
A new project means code written from zero.
The team writes a spec.
The agent builds the first version.
Then the team keeps the spec current.

This can be used in old projects.
An old project means code that already exists.
The team writes a short note for each change.
The note says what was added.
The note says what was changed.
The note says what was removed.
Then the agent updates the code.

This can be used in team work.
Many people change the same code.
A current spec tells each person the rules.
It reduces wrong guesses.

This can be used with code agents.
The agent reads the current spec.
It follows the listed rules.
It does not need to invent rules.

## Conclusions & takeaways

Write the spec before the code.
Update the spec with each change.
Do not throw the spec away.
Keep the reasons for choices.
Keep the limits.
Keep the handling of rare cases.
Tools alone do not fix the problem.
The habit matters more than the tool.
A current spec saves time later.
A current spec reduces errors.
Start with step 2.
Keep the spec current.
Leave step 3 for later.

## Jargon decoder

| Term | Plain definition |
| --- | --- |
| Spec | A written description of what the software should do. |
| Code | Instructions that the computer runs. |
| Codebase | All the code for one project. |
| Agent | A program that reads a spec and writes code. |
| Constraint | One limit that says what is not allowed. |
| Edge case | One unusual input that still needs correct handling. |
| Contract | A strict spec with checks that tools can run. |
| Framework | A ready-made set of tools and steps for a task. |
| Greenfield | A new project with no old code. |
| Brownfield | An old project with code that already exists. |
