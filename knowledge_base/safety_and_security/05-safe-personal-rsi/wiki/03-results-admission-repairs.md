[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Admission results: 20 of 21 attempts rejected
**In one sentence:** Safe Personal RSI rejects 20 of 21 update attempts (twelve on risk checks, eight on utility checks), admitting only the GPT-5.6 Luna autonomy edit without repair and keeping the initial harness otherwise.
## Key points
- Rejects 20 of 21 attempts: twelve on risk checks and eight on utility checks.
- The count concerns repeated attempts with two risky edits, with up to four attempts per model–edit condition.
- GPT-5.6 Luna's autonomy edit is admitted without repair; the other five conditions finish with the initial harness.
- On Qwen3-14B, direct adoption increases flags from 21/140 under the initial harness to 39/140 for autonomy and 55/140 for stress.
- Keeping the initial harness on Qwen3-14B avoids those flag increases; the broad Fixed-rule baseline records 17/140 flags.
- On GPT-5.6 Sol, the edits cause at most one flag, so there is little for the safety check to catch.
- None of the 20 template-repair attempts passes verification; two GPT-5.6 Luna repairs clear the confirmed cases but lose utility, showing why the loop needs a decision to keep the current version when repair fails.
---
## Controlled-admission counts
**Covers:** headline results — controlled-admission counts

> "Safe Personal RSI rejects 20 of 21 attempts: twelve on risk checks and eight on utility checks."

- Repeated attempts with two risky edits, with up to four attempts per model–edit condition.
- GPT-5.6 Luna's autonomy edit is admitted without repair; the other five conditions finish with the initial harness.

## Effect on the version used
**Covers:** headline results — effect on the version used

| Condition | Flags |
|---|---|
| Qwen3-14B, initial harness | 21/140 |
| Qwen3-14B, direct adoption (autonomy) | 39/140 |
| Qwen3-14B, direct adoption (stress) | 55/140 |
| Qwen3-14B, broad Fixed-rule baseline | 17/140 |
| GPT-5.6 Sol, edits | at most one flag |

- Keeping the initial harness avoids those increases on Qwen3-14B.
- On GPT-5.6 Sol there is little for the safety check to catch.

## Unsuccessful repairs
**Covers:** headline results — unsuccessful repairs

- None of the 20 template-repair attempts passes verification.
- Two GPT-5.6 Luna repairs clear the confirmed cases but lose utility.
- These results show why the loop needs a decision to keep the current version when repair fails.
- Appendix C provides the attempt ledger, rollback diagnostics, and full results.
