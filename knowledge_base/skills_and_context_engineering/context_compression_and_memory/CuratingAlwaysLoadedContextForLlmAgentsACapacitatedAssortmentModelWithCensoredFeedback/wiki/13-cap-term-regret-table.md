[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Table 6: Regret Experiment Cap-Term Regret
**In one sentence:** Table 6 reports ETC-m's cap-term regret normalized by the lower bound (∆L/2)(nm − 1), with the plan's upper limit in parentheses, showing ratios around 4–5 that fall as N grows and confirming the ratio does not depend on L.
## Key points
- The reported quantity is cap-term regret of ETC-m divided by the lower bound (∆L/2)(nm − 1).
- The parenthesized value in each cell is the plan's upper limit 4(∆max /∆)(1 + m(1 + nB /s)/(2N)).
- The ratio does not depend on L.
- Cells with N < 4m are outside the call and are marked "N < 4m".
- At N=16, the ratios are 4.35 (plan limit 7.77) for m=2 and 4.83 (plan limit 8.05) for m=4.
- At N=64, the ratios are 4.13 (5.39) for m=2, 4.26 (5.46) for m=4, 4.57 (5.61) for m=8, and 5.38 (5.90) for m=16.
- At N=256, the ratios decline to 4.08 (4.80) for m=2, 4.15 (4.82) for m=4, 4.32 (4.85) for m=8, and 4.66 (4.93) for m=16.
---
## Table definition
**Covers:** Table 6 caption and normalization

Table 6 is described verbatim as:

> "Table 6: Regret experiment: cap-term regret of ETC-m over the lower bound (∆L/2)(nm − 1), with the plan's upper limit 4(∆max /∆)(1 + m(1 + nB /s)/(2N )) in parentheses. The ratio does not depend on L. Cells with N < 4m are outside the call."

## Table values
**Covers:** Table 6 cells for N = 16–256 and m = 2–16

| N | m=2 | m=4 | m=8 | m=16 |
|---|---|---|---|---|
| 16 | 4.35 (7.77) | 4.83 (8.05) | N < 4m | N < 4m |
| 32 | 4.20 (6.18) | 4.42 (6.33) | 5.02 (6.61) | N < 4m |
| 64 | 4.13 (5.39) | 4.26 (5.46) | 4.57 (5.61) | 5.38 (5.90) |
| 128 | 4.09 (5.00) | 4.19 (5.03) | 4.40 (5.10) | 4.87 (5.25) |
| 256 | 4.08 (4.80) | 4.15 (4.82) | 4.32 (4.85) | 4.66 (4.93) |
