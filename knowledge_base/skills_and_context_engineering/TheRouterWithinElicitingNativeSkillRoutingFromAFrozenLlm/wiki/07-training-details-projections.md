> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Training Details: The Two Projections
**In one sentence:** Two randomly initialized 768 × 5120 bias-free projections (7.9M parameters total) are trained on the SkillRet training split at fixed temperature τ = 40 and then Wq alone is fine-tuned against compressed keys.
## Key points
- The two projections Wq and Ws are 768 × 5120 matrices without bias, 7.9M parameters in all, initialized at random.
- Both are trained on the SkillRet training split with the loss of Section 3.2 at a fixed temperature τ = 40, in fp32.
- Optimization uses AdamW at a constant learning rate of 10−3 and weight decay 0.01 for 24,000 steps.
- Gradients stop at the backbone's states, which are computed once and stored.
- Each step packs up to 256 tasks, stopping once their gold and negative skills fill a budget of 200K tokens, and resamples the negatives from the rest of the library.
- During training a skill contributes at most 8,192 tokens of keys; at evaluation the only truncation is the 30,720-token serving budget (Appendix G).
- After the banks are compressed, Wq alone is fine-tuned against the compressed keys for a further 3,000 steps, with Ws and the banks frozen, using the same loss and optimizer at a learning rate of 10−4, chosen on the validation split.
- On the written-task benchmarks the vote weights wi of Eq. (3) are uniform, and the decay of Section 4.3 applies only mid-rollout.
---
## The two projections
Wq and Ws are "768 × 5120 matrices without bias, 7.9M parameters in all, initialized at random."

## Optimization setup
Both are trained "on the SkillRet training split with the loss of Section 3.2 at a fixed temperature τ = 40, in fp32, with AdamW at a constant learning rate of 10−3 and weight decay 0.01 for 24,000 steps." "Gradients stop at the backbone's states, which are computed once and stored."

## Batching and token budgets
"Each step packs up to 256 tasks, stopping once their gold and negative skills fill a budget of 200K tokens, and resamples the negatives from the rest of the library." "During training a skill contributes at most 8,192 tokens of keys; at evaluation the only truncation is the 30,720-token serving budget (Appendix G)."

## Post-compression fine-tuning and inference settings
"After the banks are compressed, Wq alone is fine-tuned against the compressed keys for a further 3,000 steps, with Ws and the banks frozen." "It uses the same loss and optimizer at a learning rate of 10−4, chosen on the validation split." "On the written-task benchmarks the vote weights wi of Eq. (3) are uniform, and the decay of Section 4.3 applies only mid-rollout."

**Covers:** Appendix C, Training details
