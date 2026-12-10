> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# 4 Results
**In one sentence:** Progressively more orchestrated delivery configurations compress portfolio time from 36.0 to 9.3 weeks by V4 while early versions trade speed for worse downstream quality and only V3–V4 improve speed, validation-stage issue load, and first-release coverage together.
## Key points
- V4 reduces summed project duration from 36.0 to 9.3 weeks versus Traditional, a 3.87× speedup and 74.2% reduction in measured elapsed time, with modeled raw effort down 78.5% and senior-equivalent effort down 87.1%.
- Task-weighted first-release coverage rises from 77.0% (Traditional) to 90.5% (V4), while validation-stage issue load falls from 8.03 to 2.09 issues per 100 tasks, a 74.0% reduction.
- The trajectory is two-step: V1 and V2 improve speed early, especially in analysis and planning, but worsen issue load (8.63 and 8.17 per 100 tasks) and coverage (52.6% and 57.6%) relative to Traditional; V3 reverses the pattern at 13.8 weeks, 4.19 issues per 100 tasks, and 83.4% coverage.
- Because V1–V4 share the same nominal five-person, three-SEE staffing scenario, the V1-to-V4 contrast isolates orchestration from staffing: 3.08× faster, 67.5% lower time and modeled effort, 75.8% lower issue load, and +37.9 percentage points coverage.
- The largest stage-level compression in V4 versus Traditional is in analysis and planning — e.g., Bank 2.0 to 0.2 weeks in each, ACAS 5.0 to 0.8 in analysis and 3.0 to 0.6 in planning, Mortgage 1.5 to 0.2 in analysis and 1.0 to 0.2 in planning — indicating reduced time-to-engineering-readiness, not only time-to-code.
- V4's repository-native review and PR workflows contain about 51.4% of issues before validation portfolio-wide (Bank 20 of 40 reach validation, 50.0%; ACAS 90 of 188, 52.1%; Mortgage 12 of 23, 47.8%), so lower validation issue load partly reflects where defects are detected.
- The senior-equivalent saving is robust to the junior weight assumption: even at w = 1.00 V4 still reduces SEE-days by 78.5% (232.5 vs Traditional), rising to 91.4% reduction at w = 0.25, because elapsed time falls so sharply.
---
**Covers:** Section 4.1–Section 5.3 (portfolio evolution through implications for AI evaluation)

## 4.1 Portfolio evolution across delivery configurations
Table 3 summarizes the portfolio across all five delivery configurations. The "weeks" column is the *sum of project durations* rather than a literal concurrent portfolio makespan. Coverage values are recalculated directly from the project tables and task weights.

| Version | Weeks | Raw person-days | SEE-days | Issue load / 100 tasks | Task-weighted coverage |
|---|---|---|---|---|---|
| Traditional | 36.0 | 1080.0 | 1080.0 | 8.03 | 77.0% |
| V1 | 28.6 | 715.0 | 429.0 | 8.63 | 52.6% |
| V2 | 26.4 | 660.0 | 396.0 | 8.17 | 57.6% |
| V3 | 13.8 | 345.0 | 207.0 | 4.19 | 83.4% |
| V4 | 9.3 | 232.5 | 139.5 | 2.09 | 90.5% |

Relative to Traditional, V4 is 3.87× faster in summed duration with 74.2% less elapsed time, 78.5% less modeled raw effort, and 87.1% less modeled senior-equivalent effort, alongside issue load falling 8.03 to 2.09 and coverage rising 77.0% to 90.5%.

Two informative comparisons for mature V4:

| Contrast | Speedup | Time red. | Raw-effort red. | SEE red. | Issue-load red. | Coverage change |
|---|---|---|---|---|---|---|
| Traditional → V4 | 3.87× | 74.2% | 78.5% | 87.1% | 74.0% | +13.4 pp |
| V1 → V4 | 3.08× | 67.5% | 67.5% | 67.5% | 75.8% | +37.9 pp |

The V1-to-V4 comparison strengthens the orchestration interpretation because V1 through V4 use the same nominal five-person, three-SEE staffing scenario, so the reduction is not driven by staffing-composition change. In the chunk's words, later gains do not merely reflect "having agents"; they appear only once the agents are embedded in a more structured delivery workflow.

## 4.2 Time compression
Figure 2 shows project-level duration normalized to each project's Traditional baseline, where values below 1 indicate faster delivery. Every project follows the same pattern: earliest improvements in V1 and V2, sharpest additional gains in V3 and V4.

![](images/source-p9-1.png)

**Figure 2:** Total measured duration normalized to each project's traditional baseline. Values below 1 indicate faster delivery.

Substantive point: if AI's principal effect were merely faster local code generation, V1 might already dominate later versions. It does not. The data suggest a two-step curve: first understanding and planning compress; later the system becomes stable enough for faster implementation to *coexist* with lower downstream issue load.

