[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Table 5: Per-model decomposition of ∆
**In one sentence:** Table 5 decomposes ∆ (Definition 9) into ∆ctx and ∆shd (Eq. 10) per model, showing ∆shd dominates for Haiku 4.5 with a CI excluding zero at the largest library, while ∆ctx matches or exceeds ∆shd for Sonnet 4.6 but without statistical power to distinguish from zero.
## Key points
- Table 5 decomposes ∆ (Definition 9) into ∆ctx and ∆shd (Eq. 10), with ∆ctx + ∆shd = ∆ on every point estimate.
- Estimates use 95% joint two-stage clustered-bootstrap CIs with 2,000 trials and random seed 42; bold marks CIs excluding zero.
- For Haiku 4.5 at |S|=52: ∆ctx .09 [−.10, .27], ∆shd .02 [−.04, .07], ∆ .10 [−.08, .28].
- For Haiku 4.5 at |S|=102: ∆ctx .15 [−.04, .34], ∆shd .07 [.00, .16], ∆ .22 [.05, .39].
- For Haiku 4.5 at |S|=202: ∆ctx .09 [−.18, .36], ∆shd .17 [.02, .37], ∆ .26 [.09, .43], with ∆shd dominating and its CI excluding zero at this largest library.
- For Sonnet 4.6: |S|=52 gives .05 [−.22, .33] / .01 [−.07, .10] / .06 [−.21, .33]; |S|=102 gives .03 [−.23, .30] / .02 [−.06, .10] / .05 [−.21, .31]; |S|=202 gives .11 [−.16, .40] / .04 [−.04, .15] / .15 [−.11, .41].
- For Sonnet 4.6, ∆ctx matches or exceeds ∆shd at every library size, but the chunk states there is not necessary statistical power to distinguish from zero.
- Pooled estimates appear in Table 1, not in Table 5.
---
## Table 5 estimates
**Covers:** Table 5: Per-model decomposition of ∆ (Definition 9) into ∆ctx and ∆shd (Eq. 10)

| View | \|S\| | ∆ctx | ∆shd | ∆ |
|---|---|---|---|---|
| Haiku 4.5 | 52 | .09 [−.10, .27] | .02 [−.04, .07] | .10 [−.08, .28] |
| Haiku 4.5 | 102 | .15 [−.04, .34] | .07 [.00, .16] | .22 [.05, .39] |
| Haiku 4.5 | 202 | .09 [−.18, .36] | .17 [.02, .37] | .26 [.09, .43] |
| Sonnet 4.6 | 52 | .05 [−.22, .33] | .01 [−.07, .10] | .06 [−.21, .33] |
| Sonnet 4.6 | 102 | .03 [−.23, .30] | .02 [−.06, .10] | .05 [−.21, .31] |
| Sonnet 4.6 | 202 | .11 [−.16, .40] | .04 [−.04, .15] | .15 [−.11, .41] |

Method notes from the chunk: "95% joint two-stage clustered-bootstrap CIs (2,000 trials, random seed is 42). ∆ctx + ∆shd = ∆ on every point estimate. Bold marks CIs excluding zero. Pooled estimates appear in Table 1."

## Per-model breakdown interpretation
**Covers:** Table 5 presents the estimates on both effects with a per-model breakdown

Verbatim finding: "For Haiku, ∆shd dominates and its CI excludes zero at the largest library, whereas for Sonnet, ∆ctx matches or exceeds ∆shd at every size, but we do not have necessary statistical power to distinguish from zero."
