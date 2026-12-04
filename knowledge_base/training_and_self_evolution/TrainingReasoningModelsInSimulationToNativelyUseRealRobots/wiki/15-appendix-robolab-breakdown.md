[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Appendix D: RoboLab-120 Breakdown by Task Difficulty
**In one sentence:** Table 5 splits RoboLab-120 results into simple, moderate, and complex tasks plus a partial-credit Score, showing the final model leads on simple and moderate tasks but trails Cosmos3-Nano-Policy on complex tasks.
## Key points
- Table 5 reports success rate (%) on all 120 tasks and by difficulty: 64 simple, 39 moderate, and 17 complex tasks, ten episodes each.
- Score is RoboLab's graded measure of progress through a task's subtasks, where a success scores 100.
- The final model (trained with RL on LIBERO and RoboDojo, mean of two evaluation runs / 2,400 episodes) reaches 37.3% overall, 44.6% simple, 35.8% moderate, 13.2% complex, and Score 51.3.
- Cosmos3-Nano-Policy leads on complex tasks with 25.3% and on Score with 51.9, versus 13.2% and 51.3 for the final model.
- The final model has the highest success rate on simple (44.6%) and moderate (35.8%) tasks among the Table 5 policies.
- The LIBERO-only model reaches 22.1% overall (28.6% simple, 19.5% moderate, 3.5% complex, Score 35.0), improving over the base model mainly on simple and moderate tasks.
- The base model (Qwen3.8-27B) scores 5.4% overall (5.2% simple, 7.7% moderate, 1.2% complex, Score 12.1); other leaderboard policies are π0.5 at 28.0%, DreamZero at 25.7%, and GR00T N1.6 at 7.2% overall.
---
## Table 5: RoboLab-120 by task difficulty
**Covers:** Appendix D, Table 5 (RoboLab-120 results of Section 4.3 broken down by task difficulty, with RoboLab leaderboard data of 29 October 2026)

Table 5 "breaks down the RoboLab-120 (Yang et al., 2026b) results of Section 4.3 by task difficulty and adds RoboLab's Score, which gives partial credit for the subtasks that a policy completes."

"Among the policies in Table 5, the final model achieves the highest success rate on simple and moderate tasks. On complex tasks, Cosmos3-Nano-Policy (NVIDIA, 2026a) leads with 25.3%, whereas the final model reaches 13.2%."

"The LIBERO-only model improves over the base model mainly on simple and moderate tasks (from 5.2% to 28.6% and from 7.7% to 19.5%)."

Table caption in full: "RoboLab-120 by task difficulty. Success rate (%) on all 120 tasks and by difficulty (64 simple, 39 moderate and 17 complex tasks, ten episodes each), and Score, RoboLab's graded measure of progress through a task's subtasks, where a success scores 100. The final model is trained with RL on LIBERO and RoboDojo, and its values are the mean of two evaluation runs (2,400 episodes). Other policies: the RoboLab leaderboard (NVIDIA, 2026c, data of 29 October 2026). Bold: best in each column."

| Model | All | Simple | Moderate | Complex | Score |
|---|---|---|---|---|---|
| Our base model Qwen3.8-27B | 5.4 | 5.2 | 7.7 | 1.2 | 12.1 |
| Cosmos3-Nano-Policy (NVIDIA, 2026a) | 36.8 | 40.6 | 35.4 | 25.3 | 51.9 |
| π0.5 (Black et al., 2025a) | 28.0 | 29.7 | 31.5 | 13.5 | 43.4 |
| DreamZero (Ye et al., 2026) | 25.7 | 26.1 | 30.0 | 14.1 | 39.8 |
| GR00T N1.6 (NVIDIA GEAR Team, 2025) | 7.2 | 8.8 | 7.9 | 0.0 | 17.1 |
| Ours (LIBERO only) | 22.1 | 28.6 | 19.5 | 3.5 | 35.0 |
| Ours | 37.3 | 44.6 | 35.8 | 13.2 | 51.3 |
