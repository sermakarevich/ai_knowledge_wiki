# **7 Discussion**

### **7 Discussion**


The random-label task isolates the effect of selection, because it has no signal at the population level:
any rise in benchmark accuracy comes from fitting the benchmark examples. The BANKING77
search with a fixed candidate list is the simplest case of reuse on real data. The benchmark influences
which model wins even when all candidates are chosen in advance. When Qwen writes the classifier
code, the public scores can also affect what it proposes next. In a separate pilot with a fixed menu,
Qwen kept returning to a few configurations (Appendix B.9). The scores can only steer the search
among the options that the proposer actually tries.

On a finite labeled set, the Ladder rule limits score inflation but can keep a search at its starting
point. Rotation spreads the feedback over more examples, but over time the search can still adapt
to the pool. A generator can supply new examples each round. In the BANKING77 audit, even the
most varied panel supplied some messages that neither annotator assigned to the prompted intent.

The text experiments use small validation batches and an independent test sample from each
task’s official split. Some of these samples are shared between experiments. The paired intervals
show how the differences vary across runs given the test examples. The code-writing agent can use
only a limited set of classifier operations. The observed effects also depend on the test set size, not
only on the search and its feedback.





### **8 Conclusion**


Eight rounds were enough to raise the benchmark score from 48.93% to 57.13% on the random-label
task, with one bit of feedback per round. In the structured task, selecting on the frozen benchmark
raised its own score by 5.27 points relative to selecting on a separate validation set, with little
change on the independent test. Even when the Qwen agent already had validation scores, showing
public test scores widened the public–private gap on four of five tasks.

On a fixed validation set, Ladder limited score inflation at the cost of fewer accepted model
changes. Rotation lowered the gap on the first batch but not on the whole pool.

Fresh synthetic batches reduced the score advantage on the first batch. With random proposals,
drawing fresh synthetic batches instead of reusing the first batch improved real test accuracy on
three of seven tasks. For the code-writing agent, all five intervals for changes in real test accuracy
included zero.

When we can draw and label independent examples from the target distribution, we can use
successive batches for validation and draw a test set after choosing the model. If this new score
leads to another change of the model, the final test needs another fresh draw. When the generator
approximates real data, the final test should use independent real examples.


**Code** **and** **data** **availability.** We will make the experiment code, run configurations, and result
files publicly available upon approval.


18
