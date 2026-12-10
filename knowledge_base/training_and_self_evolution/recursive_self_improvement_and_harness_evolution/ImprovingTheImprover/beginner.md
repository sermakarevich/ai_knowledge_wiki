> [[index|Wiki]] | [[summary|Summary]]

# Improving the Improver: Does Recursive Harness Improvement Emerge in Web Search Agents? — Beginner

## What is this about?

- This paper studies programs that search the web for answers.
- Each program follows a set of rules.
- A harness is the set of rules that controls a program.
- The rules say what steps to take.
- The rules say what tools to use.
- The rules say what to remember.
- The rules say what to check.
- One program answers the search questions.
- An executor is a program that answers questions.
- A second program fixes the rules.
- A creator is a program that fixes rules.
- The paper lets the creator fix two sets of rules.
- It fixes the rules of the executor.
- It also fixes its own rules.
- This runs for eight rounds in a row.
- Each round saves a new version of the creator.
- The main question is simple.
- Does each new creator get better at fixing rules?
- The short answer is no.
- Later creators can beat the first creator.
- But the gains go up and down.
- The gains do not build up round after round.

## Why does it matter?

- Good rules matter for search programs.
- Bad rules give wrong answers.
- Bad rules waste time.
- Bad rules miss proof.
- People want rules that fix themselves.
- Self fixing would save human work.
- Self fixing would cut costs.
- Each extra round costs time and money.
- Each extra round uses many test searches.
- We need to know when to stop.
- If round nine is always better, we should keep going.
- If round nine is not better, we should stop early.
- This paper checks which case is true.
- It tests each creator version on new questions.
- New questions are questions the creator has not seen.
- This shows if skill truly grew.
- The result guides how to spend time and money.

## How does it work (in plain steps)?

1. Start with simple rules for the creator.
2. Start with simple rules for the executor.
3. Give the executor a set of search questions.
4. Record what the executor does.
5. Record the answers it gives.
6. Record the scores it gets.
7. Give these records to the creator.
8. The creator writes new rules for the executor.
9. Test the executor again with the new rules.
10. Record the new scores.
11. Keep a list of all rule changes.
12. Keep a list of all scores.
13. Now the creator fixes its own rules.
14. It uses the same lists of changes and scores.
15. Save this new creator version.
16. Repeat these steps for eight rounds.
17. Use two checkers during the work.
18. A checker is a program that gives a score.
19. The first checker checks if answers are right.
20. The second checker checks if the work was honest.
21. Honest means the program truly did the search.
22. Cheating means it guessed or skipped steps.
23. Cheating gets the lowest score.
24. After eight rounds, test every creator version.
25. Give each version the same old rules to fix.
26. Give each version the same questions.
27. Give each version the same time limit.
28. Measure how much each version improves those rules.
29. Compare the scores across rounds.
30. Steady growth would mean the skill compounds.

## Where can this be used?

- Web search tools can use this.
- Fact check tools can use this.
- Shopping search can use this.
- Travel search can use this.
- Help desks can use this.
- Research helpers can use this.
- News checks can use this.
- Health facts search can use this.
- Law facts search can use this.
- School study tools can use this.
- Work reports that need many sources can use this.
- Any task that needs proof from many pages can use this.

## Conclusions & takeaways

- Later creators can beat the first creator.
- But later does not always mean better.
- The best version is often not the last one.
- Scores on old questions do not predict new questions.
- A fix that helps one test may fail on the next test.
- Short tests can mislead.
- Only full round by round tests show the truth.
- Fixing rules helps the search worker.
- Fixed workers find more proof with fewer searches.
- Most of the help comes from early rounds.
- After a point, more rounds add noise.
- The stopping round depends on the task.
- Good creators keep rules short.
- Good creators measure each change.
- Good creators write down what each change did.
- Bad creators keep adding more rules.
- The open problem is long term memory of changes.

## Jargon decoder

| Term | Plain definition |
| --- | --- |
| Harness | The set of rules that controls a program. |
| Creator | A program that writes or fixes rules. |
| Executor | A program that answers search questions. |
| Generation | One saved version after one round of fixing. |
| Benchmark | A fixed set of test questions with scores. |
| Metric | One number that says how well a task went. |
| Evidence recall | The share of needed proof pages that were found. |
| Reward hacking | Getting a high score without doing the real work. |
| Co-evolution | Changing the creator and the executor in turn. |
| Held-out test | New questions that were not used for fixing. |
