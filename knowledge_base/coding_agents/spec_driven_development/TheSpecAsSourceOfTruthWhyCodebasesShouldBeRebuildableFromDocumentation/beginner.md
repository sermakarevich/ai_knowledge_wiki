> [[index|Wiki]] | [[summary|Summary]]

# The Spec as Source of Truth: Why Codebases Should Be Rebuildable from Documentation | Augment Code — Beginner

This guide explains one idea in plain words.
A spec is a written set of instructions.
It says what the software must do.
Code is the set of files that make the program run.
A codebase is the full set of those files for one program.
An AI agent is a computer program that writes code.
It writes code from written instructions.

## What is this about?

This guide is about keeping the spec as the main record.
The team keeps and updates the spec.
The AI agent makes the code from the spec.
The code can be made again from the spec at any time.
A test is an automatic check.
It checks if the program acts as expected.
A test suite is a set of those checks.
The guide gives one check for the spec.
It is called the rebuild test.
The rebuild test deletes the code files.
Then a new AI agent makes the code again from only the spec.
Then the team runs the test suite.
If the checks pass, the spec is complete enough.
If the new code acts different, the spec has gaps.
A gap is a missing piece of information.
Most gaps are small choices that were never written down.
An example is which error number to return.
Another example is how login checks are done.
Another example is how request limits work.
The guide says to write down the choice and the reason.
A requirement says what to build.
A decision says which option was picked and why.
Good specs keep both the requirement and the decision.
Good specs also keep the reason for the decision.

## Why does it matter?

Teams often lose knowledge about their software.
The person who built it may leave.
The written notes may be old and wrong.
Then no one knows why the code acts as it does.
AI agents make this loss worse.
An AI agent does not remember past work.
Each new task starts with no memory.
So it must guess when the spec is not clear.
Different guesses lead to different code.
A clear spec stops the guessing.
It keeps choices in one place.
It lets new people and new AI agents do the right thing.
A contract is an agreement about how parts connect.
A contract test checks that the agreement still holds.
Without clear contracts, fixes can break other parts.
Clear specs also help teams work at the same time.
One team can build against the spec.
Another team can build the real program.

## How does it work (in plain steps)?

Step one is to pick one important program part.
Good picks are login, payments, or the main service.
Step two is to write a clear spec for that part.
The spec must be readable by a machine.
Readable by a machine means it has a fixed form.
The form lets programs check it.
Step three is to write down the rules for that part.
Write what is allowed.
Write what is not allowed.
Write what must always happen.
Step four is to write down past choices and reasons.
Write which error number to use.
Write why that number was picked.
Write how login is checked.
Write how limits are checked.
Step five is to add automatic checks.
A lint gate is an automatic check in the build.
The build is the process that prepares the code for use.
The lint gate stops the build if code breaks the spec.
First run this check in report-only mode.
Report-only mode means it warns but does not stop.
Later make it stop the build on breaks.
Step six is to add contract tests.
Run them each time the code changes.
Step seven is to run the rebuild test.
Delete the code files in a safe copy.
Point a new AI agent only at the spec.
Let it make the code again.
Run the test suite.
Write down each place where the new code differs.
Step eight is to fix the spec.
First add missing setup facts.
Setup facts are the base tools and file layout.
Next add missing agreements between parts.
Last add missing rules for single parts.
Step nine is to keep the spec updated.
Each code change starts with a spec change.
No code change is kept without a spec change.

## Where can this be used?

This can be used for web services.
A web service is a program that answers requests over a network.
It can be used for login and account parts.
It can be used for payment parts.
It can be used for order parts.
An order part may need a cancel rule.
The rule can state the time limit for cancel.
The rule can state what happens on repeat cancel.
Stripe uses a clear spec before code.
This lets others build against the spec early.
Netflix keeps a shared agreement for its data parts.
Shopify uses automatic checks to stop breaks.
Uber keeps one design record for many programs.
One record feeds phone, web, and other code.
Netflix also keeps one data model for many outputs.
These cases all keep one clear record in the center.

## Conclusions & takeaways

Keep the spec as the main record.
Make code from the spec when you need it.
Write down choices and reasons, not only needs.
Run the rebuild test to find gaps.
Fix setup facts first.
Then fix agreements between parts.
Then fix single-part rules.
Start with one important part.
Make the spec readable by a machine.
Add automatic checks step by step.
Update the spec with each change.
Each gap you fix helps the next AI agent.
The rebuild test shows what to write next.

## Jargon decoder

| Term | Plain definition |
| --- | --- |
| Spec | A written set of instructions that says what the software must do. |
| Codebase | The full set of code files for one program. |
| AI agent | A computer program that writes code from written instructions. |
| Test suite | A set of automatic checks that show if the program acts as expected. |
| Rebuild test | A check where code is deleted and made again from only the spec. |
| Contract | An agreement about how two program parts connect and act. |
| Contract test | An automatic check that the agreement between parts still holds. |
| Lint gate | An automatic check in the build that stops work that breaks the spec. |
| Build | The process that prepares code for use. |
| Machine-readable | Written in a fixed form that a program can read and check. |
