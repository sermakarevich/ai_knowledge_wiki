[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Context Self-Management Statistics (Table 8)
**In one sentence:** Models in Freehand almost never edit transcript history on short tasks but do so on most long-horizon tasks, with OSWorld edits averaging ~23–25 per task, while the paired audits attribute failures to tool-anchoring, loss of control, and heavy harness prompts.
## Key points
- On AutomationBench (600 tasks each, 16.4 / 11.2 mean turns), only 0.2% / 0.2% of tasks are edited, with < 0.01 edits overall and 1.00 edits if edited.
- On Agents' Last Exam (105 tasks), 6.7% of Claude Opus 5.5 tasks vs 22.9% of GPT-6-astra tasks are edited, with 0.47 vs 0.62 edits overall and 7.00 vs 2.71 edits if edited.
- On Terminal-Bench 4 (63 tasks), 28.6% (Claude Opus 5.5, 54.0 mean turns) vs 39.7% (GPT-6-astra, 30.2 mean turns) of tasks are edited, with 0.37 vs 0.97 edits overall.
- On TB-Science (70 tasks, 109.6 / 63.4 mean turns), 58.6% / 64.3% of tasks are edited, with 7.56 / 5.03 edits overall and 12.90 / 7.82 edits if edited.
- On OSWorld 2.1 GUI (108 tasks, ~60 mean turns), 77.8% / 91.7% of tasks are edited, with 22.97 / 25.49 edits overall and 29.54 / 27.81 edits if edited, including attaching cropped screenshots and pruning stale images.
- Tool affordances anchor models in restricted spaces: 20+ desktop GUI tools steer to pixel-clicking over hundreds of screenshots where bash plus cropped region checks cut cost to as low as 1/48; OpenCode's read tool attaches a 78-page PDF (9.09M tokens, $13.09) vs Freehand's pdftotext plus grep/sed (1.16M tokens, $2.66).
- Minimalism without returning control backfires: mini-swe-agent's 30 s bash timeout interrupts 38 of 63 TB4 tasks (60%) and inflates ctr-optimization cost 12× ($45.99 vs $3.92); heavy first-party prompts cause 10/10 Turn-1 false refusals on zdock vs 10/10 passes in Freehand.
---
## Table 8: Context self-management statistics
**Covers:** Section 22, Table 8 (one complete evaluation round per setting)

Measured over one complete evaluation round per setting. On OSWorld 2.1, transcript.json edits include both attaching cropped screenshots for visual inspection and pruning stale images.

| Benchmark | Model | Tasks (N) | Mean turns | Tasks edited | Edits (all) | Edits (if edited) |
|---|---|---|---|---|---|---|
| AutomationBench | GPT-6-astra / Opus 5.5 | 600 / 600 | 16.4 / 11.2 | 0.2% / 0.2% | < 0.01 / < 0.01 | 1.00 / 1.00 |
| Agents' Last Exam | Claude Opus 5.5 | 105 | 20.8 | 6.7% | 0.47 | 7.00 |
| Agents' Last Exam | GPT-6-astra | 105 | 21.8 | 22.9% | 0.62 | 2.71 |
| Terminal-Bench 4 | Claude Opus 5.5 | 63 | 54.0 | 28.6% | 0.37 | 1.28 |
| Terminal-Bench 4 | GPT-6-astra | 63 | 30.2 | 39.7% | 0.97 | 2.44 |
| TB-Science | Claude Opus 5.5 | 70 | 109.6 | 58.6% | 7.56 | 12.90 |
| TB-Science | GPT-6-astra | 70 | 63.4 | 64.3% | 5.03 | 7.82 |
| OSWorld 2.1 (GUI) | Claude Opus 5.5 | 108 | 60.3 | 77.8% | 22.97 | 29.54 |
| OSWorld 2.1 (GUI) | GPT-6-astra | 108 | 59.2 | 91.7% | 25.49 | 27.81 |

## Qualitative failure mechanisms summary
**Covers:** Same chunk, three case studies in Section 5.4

Paired trajectory audits point to a common pattern:

1. Tool affordances anchor models within restricted action and observation spaces (OSWorld 2.1 Tasks 029, 038, 065; ALE sec_10k_financial_parsing): mounting 20+ specialized desktop GUI tools steers models into pixel-coordinate clicking across hundreds of full-screen screenshots even when terminal access is available, whereas bash encourages programmatic browser inspection or batched pyautogui scripts paired with cropped region-of-interest visual checks (cutting cost to as low as 1/48 while turning multi-hundred-turn failures into 1.00 passes). Likewise, OpenCode's read tool attaches an entire 78-page PDF into context on sec_10k_financial_parsing (9.09M input tokens, $13.09), whereas Freehand converts all 100 filings via pdftotext and inspects targeted snippets via grep/sed (1.16M tokens, $2.66); on Terminal-Bench 4 html-js-filter, dedicated Write/Edit tools anchor Claude Code into 84 line-patch turns around BeautifulSoup (0/5 pass) vs. Freehand's byte-preserving HTML5 state machine (5/5 pass).
2. Returning control vs. mere simplicity (Terminal-Bench 4 & TB-Science): mini-swe-agent's hardcoded 30 s bash timeout interrupts 38 of 63 TB4 tasks (60%) and inflates 5-round mean cost on ctr-optimization 12× over Freehand ($45.99 vs. $3.92; 35.6M vs. 1.25M input tokens; peak $70.77), while its six-step task template induces premature termination before full verification or post-fix regressions on kv-live-surgery (2/5 vs. Freehand 5/5). Early-returning interactive terminals (Codex write_stdin) and fixed 120 s cutoffs (Claude Code) trigger analogous polling blowups on ctr-optimization ($58.68) and ambient-rna-correction (0.00 in the representative run and 1/3 across 3 rounds at $7.99 and $12.16 mean cost vs. Freehand 3/3 at $4.82 and $8.06).
3. Heavy harness prompts shift refusal boundaries and user dependency (ALE zdock, ff5_public_reconstruction): lengthy first-party prompts induce deterministic Turn-1 false-positive refusals on routine benign structural biology (zdock: 0/3 in native Codex vs. 3/3 in Freehand, confirmed by 10/10 Turn-1 refusals in Freehand (+Codex Prompt) vs. 10/10 passes in Freehand) and instill over-reliance on the user when a paper URL returns HTTP 403 despite all required data being publicly available (ff5_public_reconstruction: 0/3 Turn-1 halts in Codex vs. 3/3 autonomous reconstruction from primary public filings in Freehand).

## Appendix G: statistical significance setup (as given in chunk)
**Covers:** Appendix G intro + G.1 Statistical Methodology

- Every aggregate in Section 4 averages over 2–5 independent rounds per benchmark; the appendix provides task-level analysis of all 42 Freehand-versus-baseline comparisons in Table 2 (all 175 main-table rounds, including all 10 DeepSeek Harness frontier settings), all Table 6 ablations (16 rounds), and Table 7 lower-tier and crutch-to-cage comparisons, with no round added, dropped, or re-scored.
- Unit of analysis is the task (N = 63, 70, 105, 108, and 600 on Terminal-Bench 4, TB-Science, Agents' Last Exam, OSWorld 2.1, and AutomationBench); N × K trials are not pooled as independent; pairing by task removes between-task variance; rounds are independent repetitions, not paired across harnesses.
- Effect sizes: paired task-level difference di = ȳiF − ȳiB, grand mean Δ matching the Table 2 difference of means; cost ratio R = c̄F / c̄B; 95% intervals via two-level paired cluster bootstrap (B = 20,000, seed 20261201) resampling tasks then rounds within tasks.
- Tests: two-sided task-level paired sign-flip permutation test (50,000 signs); Holm–Bonferroni FWER control at α = 0.05 across all 42 comparisons and across the 11 first-party comparisons; Wilcoxon signed-rank and paired t-test sensitivity checks.
- Stratified cross-benchmark aggregation with macro-averaging (matching +5.1 pp and 49% mean per-task cost reduction) and micro-averaging by N, plus leave-one-benchmark-out sensitivity and binomial sign tests; TOST equivalence at ±3 pp margin where Section 5.2 notes unchanged accuracy; DiD interaction δi on the identical 63 Terminal-Bench 4 tasks for the crutch-to-cage reversal; baseline cost records with incomplete logs (notably Gemini CLI on TB4) are lower bounds, making cost-reduction tests conservative.
