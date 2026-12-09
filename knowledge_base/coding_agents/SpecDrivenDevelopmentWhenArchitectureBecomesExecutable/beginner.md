> [[index|Wiki]] | [[summary|Summary]]

# Spec Driven Development: When Architecture Becomes Executable - InfoQ — Beginner

This guide explains the article in plain words.
Each sentence holds one idea.
No prior knowledge is needed.

## What is this about?

Software teams write a plan before they build.
The plan says what the system must do.
The built system often stops matching the plan.
People forget to update the plan.
People change the code without updating the plan.
The article calls the plan a specification.
A specification is a written plan for a system.
The article says the plan should be exact.
Exact means clear enough for a computer to check.
The article says the plan should come first.
The code should follow the plan.
Code means the instructions a computer runs.
Checks should compare the code with the plan.
People should stay in charge of the plan.

## Why does it matter?

Plans and code often say different things.
That difference causes errors.
Errors can break parts of a system.
Errors can block work between teams.
Errors can weaken safety checks.
Errors are often found too late.
Late means after harm is done.
A clear plan reduces these errors.
The plan gives all teams the same rules.
The same rules reduce confusion.
Computers can check the rules all the time.
People do not have to check by hand.
People can spend time on choices.
Choices include what is safe.
Choices include what is fair.
Choices include what a change means.

## How does it work (in plain steps)?

Step 1: Write the plan.
Say what each part must accept.
Say what each part must return.
Say what values are allowed.
Say what values are refused.
Say who is allowed to connect.
Step 2: Check the plan.
Make sure the plan is clear.
Make sure the plan has no gaps.
Make sure the parts fit together.
Ask other people to read the plan.
Fix the plan before building.
Step 3: Make parts from the plan.
A computer reads the plan.
The computer makes lists of allowed data.
The computer makes checks for bad data.
The computer makes test cases.
Test cases are small trials that check behavior.
Step 4: Use the made parts to build the system.
Do not change the made parts by hand.
If the plan changes, make the parts again.
Old parts can be thrown away.
The plan stays.
Step 5: Check the system all the time.
Compare requests with the plan.
Compare answers with the plan.
Compare changes with the plan.
Stop work that breaks the plan.
Step 6: Let people approve large changes.
A large change alters allowed data.
A large change alters safety rules.
A large change alters who can connect.
A person must say yes first.
Then the plan is updated.
Then the parts are made again.

## Where can this be used?

It can be used for online shops.
It can check orders before they are saved.
It can refuse a count that is zero or less.
It can be used for sending messages between parts.
It can check that each message has the right fields.
A field is one named piece of data.
It can be used for safety rules.
It can check who is allowed to connect.
It can be used by teams that build in many languages.
One plan can guide many languages.
It can be used where many people or tools change the same system.

## Conclusions & takeaways

The plan should lead.
The code should follow.
Checks should run all the time.
A difference between plan and system must be found fast.
People decide meaning.
People decide safety.
People decide when large changes are allowed.
Computers check rules.
Computers refuse work that breaks rules.
Writing a good plan takes care.
Keeping the plan current takes work.
That work pays back in fewer errors.

## Jargon decoder

| Term | Plain definition |
| --- | --- |
| Specification | A written plan that says what a system must do |
| Validation | Checking that a thing follows the plan |
| Drift | A difference between the plan and the built system |
| Contract | An agreed rule about inputs and outputs |
| Schema | A list of allowed data and allowed values |
| Artifact | A part made from the plan by a computer |
| Compatibility | Old and new parts can still work together |
| Runtime | The time when the system is running and serving users |
| Approval | A clear yes from a person before a large change |
| Policy | A rule about safety, access, or allowed change |
