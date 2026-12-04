> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Score vs Context Budget: OfficeQA Pro v2 and MLE-bench Lite
**In one sentence:** Models that use NOOA's context API well score much higher than harness-driven compaction at tight context budgets, but the gain shrinks as budgets grow and varies a lot by model.
## Key points
- GPT-6.1 Sol shows the clearest benefit: nearly 3x higher accuracy than harness-driven management at a 32K context budget on OfficeQA Pro v2.
- Gains are strongest at tight budgets where the agent must manage history repeatedly, and shrink as the budget grows.
- On OfficeQA Pro v2, GPT and Kimi beat the harness baseline at small budgets, while Opus trails it until budgets are large enough that strategies converge.
- On MLE-bench Lite the effect is much smaller and limited to the tightest budgets, probably because its tasks need far less context.
- GPT, Kimi, and DeepSeek call the context API in 42–53% of tasks, while Claude Opus 5.5 edits context in only 4% of tasks.
- When GPT compacts, the request shrinks by a median of 3.7x, versus 2.1x for Kimi, 1.8x for DeepSeek, and 1.5x for Opus.
- GPT retrieves archived content again after 19% of compaction calls, versus 7% for Kimi, 3% for DeepSeek, and 14% for Opus (noisy due to rare compaction).
---
## Figure 3 — Score vs. context budget on OfficeQA Pro v2
**Covers:** Figure 3 caption; Section 4 (p. 4)

Score is passed tasks over all 90 trials, including errors. Points are equal-weight replicate means; bars span replicate min–max. Context budgets shown: 8K, 16K, 32K, 64K, 128K, 256K, 512K, split by model (DeepSeek V4 Pro, Claude Opus 5.5 shown in this chunk fragment; full figure covers all models).

Verbatim caption:

> "Figure 3 | Score vs. context budget, OfficeQA Pro v2, harness-driven vs. model-driven, by model. Score is passed tasks over all 90 trials, including errors. Points are equal-weight replicate means; bars span replicate min–max."

## The Promise of Model-Driven Context Management
**Covers:** Section 4 (p. 4)

- Models that understand and use NOOA's context API effectively "can reach substantially higher accuracy at the same context budget compared to harness-driven compaction, without extra training."
- GPT-6.1 Sol: "improving accuracy by nearly 3× over harness-driven context management at a 32K context budget on OfficeQA Pro v2 (Figure 3)."
- Gains are not consistent: "DeepSeek V4 Pro shows less improvement, and Opus 5.5 rarely uses the context API."
- "The strongest gains are at tight budgets, where the agent has to manage its history repeatedly to make progress, and they shrink as the budget grows."
- "GPT and Kimi are ahead of the harness baseline at small budgets, while Opus trails it until the budget is large enough that the strategies converge."
- "On MLE-bench Lite the effect is much smaller and limited to the tightest budgets (Figure 4), probably because its tasks need far less context."
- "This corroborates recent work (Shao et al., 2026; Fan et al., 2026; Kontonis et al., 2026), which finds that context management helps most when the window is tight relative to the task length."

## Figure 4 — Score vs. context budget on MLE-bench Lite
**Covers:** Figure 4 caption (p. 5)

Mean over 22 tasks. Scores are leaderboard percentile (missing scores count as zero). Each point averages the verified runs at that budget. Panels: GPT-6.1 Sol, Kimi K3, DeepSeek V4 Pro, Claude Opus 5.5; harness-driven vs. model-driven.

Verbatim caption:

> "Figure 4 | Score vs. context budget, MLE-bench Lite, harness-driven vs. model-driven, by model. Mean over 22 tasks. Scores are leaderboard percentile (missing scores count as zero). Each point averages the verified runs at that budget."

## Figure 5 — How often models use the context API
**Covers:** Figure 5 caption + Section 5 text (pp. 5–6)

Share of tasks with at least one compaction call, model-driven runs, all budgets:

| Model | Tasks with a compaction (%) |
|---|---|
| DeepSeek V4 Pro | 53% |
| Kimi K3 | 45% |
| GPT-6.1 Sol | 42% |
| Claude Opus 5.5 | 4% |

Verbatim caption:

> "Figure 5 | Models differ in how often they use the context API. Share of tasks with at least one compaction call, model-driven runs, all budgets."

Supporting text: "All models receive the same context API and instructions, yet they use them very differently. GPT, Kimi, and DeepSeek call it in 42–53% of tasks. Opus rarely reaches for it: it edits its context in only 4% of tasks (Figure 5)."

## Some Models Get It More Than Others
**Covers:** Section 5 (pp. 5–6)

- Median request shrink per compaction (Figure 6, left): GPT 3.7x, Kimi 2.1x, DeepSeek 1.8x, Opus 1.5x.
- Share of compaction calls where archived content is retrieved again (Figure 6, right): GPT 19% (18.6% in figure), Kimi 7% (6.9%), DeepSeek 3% (3.5%), Opus 14% (14.1%) — "but it compacts so rarely that this estimate is noisy."
- Summary claim: "Taken together, GPT looks like the model most comfortable with the context API: it knows when to call it, compacts the most per call, and retrieves archived content when it needs it."
- At 64K budget, from first context-pressure warning to episode end (accepted answer or compaction call): "Opus mostly acknowledges the warning and wraps up: it returns an answer in most of its episodes instead of continuing."
- "GPT reads the API docs before compacting in 69% of episodes and DeepSeek inspects the event history first in 46%, while Kimi compacts straight away in 49% (Figure 7)."
- Training note: "Working in a harness that compacts history automatically does not necessarily teach a model when to compact, what to remove, or how to keep useful information."
- Context: "Harnesses such as Mainplane (mai) now offer context management similar to NOOA's, and Codex's experimental mode with history, notes, and a new-context tool (OpenAI Codex, 2026a) makes it plausible that related capabilities receive attention during GPT development."
- Conjecture: "We conjecture that training for model-driven context management may contribute to GPT's stronger results. The feature's existence does not tell us how the evaluated model was trained, however, or whether any such training transfers to NOOA's interface."
- "Our results motivate investigating how training can make context management more reliable and effective."

**Covers:** Figure 3 caption through Figure 6 fragment (Section 4 through Section 5, pp. 4–6); context budgets 8K–512K
