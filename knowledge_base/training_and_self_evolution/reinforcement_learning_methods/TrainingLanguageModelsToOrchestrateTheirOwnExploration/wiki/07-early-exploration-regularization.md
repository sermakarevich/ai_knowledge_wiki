[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Early Exploration Regularization Improves RL
**In one sentence:** Applying the RL exploration bonus only during early training prevents collapse in exploration breadth without trading away sustained multi-turn exploration, and reusing buffered contexts cuts rollout cost without sacrificing performance.
## Key points
- The RL exploration bonus is ablated by either removing it entirely or retaining it throughout the entire RL run, versus the default schedule of removing it halfway; results are reported in Table 7.
- Removing the bonus consistently reduces performance and reduces the mean number of proposed directions per turn from 4.5 in the default setup to less than 2.
- Retaining the bonus throughout all of training also underperforms the default schedule, increasing proposed directions per turn to about 6.2 while reducing the mean number of exploration turns from 7.6 to 6.3.
- The pattern suggests the bonus prevents an early collapse in exploration breadth, but excessive regularization favors breadth at the expense of sustained exploration across turns.
- The RL context buffer reduces the cost of multi-turn rollouts by reusing previously generated partial explorations; buffered training uses up to _T_ = 8 turns with rollouts starting from buffered contexts containing up to two completed turns.
- Without the buffer every rollout must begin from scratch, so the training horizon is reduced to _T_ = 5 to approximately match rollout compute, yet both models are evaluated under the same inference configuration with up to _T_ = 12 turns.
- The buffered and unbuffered configurations are broadly comparable with a modest advantage for the buffered model on ArxivMath, and even the unbuffered _T_ = 5 model performs strongly at _T_ = 12, showing orchestration behaviors generalize beyond the training horizon.
---
## Early exploration regularization improves RL
**Covers:** Ablation: early exploration-bonus schedule and its effect on RL training

> "We ablate our RL exploration bonus by either removing it entirely or retaining it throughout the entire RL training run rather than removing it halfway."

- "We report our results in Table 7."
- "We find that removing the bonus consistently reduces performance while also reducing the mean number of proposed directions per turn from 4.5 (in our default setup) to less than 2."
- "Retaining the bonus throughout all of training also underperforms our default schedule, and this time we see an increase in the number of proposed directions per turn to about 6.2, with a corresponding reduction in the mean number of exploration turns from 7.6 to 6.3."

Verbatim interpretation:

> "These results suggest that the exploration bonus helps prevent an early collapse in exploration breadth, but that excessive regularization can favor breadth at the expense of sustained exploration across turns."

> "Applying the bonus only during early training therefore provides a useful balance by encouraging diverse exploration initially before allowing outcome rewards to determine which exploration strategies are most effective."

![Results reported in Table 7 for the RL ablations](images/source-p18-1.png)

## Context reuse reduces training cost without sacrificing performance
**Covers:** Ablation: early exploration-bonus schedule and its effect on RL training

> "We now ablate the RL context buffer, which serves to reduce the cost of generating multi-turn rollouts by reusing previously generated partial explorations."

Setup stated in the chunk:

- "We train with up to _T_ = 8 turns and allow rollouts to start from buffered contexts containing up to two completed turns."
- "Without the buffer, every rollout must begin from scratch, so we reduce the training horizon to _T_ = 5 to approximately match rollout compute."
- "We evaluate both models under the same inference configuration, with up to _T_ = 12 turns."

Findings:

- "As shown in Table 7, the two configurations are broadly comparable, with a modest advantage for the buffered model on ArxivMath."
- "Notably, even the unbuffered model trained with only _T_ = 5 turns achieves strong performance when evaluated at _T_ = 12, which demonstrates that the learned orchestration behaviors can generalize beyond the training horizon."

Verbatim conclusion:

> "This suggests that relatively short-horizon RL training can suffice for effective orchestration at substantially greater inference depths, although training at greater depths may eventually be necessary to sustain further improvements as test-time compute is scaled beyond _T_ = 12."

**Covers:** Ablation: early exploration-bonus schedule and its effect on RL training (exploration-bonus schedule and context-buffer ablations; Table 7)
