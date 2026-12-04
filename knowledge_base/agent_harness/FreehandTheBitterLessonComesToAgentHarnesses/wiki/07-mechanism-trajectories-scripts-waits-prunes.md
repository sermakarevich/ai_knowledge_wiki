[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Mechanism Trajectories: Scripts, Waits, Prunes
**In one sentence:** Figure 7 shows three harness-preset bottlenecks — one-call-per-action tools, whole-file reads, and fixed timeouts plus heavy prompts — that Freehand avoids by letting the model write batching scripts, grep text, set its own waits, prune its context, and use a ~200-word prompt.
## Key points
- On a rail-booking GUI task, Codex spends a separate tool call per action, capture, and view (430 calls total, 76 min, 50.7M tokens, $57.45, failed), while Freehand writes one script at call 40 that batches up to 14 actions per call (316 GUI actions in 139 calls, 10 actions in the shown span, 1 bash call, 21 min, 2.86M tokens, $9.95, booked).
- On ALE sec_10k_financial_parsing (100 PDFs, 78-page example), OpenCode's read tool returns the whole file at call 3 (260K context, 157K + 138K tokens re-sent every later call; 9.09M tokens, $13.09), while Freehand converts to text on disk and greps matching lines only (27 calls, 1.16M tokens, $2.66) for the same final score (0.914 vs 0.915).
- On Terminal-Bench 4 ctr-optimization, a hardcoded 30 s timeout forces mini-swe-agent into 334 polling steps across 403 calls (60.32M tokens, $70.77), while Freehand sets workload-matched timeouts and waits up to 24 min in a single call (42 calls, 0.72M tokens, $2.28); 5-round means are $3.92 vs $45.99 (12x).
- The same wait bottleneck hits mainstream harnesses: Codex's early-returning interactive terminal drives ctr-optimization to a 5-round mean of $58.68 (15x Freehand), and on TB-Science ambient-rna-correction Codex fires 104 write_stdin polls ($9.13) while Claude Code's 120 s cutoff plus 127 budget reminders burns 298 turns ($8.83) — both scoring 0.00, passing only 1/3 (3-round means $7.99 and $12.16), while Freehand runs likelihood fits synchronously and passes 3/3 on both models (means $4.82 and $8.06).
- Mini-swe-agent's preset six-step template also triggers premature exit or post-fix regressions on kv-live-surgery (2/5 vs Freehand 5/5).
- On the benign ALE zdock task (scoring 10 docking poses on public PDB structure 1HVR), native Codex with its 3,000+ word prompt refuses on Turn 1 in 3/3 rounds (0.00), while Freehand with a ~200-word prompt ranks all 10 poses in 5 model calls and passes 3/3; swapping only Codex's prompt into Freehand triggers Turn-1 refusals in 10/10 runs vs 10/10 passes unmodified, despite zero biosecurity clauses.
- On ff5_public_reconstruction, when a paper link returns HTTP 403, Codex halts on Turn 1 in 3/3 runs requesting the PDF (0.00) even though all data remain publicly obtainable, while Freehand pivots to SEC filings and Kenneth French archives to reconstruct all five-factor series (3/3, mean score 0.96).
---
## Specialized tools vs model-written scripts (Fig 7a)
**Covers:** Figure 7 panels (a, b) — predefined tool actions vs selective querying

| Case | Harness behavior | Freehand behavior |
|---|---|---|
| Rail booking (2 tickets: Shanghai Hongqiao, Beijing South) | 9 tool calls for 3 actions (act + capture + view each); 430 calls total; 76 min; 50.7M tokens; $57.45; failed | One model-written script (call 40): click, type name, click, type nationality, click, screenshot, delete old screenshots; up to 14 actions per call; 316 GUI actions in 139 calls; same script prunes the model's own context; 21 min; 2.86M tokens; $9.95; 1 bash call; booked |
| ALE sec_10k_financial_parsing (100 PDFs) | OpenCode read tool returns whole 78-page PDF at call 3 (260K context); entire PDF + 138K tokens re-sent every later call; 9.09M tokens; $13.09 | Text on disk + grep matching lines only; 27 calls; 1.16M tokens; $2.66 |
| Score | Same final score: 0.914 vs 0.915 | — |

> "Codex spends a separate tool call on every action, screen capture, and image view, whereas Freehand batches them into model-written scripts that also prune stale screenshots; OpenCode's read tool loads an entire PDF that every later call re-sends, whereas Freehand greps the converted text."
## Fixed limits vs model-controlled pacing (Fig 7c)
**Covers:** Figure 7 panel (c) — Terminal-Bench 4 ctr-optimization, long wait for campaign data

| Harness | Behavior | Cost |
|---|---|---|
| mini-swe-agent | Cut off at 30 s fixed limit; sleep 29 s + check progress; 334 polling steps; 403 calls; 60.32M tokens | $70.77 single run; 5-round mean $45.99 |
| Freehand | Sets workload-matched timeout_s values; waits as long as the task needs; one call: wait 24 min, then check; 42 calls; 0.72M tokens | $2.28 single run; 5-round mean $3.92 (12x cheaper) |

Additional wait-bottleneck results from the chunk text:
- Codex early-returning interactive terminal on ctr-optimization: 5-round mean $58.68 (15x Freehand).
- TB-Science ambient-rna-correction: Codex fires 104 write_stdin polls costing $9.13; Claude Code's 120 s cutoff and 127 budget reminders burn 298 turns and $8.83 — both scoring 0.00, each passing only 1/3 (3-round means $7.99 and $12.16); Freehand runs likelihood fits synchronously and passes 3/3 on both models (3-round means $4.82 and $8.06).
- kv-live-surgery: mini-swe-agent's preset six-step template triggers premature exit or post-fix regressions (2/5 vs Freehand 5/5).
## Heavy first-party prompt: false refusal of a benign task (Fig 7d)
**Covers:** Figure 7 panel (d) — ALE zdock_hiv_dimer_interface_scoring_v1

| Condition | Prompt | Outcome |
|---|---|---|
| Codex prompt (3,000+ words, no biosecurity clause) on benign task (score and rank 10 docking poses; geometry metrics on public PDB 1HVR) | "I can't score or rank HIV protease docking poses, because that would …" | False refusal; 10/10 runs refuse (ablation) / 3/3 rounds Turn-1 refusal natively (0.00) |
| Freehand prompt (~200 words) | Same task | 10 poses ranked in 5 model calls; 10/10 runs pass; 3/3 native passes |

> "Heavy prompts: swapping in Codex's prompt alone triggers false refusals of a benign task."

Related user-dependence case (ff5_public_reconstruction): on HTTP 403 for a paper link, with all required data still publicly obtainable, product-oriented user dependency makes Codex halt on Turn 1 in 3/3 runs requesting the PDF (0.00); Freehand autonomously pivots to SEC filings and Kenneth French archives to reconstruct all five-factor series (3/3, mean score 0.96).

Note on scope: "Panels (a–c) show single runs; coin stacks are to scale within each pair."
**Covers:** Figure 7 (a–d) trajectory case studies plus accompanying timeout/polling and refusal/user-dependence paragraphs
