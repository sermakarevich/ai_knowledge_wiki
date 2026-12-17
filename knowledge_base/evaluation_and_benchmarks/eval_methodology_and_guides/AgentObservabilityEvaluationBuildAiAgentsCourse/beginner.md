> [[index|Wiki]] | [[summary|Summary]]

# Agent Observability & Evaluation: Build AI Agents Course — Beginner

## What is this about?

This is a free online course.
It has 27 lessons and takes about two hours.
It is offered by LangChain Academy.
An agent is an AI assistant that does tasks for a user.
The course teaches how to check if an agent does its job well.
Evaluation means checking quality with saved examples and scores.
Observability means recording the steps an agent took.
A person can then look at those steps later.
The course starts with basic checks.
It then covers checks for long conversations.
It then covers checks during live use.
It ends with a final project to build a test set.

## Why does it matter?

An agent can make mistakes that are hard to see.
One chat may not show the problem clearly.
A team may have no tests and no starting score.
Without a starting score, the team cannot tell if a change helped.
Without tests, the team cannot tell if a change caused harm.
Failures may reach real users and stay unnoticed.
Real failure examples show which problems happen most.
They show which problems should be fixed first.
Some checks are exact and can be done by code.
Some checks need human judgement.
Live use can show failures that saved tests did not include.
Those failures can be added to the saved tests.
This helps stop the same failure in the next release.

## How does it work (in plain steps)?

1. Read about 20 to 30 records of one agent run when no tests exist.
2. Such a record is called a trace.
3. The record shows inputs, steps, and outputs.
4. Group what went wrong into failure categories.
5. Pick one category to fix first.
6. Turn those records into a saved set of test examples.
7. Such a set is called a dataset.
8. Run the whole dataset once before a fix.
9. That first run gives the starting score, called a baseline.
10. One such run on the whole dataset is called an experiment.
11. Fix the behavior, then run the dataset again.
12. Compare the new score with the baseline score.
13. Use code for checks with one correct answer.
14. A check giving the same result each time is called deterministic.
15. Same input gives the same result for such a check.
16. Code checks are free, fast, and repeatable.
17. Use code, for example, to check values sent to a tool.
18. Those values are called tool arguments.
19. Use another AI system to judge judgement questions.
20. Such a judging system is called an LLM judge.
21. A model is an AI system that produces answers.
22. Use a judge for tone or recommendation quality.
23. Do not trust a judge before checking it.
24. Label traces by hand and run the judge on them.
25. Compare judge scores with the human labels.
26. Examine each disagreement closely.
27. A disagreement may show an unclear team rule.
28. Write the rule in the written instructions for the judge.
29. Those written instructions are called a prompt.
30. Run the judge again after adding the rule.
31. A test run before a release is called an offline evaluation.
32. A test run on live traffic is called an online evaluation.
33. Online checks often have no reference answer.
34. Add online failures to the offline dataset.
35. Grade a long conversation as a whole, not turn by turn.
36. The full conversation with many turns is called a thread.
37. Each turn can look fine while the full thread fails.
38. The agent may lose a detail given early on.
39. LangSmith groups turns under one shared name.
40. That shared name is called a thread ID.
41. A separate checker grades the thread once it goes idle.
42. That checker is called a thread evaluator.
43. Idle means no new message arrives for a time.
44. Run code checks on every live trace.
45. Run judge checks only on a small part of all traces.
46. That small part is called a sample.
47. Filter to traces likely to fail, or check a set percentage.
48. Or use a cheaper model to judge.
49. Such a cheaper judging model is called a decision model.
50. A benchmark is a set of tasks with tests.
51. Each task has an instruction and an environment to work in.
52. Each task also has a test of the result after it ends.
53. That result after the task ends is called the final state.
54. Harbor runs each task in its own separate area.
55. That separate area is called a sandbox.
56. Harbor logs each run in LangSmith as an experiment.
57. Scores can then be compared across versions.
58. Run evaluations automatically on each proposed change.
59. Those automatic checks are called CI.
60. Fail the check if the score drops below a set minimum.
61. A GitHub Action can block the change from being merged.
62. Merged means added to the main code.

## Where can this be used?

Use it before releasing a change to an agent.
Use it when a team has no tests yet.
Use it to pick the most common failure to fix.
Use it to prove a fix improved the score.
Use it during live use to catch new failures.
Add those failures to the saved dataset.
Use it for long conversations with many turns.
Check tone and recommendation quality with a judge.
Check exact values, such as tool arguments, with code.
Use it to compare two versions of an agent.
Use it to block a change that drops the score.
Use it to keep live checking costs low.

## Conclusions & takeaways

Start from real failures, not invented rules.
Read 20 to 30 traces and group the failures.
Pick one category and fix it first.
Measure before the fix and after the fix.
Use code for exact checks.
Use an LLM judge only for judgement questions.
Check the judge against human labels.
Use offline tests before release.
Use online checks during live use.
Grade the whole thread for long conversations.
Use a benchmark and CI checks to compare versions.
Block changes when the score drops below the minimum.

## Jargon decoder

| Term | Plain meaning |
|---|---|
| Agent | An AI assistant that does tasks for a user |
| Eval | A test that checks agent quality |
| Trace | A record of one agent run |
| Dataset | A saved set of test examples |
| Baseline | The first score before a fix |
| Deterministic | Same input gives same result |
| LLM judge | Another AI model that scores answers |
| Offline eval | A test run before live release |
| Online eval | A test run on live user traffic |
| Thread | The full conversation with many turns |
| Benchmark | A set of tasks with tests of final state |
| CI | Automatic checks on proposed code changes |
