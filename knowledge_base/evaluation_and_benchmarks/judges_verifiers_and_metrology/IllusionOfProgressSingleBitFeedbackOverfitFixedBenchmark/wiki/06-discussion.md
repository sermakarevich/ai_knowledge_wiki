> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# 7 Discussion
**In one sentence:** Reusing a fixed benchmark steers selection — and, for a code-writing agent, even what it proposes next — toward benchmark-specific wins rather than real generalization, so validation should use successive fresh batches and the final test should be drawn after the model is chosen.
## Key points
- The random-label task has no signal at the population level, so any rise in benchmark accuracy comes from fitting the benchmark examples; eight rounds with one bit of feedback per round raised the benchmark score from 48.93% to 57.13%.
- In the structured task, selecting on the frozen benchmark raised its own score by 5.27 points relative to selecting on a separate validation set, with little change on the independent test.
- The BANKING77 search with a fixed candidate list is the simplest case of reuse on real data: the benchmark influences which model wins even when all candidates are chosen in advance.
- When Qwen writes the classifier code, public scores can also affect what it proposes next, and showing public test scores widened the public–private gap on four of five tasks even when the agent already had validation scores.
- On a finite labeled set, the Ladder rule limits score inflation but can keep a search at its starting point, accepting fewer model changes.
- Rotation spreads the feedback over more examples and lowered the gap on the first batch but not on the whole pool, and over time the search can still adapt to the pool.
- Fresh synthetic batches reduced the score advantage on the first batch; with random proposals, drawing fresh synthetic batches instead of reusing the first batch improved real test accuracy on three of seven tasks, while for the code-writing agent all five intervals for changes in real test accuracy included zero.
- When independent examples from the target distribution can be drawn and labeled, successive batches should be used for validation and a test set drawn after choosing the model — redrawn if that score leads to another model change — and the final test should use independent real examples when the generator only approximates real data.
---
## 7 Discussion

### Selection with no population-level signal

The random-label task isolates the effect of selection, because it has no signal at the population level. As the discussion puts it:

> "any rise in benchmark accuracy comes from fitting the benchmark examples."

The BANKING77 search with a fixed candidate list is described as the simplest case of reuse on real data. The benchmark influences which model wins even when all candidates are chosen in advance.

### Public scores steering a code-writing agent

When Qwen writes the classifier code, the public scores can also affect what it proposes next. In a separate pilot with a fixed menu, Qwen kept returning to a few configurations (Appendix B.9). The limit is stated directly:

> "The scores can only steer the search among the options that the proposer actually tries."

### Limiting reuse on a finite labeled set: Ladder and rotation

On a finite labeled set, the Ladder rule limits score inflation but can keep a search at its starting point. Rotation spreads the feedback over more examples, but over time the search can still adapt to the pool.

A generator can supply new examples each round. In the BANKING77 audit, even the most varied panel supplied some messages that neither annotator assigned to the prompted intent.

### Scope of the text experiments

The text experiments use small validation batches and an independent test sample from each task's official split. Some of these samples are shared between experiments. The paired intervals show how the differences vary across runs given the test examples. The code-writing agent can use only a limited set of classifier operations. The observed effects also depend on the test set size, not only on the search and its feedback.

## 8 Conclusion

### Headline results

| Setting | Result |
|---|---|
| Random-label task, one bit of feedback per round | Eight rounds were enough to raise the benchmark score from 48.93% to 57.13% |
| Structured task, selecting on the frozen benchmark vs. a separate validation set | Selecting on the frozen benchmark raised its own score by 5.27 points, with little change on the independent test |
| Qwen code-writing agent, already has validation scores, shown public test scores | Showing public test scores widened the public–private gap on four of five tasks |

### What the mitigations did

| Mitigation on a fixed set | Effect reported in the conclusion |
|---|---|
| Ladder on a fixed validation set | Limited score inflation at the cost of fewer accepted model changes |
| Rotation | Lowered the gap on the first batch but not on the whole pool |
| Fresh synthetic batches | Reduced the score advantage on the first batch |
| Fresh synthetic batches with random proposals | Improved real test accuracy on three of seven tasks, compared with reusing the first batch |
| Fresh synthetic batches for the code-writing agent | All five intervals for changes in real test accuracy included zero |

### Recommendation

When independent examples can be drawn and labeled from the target distribution, the recommendation is:

> "we can use successive batches for validation and draw a test set after choosing the model."

If this new score leads to another change of the model, the final test needs another fresh draw. When the generator approximates real data, the final test should use independent real examples.

**Code and data availability:** the experiment code, run configurations, and result files will be made publicly available upon approval.

**Covers:** Section 7 Discussion and Section 8 Conclusion
