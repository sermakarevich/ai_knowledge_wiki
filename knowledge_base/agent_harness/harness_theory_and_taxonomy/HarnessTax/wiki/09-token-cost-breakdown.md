[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Per-Call Cost Breakdown: Prefix vs Accumulated Context vs Output
**In one sentence:** The chunk argues that extra cost over Pi is prefix-dominated on short tasks but shifts to accumulated context (re-sent tool outputs and earlier responses) and generated output on long tasks, with the timing of the prefix-to-context crossover explaining the shift.
## Key points
- On SWE-bench Lite, the prefix (tool definitions and instructions) accounts for 88–94% of Claude Code's extra cost over Pi with Fable 5 and Opus 4.8 (Table 27 decomposition).
- On TB4, accumulated context and output exceed the prefix in every pair with shares in Table 27 except Claude Code with Opus 4.8, where the prefix accounts for 49%.
- With GPT-5.6 models on short tasks, the prefix accounts for only 25–41% of Claude Code's extra cost; re-sent tool outputs from many extra (mostly subagent) calls account for 31% (Sol) and 53% (Luna) of the extra cost.
- On TB4, the prefix accounts for 15–49% of Claude Code's extra cost where Claude Code costs more and 7–20% of Codex's; output alone contributes 25–83% of Claude Code's extra cost (highest with Opus 4.8).
- Claude Code's large prefix delays the prefix-to-context crossover: with Claude models on SWE-bench Lite, 14% of its runs pass it, compared with 79% in Codex and 97% in Pi; on TB4, 79% of Claude Code's runs pass it.
- Once runs pass the crossover, the prefix share falls: with Fable 5, 94% on SWE-bench Lite (88 of 90 runs end before crossover), 80% vs 34% on TB2 (57 pairs before vs 33 pairs past), and 22% on TB4 (47 of 63 runs pass).
- An average tool-output token is sent 20–112 times on TB4 and 7–40 times on SWE-bench Lite and TB2; shell commands and file reads generate at least 90.7% of tool-output cost while file edits account for at most 5.1%.
---
## Figure 15 context
**Covers:** Figure 15 caption and axes (lines 71–91) plus garbled percentage grid (lines 1–70)

The opening grid in this chunk is garbled percentages without labels and cannot be read as claims.

Verbatim caption context:

> "_Figure 15._ Calls, cost per call, and cost breakdown across all 24 model–harness pairs on SWE-bench Lite (90 runs each). Numbers at the"
> "right give the mean cost per run in (b) and the mean input tokens per main-agent call in (c). (d) How many times each tool-output token is"
> "sent to the model over a run, including the first time (Appendix B.2.7)."

Axes / notes present in the chunk:

- "0 50 100 Calls per run"
- "0 5 10 Cost per call (¢)"
- "0% 50% 100% Share of cost per run"
- "0% 50% 100% Share of input per call"
- "0 20 40 Per tool-output token"
- "In (d), the count includes the first time each tool output is sent."

## B.2.5 Extra-Cost Decomposition Over Pi
**Covers:** B.2.5 (Table 27 decomposes extra cost; Table 28 output per turn)

> "Table 27 decomposes each harness's extra cost over Pi into the prefix, accumulated context (tool outputs and earlier model responses), and output, while Table 28 reports output tokens per main-agent turn."

> "The source of extra cost shifts between short and long tasks. On SWE-bench Lite, the prefix (tool definitions and instructions) accounts for 88–94% of Claude Code's extra cost with Fable 5 and Opus 4.8."

> "On TB4, accumulated context and output exceed the prefix in every pair with shares in Table 27 except Claude Code with Opus 4.8, where the prefix accounts for 49%."

Short tasks:

> "**Short tasks.** With the GPT-5.6 models, the prefix accounts for only 25–41% of Claude Code's extra cost. Their many extra calls, mostly subagent calls, re-send tool outputs that account for 31% (Sol) and 53% (Luna) of the extra cost."

Long tasks:

> "**Long tasks.** On TB4, the prefix (tool definitions and instructions) accounts for 15–49% of Claude Code's extra cost with every model where Claude Code costs more, and for 7–20% of Codex's."

> "Accumulated context and generated output account for the rest, and output alone contributes 25–83% of Claude Code's extra cost (highest with Opus 4.8)."

Output per turn (Table 28, mean output tokens per main-agent turn):

| Model | Claude Code (SWE-bench Lite) | Codex (SWE-bench Lite) | Pi (SWE-bench Lite) | Claude Code (TB4) | Codex (TB4) | Pi (TB4) |
|---|---|---|---|---|---|---|
| Fable 5 | 507 | 460 | 383 | 2,703 | 2,057 | 1,984 |
| Opus 5.5 | 412 | 372 | 377 | 2,463 | 1,771 | 2,413 |
| Opus 4.8 | 443 | 402 | 377 | 2,374 | 2,324 | 2,402 |
| Sonnet 4.6 | 530 | 446 | 532 | 3,307 | 3,018 | 2,707 |
| Haiku 4.5 | 346 | 269 | 391 | 627 | 670 | 687 |
| GPT-5.6 Sol | 194 | 320 | 306 | 550 | 647 | 707 |
| GPT-5.6 Luna | 205 | 350 | 281 | 549 | 590 | 720 |
| Kimi K3 | 574 | 440 | 484 | 1,659 | 1,449 | 1,529 |

> "With Fable 5, Sonnet 4.6, and Kimi K3, Claude Code also writes more per turn than Pi (1.36 _×_, 1.22 _×_, and 1.09 _×_ Pi's output per turn). With the other five models it writes 0.76–1.02 _×_ as much per turn, and with the GPT-5.6 models its extra cost stems from making far more calls."

Reasoning:

> "**Reasoning.** Recorded usage separates reasoning tokens only for GPT-5.6 Sol, Luna, and Kimi K3 in Codex and Pi (55–74% of output), and never for Claude models."

> "We estimate from re-sent reasoning in subsequent calls that reasoning accounts for 61% of Claude Code's output with Fable 5 on TB4, compared with 65% in Pi."

Selected Table 27 shares (share of extra cost %, columns: tool definitions / other prefix / tool outputs / earlier responses / output; extra cost $ per run):

- SWE-bench Lite, Fable 5, Claude Code, $0.66: 66 / 28 / −4 / 0 / 10
- SWE-bench Lite, Fable 5, Codex, $0.22: 39 / 53 / −6 / 2 / 12
- SWE-bench Lite, GPT-5.6 Sol, Claude Code, $1.10: 31 / 10 / 31 / 7 / 20
- SWE-bench Lite, GPT-5.6 Luna, Claude Code, $0.12: 18 / 7 / 53 / 8 / 14
- TB4, Fable 5, Claude Code, $14.02: 6 / 17 / 6 / 45 / 25
- TB4, Fable 5, Codex, $11.07: 4 / 9 / 11 / 31 / 44
- TB4, Opus 4.8, Claude Code, $3.95: 16 / 33 / 7 / −46 / 83
- TB4, GPT-5.6 Sol, Claude Code, $23.25: 5 / 10 / 37 / 15 / 29
- TB4, GPT-5.6 Luna, Claude Code, $0.63: 8 / 11 / 42 / 9 / 30

Note from chunk: "Extra cost equals mean cost per run minus Pi's (when negative, shares decompose Pi's extra cost). Shares are omitted where the two costs differ by less than 15%, with task and compaction input accounting for the small remainder."

## B.2.6 Prefix-to-Context Cost Crossover
**Covers:** B.2.6 and Table 29

> "Table 29 shows when the accumulated context overtakes the prefix in cumulative cost across all eight models and three harnesses (defined in Appendix C.3). Claude Code's large prefix delays this crossover."

> "With Claude models on SWE-bench Lite, 14% of its runs pass it, compared with 79% in Codex and 97% in Pi. On TB4, where runs are longer, 79% of Claude Code's runs pass it."

Per-call accumulation:

> "Each Claude Code call on TB4 also adds 3.2–4.3 _×_ as much to the accumulated context as on SWE-bench Lite across the Claude models other than Haiku 4.5 (2.9–3.5K tokens vs. 0.8–1.0K, or roughly 3,000 vs. 800 with Fable 5)."

> "With Haiku 4.5, each call adds 0.9–1.0K tokens on both benchmarks, pushing its TB4 crossover to call 45. Because Pi's prefix is small, 97% of its SWE-bench Lite and TB4 runs pass the crossover."

Extra-cost shift across the crossover (Fable 5, Claude Code vs Pi paired on same task and repetition):

> "**Extra-cost** **shift** **across** **the** **crossover.** Pairing Claude Code and Pi runs on the same task and repetition shows that the prefix's share of Claude Code's extra cost falls once its runs pass the crossover, even within one benchmark (Fable 5; split as in Table 27)."

- "On SWE-bench Lite, where 88 of the 90 Claude Code runs end before the crossover, the prefix accounts for 94% of the extra cost."
- "On TB2, it accounts for 80% in the 57 pairs where the Claude Code run ends before the crossover, and for 34% in the 33 pairs where the run passes it."
- "On TB4, 47 of the 63 Claude Code runs pass the crossover, and in those pairs the prefix accounts for 22% of the extra cost."

## B.2.7 Tool-Output Exposure Across Calls
**Covers:** B.2.7 and Table 30

> "Table 30 reports each tool-output token's average _exposure_ across all eight models and three harnesses: the number of times a tool-output token is sent to the model (including the first call in which it enters context, regardless of whether the model references it)."

> "Every subsequent call that retains a tool output pays for it again."

> "An average tool output is sent 20–112 times on TB4 depending on the model–harness pair, and 7–40 times on SWE-bench Lite and TB2."

Selected Table 30 values (average tool-output exposure ×; columns TB4 Claude Code / Codex / Pi; SWE-bench Lite Claude Code / Codex / Pi; TB2 Claude Code / Codex / Pi):

- Fable 5: 51.9 / 42.8 / 43.3; 11.3 / 10.8 / 12.5; 12.8 / 12.7 / 10.5
- Opus 5.5: 19.7 / 47.7 / 83.9; 7.1 / 8.4 / 7.5; 12.2 / 13.6 / 11.1
- Opus 4.8: 31.1 / 43.8 / 57.0; 18.7 / 17.4 / 22.2; 17.2 / 22.0 / 21.4
- Sonnet 4.6: 26.0 / 46.5 / 78.4; 13.4 / 24.8 / 25.8; 17.0 / 18.7 / 17.5
- Haiku 4.5: 44.5 / 50.1 / 48.2; 27.7 / 38.5 / 38.5; 33.9 / 31.0 / 37.1
- GPT-5.6 Sol: 21.7 / 66.8 / 53.9; 12.5 / 15.5 / 16.2; 12.1 / 27.1 / 17.8
- GPT-5.6 Luna: 29.9 / 86.1 / 62.6; 28.7 / 18.0 / 20.6; 22.9 / 40.4 / 31.7
- Kimi K3: 41.0 / 59.7 / 112.3; 25.5 / 21.4 / 23.7; 14.7 / 21.1 / 20.6

Chunk notes: "On TB4, Pi has the highest exposure with four of the eight models, Codex with three, and Claude Code with Fable 5."

> "Shell commands and file reads generate at least 90.7% of tool-output cost across all 24 model–harness pairs on the three benchmarks (counting Codex's code-execution tool as a shell), whereas file edits account for at most 5.1%."

## B.2.8 Claude Code Version Difference for Opus 5.5
**Covers:** B.2.8

> "Opus 5.5 runs on Claude Code 2.1.280, whereas the other Claude Code pairs on SWE-bench Lite run on 2.1.224."

> "Because release and model change together, this comparison reflects the pair rather than the release alone."

- "On SWE-bench Lite, Claude Code's first request with Opus 5.5 contains 25,336 tokens and declares 19 tools, compared with 32,176 tokens and 23 tools with Opus 4.8 on 2.1.224 (Pi's first request contains 2,553 tokens)."
- "The tokenizers of Opus 5.5 and Opus 4.8 split identical text into nearly the same number of tokens (1.60 and 1.58–1.60 tokens per token of a common reference tokenizer), so the smaller request reflects the harness."
- "Opus 5.5 runs make 9.7 calls on average in Claude Code and 9.4 in Pi, compared with 22.0 and 18.2 for Opus 4.8."
- "**Cost** **compared** **with** **Pi.** Claude Code costs 1.63 _×_, 1.32 _×_, and 1.00 _×_ as much as Pi with Opus 5.5 on SWE-bench Lite, TB2, and TB4, compared with 2.00 _×_ and 2.14 _×_ with Fable 5 on SWE-bench Lite and TB4."
