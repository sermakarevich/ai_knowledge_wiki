> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Appendix: Latent optimization baselines — steps to target accuracy
**In one sentence:** Figure 15 reports, for three unnamed tasks, the steps needed to reach target test accuracy (median of 10 seeds) for Adam baselines, NiNo, a random decoder, and Theta models with and without the shell constraint, with speedup over each task's reference Adam in parentheses.
## Key points
- Figure 15 is captioned: "Latent optimization on the three tasks: steps to the target test accuracy (median of 10 seeds) and, in parentheses, the speedup over the reference Adam of each task ("ref."). Hatched bars: with the shell constraint. Same numbers as Table 5."
- In the first task (x-axis 0, 4k, 8k steps), Adam at the published rate is the reference at 7,934 steps, while Adam tuned takes 5,804 steps (1.37× speedup).
- The fastest result in the first task is Theta-200M + shell at 2,822 steps (2.81×), shown bold in the source; Theta-200M without the shell takes 3,534 steps (2.25×).
- In the second task (x-axis 0, 1.5k, 3k steps), Adam tuned is the reference at 3,060 steps and the fastest result is the bare Theta-3B at 2,540 steps (1.20×), shown bold; Theta-3B + shell takes 2,690 steps (1.14×), more steps than the bare Theta-3B in this task.
- In the third task (x-axis 0, 1k, 2k steps), Adam tuned is the reference at 1,730 steps and the fastest result is Theta-3B + shell at 1,280 steps (1.35×), shown bold.
- NiNo reaches 3,542 steps (2.24×) in the first task but only 3,200 steps (0.96×) and 1,450 steps (1.19×) in the second and third tasks, relative to each task's reference Adam.
- The random decoder is slower than the reference in the second and third tasks, at 3,230 steps (0.95×) and 2,070 steps (0.84×), despite taking 5,656 steps (1.40×) in the first task.
- Comparing paired rows, the shell reduces steps for Theta-200M in all three tasks (3,534→2,822; 2,860→2,650; 1,780→1,420) and for Theta-1B in all three (5,037→4,614; 3,150→2,970; 1,430→1,320), and for Theta-3B in the first and third tasks (3,766→3,534; 1,400→1,280) but not the second (2,540→2,690).
---
## Figure 15: Latent optimization on the three tasks

> "Latent optimization on the three tasks: steps to the target test accuracy (median of 10 seeds) and, in parentheses, the speedup over the reference Adam of each task ("ref."). Hatched bars: with the shell constraint. Same numbers as Table 5."

The chunk text is a repeated, garbled extraction of the same table; the task names/headings are not legible in it, so the three columns below are labelled in extraction order and identified by their axis ranges ("steps to the target accuracy": 0–8k, 0–3k, and 0–2k). Bold values reproduce the bolding in the source.

| Method | Steps to target accuracy — task 1 (0–8k) | Steps to target accuracy — task 2 (0–3k) | Steps to target accuracy — task 3 (0–2k) |
|---|---|---|---|
| Adam, published rate | 7,934 (ref.) | – | – |
| Adam, tuned | 5,804 (1.37×) | 3,060 (ref.) | 1,730 (ref.) |
| NiNo | 3,542 (2.24×) | 3,200 (0.96×) | 1,450 (1.19×) |
| Random decoder | 5,656 (1.40×) | 3,230 (0.95×) | 2,070 (0.84×) |
| Theta-200M | 3,534 (2.25×) | 2,860 (1.07×) | 1,780 (0.97×) |
| Theta-1B | 5,037 (1.58×) | 3,150 (0.97×) | 1,430 (1.21×) |
| Theta-3B | 3,766 (2.11×) | 2,540 (1.20×) | 1,400 (1.24×) |
| Theta-200M + shell | **2,822 (2.81×)** | 2,650 (1.15×) | 1,420 (1.22×) |
| Theta-1B + shell | 4,614 (1.72×) | 2,970 (1.03×) | 1,320 (1.31×) |
| Theta-3B + shell | 3,534 (2.25×) | 2,690 (1.14×) | 1,280 (1.35×) |

**Covers:** Appendix details for latent-optimization baselines, including the Adam published-rate comparison table (Figure 15 / Table 5 numbers).
