> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Appendix detailed results — continued (Figures 17–19, Tables 11–13)
**In one sentence:** This chunk continues the appendix detailed results with SWE-Marathon compaction counts and memory audits, explains seed variance in DABStep and APIArch by faulty or incompletely reused rules, and shows a stronger Mem0 extractor gives no clear gain while newer models gain more over repeated attempts with memory and feedback.

## Key points
- Figure 17 reports the number of compactions per model × arm pair triggered for SWE-Marathon tasks, across Filestore + oracle feedback, Filestore + binary feedback, ICL + oracle feedback, ICL + binary feedback, and Best-of-N, for GPT-6-Luna, GPT-6.1-Sol, GPT-6-Astra, Claude Haiku 5.5, Claude Sonnet 5.5, and Claude Opus 5.5.
- Figure 18 presents full memory audits from SWE-Marathon runs, judged by Opus-5.5, broken into memory writes, memory reads, and helpful reads by mechanism, each on a 0–100% scale (% of write calls, % of read calls, and % of helpful reads).
- In Table 11 (DABStep applicable fee IDs, 45 tasks), some file-store seeds checked only merchant conditions and returned 47 IDs instead of the 10 rules its transactions triggered, then saved that partial check in memory as the method for later tasks.
- The Table 11 fee rule requires both merchant conditions (account type, MCC, capture delay, monthly volume and fraud band) and transaction conditions (card scheme, credit/debit, ACI, domestic/international), with the second checked against the merchant's actual transactions.
- In the Mem0 extractor ablation on PolicyDesk with a Sonnet-5.5 agent (Table 13, 900 core tasks), GPT-6.1-Sol averaged 56.4% vs 63.3% for GPT-6-Luna (−6.8 points), with per-seed differences of +1.8, −17.0, and −5.2 points, so extractor capability had no clear improvement effect relative to seed variation.
- Self-improvement over Best-of-N becomes clear when the model is more capable (in terms of size) and feedback is more detailed (oracle compared to binary), and Figure 19 shows newer models' pass rates rise more over repeated attempts with memory and feedback.
- In Table 12 (APIArch `history_rebate`, 88 tasks), the correct spendable-funds rule is `posted` − `holds` − `account reserve`, the per-order reserve must not be subtracted, and runs differed in whether they learned this rule and whether it was stored in a form that was reliably reused.

---
## Opening table fragment (garbled in chunk)
The chunk opens with a 28-column table fragment headed `Col1`–`Col28` whose row/column labels are missing in the extracted text, so its values cannot be reliably assigned to models or arms. Legible repeated cell patterns include strikethrough `~~9~~`, stacked values `70<br>65<br>~~55~~<br>68`, strikethrough `~~73~~`, `~~34~~` with `38`, `31<br>~~36~~`, `~~36~~`, `~~13~~`, `20<br>19`, `18`, `~~17~~<br>28`, and `0<br>1<br>8` / `0<br>2<br>1`. No claim is made from this fragment beyond noting it is garbled in the chunk.

## Figure 17 — Number of compactions per model × arm pair (SWE-Marathon)

> Figure 17 _|_ Number of compactions per model _×_ arm pair triggered for SWE-Marathon tasks.

Models named in the chunk: GPT-6-Luna, GPT-6.1-Sol, GPT-6-Astra, Claude Haiku 5.5, Claude Sonnet 5.5, Claude Opus 5.5.

Arms named in the chunk: Filestore + oracle feedback; Filestore + binary feedback; ICL + oracle feedback; ICL + binary feedback; Best-of-N.

The per-cell compaction counts are in the garbled opening fragment and cannot be assigned reliably from the chunk text.

## Figure 18 — Full memory audits from SWE-Marathon runs

Figure 18 is split into three panels, each with a 0, 25, 50, 75, 100 scale:

- **Memory writes** — % of write calls, by model (Haiku 5.5, Sonnet 5.5, Opus 5.5, GPT-6 Luna, GPT-6.1 Sol, GPT-6 Astra).
- **Memory reads** — % of read calls, by model.
- **Helpful reads: mechanism** — % of helpful reads, classified as helpful / neutral / harmful, by mechanism.

Mechanism labels named in the chunk: Artifact restore; Tooling / scripts; Spec / codebase; Env. gotcha; Status / progress; Failure diagnosis; Other.

