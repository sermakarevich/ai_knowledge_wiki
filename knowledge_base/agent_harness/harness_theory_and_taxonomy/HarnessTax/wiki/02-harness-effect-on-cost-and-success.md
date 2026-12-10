[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Model Choice Drives Capability Far More
**In one sentence:** Model choice drives success-rate variation far more than harness choice (15.9-point spread across models versus 1.8-point standard deviation across harnesses), while both strongly affect cost (3.0× versus 1.5×), and a simple harness is often on the cost–success Pareto frontier.
## Key points
- For a fixed model across SWE-bench Lite, TB2, and TB4, success rates vary across harnesses with a standard deviation of only 1.8 percentage points, about a ninth of the 15.9-point spread across models in a fixed harness (Figure 4).
- Cost varies by a factor of 1.5 across harnesses compared with 3.0 across models; the cheaper harness also depends on the model, with Pi costing more than Claude Code by a statistically detectable amount in four comparisons: Kimi K3 on TB4 and TB-Science, Opus 4.8 on TB-Science, and Sonnet 4.6 on TB4 (Figure 9).
- On long tasks (TB4 and TB-Science), only 2 of 42 same-model comparisons show a statistically detectable success-rate gap, and neither survives Holm correction (Table 12); averaged across models, Pi stays within 3.4% on TB4 and 1.2% on TB-Science of the other harnesses, with no statistically detectable gap (Table 14).
- Pi is the simplest of the three harnesses yet reaches the Pareto frontier on all four benchmarks, both with the cheapest model (GPT-5.6 Luna) and with frontier models such as Opus 5.5 and GPT-5.6 Sol (Figure 2), staying on each benchmark's frontier in over 99% of 10,000 bootstrap draws with Luna and at least 72% with another model (Table 18).
- Models perform competitively outside their provider's harness: the provider's harness never has a statistically detectable lead over the best alternative across all 21 comparisons on SWE-bench Lite, TB2, and TB4, the two rates are *similar* in 10 of them, and no alternative beats the provider's harness detectably either.
- The provider's harness costs more than Pi in 17 of 21 comparisons, with a statistically detectable gap in 15 of them (10 after Holm correction; Table 13), and costs less than Pi detectably only once (Sonnet 4.6 on TB4, 0.58×), which does not survive Holm correction.
---
## Success varies with model, cost varies with both
**Covers:** §4 tail / Figure 4 and Figure 9

> "Model choice drives capability far more than harness choice, whereas both strongly affect cost (Figure 4)."

- Fixed model across SWE-bench Lite, TB2, TB4: success-rate standard deviation across harnesses is 1.8 percentage points, about a ninth of the 15.9-point spread across models in a fixed harness.
- Cost varies by 1.5× across harnesses versus 3.0× across models.
- Counter-example to "Pi is always cheaper": Pi costs more than Claude Code by a statistically detectable amount in four comparisons — Kimi K3 on TB4 and TB-Science, Opus 4.8 on TB-Science, and Sonnet 4.6 on TB4 (Figure 9).

## Long tasks rarely separate harnesses on success rate
**Covers:** TB4 and TB-Science same-model comparisons / Table 12 and Table 14

- Expectation tested in chunk: the harness might matter more on long tasks that can run for hours, "yet success rates rarely differ on TB4 and TB-Science either."
- Only 2 of 42 same-model comparisons show a statistically detectable gap, and neither survives Holm correction (Table 12).
- One gap is on TB4, where Pi trails Codex by 17.5% with Opus 4.8.
- The other is Claude Code's lead over Codex with Sol on TB-Science, which "is no longer statistically detectable when passing runs in which subagents fetched benchmark material count as failed (Section 7; Appendix B.1.2)."
- Pi's own gaps on TB-Science point in both directions, and none is statistically detectable.
- Averaged across models, Pi stays within 3.4% on TB4 and 1.2% on TB-Science of the other harnesses, with no statistically detectable gap (Table 14).

## Safety refusals cap measured success on TB4 and TB-Science
**Covers:** TB4 / TB-Science refusal note

- "Safety refusals also cap measured success rates on TB4 and TB-Science, where security, biology, and chemistry tasks often trigger refusals rather than testing coding capability alone, consistent with Terminal-Bench's official note (Terminal-Bench team, 2026b)."
- "We retain official verifier grades for all runs and examine how each harness handles refusals in Section 7 (Table 3)."

## A simple harness is often on the Pareto frontier
**Covers:** OBSERVATION 2 / Figure 2 and Table 18

> "OBSERVATION 2 A simple harness is often on the cost–success Pareto frontier."

- "Pi is the simplest of the three harnesses (Section 2), yet it reaches the Pareto frontier on all four benchmarks, both with the cheapest model (GPT-5.6 Luna) and with frontier models such as Opus 5.5 and GPT-5.6 Sol (Figure 2)."
- "This result holds under task resampling, where Pi stays on each benchmark's frontier in over 99% of 10,000 bootstrap draws with Luna and at least 72% with another model (Table 18)."

## Do models need their provider's harness? (RQ2)
**Covers:** §5 RQ2 / OBSERVATION 3, Table 2, Table 13, Appendices B.1.4 and B.1.2

- Motivation in chunk: "Model providers such as OpenAI post-train their models on their own harnesses (OpenAI, 2025), so one might expect a model to perform best in its provider's harness."
- Method in chunk: "we compare each Claude and GPT-5.6 model in its provider's harness with the best alternative (the other harness with the higher success rate)."

> "OBSERVATION 3 Models can perform competitively outside their provider's harness, often at a lower cost."

- "The provider's harness, however, never has a statistically detectable lead over the best alternative across all 21 comparisons on SWE-bench Lite, TB2, and TB4, and the two success rates are *similar* in 10 of them."
- "Across these 21 comparisons, no alternative beats the provider's harness by a statistically detectable gap either."
- Example: "With Opus 5.5 on TB2, for example, Codex reaches 85.6% compared with Claude Code's 78.9% (Table 2), but their outcomes differ on only 4 of the 30 tasks."
- "On TB-Science, the provider's harness likewise never has a statistically detectable lead. It trails only with Sol (behind Claude Code), and that gap neither survives Holm correction nor remains statistically detectable when passing runs that fetched benchmark material count as failed (Appendices B.1.4 and B.1.2)."
- Cost: "The provider's harness also costs more than Pi in 17 of 21 comparisons, with a statistically detectable gap in 15 of them (10 after Holm correction; Table 13). It costs less than Pi by a statistically detectable gap only once (Sonnet 4.6 on TB4, 0.58 ×), which does not survive Holm correction."

![Main-agent turns, model calls by role, and mean cost per run for Fable 5 and GPT-5.6 Sol on TB4 and GPT-5.6 Luna on SWE-bench Lite](images/source-p7-1.png)

*Figure 5 in chunk (verbatim caption): "Main-agent turns (a), model calls by role (b), and mean cost per run (c) for Fable 5 and GPT-5.6 Sol on TB4 and GPT-5.6 Luna on SWE-bench Lite. In each case, Claude Code takes 1.3–2.1 × Pi's turns but costs 2.1–6.1 × as much (brackets, including Luna's 5.1 × harness tax from Figure 2a). Each benchmark uses its own axis scale. Figures 12 and 13 show all eight models." Included here only as the chunk's referenced cost illustration; the per-call decomposition itself is covered on the token-cost page.*