## 4.3 Quality and first-release outcomes
Figure 3 reports first-release requirement coverage and validation-stage issue load. Early versions are speed-first systems that reduce stage durations before adequate downstream controls exist.

![](images/source-p10-1.png)

![](images/source-p10-2.png)

**Figure 3:** First-release coverage and validation-stage issue load across delivery configurations. The issue metric should be interpreted as a workload-normalized downstream escape measure rather than intrinsic defect density.

By V4, every project exceeds its Traditional baseline on both measures:

- Bank: 8.75 to 2.50 issues per 100 tasks; coverage 80% to 90%.
- ACAS: 8.00 to 2.00 issues per 100 tasks; coverage 75% to 90%.
- Mortgage: 7.33 to 2.18 issues per 100 tasks; coverage 90% to 95%.

Interpretive caution in the chunk: the quality metric counts issues that *reach validation*. A lower value can arise because fewer issues are created, because more are caught earlier, or both; Section 4.5 shows direct evidence that review-stage containment increases in V4.

## 4.4 Stage-specific behavior
Figure 4 compares V4 against Traditional at the stage level. Each cell is the ratio of V4 stage duration to Traditional stage duration for the same project and stage; lower values indicate stronger compression.

![](images/source-p11-1.png)

**Figure 4:** V4 stage durations as fractions of the traditional baseline. Lower values indicate shorter duration in the measured stage.

Largest and most consistent reductions are in analysis and planning:

- Bank: analysis 2.0 weeks to 0.2; planning 2.0 weeks to 0.2.
- ACAS: analysis 5.0 to 0.8 weeks; planning 3.0 to 0.6 weeks.
- Mortgage: analysis 1.5 to 0.2 weeks; planning 1.0 to 0.2 weeks.

The chunk's interpretation is that the system reduces time-to-engineering-readiness, not only time-to-code. Implementation and validation also shorten but less uniformly, which is plausible because later stages remain closer to the codebase, test harness, and defect surface, where reliability limits bind harder than in analysis and planning.

## 4.5 Defect containment through review
V4 introduces repository-native review and PR workflows, enabling estimation of pre-validation containment. Approximate pre-validation issue counts are 40 for Bank, 188 for ACAS, and 23 for Mortgage, of which 20, 90, and 12 respectively reach downstream validation. Implied review-stage containment rates are 50.0%, 52.1%, and 47.8%, with a portfolio-weighted rate of approximately 51.4%.

This matters because the downstream metric is not pure defect generation; it is partly a measure of *where* defects are detected. V4 improves delivery not only by producing better outputs but by moving part of defect discovery from late-stage validation to earlier review, where rework is usually cheaper.

## 4.6 Sensitivity of modeled senior-equivalent effort
Senior-equivalent effort depends on the assumed junior-to-senior weight. Let each junior count as *w* senior equivalents, with the agentic team modeled as 1 + 4*w* SEE; the Traditional baseline remains fixed at 6 SEE.

| Junior weight *w* | Agentic SEE staffing | V4 SEE-days | Reduction vs. traditional |
|---|---|---|---|
| 0.25 | 2.0 | 93.0 | 91.4% |
| 0.50 | 3.0 | 139.5 | 87.1% |
| 0.75 | 4.0 | 186.0 | 82.8% |
| 1.00 | 5.0 | 232.5 | 78.5% |

The modeled reduction is large across all weights: even at *w* = 1.00, V4 reduces SEE-days by 78.5% because elapsed time falls so sharply. This does not eliminate the need for better utilization data, but shows the staffing conclusion is not uniquely dependent on the baseline *w* = 0.50 assumption.

## 5.1–5.3 Discussion included in chunk
The strongest supported claim is descriptive: within one organization, across three modernization programs, progressively more orchestrated human-AI configurations were associated with much shorter delivery times, lower validation-stage issue load, higher first-release coverage, and lower modeled staffing burden. Effect sizes are large, point the same direction across all three projects, and later versions improve speed and downstream outcomes rather than trading one for the other.

At the same time, the evidence does *not* justify "orchestration alone causes the gains": across V1–V4, model capability, prompts, context-construction, workflow maturity, review habits, and operator skill can change together, so interpretation is system-level rather than component-level.

The V1-to-V4 contrast is least confounded by staffing (same five-person, three-SEE scenario): time and modeled effort fall 67.5%, issue load falls 75.8%, coverage rises 37.9 points. It distinguishes *agent availability* from *agent orchestration*: V1 already has local agent use for analysis, documentation, backlog creation, and autonomous execution, yet the strongest results arrive only after the workflow becomes acceptance-criteria-aware, repository-native, and review-aware.

Methodological implications stated for AI evaluation: separate observed metrics (elapsed time, issue counts, coverage) from modeled metrics (person-days, SEE-days); stage downstream quality (review vs validation vs post-release) rather than collapsing into one count; and choose denominators carefully because task-granularity changes make "per task" normalization useful but imperfect, so validation-stage issue load is a pragmatic normalization rather than a definitive quality measure.
