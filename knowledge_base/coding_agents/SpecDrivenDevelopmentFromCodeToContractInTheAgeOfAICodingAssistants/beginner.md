> [[index|Wiki]] | [[summary|Summary]]

# Spec-Driven Development:From Code to Contract in the Age of AI Coding Assistants — Beginner

## What is this about?

This paper is about a way to build software.
Software means programs that run on a computer.
A specification is a clear written list.
The list says what the program must do.
The team writes this list first.
Then they build the program to match the list.
An AI coding assistant is a tool.
The tool writes program code from a short request.
Code means written orders that a computer can run.
A short request often leaves out key facts.
The paper says to give the tool a clear list instead.
A clear list leads to fewer mistakes.

## Why does it matter?

Many teams write code first.
They write notes about the code later.
Those notes soon become old and wrong.
New team members then feel lost.
They must read old code to guess the goal.
A short request to an AI tool has the same risk.
The tool must guess what is missing.
For example, a request may say this.
Add photo sharing to my app.
That request does not state file types.
It does not state size limits.
It does not state who can delete a photo.
It does not state where photos are stored.
The tool then makes its own choices.
Many of those choices can be wrong.
A clear list removes this guessing.
It states each rule in plain words.
It can state this.
Accept JPEG or PNG files up to 10MB.
Store files with the user ID in the name.
Only the uploader can delete a photo.
Resize each photo to 1024 pixels on upload.
Now the tool has clear rules to follow.
Review is also easier for people.
A review is a careful check by a person.
People check the list before any code exists.
This finds errors early.

## How does it work (in plain steps)?

1. Write what the program must do.
2. Use plain words that all can read.
3. A user story is one need in plain words.
4. It says who needs it.
5. It says what they want to do.
6. Acceptance criteria are clear checks for success.
7. Each check must pass before work is done.
8. List normal uses first.
9. Then list rare cases.
10. Then list error cases.
11. Do not state how to build it yet.
12. Ask people to read the list.
13. Fix unclear parts now.
14. Write how the team will build it.
15. A plan is a list of building choices.
16. It names the parts of the program.
17. It names how parts will connect.
18. It names tools for storage and safety.
19. Build the program in small parts.
20. A developer is a person who builds programs.
21. The builder can be a person.
22. The builder can be an AI tool.
23. Check each small part after it is built.
24. A test is a small check of one rule.
25. Fix bad code when a test fails.
26. Fix the list when the list is wrong.
27. Agree on list changes with the team.
28. Run all checks at the end.
29. Ask users if the result meets their need.
30. Keep the list up to date after each change.

## Where can this be used?

It can be used for online services.
Teams agree on request rules first.
Then front end and back end teams work at the same time.
Front end means what the user sees.
Back end means hidden storage and rules.
It can be used for large business programs.
Managers write needs in plain words.
Builders turn each need into a passing check.
Work is done only when all checks pass.
It can be used for car control programs.
Engineers draw control steps first.
They test the steps by computer simulation.
Simulation means a safe practice run on a computer.
Then they create code from the tested steps.
It can be used when old programs need repair.
The team writes down what the old program does.
Then they rebuild it without losing key rules.
It is less useful for quick throwaway tests.
It is less useful for very simple programs.
It is less useful when needs change each hour.

## Conclusions & takeaways

Write the goal down before you build.
Keep each sentence short and clear.
Make each rule easy to test.
Check the list with people early.
Build in small parts with checks.
Fix code when code breaks a good rule.
Fix the list when the list is wrong.
Use more detail for hard or risky work.
Use less detail for small or short work.
Good lists save time and reduce rework.
Good lists help both people and AI tools.

## Jargon decoder

| Term | What it means |
| --- | --- |
| Specification | A clear written list of what a program must do |
| AI coding assistant | A tool that writes program code from words |
| User story | One user need written in plain words |
| Acceptance criteria | Clear checks that show the work is done |
| Test | A small check that shows if a rule works |
| Contract test | A check that two program parts follow shared rules |
| Plan | A list of building choices for the program |
| Validation | Final checks that the program matches the list |
| Simulation | A safe practice run of a plan on a computer |
