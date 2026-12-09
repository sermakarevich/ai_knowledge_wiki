> [[index|Wiki]] | [[summary|Summary]]

# Spec-Driven Development: When the Spec Becomes the Product — Beginner

## What is this about?

A spec is a written description of what software must do.
It lists who will use the software.
It lists what those people need to do.
It lists rules that must always hold.
It lists how to check success.
Spec-driven development is a way of working.
The team keeps the spec as the main record.
The team trusts the spec more than the code.
An AI agent is a computer program that writes code from words.
The agent reads the spec.
The agent writes the code from the spec.
People change the software by changing the spec first.
Then they ask the agent to build the code again.

## Why does it matter?

Old plans often become out of date.
Code often becomes the only true record.
That makes it hard to know what was wanted.
A clear spec keeps the want in one place.
Many people can read the same spec.
Many agents can work from the same spec.
Review means checking a change before it is accepted.
Review can focus on the spec change.
That is faster than reading all the code.
Tests check that the code does what is wanted.
Tests can come from the same spec.
That helps trust the built code.

## How does it work (in plain steps)?

Write what you want to build and why.
List the users of the software.
List the main tasks for each user.
Write one rule for success for each task.
A rule for success is called an acceptance criterion.
Write rules that must always hold.
Write what is out of scope.
Out of scope means what you will not build.
Write a few clear examples.
Keep code choices in a separate plan.
A plan lists tools and structure for building.
Break the work into small tasks.
Each small task must be easy to test alone.
Ask the agent to build each small task.
Check the built code with tests.
Look at the change in behavior.
If the result is wrong, fix the spec first.
Build again after the spec fix.
Clean the spec often.
Cleaning means removing old or repeated rules.

## Where can this be used?

It is useful when the want is clear.
It is useful when many people share the work.
It is useful when the software will be used for years.
It is useful for rules about money.
It is useful for rules about access.
Access means who is allowed to do what.
It is useful for rules about the law.
It is less useful for a one-line fix.
It is less useful for a test that will be thrown away.
It is less useful for visual polish.
Visual polish means how things look on screen.
It is less useful when no one knows yet what to build.
A good start is a one-page spec.
Keep that one page up to date.
Use it for every new change.

## Conclusions & takeaways

Keep the spec as the main record.
Change the spec before you change the code.
Build the code again from the changed spec.
Check each change with tests.
Keep the spec short and clear.
Remove rules you no longer need.
Do not fix built code by hand only.
A hand fix done without a spec fix will be lost.
Start small with a one-page spec.
Add more detail only when needed.

## Jargon decoder

| Term | Plain definition |
| --- | --- |
| Spec | A written description of what software must do |
| AI agent | A computer program that writes code from words |
| Acceptance criterion | One clear rule for success for one task |
| Test | A check that the code does what the spec says |
| Plan | A separate note that lists tools and structure |
| User journey | The steps one person takes to finish one task |
| Review | Checking a change before it is accepted |
| Non-goal | Something the team has decided not to build |
| Constraint | A limit the built software must obey |
| Regeneration | Building the code again from the changed spec |