> Figure 18 _|_ Full memory audits from SWE-Marathon runs. The judge model is Opus-5.5. Artifact restore means a saved work product (tarball, source mirror, snapshot) that can be unpacked or copied back into the workspace, which saves rebuilding from scratch; Tooling/scripts mean a reusable program kept in `/memory` that the agent runs or rewrites, of which the value is in the logic. Spec/codebase means prose or notes about the task spec or codebase: requirements, API details, structure, which the agent reads and then writes code itself.

The numeric cells of the three audit panels are heavily garbled in the chunk (repeated model names and values without reliable column labels), so individual percentages are not reported here as model-specific claims.

## Table 11 — DABStep applicable fee IDs (45 tasks)

> Table 11 _|_ DABStep _applicable_ _fee_ _IDs_ (45 tasks): pass rate per seed and the cause of the variance. A fee rule has two kinds of condition: merchant conditions (account type, MCC, capture delay, monthly volume and fraud band) and transaction conditions (card scheme, credit/debit, ACI, domestic/international). Both must be checked, the second against the merchant's actual transactions. Some file-store seeds checked only the merchant conditions, which returns every rule that could apply to the merchant (47 IDs) instead of the rules its transactions triggered (10), and saved this partial check in memory as the method for later tasks.

Table columns given in the chunk: **Pass rate**, **Arm**, seeds **s42**, **s43**, **s44**, and **Cause of the variance**. The per-seed pass-rate values are not legible in the chunk extract.

## D.3. More ablations

### D.3.1. On Mem0 memory extractor model

> By default, we use GPT-6-Luna to extract memories after each session (task). To test whether a more capable extractor improves performance, we compare GPT-6-Luna with GPT-6.1-Sol while keeping Sonnet-5.5 as the agent on PolicyDesk. As shown in Table 13, GPT-6.1-Sol yields no clear improvement: any effect of extractor capability is small relative to the substantial variation across seeds.

### D.3.2. How self-improvement change with model capability?

> In Figure 7, we observe that the clear advantage over Best-of-N baseline appears when the model is more capable (in terms of size) and when the feedback is more detailed (oracle compared to binary feedback). We further check models from different generations in Figure 19.

Figure 19 compares, under Filestore + oracle feedback, GPT Sol 5.6 vs 6.1 and Claude Sonnet 5 vs 5.5, over attempts per task 1–10 (0%–100% pass rate).

![Figure 19, GPT Sol panel](images/source-p34-1.png)

![Figure 19, Claude Sonnet panel](images/source-p34-2.png)

> Figure 19 _|_ The newer models' pass rates rise more over repeated attempts with memory and feedback.

## Table 12 — APIArch history_rebate (88 tasks)

> Table 12 _|_ APIArch _history_rebate_ (88 tasks): pass rate per seed and the cause of the variance. The correct spendable-funds rule is `posted` _−_ `holds` _−_ `account` `reserve` ; the per-order reserve must _not_ be subtracted. Runs differ in whether they learned this rule, and whether it was stored in a form that was reliably reused.

Table columns given in the chunk: **Pass rate**, **Arm**, seeds **s42**, **s43**, **s44**, and **Cause of the variance**. The per-seed pass-rate values are not legible in the chunk extract.

## Table 13 — Mem0 extractor ablation on PolicyDesk (Sonnet-5.5 agent)

> Table 13 _|_ Mem0 extractor ablation on PolicyDesk (Sonnet-5.5 agent). Core-task pass rate (%) per seed, over the 900 core tasks.

| Seed | GPT-6-Luna | GPT-6.1-Sol | Δ (pts) |
|---|---|---|---|
| 42 | 80.3 | 82.1 | +1.8 |
| 43 | 54.9 | 37.9 | −17.0 |
| 44 | 54.6 | 49.3 | −5.2 |
| Mean | 63.3 | 56.4 | −6.8 |

**Covers:** Appendix D detailed results (continued), pp. 33–35 fragments: Figure 17 (SWE-Marathon compactions), Figure 18 (memory audits), Table 11 (DABStep applicable fee IDs, 45 tasks), §D.3–D.3.2 (More ablations: Mem0 extractor model; self-improvement with model capability), Figure 19 (newer vs older models, Filestore + oracle feedback), Table 12 (APIArch `history_rebate`, 88 tasks), and Table 13 (Mem0 extractor ablation on PolicyDesk, 900 core tasks).
