> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Outcome & Shared-Context Writeback
**In one sentence:** §4 reports that an isolated-replay artifact blocked pre-merge — thus causing zero post-merge rollbacks on `Slime` — was converted into a verified autograd guard contributing to a 1.40× step / 1.53× non-env 6-merge paired whole-step speedup and to the 10-merge stack's 6.58× Megatron actor replay.
## Key points
- An isolated-replay artifact was blocked pre-merge, so there were zero post-merge rollbacks on `Slime`.
- That artifact was converted into a verified autograd guard.
- The verified autograd guard contributed to the 6-merge paired whole-step speedup of 1.40× step.
- The same 6-merge paired whole-step result is reported as 1.53× non-env.
- The guard also contributed to the 10-merge stack's 6.58× Megatron actor replay speedup.
- Megatron actor replay time fell from 118.1 s to 17.94 s in the reported 6.58× result.
- Peak VRAM fell from 70.4 GiB to 45.8 GiB, a −24.6 GiB change, in that replay result.
- The sentence also reports a 2,928.2 s whole-step figure alongside the 10-merge stack results.
---
## 4. Outcome & Shared-Context Writeback: Converted

> **4.** **Outcome** **&** **Shared-Context** **Writeback:** Converted an isolated-replay artifact (blocked pre-merge, thus zero post-merge rollbacks on `Slime`) into a verified autograd guard contributing to the 6-merge paired whole-step speedup (1.40× step / 1.53× non-env) and the 10-merge stack's 6.58× Megatron actor replay (118.1→17.94 s, peak VRAM 70.4→45.8 GiB, −24.6 GiB) and 2,928.2 s whole-step.

### Reported numbers

| Measure | Value as reported |
|---|---|
| Rollbacks on `Slime` | Zero post-merge rollbacks; the artifact was blocked pre-merge |
| 6-merge paired whole-step speedup | 1.40× step / 1.53× non-env |
| 10-merge stack Megatron actor replay speedup | 6.58× |
| Megatron actor replay time | 118.1 → 17.94 s |
| Peak VRAM | 70.4 → 45.8 GiB (−24.6 GiB) |
| Whole-step figure reported in the same sentence | 2,928.2 s |

The chunk is a single closing paragraph ending with the page number “28”; no additional mechanism detail, table, or figure is present in it beyond the verified autograd guard and the numbers above.

**Covers:** §4 Outcome & Shared-Context Writeback (closing appendix note)
