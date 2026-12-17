[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# From crutch to cage as model capability grows
**In one sentence:** The same first-party harness presets that help weaker models (+5–7 pp on Terminal-Bench 4) hurt frontier models (Freehand leads by +2.5–7.6 pp), because frontier models use direct `bash` access to write task-adapted automation, skip polling/reminder loops, and curate their own context.
## Key points
- On lower-tier models (Terminal-Bench 4, 5 rounds each), first-party harnesses beat Freehand: Codex leads by 5.7 pp on GPT-6 Sol (34.9% vs. 29.2%), Claude Code by 6.7 pp on Claude Sonnet 5.5 (41.6% vs. 34.9%), and DeepSeek Harness by 5.1 pp on DeepSeek V4.1 Flash (28.9% vs. 23.8%).
- On frontier models the result flips: Freehand leads by 2.5 pp on GPT-6-astra (57.1% vs. 54.6%) and 7.0 pp on Claude Opus 5.5 (61.9% vs. 54.9%), by 7.6 pp over Gemini CLI on Gemini 4 Carbon (57.1% vs. 49.5%), and by +5.1 pp mean across all 11 frontier settings.
- The identical DeepSeek Harness (`0.2.2rc2`) that aids DeepSeek V4.1 Flash by +5.1 pp trails Freehand by 6.0 pp on GPT-6-astra, 4.4 pp on Claude Opus 5.5, and 5.8 pp mean across all 10 frontier settings — so the reversal reflects model capability, not weak harness implementation.
- Frontier models given direct `bash` build task-adapted automation: on ALE (Astra), 85.1% of Freehand calls execute multi-stage pipelines or bespoke Python scripts vs. 51.5% in Codex.
- Harnessed runs carry polling/reminder overhead Freehand avoids: Codex averages 11.6 `write_stdin` PTY polls per task on ALE vs. 0 in Freehand, while Claude Code injects 38–199 runtime reminders per task, roughly doubling model turns at matched command counts.
- Frontier models curate memory by horizon without prompt rules: `transcript.json` editing rises from 0.2–2.2% on AutomationBench to 58.6–64.3% on TB-Science and 77.8–91.7% on GUI OSWorld 2.1, including inserting/pruning cropped screenshots.
- On matched-pass TB-Science `microarch-modeling` (GPT-6-astra), Freehand makes six subtask-boundary resets capping peak context 5.0× lower (48.7K, down to 6.9K; 104 turns, $9.32) vs. Codex's uncompacted climb to 241.6K (114 turns, $25.13; −63% cost).
- Case studies across 191 evaluation rounds trace the cage to three presets: specialized tools that anchor models in restricted action/observation spaces, fixed timeouts / control-withholding designs, and heavy harness prompts.
---
## From crutch to cage as model capability grows
**Covers:** "From crutch to cage as model capability grows" through §5.4 case study 3 (chunk truncates mid-sentence on p. 12)

> "Our central hypothesis predicts that the net effect of the same external presets flips from positive to negative as the underlying model strengthens."

| Setting (Terminal-Bench 4, 5 rounds each) | First-party harness | Freehand | Gap |
|---|---|---|---|
| GPT-6 Sol (lower-tier) | Codex 34.9% | 29.2% | harness +5.7 pp |
| Claude Sonnet 5.5 (lower-tier) | Claude Code 41.6% | 34.9% | harness +6.7 pp |
| DeepSeek V4.1 Flash (lower-tier) | DeepSeek Harness 28.9% | 23.8% | harness +5.1 pp |
| GPT-6-astra (frontier) | Codex 54.6% | 57.1% | Freehand +2.5 pp |
| Claude Opus 5.5 (frontier) | Claude Code 54.9% | 61.9% | Freehand +7.0 pp |
| Gemini 4 Carbon (frontier) | Gemini CLI 49.5% | 57.1% | Freehand +7.6 pp |
| All 11 frontier settings (mean) | — | — | Freehand +5.1 pp mean |
| Same DeepSeek Harness `0.2.2rc2` on GPT-6-astra / Opus 5.5 / 10 frontier settings | — | — | trails Freehand by 6.0 pp / 4.4 pp / 5.8 pp mean |

> "Harnesses designed for earlier or weaker models still serve as a useful crutch, whereas for today's frontier intelligence those same designs become constraints and warrant reconsideration (full lower-tier metrics appear in Appendix E; formal capability-by-harness interaction tests confirming the reversal appear in Appendix G)."

## 5.3 Trajectory-level behavioral dynamics
**Covers:** §5.3 (request-level logs; Figures 6a–6b)

Three behavioral shifts explain both higher scores and lower cost:

1. **Task-adapted programmatic execution.** Given direct `bash` access, frontier models build custom probes, parsers, and verification pipelines matched to each problem's granularity — e.g., on ALE (Astra), 85.1% of Freehand calls execute multi-stage pipelines or bespoke Python scripts vs. 51.5% in Codex.
2. **Elimination of polling and reminder loops.** Codex averages 11.6 `write_stdin` PTY polls per task on ALE vs. 0 in Freehand, while Claude Code injects 38–199 runtime reminders per task across benchmarks, roughly doubling model turns at matched command counts.
3. **Horizon-adaptive memory curation.** Context editing rises smoothly from 0.2–2.2% on AutomationBench to 58.6–64.3% on TB-Science, and reaches 77.8–91.7% on GUI OSWorld 2.1 where models also insert and prune cropped screenshots directly via `transcript.json` (Figure 6a).

On matched-pass `microarch-modeling` (Figure 6b), GPT-6-astra trims bulky simulator outputs and checkpoints surrogate-model progress to disk across six sawtooth resets, capping peak context 5.0× lower (48.7K, resetting down to 6.9K) and finishing in 104 turns at $9.32 vs. Codex's uncompacted climb to 241.6K across 114 turns at $25.13 (−63% cost).

> **Figure 6** "Cross-benchmark context self-management distribution and per-turn memory trajectories. (a) Share of Freehand tasks invoking `transcript.json` editing (bars), scaling monotonically with task horizon across text/CLI benchmarks without prompt rules on when to prune, and reaching 78–92% on GUI OSWorld 2.1 where models also insert and prune screenshots directly via `transcript.json` (_×N_: mean edits per edited task). (b) Paired context trajectories on TB-Science `microarch-modeling` (GPT-6-astra), contrasting Codex's monotonic context growth (241.6K) against Freehand's six subtask-boundary resets (48.7K peak)."

Benchmark horizon reference in the chunk: AutoBench ~13 turns, ALE ~20 turns, TB 4 ~42 turns, TB-Sci multi-hour, OSWorld GUI+img.

## 5.4 Qualitative case studies
**Covers:** §5.4 cases 1–2 and start of case 3 (chunk ends mid-sentence at "On the benign structural-biology task `zdock` (scoring protein-dimer docking")

> "Comparing paired trajectories across all 191 evaluation rounds shows concretely how specialized tools, fixed timeouts, and heavy harness prompts constrain frontier models (Figure 7; extended statistics in Appendix F)."

> **Figure 7** "Trajectory case studies of three harness-preset bottlenecks. (a, b) Specialized tools: Codex spends a separate tool call on every action, screen capture, and image view, whereas Freehand batches them into model-written scripts that also prune stale screenshots; OpenCode's `read` tool loads an entire PDF that every later call re-sends, whereas Freehand greps the converted text. (c) Fixed limits: a hardcoded 30 s timeout forces `mini-swe-agent` into 334 polling steps, whereas Freehand sets its own timeouts. (d) Heavy prompts: swapping in Codex's prompt alone triggers false refusals of a benign task. Panels (a–c) show single runs; coin stacks are to scale within each pair."

### 1. Specialized tools anchor the model within restricted action and observation spaces (OSWorld 2.1 & ALE)
Even when the container or VM grants full terminal access, fine-grained tools pull the model into inefficient interaction spaces.

![Constrained action tools vs. model-authored automation, OSWorld Task 065](images/source-p12-1.png)

- On OSWorld 2.1, 20+ desktop tools draw Codex into hundreds of screenshot-and-click turns (202 turns and $19.53 for 0.00 on Task 029; 545 turns and $72.68 on Task 038), whereas Freehand — holding only `bash` — writes scripts paired with cropped visual checks by base64-encoding cropped screenshots into `transcript.json` (0.96 in 25 turns/$2.00, and 1.00 in 36 turns/$1.52).
- Even on pure GUI railway booking (Task 065), Freehand scripts batched `pyautogui` inputs with local verification to pass on both Astra ($9.95 vs. Codex's $57.45 failure) and Opus ($3.62 vs. Claude Code's 931 turns/$34.55).
- File reading shows the same effect on ALE `sec_10k_financial_parsing`: OpenCode directs the model to prefer its dedicated `read` tool, yet such wrappers can only load an entire PDF into the conversation — a single Turn-3 call loads a full 78-page filing into context, forcing dozens of subsequent calls to carry and re-pay for it (44 calls totaling 9.09M input tokens, $13.09). Freehand instead batch-converts filings on disk via `pdftotext` and pipes only target statement snippets via `grep` / `sed`, matching accuracy in 27 calls, 1.16M tokens, and $2.66 with zero context edits (0.915 vs. 0.914).

![Predefined tool actions vs. selective querying, ALE sec_10k_financial_parsing](images/source-p12-2.png)

### 2. Returning control, not mere simplicity (Terminal-Bench 4 & Science)
`mini-swe-agent` likewise exposes only `bash` yet scores lower and costs 30% more per task because it withholds control from the model: its hardcoded 30 s timeout interrupts 60% (38/63) of Terminal-Bench 4 tasks, forcing backgrounding and repetitive log polling.

![Static harness limits vs. model-controlled pacing, Terminal-Bench 4 ctr-optimization](images/source-p12-3.png)

- On `ctr-optimization` (Figure 7c), Freehand sets workload-matched `timeout_s` values and waits up to 24 min in a single call, finishing the round in 42 calls for $2.47, whereas `mini-swe-agent` polls 334 times across 403 calls for $71.45 (5-round means: $4.27 vs. $42.60, 10×); its preset six-step template also triggers premature exit or post-fix regressions on `kv-live-surgery` (2/5 vs. Freehand 5/5).
- Codex's early-returning interactive terminal drives `ctr-optimization` to a 5-round mean of $59.49 (14× Freehand); in a representative TB-Science `ambient-rna-correction` run, Codex fires 104 `write_stdin` polls costing $9.13 while Claude Code's 120 s cutoff and 127 budget reminders burn 298 turns and $8.83 — both scoring 0.00 (3-round mean $7.99 and $12.16, each passing only 1/3), whereas Freehand runs likelihood fits synchronously and passes 3/3 on both models (3-round mean $4.82 and $8.06).

### 3. Heavy harness prompts induce false refusals on benign tasks and over-reliance on the user (ALE) — truncated in chunk
The chunk begins this case on the benign structural-biology task `zdock` (scoring protein-dimer docking …) and breaks off mid-sentence at the bottom of p. 12. Per Figure 7d's caption, the claim is that swapping in Codex's 3,000+-word prompt alone triggers false refusals of the benign task (10 poses ranked vs. completed framing in the figure).

![Heavy first-party prompt: false refusal of a benign task, ALE zdock](images/source-p12-4.png)

*Note: the chunk body ends mid-sentence here ("On the benign structural-biology task `zdock` (scoring protein-dimer docking"); no further sentences from case 3 were available as source, so none are summarized above.*
