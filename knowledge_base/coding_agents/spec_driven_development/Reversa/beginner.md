> [[index|Wiki]] | [[summary|Summary]]

# Reversa: A Reverse Documentation Engineering Framework for Converting Legacy Software into Operational Specifications for AI Agents — Beginner

## What is this about?

Old programs still run many daily tasks.
These old programs are called legacy software.
Legacy software means old computer programs that are still in use.
Much knowledge about these programs was never written down.
The rules live only in the code.
The rules also live in past fixes and daily use.
Reversa is a method to study these old programs.
It writes down what the program does.
The written result is called an operational specification.
An operational specification means a clear list of what the program must do.
The list is made for AI agents.
An AI agent means a computer program that writes or changes code.
The paper also tested the method on one small cash machine program.
That program was written in an old language called COBOL.
COBOL means an old programming language used for business tasks.

## Why does it matter?

Old programs are hard to change.
No one has a full list of what must keep working.
A small change can break an important rule.
Rebuilding the program is risky for the same reason.
AI agents need clear lists to work safely.
Without a clear list, the AI agent must guess.
A guess can cause a wrong change.
Wrong documentation is also harmful.
Missing documentation is less harmful than wrong documentation.
So it is better to say what we do not know.
Reversa marks how sure it is about each point.
How sure we are is called confidence.
It also keeps open questions for people to check.
An open question we cannot answer yet is called a gap.

## How does it work (in plain steps)?

1. Look at all files in the old program.
2. List the parts and the places where the program starts.
3. Study each part in detail.
4. A business rule means a rule the office must follow.
5. Find the business rules.
6. Find the allowed steps for each task.
7. Find who is allowed to do each action.
8. Find special cases and errors.
9. Write down how the parts connect to each other.
10. Write down where the data is stored.
11. Turn each finding into one statement.
12. One statement about what the program does is called a claim.
13. Proof means the file or lines that show the claim is true.
14. Attach proof to each claim.
15. Links between claims and proof are called traceability.
16. Mark each claim as confirmed or inferred.
17. Confirmed means we saw direct proof in the code.
18. Inferred means we saw a pattern but no direct proof.
19. Leave out lines that have no enough proof.
20. A second reading looks at the claims again.
21. The reading compares each weak claim with the code.
22. The reading writes a confidence report.
23. The reading writes a list of questions.
24. The reading writes a list of gaps.
25. People then read the questions and gaps.
26. People give answers where they can.

## Where can this be used?

Banks can use it before they rebuild old account programs.
Offices can use it before they move data to a new system.
Teams can use it before they change an old language to a new one.
Teams can use it before they let an AI agent change old code.
New workers can read the written list to learn the rules.
Test writers can use the list to write checks.
A check means a test that proves the new program acts the same.
Managers can use the gap list to plan what still needs review.
It fits programs with no written rules.
It fits programs with no tests.

## Conclusions & takeaways

Reversa turns hidden rules into a written list.
The list links each point to proof in the code.
The list separates sure points from unsure points.
The list keeps unsure points visible.
People must still check the unsure points.
One small test showed the method can work.
The test made 517 claims about a cash machine program.
Most claims had direct proof.
Ten larger gaps still needed human review.
The test also made 53 checks for the new program.
The new program was not fully finished or approved.
More tests on other programs are still needed.

## Jargon decoder

The table below defines hard words in plain words.

| Term | Plain definition |
| --- | --- |
| Legacy software | Old computer programs that are still in use |
| Operational specification | A clear list of what the program must do |
| AI agent | A computer program that writes or changes code |
| Claim | One statement about what the program does |
| Evidence | The file or lines that show a claim is true |
| Traceability | Links that show which proof supports which claim |
| Confidence | A mark that shows how sure we are about a claim |
| Gap | An open question that still needs human review |
| Parity test | A test that checks the new program acts like the old one |
