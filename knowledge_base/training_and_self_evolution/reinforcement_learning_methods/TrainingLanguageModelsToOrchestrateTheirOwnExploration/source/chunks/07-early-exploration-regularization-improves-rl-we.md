# **Early exploration regularization improves RL.** We

**Early exploration regularization improves RL.** We ablate our RL exploration bonus by either removing
it entirely or retaining it throughout the entire RL training run rather than removing it halfway. We
report our results in Table 7. We find that removing the bonus consistently reduces performance while
also reducing the mean number of proposed directions per turn from 4.5 (in our default setup) to less
than 2. Retaining the bonus throughout all of training also underperforms our default schedule, and this
time we see an increase in the number of proposed directions per turn to about 6.2, with a corresponding
reduction in the mean number of exploration turns from 7.6 to 6.3. These results suggest that the
exploration bonus helps prevent an early collapse in exploration breadth, but that excessive regularization

17

Training Language Models to Orchestrate Their Own Exploration

can favor breadth at the expense of sustained exploration across turns. Applying the bonus only during
early training therefore provides a useful balance by encouraging diverse exploration initially before
allowing outcome rewards to determine which exploration strategies are most effective.

**Context reuse reduces training cost without sacrificing performance.** We now ablate the RL context
buffer, which serves to reduce the cost of generating multi-turn rollouts by reusing previously generated
partial explorations. We train with up to _𝑇_ = 8 turns and allow rollouts to start from buffered contexts
containing up to two completed turns. Without the buffer, every rollout must begin from scratch, so
we reduce the training horizon to _𝑇_ = 5 to approximately match rollout compute. We evaluate both
models under the same inference configuration, with up to _𝑇_ = 12 turns. As shown in Table 7, the two
configurations are broadly comparable, with a modest advantage for the buffered model on ArxivMath.
Notably, even the unbuffered model trained with only _𝑇_ = 5 turns achieves strong performance when
evaluated at _𝑇_ = 12, which demonstrates that the learned orchestration behaviors can generalize beyond
the training horizon. This suggests that relatively short-horizon RL training can suffice for effective
orchestration at substantially greater inference depths, although training at greater depths may eventually
be necessary to sustain further improvements as test-time compute is scaled beyond _𝑇_ = 12.

![](../images/source-p18-1.png)
