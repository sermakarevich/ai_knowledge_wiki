> [[index|Wiki]] | [[summary|Summary]]

# Constitutional Spec-Driven Development: Enforcing Security by Construction in AI-Assisted Code Generation — Beginner

## What is this about?

AI help means a computer program writes software from a short request.
Security flaw means a mistake that lets a bad actor steal or change data.
This paper is about fewer security flaws in software written with AI help.
The paper asks teams to write safety rules before they write software.
Safety rules mean clear orders about what the software must do.
The orders are kept in one shared rules document.
The version number of the rules document is written on each change.
The rules document is used for every later step of the work.
Every new request to the AI includes the matching rules.
Every new piece of software is checked against the rules.
A written link shows which rule each piece of software follows.
The paper tests this method on banking software.
The banking software handles customers and accounts and payments.
The test rules document has 15 safety rules.
The test links 15 rules to 47 places in the software.

## Why does it matter?

Many workers now use AI help to write software.
AI help is fast.
AI help often makes software that runs but has security flaws.
One study found flaws in about 40 of 100 AI-written cases.
Workers often trust AI output and miss the flaws.
Workers must repeat safety orders in every request.
Workers forget orders when they are busy.
Early safe choices are lost when new parts are added.
No clear record shows which rules were followed.
Fixing flaws after the software is built is slow.
Fixing flaws after the software is built is costly.
Banks face strict safety laws.
One flaw in a bank can expose many records.
One flaw in a bank can bring fines over 10 million dollars.
The paper shows a way to add safety before the software is built.
The test cut flaws from 11 cases to 3 cases.
The test cut first safe build time from 9 days to 4 days.
The test cut safety review rounds from 4 rounds to 1 round.
The test raised rule records from 23 percent to 100 percent.

## How does it work (in plain steps)?

Step 1: Write the rules document.
Step 2: Give each rule a code such as SEC-002.
Step 3: Write what each rule requires in clear words.
Step 4: Write how to meet each rule.
Step 5: Write why each rule exists.
Step 6: Approve the rules document and save its version.
Step 7: Write a feature plan that respects the rules.
Step 8: A feature plan says what to build.
Step 9: Write a build plan that respects the rules.
Step 10: A build plan says how to build it.
Step 11: Split the build plan into small tasks.
Step 12: Send each small task with only its matching rules to the AI.
Step 13: The AI writes the software for that small task.
Step 14: Check the new software against the rules.
Step 15: Bad output is thrown out.
Step 16: Bad output is made again with the rule named.
Step 17: Good output is saved.
Step 18: Record the rule code and file name and line numbers.
Step 19: Repeat these steps for each small task.
Step 20: Check at the end that all 15 rules have software links.
Step 21: Fix gaps before release.

## Where can this be used?

This method was tested on banking software.
Banking software needs strong checks on users and payments.
The same method can be used in health care software.
The same method can be used in shop software.
The same method can be used in government software.
Any team with strict safety laws can use this method.
Any team that uses AI help to write software can use this method.
Any team that must show proof of safety checks can use this method.
The paper also names non-safety uses.
A team can set rules for clear names in software.
A team can set rules for clear logs in software.
A team can set rules for safe page sizes in software.

## Conclusions & takeaways

Write safety rules once before building.
Use the same rules for every AI request.
Keep only matching rules in each AI request.
Short rule sets work better than long rule sets.
Clear rules work better than broad rules.
Reasons help workers judge hard cases.
Thrown-out output should be made again with the rule named.
Records should link each rule to file names and line numbers.
Upfront rule work saves later fix work.
The test took 16 hours of rule work.
That time was regained in fewer review rounds.
The method does not catch new or unknown attack types.
The method needs complete rules and skilled review.

## Jargon decoder

| Term | Plain definition |
| --- | --- |
| AI-assisted code generation | A computer program writes software from a short request |
| Security flaw | A mistake that lets a bad actor steal or change data |
| Constitution | One shared rules document that is used before any software is built |
| Principle | One single safety rule with a code |
| Specification | A written plan that says what to build |
| Implementation plan | A written plan that says how to build it |
| Traceability matrix | A list that links each rule to file names and line numbers |
| Authentication | A check that proves who the user is |
| Authorization | A check that proves the user may use this item |
| Input validation | A check that typed-in data has a safe form and safe size |
