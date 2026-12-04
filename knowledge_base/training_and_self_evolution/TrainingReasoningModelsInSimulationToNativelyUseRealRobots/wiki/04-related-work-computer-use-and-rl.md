[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Related Work: Computer Use and RL
**In one sentence:** RURL applies the computer-use RL recipe — RL with verifiable rewards that trains long chains of thought while preserving skills and generalization — to simulated robot tasks using the reasoning model itself as the policy.
## Key points
- RL has been applied to Android devices in DigiRL (Bai et al., 2024).
- RL has been applied to the web in WebRL (Qi et al., 2025).
- RL has been applied to desktop operating systems in UI-TARS-2 (Wang et al., 2025).
- RL with verifiable rewards is widely used to train long chains of thought (Shao et al., 2024; Guo et al., 2025; Yu et al., 2025).
- RL on a new task erodes a model's other skills less than supervised fine-tuning does (Shenfeld et al., 2026).
- RL generalizes better than supervised fine-tuning (Chu et al., 2025).
- RURL applies this recipe to simulated robot tasks and uses the reasoning model itself as the policy.
---
## RL for computer-use agents
**Covers:** tail of related work (Section 2) into start of Section 3, chunk 04-on-android-devices-in-digirl-bai

The chunk lists three prior computer-use RL results:

| Domain | Work cited in chunk |
|---|---|
| Android devices | DigiRL (Bai et al., 2024) |
| Web | WebRL (Qi et al., 2025) |
| Desktop operating systems | UI-TARS-2 (Wang et al., 2025) |

## Why RL with verifiable rewards
The chunk states that "verifiable rewards is also widely used to train long chains of thought (Shao et al., 2024; Guo et al., 2025; Yu et al., 2025)."

It gives two claimed advantages of RL over supervised fine-tuning, quoted verbatim:

> "RL on a new task erodes a model's other skills less than supervised fine-tuning does (Shenfeld et al., 2026), and it generalizes better (Chu et al., 2025)."

## RURL recipe transfer
Quoted verbatim from the chunk:

> "RURL applies this recipe to simulated robot tasks and uses the reasoning model itself as the policy."

Note on source quality: this chunk body is a garbled two-column PDF extraction that interleaves the related-work tail with fragmented starts of Section 3 ("3. Robot-Use Reinforcement Learning"), Section 3.1 ("Robot-use agent") and Section 3.2 ("PEAR: a Post-training Engine for Agentic Robotics"); only the related-work claims above are complete enough to report here, and no numbers beyond citation years appear in the readable portion.
