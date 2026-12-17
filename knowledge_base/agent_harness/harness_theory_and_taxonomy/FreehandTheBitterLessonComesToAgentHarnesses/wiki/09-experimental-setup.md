> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# C Experimental Setup, Pinned Versions, and Accounting
**In one sentence:** The chunk fixes the uniform evaluation protocol — isolated containers/VMs with pinned harness versions, identical models and limits, unified list-price cost accounting and normalized net-time, no filtering of early terminations — and shows via a matched sensitivity check that Freehand's lead survives exclusion of tasks with fatal API payload/image or classifier-refusal terminations.
## Key points
- All runs execute inside isolated Docker containers or QEMU/KVM virtual machines managed by Harbor `0.22.0` or benchmark-native runners, with identical CPU, memory, disk, and wall-clock limits across harnesses on the same benchmark (Table 4).
- All three frontier models (`gpt-6-astra`, `claude-opus-5-5`, `gemini-4-carbon`) run with `reasoning_effort` `=` `high`.
- On OSWorld 2.1 every harness runs inside the same Ubuntu VM with identical shell and display access (`DISPLAY=:0`) and official post-state evaluators; Codex, Claude Code, OpenCode, Pi, and DeepSeek Harness connect to OSWorld 2.1's official default desktop GUI MCP server alongside shell access, whereas Freehand intentionally omits all domain-specific MCP tools and operates through its single `bash` interface alone.
- Every trial's cost is computed through a single unified accounting pipeline at official list prices: GPT-6-astra at $10.00 / $1.00 / $12.50 / $50.00, Claude Opus 5.5 at $4.00 / $0.20 / $5.00 / $20.00 per 10^6 uncached input / cache-read / cache-write / output tokens (including reasoning tokens), and Gemini 4 Carbon at $4.00 / $0.20 / $20.00 per 10^6 uncached input / cached input / output tokens (including thinking tokens).
- Net agent time excludes upstream HTTP 429/5xx backoff wait intervals recorded at the API layer and is further normalized across host hardware generations, host concurrency, and API speed drift onto a unified reference scale anchored to each model's median API speed (detailed in Appendix H).
- Shared conditions within each model–benchmark setting: same API endpoints, container memory limits, per-task wall-clock budgets, and official verifiers; APIs have a 32 MB HTTP request-body limit and per-request image-count limits of 50 images for GPT-6-astra and 100 images for Claude Opus 5.5; append-only harnesses that compact only on token-count thresholds can hit payload/image limits before compacting, whereas Freehand actively prunes stale images from `transcript.json` during execution and therefore rarely encounters these limits.
- On Claude Opus 5.5, following Claude Code's category-specific classifier fallback, Freehand falls back upon explicit classifier refusals (`stop_reason` `=` `refusal`) to `claude-opus-5` (biology or reasoning-extraction) or `claude-opus-4-8` (cybersecurity or second-stage fallback), billed at actual list prices ($5.00 / $0.50 / $6.25 / $25.00 per 10^6 uncached input / cache-read / cache-write / output tokens); runs terminating early from API payload/image limits, kernel OOM (`exit` `137`), or per-task timeouts are neither filtered nor rerun and partial deliverables are graded as-is, and a matched sensitivity check over 23,955 counted trials (50 metadata-only trials excluded) drops the union of fatal tasks per setting yet Freehand still leads 10/10 settings vs first-party (+4.3 pp macro average), OpenCode (+4.8 pp), and DeepSeek Harness (+5.5 pp), and leads Pi by +2.4 pp on average (8 wins, 1 tie, 0.6 pp within cross-round SD on OSWorld 2.1 Opus).
---
## Pinned harness versions and benchmark runners
**Covers:** Appendix C, Table 4 (benchmarks, task counts, pinned versions, runner notes)

> "All evaluated runs execute inside isolated Docker containers or QEMU/KVM virtual machines managed by Harbor 0.22.0 or benchmarknative runners, with identical CPU, memory, disk, and wall-clock limits across harnesses on the same benchmark (Table 4)."

