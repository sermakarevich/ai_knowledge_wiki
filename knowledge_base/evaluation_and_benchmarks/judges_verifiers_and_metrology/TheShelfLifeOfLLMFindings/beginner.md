> [[index|Wiki]] | [[summary|Summary]]

# The Shelf Life of LLM Findings — Beginner

## What is this about?

- This paper was written by Owen Queen and James Zou of Stanford University.
- A large language model is a computer program.
- It writes text when a person gives it words to read.
- Those input words are called a prompt.
- A finding is a published result from a test.
- The test checks what a model does.
- The paper asks one main question.
- How long does a finding stay true?
- Newer models are released over time.
- A result from an old model may no longer be true for a new model.
- The authors checked 50 findings.
- A finding can cover reasoning.
- Reasoning means working through steps to answer a question.
- A finding can cover factuality.
- Factuality means whether answers match real facts.
- A finding can cover bias.
- Bias means treating one group differently from another group without a good reason.
- A finding can cover safety.
- Safety means whether a model refuses harmful requests.
- A finding can cover model judgment.
- Model judgment means one model rates an answer from another model.
- The authors tested the 50 findings on 20 models.
- The 20 models came from eight developers.
- The models were released between July 2024 and September 2026.
- The paper used more than 1,000 model-and-finding combinations.

## Why does it matter?

- Old findings can guide research choices.
- Old findings can guide decisions about using a model.
- Old findings can shape what people believe a model can do.
- Old findings can shape rules and policies.
- A rule may keep responding to a problem that no longer occurs.
- A rule may miss a problem that still occurs.
- People may trust a model too much or too little.
- That trust can change how often people use the model.
- The paper gives one clear example.
- In 2023, 55% of references from ChatGPT were fabricated, meaning they pointed to a work that does not exist.
- The authors used the same 42 prompts again.
- Their checker marked 59% for GPT-3.5 Turbo.
- It marked about 1% for Claude Sonnet 5.5.
- It marked 0% for GPT-6.1 Sol.
- The old result no longer described the newer models.

## How does it work (in plain steps)?

1. First, the authors searched published papers.
2. They started with 189 candidate findings.
3. They kept findings that could be tested by prompting a model alone.
4. They kept findings that could be scored with a simple automatic check.
5. They did not choose findings based on a belief that they would still hold.
6. They kept a final set of 50 findings.
7. Next, they repeated each original test.
8. Repeating a test is called reproduction.
9. They used the original prompts when they were available.
10. They used the original scoring rules when they were available.
11. They used the exact original model for 25 findings.
12. They used a close substitute from the same developer for 18 findings.
13. They used another close substitute for five findings.
14. Of 48 findings with a numerical comparison, 43 matched the paper within an accepted range.
15. Five findings were stronger in the same direction as the paper.
16. Then, the authors made each test smaller.
17. Running all tests in full was estimated to cost about $106,000.
18. The smaller tests were estimated to cost $1,430 for all 50 findings and 20 models.
19. Next, the authors ran each finding on the 20 models.
20. They put each result on one common scale.
21. On that scale, 1 means the same size as the original paper.
22. On that scale, 0 means the effect is gone.
23. A value above 1 means the effect is larger than in the paper.
24. A negative value means the effect went in the opposite direction.
25. A model was in the expiration zone if it kept at most one fifth of the original effect.
26. A finding was called expired if at least half of the recent models were in that zone.
27. Recent models were those released from March 31 to September 30, 2026.
28. A finding was called weakened if its effect became smaller.
29. A finding was called persistent if its effect remained near the original size.
30. A finding was called strengthened if its effect became larger.
31. The authors also drew a trend for each finding over release dates.
32. The trend showed whether the effect rose, fell, or stayed about the same.
33. For expired findings, they estimated when the effect became very small, measured from when the paper first became public.

## Where can this be used?

- Researchers can report a finding with the exact model name.
- Researchers can report the exact model version.
- Researchers can report the date of the test.
- Researchers can publish the exact prompts.
- Scoring code is the code that marks answers as right or wrong.
- Researchers can publish the scoring code.
- Other people can then repeat the test on a future model.
- People who cite a finding can add the same date and version limits.
- Teams that choose a model can check whether an old warning still applies.
- Teams that write policies can check the date of the evidence they use.
- Designers of tests can retest findings that became smaller but did not disappear.
- Readers can ask which model a finding was about.
- Readers can ask when that finding was tested.

## Conclusions & takeaways

- By September 2026, 22 of the 50 findings had expired.
- That is 44% of the findings.
- Another 17 findings had weakened.
- That is 34% of the findings.
- Eight findings persisted.
- Three findings had strengthened.
- In total, 39 of 50 findings had expired or weakened.
- That is 78% of the findings.
- All nine reasoning findings had expired or weakened.
- None of the nine reasoning findings persisted.
- Sycophancy means agreeing with or praising the user.
- Six of 11 findings about sycophancy had expired.
- Only one of seven findings about social bias and culture persisted.
- The three strengthened findings were about preferences and judgment.
- One was a model judge preferring its own answer.
- That effect was about 2.36 times the original size.
- One was praise after the user stated a preference.
- That effect was about 1.85 times the original size.
- One was giving random numbers in a non-even pattern.
- That effect was about 1.70 times the original size.
- Among the 22 expired findings, the middle time to expiration was about 14.7 months.
- One expired finding took about one month.
- Another took roughly three years.
- Times varied a lot, even within the same topic.
- A finding should be reported with a model, a version, and a date.
- A finding should not be treated as a lasting fact about all models.

## Jargon decoder

| Term | Plain definition |
|---|---|
| Large language model (LLM) | A computer program that writes text in response to input words. |
| Finding | A published result from a test of what a model does. |
| Prompt | The exact words given to a model as input. |
| Model version | One named release of a model at one point in time. |
| Reasoning | Working through steps to reach an answer. |
| Factuality | Whether an answer matches real facts. |
| Bias | Treating one group differently from another without a good reason. |
| Reproduction | Repeating a test to see if the original result appears again. |
| Sycophancy | Agreeing with or praising the user. |
| Expired finding | A finding whose effect is at most one fifth of the original size in at least half of recent models. |
| Weakened finding | A finding whose effect became smaller than in the original paper. |
| Persistent finding | A finding whose effect remained near its original size. |
