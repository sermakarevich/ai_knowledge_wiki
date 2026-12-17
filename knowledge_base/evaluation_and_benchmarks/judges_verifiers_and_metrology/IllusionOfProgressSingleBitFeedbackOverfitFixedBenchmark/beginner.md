> [[index|Wiki]] | [[summary|Summary]]

# Illusion of Progress: How a Single Bit of Feedback Can Overfit a Fixed Benchmark — Beginner

## What is this about?

- A model is a computer program that gives an answer for each input.
- A benchmark is a fixed set of examples with correct answers.
- Accuracy is the share of correct answers.
- A candidate is a new version of the model.
- A round is one trial of a candidate.
- The paper studies repeated rounds on the same benchmark. That repeated trying is called a search.
- The higher scoring model is kept for the next round.
- Overfitting here means a higher score on the used examples.
- Overfitting here does not mean a higher score on new examples.
- A test set is a separate set used only at the end.
- The test set was not used to choose models.
- The paper asks if the benchmark score can rise alone.
- It can, quickly and with very little information per round.

## Why does it matter?

- A rising benchmark score may not mean real progress.
- A team may keep a model for the wrong reason.
- The kept model may do poorly on new examples.
- A choice set is a set used to pick between models.
- Repeated choice turns the benchmark into such a set.
- This happens even if correct answers stay hidden.
- This happens even if exact scores stay hidden.
- One yes-or-no reply per round is enough.
- A bit here means one of two possible replies.
- That reply, whether the candidate scored higher, is one bit.
- Small benchmarks show the effect more strongly. The paper used sets of 12 to 128 examples.
- More rounds can make the misleading rise larger.

## How does it work (in plain steps)?

- Step 1: Start with a current model.
- The current model is the model kept so far.
- Step 2: Propose one candidate model.
- Step 3: Score both models on the same examples.
- Step 4: Keep the candidate only if its score is higher.
- Step 5: Repeat with the next candidate.
- The kept model then has the best score so far.
- Best so far means best on that same benchmark. It does not mean best on new examples.
- Step 6: End the search.
- Step 7: Score the kept model on the separate test set.
- The gap is the benchmark score minus the test score.
- A positive gap means the benchmark score is higher. A growing gap warns that the benchmark overstates performance.

- The first test used random labels. Random labels means correct answers were set by coin flips.
- There was no real pattern to learn.
- Guessing gives an expected score of 50%.
- The benchmark score rose from 48.93% to 57.13% in eight rounds.
- After 256 rounds, it reached 64.26%.
- The test score stayed near 50%, ending at 49.85%.
- A batch is a group of examples. Fresh means new and not used before in that search.
- With fresh batches, the benchmark score stayed near 50%.

- The second test used a banking message task. Its name in the paper is BANKING77.
- It used 12 examples per round.
- A percentage point is the difference between two percentages.
- Reuse raised the gap by 6.58 percentage points after 32 rounds.
- Candidates were chosen before scoring started. The gap still rose.
- One yes-or-no reply per round gave the same choices.
- Selection reached 81.35% on the benchmark. Selection with fresh batches reached 75.52%.
- Directly means using the benchmark examples for training. That training reached 100.00%.
- Simple selection got 30.3% of the direct training gain.
- The test score did not rise with that gain.

- The third test used an automated code writer. An agent here is a program that proposes model code.
- A validation set is a set used to choose between models. The agent saw scores on such a set.
- Public means a test score is shown during the search. One version also saw that public score.
- Its examples and correct answers stayed hidden.
- Private means a separate test set scored only at the end. The public-private gap widened on four of five tasks.
- The widening was 2.60 to 8.51 percentage points.

- One remedy is a stricter keeping rule. The paper calls this rule the Ladder rule.
- Net corrections means fixes minus new errors. It needs at least two net corrections.
- On 12 examples, it cut the gap by 4.37 percentage points.
- It mainly lowered the benchmark score. It did not raise the test score.
- It accepted far fewer candidates. It left the starting model in place in 106 of 128 runs.
- A pool is a limited collection of batches. Rotation means cycling through such a pool.
- Rotation lowered the first-batch gap, not the whole-pool gap. The search can still adapt to the whole pool.
- Draw fresh batches and draw the final test set last.

## Where can this be used?

- Labelled means each example has a correct answer. Use fresh batches when new labelled examples are available.
- Draw each validation batch from the same kind of source as the final test.
- Draw the final test set only after the last choice.
- Redraw it if its score leads to another model change.
- This applies to teams choosing models during development.
- This applies to public scoring systems.
- This applies to agents that try many models.
- This applies when a program can create new examples.
- Created examples are called synthetic examples. They can have wrong or unclear labels.
- Human raters agreed on 104 of 120 generated messages.
- Generated scores matched real scores only weakly.
- Check generated examples against real examples. Use real examples for the final test when possible.
- If only a fixed set exists, use a stricter rule. Expect fewer accepted changes.
- Report benchmark and test scores together. Report the gap and distinct examples used.

## Conclusions & takeaways

- Keeping the higher scoring model changes the benchmark role. The benchmark becomes a set used for choice.
- One yes-or-no reply per round is enough for this effect.
- The benchmark score can rise in eight rounds.
- The test score can stay at the guessing level.
- Pre-chosen candidates do not prevent the rise.
- Showing a public test score can widen the public-private gap.
- A stricter rule reduces the rise but rejects many changes.
- Cycling through a fixed pool does not fully solve the problem.
- Fresh batches are the main remedy in the paper.
- Draw the final test set after choosing the model.
- Compare benchmark and test scores before claiming progress.

## Jargon decoder

| Term | Plain meaning |
|---|---|
| Benchmark | A fixed set of examples with correct answers, used for scoring |
| Model | A computer program that gives an answer for each input |
| Candidate | A new version of the model proposed for one round |
| Accuracy | The share of examples answered correctly |
| Bit | One yes-or-no reply, here whether the candidate scored higher |
| Validation set | A set used to choose between the current model and a candidate |
| Test set | A separate set used at the end to check performance on new examples |
| Overfitting | A higher score on used examples without a higher score on new examples |
| Fresh batch | A new group of examples not used before in that search |
| Synthetic example | An example made by a computer program, not a collected real example |
| Ladder rule | A stricter keeping rule requiring at least two net corrections |
| Percentage point | The difference between two percentages |
