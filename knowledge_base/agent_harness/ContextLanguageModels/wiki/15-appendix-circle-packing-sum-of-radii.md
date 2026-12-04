> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Appendix: Sum-of-radii results (Figure 18)

**In one sentence:** This chunk is mostly garbled axis text from Figure 18 (best-so-far score versus scored attempts on four open optimization problems with Claude 4.6 Sonnet at a 32K context limit), plus a short trailing passage comparing CLM, CLM with subagents and summarization at 128K.

## Key points
- The chunk is largely OCR debris from a four-panel figure; the plotted curves cannot be recovered from it.
- Figure 18 plots best-so-far score against evaluator-scored attempts on four open optimization problems.
- All runs use Claude 4.6 Sonnet with a 32K context limit and stop after 100 attempts or five hours.
- Lines show the best score so far, dots show individual scored candidates, and insets show the final-score range.
- Panels: (a) Circle packing (↑), (b) Min-max/min-dist (↑), (c) Erdős min-overlap (↓), (d) Heilbronn triangle (↑). The arrows show whether higher or lower is better.
- Surviving tick labels include 0, 50, 100 on the attempts axis, and values such as 0.0770, 0.030, 0.02, 0.01 and 0.00; they are not tied to specific curves.
- A trailing fragment (from a different passage) says two runs with subagents end within 0.4 points of each other (44.2 and 44.6).
- At 128K, CLM with subagents reaches 50.2, versus 47.3 for CLM and 47.8 for summarization, using 219, 142 and 222 prefix-reuse PFLOPs per trial.

---

## Figure 18 caption
> "Best-so-far score versus evaluator-scored attempts on four open optimization problems. All runs use Claude 4.6 Sonnet with a 32K context limit and stop after 100 attempts or five hours. Lines show the best score so far, dots individual scored candidates, and insets the final-score range."

| Panel | Problem | Direction |
|---|---|---|
| (a) | Circle packing | ↑ |
| (b) | Min-max/min-dist | ↑ |
| (c) | Erdős min-overlap | ↓ |
| (d) | Heilbronn triangle | ↑ |

The y-axis label of the first panel reads "Sum of radii (↑)". The x-axis of every panel is "Scored attempts".

## Surviving numeric fragments
Overlapping tick labels in the extraction: 0.5, 0.4, 0.00, 0.01, 0.02, 0.030, 0.0770, 2.5, and x ticks 0, 50, 100. Their mapping to panels is not recoverable.

## Trailing text (128K comparison)
"subagents end within 0.4 points of each other (44.2 and 44.6). At 128K, CLM with subagents reaches 50.2, compared with 47.3 for CLM and 47.8 for summarization, using 219, 142 and 222 prefix-reuse PFLOPs per trial."

| Method (128K) | Score | Prefix-reuse PFLOPs per trial |
|---|---|---|
| CLM with subagents | 50.2 | 219 |
| CLM | 47.3 | 142 |
| Summarization | 47.8 | 222 |

The chunk does not say which benchmark these scores belong to.

**Covers:** Figure 18 (appendix, sum-of-radii and three other optimization problems) and the following 128K comparison sentence.