| Benchmark | Tasks | Rounds | Pinned harness versions | Task set & runner notes |
|---|---|---|---|---|
| Terminal-Bench 4 | 63 | 5 | Codex `0.156.1`; Claude Code `2.1.299`; Gemini CLI `0.66.0`; OpenCode `1.19.0`; Pi `0.87.1`; DeepSeek Harness `0.2.2rc2`; mini-swe-agent `2.4.6`; Freehand | All 63 validated tasks across all evaluated harnesses and all three frontier model families. |
| TB-Science | 70 | 3 | Codex `0.162.1`; Claude Code `2.1.299`; OpenCode `1.19.0`; Pi `0.87.1` / `1.5.2`; DeepSeek Harness `0.2.2rc2`; Freehand | Full 70-task scientific computing suite; official container verifiers. |
| Agents' Last Exam | 105 | 3 | Codex `0.162.1`; Claude Code `2.1.299`; OpenCode `1.19.0`; Pi `0.87.1` / `1.5.2`; DeepSeek Harness `0.2.2rc2`; Freehand | Native-shell runner; all 105 scored tasks across physical, life, quantitative, and software sciences. |
| OSWorld 2.1 | 108 | 3 | Codex `0.153.2`; Claude Code `2.1.170`; OpenCode `1.19.0`; Pi `1.5.2`; DeepSeek Harness `0.2.2rc2`; Freehand | 108 Ubuntu desktop tasks across LibreOffice, Chrome, OS/system, GIMP, and VS Code; official post-state evaluators. |
| AutomationBench | 600 | 2 | Codex `0.162.1`; Claude Code `2.1.299`; OpenCode `1.19.0`; Pi `1.5.2`; DeepSeek Harness `0.2.2rc2`; Freehand | Full 600-task enterprise workflow suite via Harbor `0.22.0`. |

Note on source text: the chunk repeats the OSWorld 2.1 version block (Codex `0.153.2`; Claude Code `2.1.170`; OpenCode `1.19.0`; Pi `1.5.2`; DeepSeek Harness `0.2.2rc2`; Freehand) and the line "Full 600-task enterprise workflow suite via Harbor `0.22.0`." a second time after the AutomationBench row; the table above consolidates each benchmark to one row without adding versions.

OSWorld access detail (verbatim arrangement):

> "On OSWorld 2.1, every harness runs inside the same Ubuntu VM with identical shell and display access ( `DISPLAY=:0` ) and official post-state evaluators; Codex, Claude Code, OpenCode, Pi, and DeepSeek Harness connect to OSWorld 2.1's official default desktop GUI MCP server alongside shell access, whereas Freehand intentionally omits all domain-specific MCP tools and operates through its single `bash` interface alone (consistent with its uniform setup across all five benchmarks)."

## Unified cost and normalized net-time accounting
**Covers:** Appendix C (cost pipeline, net-time normalization)

> "Every trial's cost is computed through a single unified accounting pipeline at official list prices: GPT-6-astra at $10.00 / $1.00 / $12.50 / $50.00 per 10 [6] uncached input / cache-read / cache-write / output tokens (including reasoning tokens); Claude Opus 5.5 at $4.00 / $0.20 / $5.00 / $20.00 per 10 [6] uncached input / cache-read / cache-write / output tokens; and Gemini 4 Carbon at $4.00 / $0.20 / $20.00 per 10 [6] uncached input / cached input / output tokens (including thinking tokens)."

> "Net agent time excludes upstream HTTP 429/5xx backoff wait intervals recorded at the API layer and is further normalized across host hardware generations, host concurrency, and API speed drift onto a unified reference scale anchored to each model's median API speed (detailed in Appendix H)."

## Shared API limits, classifier fallback, and runtime terminations
**Covers:** Appendix C (payload/image limits, Freehand image pruning, classifier fallback, termination policy)

- Identical conditions within each model–benchmark setting: same API endpoints, container memory limits, per-task wall-clock budgets, and official verifiers.
- API limits: 32 MB HTTP request-body limit; per-request image-count limits of 50 images for GPT-6-astra and 100 images for Claude Opus 5.5.
- Failure mode: "On screenshot- and vision-heavy benchmarks (notably OSWorld 2.1 and TB-Science), append-only harnesses that compact only on token-count thresholds can hit these payload or image-count limits before triggering compaction, whereas Freehand actively prunes stale images from `transcript.json` during execution and therefore rarely encounters these limits."
- Classifier fallback (Claude Opus 5.5): "following Claude Code's category-specific classifier fallback, Freehand falls back upon explicit classifier refusals ( `stop_reason` `=` `refusal` ) to `claude-opus-5` (biology or reasoning-extraction) or `claude-opus-4-8` (cybersecurity or second-stage fallback), billed at their actual list prices ($5.00 / $0.50 / $6.25 / $25.00 per 10 [6] uncached input / cache-read / cache-write / output tokens)."
- Termination policy: "runs that terminate early due to API payload or image limits, official per-task container memory limits (kernel OOM, `exit` `137` ), or per-task timeouts are neither filtered nor rerun; any partial deliverables are graded as-is by the official verifier and included in all reported averages."

