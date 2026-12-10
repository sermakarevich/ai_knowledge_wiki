[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Compression Factor and Compaction Behavior
**In one sentence:** Compression factor measures how much each compaction call shrinks the context, and models differ widely in when and how aggressively they compact — often compacting earlier than needed ("context anxiety") yet sometimes reaching equal or better accuracy with fewer cumulative input tokens.
## Key points
- Compression factor is defined as input tokens of the request in which the model decided to compact divided by input tokens of the next request, which also carries the executed cell's output; 2× means the context was halved and below 1× means it grew.
- Figure 6 Left pools all confirmed compaction calls across context budgets, with boxes spanning the middle half of calls, median inside, whiskers spanning 5th to 95th percentile, and a logarithmic axis.
- Figure 6 Right is the share of compaction calls whose archived events were later retrieved again (via `self.events[...]` or `.get`), described as a lower bound.
- Under context pressure at 64K budget (Figure 7), first-warning episodes resolve as Return an answer, Compact straight away, Read docs then compact, Inspect history then compact, or Other, with widely different shares (e.g. 88% one category for Claude Opus 5.5, 69% for GPT-6.1 Sol, 27%/19%/49% splits for Kimi K3).
- Compaction timing is measured as the fraction of the context budget in use at the first compaction call in a task; with the instruction to consider compacting only at 85% usage, most models wait until close to that point.
- Removing the 85% timing instruction makes Kimi K3 compact much earlier (median first compaction drops from about 84% to 29% at 128K) and DeepSeek V4 Pro earlier (83% to 40% at 256K), while Opus almost never compacts with the instruction but compacts regularly and early without it (median 16% at 128K).
- At 32K budget Kimi K3 processes 41% fewer cumulative input tokens under model-driven management (36M vs. 62M) and scores slightly higher (43% vs. 41%), but at 128K+ budgets the variants without the timing instruction score about 8 points below the harness baseline for Kimi and DeepSeek.
- At 64K budget Kimi uses about 11% fewer cumulative input tokens than its harness baseline while scoring higher (57% vs. 52%), though GPT shows no comparable saving; shorter context is not automatically cheaper because edits invalidate KV-cache after the edit point.
---
## Figure 6 Left: compression factor definition
**Covers:** Figure 6 caption, Left panel

> "Figure 6 | Left: compression factor per compaction call, the input tokens of the request in which the model decided to compact divided by the input tokens of the next request, which also carries the executed cell's output. A factor of 2× means the context was halved; below 1× means it grew. Boxes span the middle half of calls with the median inside, whiskers span the 5th to 95th percentile, and the axis is logarithmic. All confirmed compaction calls are pooled across context budgets."

| Detail | Value from chunk |
|---|---|
| Numerator | input tokens of the request in which the model decided to compact |
| Denominator | input tokens of the next request, which also carries the executed cell's output |
| 2× means | context was halved |
| Below 1× means | context grew |
| Boxes | middle half of calls, median inside |
| Whiskers | 5th to 95th percentile |
| Axis | logarithmic |
| Pooling | all confirmed compaction calls across context budgets |

## Figure 6 Right: re-retrieval of archived events
**Covers:** Figure 6 caption, Right panel

> "Right: share of compaction calls whose archived events were later retrieved again ( self.events[...] or .get ). This is a lower bound."

## Figure 7: what models do under context pressure
**Covers:** Figure 7 caption + bar labels (64K context budget)

> "Figure 7 | What models do under context pressure. Share of first-warning episodes by how they resolved, 64K context budget. When the context approaches its limit, we send the model a warning and observe how it responds."

Resolution categories shown: Return an answer, Compact straight away, Read docs, then compact, Inspect history, then compact, Other. Models shown: GPT-6.1 Sol, Kimi K3, DeepSeek V4 Pro, Claude Opus 5.5.

Numeric labels visible in chunk (assignment to exact bars is garbled in extraction, reproduced verbatim as printed):

| Label as extracted | Context |
|---|---|
| 69% | near GPT-6.1 Sol |
| 19% | near GPT-6.1 Sol / Kimi K3 boundary |
| 27%, 10% | near Kimi K3 |
| 13%, 49% | near DeepSeek V4 Pro |
| 46%, 10% | near DeepSeek V4 Pro |
| 19%, 17%, 12%, 88% | near Claude Opus 5.5 |

Note: the PDF-text extraction scrambles bar-to-label mapping, so only the category names, models, 64K budget, and warning method are reliable; the percentages above are quoted as printed without assigning a bar.

## Figure 8: context in use at first compaction
**Covers:** Figure 8 caption + Section 6 Context Anxiety

> "Figure 8 | Context in use at the first compaction: median % of the context budget, with and without the timing instruction. Each point is the median over tasks of the first compaction decision in that task. It measures when a model starts compacting. A budget with no point means the model never compacted at that budget."

> "Even models that use the API can compact more aggressively than they need to, keeping their context small while space remains. We call this context anxiety, following prior work (Igbinedion et al., 2026) on models that misjudge their remaining token budget."

> "We measure compaction timing as the fraction of the context budget in use when the model makes its first compaction call in a task. With the instruction to consider compacting only at 85% usage, most models wait until they are close to that point. Removing the instruction changes the behavior substantially for some of them (Figure 8)."

| Model | With 85% instruction (median first compaction) | Without timing instruction (median first compaction) |
|---|---|---|
| Kimi K3 | about 84% of budget | 29% at 128K |
| DeepSeek V4 Pro | 83% | 40% at 256K |
| GPT-6.1 Sol | close to 85% / less sensitive, which may reflect how it was trained | less sensitive, no large shift stated |
| Claude Opus 5.5 | almost never compacts with the instruction | compacts regularly and early, median 16% of budget at 128K |

Context budgets on the x-axis: 8K, 16K, 32K, 64K, 128K, 256K, 512K. Two conditions: model-driven (85% instruction) vs no timing instruction.

## Figure 9: Kimi K3 score vs cumulative input tokens
**Covers:** Figure 9 caption + Section 6 paragraph

> "Figure 9 | Kimi K3: score vs. cumulative input tokens on OfficeQA Pro v2, each point labelled with its context budget. Cumulative input counts all input tokens, cached or not, at every turn."

> "Kimi K3 shows the effect in token usage too (Figure 9). At a 32K budget, both strategies have the same maximum context size, yet the model-driven agent processes 41% fewer cumulative input tokens (36M vs. 62M) and scores slightly higher (43% vs. 41%). The same budget does not mean the same use of it."

| Budget | Finding (Kimi K3, OfficeQA Pro v2) |
|---|---|
| 32K | same maximum context size for both strategies; model-driven uses 41% fewer input tokens (36M vs. 62M), scores 43% vs. 41% |
| 128K and above | variants without the timing instruction score about 8 points below the harness baseline for Kimi and DeepSeek; GPT and Opus show no comparable change in accuracy |

Possible cause quoted: "Why do some models compact early? Many models are trained to keep their context short. Kimi K3, for example, is trained with RL penalties for overly long rollouts (Kimi Team, 2026), which may teach it to economize on tokens even when space remains."

## From fewer tokens to cheaper inference (partial, in-chunk)
**Covers:** Section 7 opening paragraphs (truncated in chunk)

- "Context management pays off most when a model reaches equal or better accuracy with fewer input tokens. Model-driven context management can do exactly that: at a 64K budget, Kimi uses about 11% fewer cumulative input tokens than its harness baseline while scoring higher (57% vs. 52%). The effect varies by model: GPT shows no comparable saving, and the other models fall in between (Figures 10 and 11)."
- "However, input-token counts tell only part of the story. Inference engines avoid reprocessing the prompt on every turn by reusing cached computation (the KV cache) for the prefix of the prompt that hasn't changed (Zheng et al., 2024; vLLM Team). Editing the context, for example replacing part of the history with a summary, keeps that cache valid up to the edit but invalidates everything after it, even text that didn't change (Figure 12), so a shorter context isn't automatically cheaper."
- Cited inference-saving proposals in chunk: SideQuest (Kariyappa and Suh, 2026) from NVIDIA, Context Language Models (Shao et al., 2026), and Cache Engineering for Agents (Fu et al., 2026), plus a suffix KV reuse prototype in SGLang (Zheng et al., 2024) with Qwen3.6-27B (Qwen Team, 2026) — details beyond this point are outside this chunk.
