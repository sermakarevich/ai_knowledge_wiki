> [[index|Wiki]] | [[summary|Summary]]

# Specification-Driven Development as the Foundation of AI-Native Enterprise Software Engineering — Beginner

## What is this about?

This paper is about how to make software with AI help.
AI here means a computer program that writes code from words.
Code here means the written orders that tell a computer what to do.
A specification is a clear written list of what the software must do.
A specification also lists what the software must not do.
Vibe coding is writing code by chatting with AI.
In vibe coding, a person accepts code if it looks right when run.
Specification-Driven Development is a different way to work.
Specification-Driven Development will be called SDD in this text.
In SDD, the team writes the specification first.
Then AI makes code that must fit the specification.
A check is a fixed test that shows if code fits the specification.
Only code that passes all checks is kept.
The paper gives a named method for this way of work.
The method is called SGRM in this text.
SGRM means Specification Governance Reference Model.

## Why does it matter?

AI can write code very fast.
One study found AI help made a task about 55.8 percent faster.
Another study with 151 people found about 30.7 percent less time.
Fast code is not always correct code.
Correct here means it does what is needed in all cases.
Many AI-made answers pass simple tests.
Many of those answers fail stronger tests.
Stronger here means tests built from the specification.
A review of 101 sources found the same worry.
People liked the speed.
Most people said the code felt unsafe to use.
Checks were often thin.
Thin here means few or none.
Security is how well software blocks harmful use.
About 40 percent of AI-made programs had known weak spots.
People still accepted the code with high trust.
Structure is how the parts of the software fit together.
AI code often lacks logging.
Logging here means a written record of what the software did.
AI code often lacks clear limits for load.
Load here means many users or much data at once.
Old chat text does not record why a choice was made.
So later fixes become hard.

## How does it work (in plain steps)?

Step 1. Write what the software must do.
This list is called functional needs.
Functional here means what the user can see and use.
Step 2. Write limits for quality.
Quality here means speed, safety, and ease of fix.
Step 3. Write rules that must never be broken.
These strict rules include safety and legal rules.
Step 4. Write how parts fit together.
This includes names of parts and allowed links.
Step 5. Keep this full list in one shared place.
The place must track each change with date and name.
Step 6. Let AI read the list and make a first code draft.
Step 7. Run fixed checks on the draft.
Checks include file review.
Checks include running tests.
Checks include review of strict rules.
Checks include review of part links.
Step 8. Keep the draft only if it passes all checks.
Step 9. If it fails, send the error notes back to AI.
Step 10. Let AI try again with the error notes.
Step 11. Repeat tries up to a fixed limit.
Step 12. If tries run out, ask a person to decide.
Step 13. A person must approve the final code.
Step 14. A person must approve any change to the list.
Step 15. Any change to what the software does starts with the list.
Step 16. Then make new code from the changed list.
There are three levels of care.
Level one writes the list before the code.
Level one checks the code once at the end.
Level two checks the code after every change.
Level three only allows changes to the list.
Level three then makes new code from the list.

## Where can this be used?

Chat-only work fits early ideas.
Chat-only work fits learning.
Chat-only work fits quick test models.
A test model here means code made to try an idea fast.
Level one fits small helper tools.
A helper tool here means a short-lived program for one team.
Level two fits products with many workers.
Level two fits products that live for years.
Level two with strict rules fits banks.
Level two with strict rules fits hospitals.
Level three fits systems where harm is costly.
Harm here means loss of money, health, or private data.
One bank case cut safety faults by 73 percent with strict rules.
One finance team delivered planned work in half the time.
That team had one senior worker and four AI helpers.
90 percent of AI code passed first human review.
The paper says these two cases need more repeats.
ISO/IEC 25010 is a public list of quality goals for software.
The paper links each goal on that list to a risk.
The paper then links each risk to a check in SGRM.

## Conclusions & takeaways

AI speed helps.
Speed alone does not give safe software.
A clear written list must come first.
Fixed checks must filter all AI code.
People must stay in charge of approval.
People must stay in charge of changes to the list.
Use chat-only work for early tries.
Use SDD for important systems.
Important here means systems that need proof of safety.
Important here means systems that need proof of care over time.
Good results depend on a good list.
A good list needs clear thought from skilled workers.

## Jargon decoder

| Term | Plain definition |
| --- | --- |
| Specification | A clear written list of what software must do and must not do |
| Vibe coding | Making code by chat with AI and judging by quick looks |
| SDD | Short name for Specification-Driven Development |
| SGRM | Short name for the step-by-step method in the paper |
| Functional needs | A list of what the user can see and use |
| Quality limits | Fixed numbers for speed, load, and ease of fix |
| Strict rules | Safety and legal rules that must never be broken |
| Structure | Names of parts and allowed links between parts |
| Check | A fixed test that shows if code fits the list |
| Traceability record | A saved link from each list item to its code |
