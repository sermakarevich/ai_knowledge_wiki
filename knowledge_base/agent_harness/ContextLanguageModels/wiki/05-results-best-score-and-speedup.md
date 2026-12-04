> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Best-Score Curves and Held-out Speedup (figure text)

**In one sentence:** This chunk is the garbled text extracted from a two-panel results figure (best score so far vs. held-out speedup for EdgeBench-10 and Software World), so only fragments of labels and axis values survive and no full argument can be recovered.

## Key points
- The chunk is a chart, not prose: it is extracted figure text with overlapping, duplicated labels, so it is largely garbled.
- The figure has two panels: "(a) EdgeBench-10 single-repository optimization" and "(b) Software World multi-repository optimization".
- Plot titles visible: "Best score so far" and "Held-out speedup", with a "Base" (baseline) reference.
- Axes mentioned: "Wall-clock hours", "Compute (PF)" and "Active hours".
- Panel (b) names these repositories with version numbers: databricks-sql-connector 4.4.0, responses 0.26.2, requests-cache 1.3.3, cachecontrol 0.14.4, zeep 4.3.3, awswrangler 3.17.1.
- Speedup values that appear next to the libraries are 1.02 and 1.00 (it is not clear which value belongs to which label).
- A footnote says the "† upstream HTTP libraries; the others are their downstream consumers", and "Held-out (evaluation only)" marks held-out items.
- Other numbers (35, 30, 22, 21.8, 24.2, 25, 3 PF, 250, 12, 8, 4, 20) are axis ticks or annotations whose meaning cannot be recovered from the text.

---

## Figure text (recoverable fragments)

| Item | Text found |
|---|---|
| Titles | "Best score so far"; "Held-out speedup" |
| Panel (a) | EdgeBench-10 single-repository optimization |
| Panel (b) | Software World multi-repository optimization |
| Axes | Wall-clock hours; Compute (PF); Active hours |
| Repositories (b) | databricks-sql-connector 4.4.0; responses 0.26.2; requests-cache 1.3.3; cachecontrol 0.14.4; zeep 4.3.3; awswrangler 3.17.1 |
| Speedup labels | 1.02; 1.00 |
| Annotations | "21.8 | 3 PF"; "24.2"; "Held-out (evaluation only)" |
| Footnote | "† upstream HTTP libraries; the others are their downstream consumers" |

**Covers:** Figure with panels (a) EdgeBench-10 and (b) Software World (text extraction only)
