> [[index|Wiki]] | [[summary|Summary]]

# How Spec-Driven Development Changes AI-Assisted Development — Beginner

## What is this about?

This guide explains one change in how people build programs with AI help.
AI here means a computer program that can read and write text.
Code means the written orders that a computer follows.
A spec means a written list of what the program should do.
In the old way, a person asks AI to write code at once.
Each choice goes straight into the code.
Later, no one can see why those choices were made.
In the new way, the person first makes a clear spec.
The AI then builds the code from that spec.
The team keeps the spec up to date.
They make new code from the spec when they need it.
The main point is this.
The spec is the master copy.
The code follows the spec.

## Why does it matter?

Fixing old code is often slow.
The reason for the code is lost.
The AI helper cannot see that reason.
So each fix takes more time.
This is worse when programs connect to outside services.
An outside service means a program run by another group.
Your program must follow its rules.
Those rules change often.
About 5 in 100 such links fail each month.
A team with many links must fix them all the time.
That work adds little new value.
A clear spec helps with this problem.
The reason stays in the spec.
A fix often needs only a small change in the spec.
Then the AI builds fresh code from the new spec.

## How does it work (in plain steps)?

Step 1. Say what the program must do.
Write it in plain text.
Use short and clear lines.
Step 2. Let the AI write a first draft of the spec.
An AI helper means an AI program that does one job in this process.
The person does not need to start from a blank page.
Step 3. The person reads the draft with care.
Fix what is wrong.
Add what is missing.
Remove what conflicts.
Step 4. Split the spec into small parts.
Each part should do one clear job.
Each part should be small enough to check.
Do not put all rules in one long block.
Long blocks are hard to read.
Long blocks are hard to check.
Step 5. Check that the spec is complete.
Complete means nothing important is missing.
Check that it is precise.
Precise means it has exact details.
Check that it is clear.
Clear means it has only one meaning.
Step 6. Let the AI build the code from the spec.
Step 7. Let the AI build checks from the spec.
A check means a test that the code does what the spec says.
The checks use only the spec.
They do not copy the code.
Step 8. Run the checks against the new code.
Step 9. The person reviews the spec, not the code.
The person also looks at the check results.
The person still does some manual testing.
Manual testing means a person tries the program by hand.
Step 10. When an outside service changes, update the spec first.
Then build and check the code again.

## Where can this be used?

This way works best where checks can run without a person.
The program action must be easy to test by rules.
It works well for links between programs.
These links join your program to an outside service.
It also works well for readers.
A reader here means a program that takes facts from web pages.
It also works well for ETL jobs.
An ETL job means a program that moves facts from one place to another.
It moves them in three stages.
It takes facts out.
It cleans them.
It stores them.
It is less safe for screens people see.
A screen with buttons and images is hard to check by rules alone.
Teams should be careful there for now.
They should wait for better checking tools.

## Conclusions & takeaways

Write down what the program should do before you build it.
Keep that list as the master copy.
Keep code as a product made from that list.
Let AI draft the list.
A person should review the list with care.
Keep each part small and clear.
Use checks that come from the list.
Use this way first for links and fact-moving jobs.
Be careful with screens people see.
Good lists save time later.
Small list changes can fix large code problems.

## Jargon decoder

| Term | Plain definition |
| --- | --- |
| Spec | A written list of what a program should do |
| Code | Written orders that a computer follows |
| AI helper | An AI program that does one job in building programs |
| Agentic skill | A set order of steps that an AI helper follows |
| Integration | A link between your program and an outside service |
| API | The stated rules for using an outside service |
| Validation | Checking that code does what the spec says |
| Black-box test | A check that looks only at inputs and outputs |
| ETL | A job that takes facts out, cleans them, and stores them |
| Scraper | A program that takes facts from web pages |