## Table 5 — Matched sensitivity analysis excluding fatal terminations
**Covers:** Appendix C, Table 5 (full → retained means on identical retained task sets)

> "To verify that our conclusions do not hinge on API payload/image limits or classifier refusals, Table 5 reports a matched task-level sensitivity check excluding, within each setting, the union of all tasks on which any evaluated harness terminated fatally due to an API payload/image-limit or classifier-refusal error (verified from raw execution logs across all 23,955 counted main-table trials; 50 metadata-only trials have empty official exception fields): on the remaining identical task sets, Freehand retains its lead in 10/10 settings against first-party harnesses (+4.3 pp macro average), OpenCode (+4.8 pp), and DeepSeek Harness (+5.5 pp), and leads Pi by +2.4 pp on average (8 wins, 1 tie, and a 0.6 pp difference within cross-round SD on OSWorld 2.1 Opus)."

Method note: "Within each setting, we take the union of all tasks on which _any_ harness terminated due to an API payload/image-limit or classifier-refusal error and drop those same tasks from _all_ harnesses, reporting full _→_ retained mean scores (%) on the identical retained task set ( _N_ _′_ _/N_ ). Bold marks the highest retained score per setting."

| Benchmark | Model | Kept (N′/N) | Freehand full → retained | First-party | OpenCode | Pi | DeepSeek Harness |
|---|---|---|---|---|---|---|---|
| Terminal-Bench 4 | GPT-6-astra | 62 / 63 | 57.1 → 56.5 | 54.6 → 53.9 | 54.3 → 54.8 | 51.1 → 51.9 | 51.1 → 50.3 |
| Terminal-Bench 4 | Claude Opus 5.5 | 60 / 63 | 61.9 → 61.3 | 54.9 → 54.0 | 48.9 → 49.7 | 57.1 → 58.0 | 57.5 → 58.7 |
| TB-Science | GPT-6-astra | 63 / 70 | 63.8 → 66.1 | 58.1 → 61.9 | 61.0 → 65.1 | 62.9 → 66.1 | 52.9 → 56.6 |
| TB-Science | Claude Opus 5.5 | 62 / 70 | 55.2 → 56.5 | 54.3 → 55.9 | 39.5 → 42.5 | 47.1 → 51.1 | 49.5 → 51.6 |
| Agents' Last Exam | GPT-6-astra | 104 / 105 | 67.5 → 68.1 | 63.6 → 64.2 | 63.6 → 64.2 | 66.5 → 67.1 | 60.3 → 60.8 |
| Agents' Last Exam | Claude Opus 5.5 | 101 / 105 | 66.5 → 67.6 | 62.2 → 62.7 | 63.7 → 64.6 | 62.1 → 63.2 | 63.9 → 64.4 |
| OSWorld 2.1 | GPT-6-astra | 90 / 108 | 76.2 → 76.4 | 68.3 → 74.2 | 70.9 → 73.8 | 72.0 → 73.3 | 66.8 → 66.9 |
| OSWorld 2.1 | Claude Opus 5.5 | 86 / 108 | 80.1 → 83.4 | 74.9 → 77.7 | 70.9 → 81.9 | 72.9 → 84.0 | 77.7 → 80.5 |
| AutomationBench | GPT-6-astra | 600 / 600 | 49.5 → 49.5 | 44.8 → 44.8 | 44.5 → 44.5 | 47.8 → 47.8 | 43.8 → 43.8 |
| AutomationBench | Claude Opus 5.5 | 598 / 600 | 54.4 → 54.3 | 47.9 → 47.9 | 51.0 → 51.1 | 53.3 → 53.3 | 50.8 → 50.7 |
| Macro Average (10 settings) | — | — | 63.2 → 64.0 | 58.4 → 59.7 | 56.8 → 59.2 | 59.3 → 61.6 | 57.4 → 58.4 |

Additional notes stated with Table 5:

- "On Terminal-Bench 4 GPT-6-astra, `mini-swe-agent` moves from 53 _._ 7 _→_ 53 _._ 2."
- "Excluding non-fatal occurrences (recoveries and classifier fallbacks) as well yields nearly identical 10-setting macro averages (Freehand 64.0 vs. first-party 60.0, OpenCode 59.8, Pi 61.8, DeepSeek Harness 58.5)."
