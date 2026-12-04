> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Skill Design Factors, Failure Modes, and Confidence Intervals (chunk labeled cyber/industrial catalog)
**In one sentence:** This chunk does not contain the planned cyber/industrial catalog entries and instead contains garbled Figure 13 plus Appendices F–I showing that 1–3 compact/standard Skills give the largest gains (+18.0 to +21.5 pp), ≥4 Skills and comprehensive prose show diminishing returns, and Skills hurt via three repeatable failure patterns.
## Key points
- Figure 13 plots per-task Skills uplift (with-Skills minus without-Skills), with blue cells for positive uplift and red for negative, and states the majority of cells are blue confirming broad Skill benefit.
- Skill Quantity (Table 8, 87-task 18-configuration aggregate, fixed three-trial denominator): 1 Skill (N=23) goes 32.2% to 50.2% (+18.0); 2–3 Skills (N=43) goes 34.4% to 53.4% (+19.0); ≥4 Skills (N=21) goes 34.8% to 44.9% (+10.1), consistent with cognitive overhead and conflicting guidance.
- Skill Complexity (Table 9, total SKILL.md text size with 25th/50th/95th percentile cutpoints): Compact (N=22) 37.6% to 56.6% (+19.0); Standard (N=22) 19.8% to 41.2% (+21.5); Detailed (N=38) 39.3% to 53.8% (+14.5); Comprehensive (N=5) 39.3% to 40.0% (+0.7), so focused documentation outperforms comprehensive prose.
- Pattern A (heavyweight pipeline crowds out simpler execution): adaptive-cruise-control (−5.6 pp), r2r-mpc-control (−5.6 pp), dynamic-object-aware-egomotion (−1.9 pp); implication is authors should mark optional steps and supply a fast path.
- Pattern B (Skill activation displaces a stronger native strategy): exam-block-sequencing (−7.4 pp), econ-detrending-correlation (−5.6 pp), python-scala-translation (−1.9 pp); implication is Skills should include applicability boundaries, not just preferred procedures.
- Pattern C (Skill points the agent at a solver it cannot debug): suricata-custom-exfil (−7.4 pp), mars-clouds-clustering (−5.6 pp), fix-erlang-ssh-cve (−3.7 pp); implication is Skills should provide debugging fallbacks and validation checks.
- Author-pattern audit on the 10 highest-Δ tasks (mean +67.0 pp) yields five patterns: (1) ship an executable script with calibrated defaults; (2) name the canonical data source and parsing quirk; (3) encode the exact file-format constraint the verifier inspects; (4) surface the algorithmic invariant the verifier asserts; (5) make the Skill description/frontmatter task-specific for first-scan matching.
---
## Figure 13: Skills uplift per task
The y-axis task labels are garbled in extraction but include `fix-druid-loophole-cve [Cyber]`, `setup-fuzzing-py [Cyber]`, `energy-ac-optimal-power-flow [Industrial]`, `adaptive-cruise-control [Industrial]`, `financial-modeling-qa [Finance]`, `fix-build-google-auto [SW]`, and others through `xlsx-recover-data [Finance]`; the x-axis lists model–harness configurations sorted by Curated-Skills score.

Verbatim caption:

> "Figure 13: Skills uplift per task (with Skills − without Skills). Blue cells indicate positive uplift; red cells indicate tasks where Skills hurt performance. The majority of cells are blue, confirming broad Skill benefit. A small number of tasks show negative delta for specific models."

## F Skill Design Factors
Verbatim scope:

> "We expand on the design ablations summarized in Finding 5 (§5). All numbers use the latest 87-task, 18-configuration aggregate with the same fixed three-trial denominator as Table 2."

### F.1 Skill Quantity
Verbatim claim:

> "Table 8: Pass rates by number of Skills attached to a task. One to three Skills remain strongest; ≥ 4 Skills introduces diminishing returns consistent with cognitive overhead and conflicting guidance."

| Skills Count | N tasks | No Skills | With Skills | ∆abs |
|---|---|---|---|---|
| 1 | 23 | 32.2% | 50.2% | +18.0 |
| 2–3 | 43 | 34.4% | 53.4% | +19.0 |
| ≥4 | 21 | 34.8% | 44.9% | +10.1 |

### F.2 Skill Complexity
Verbatim claim:

> "Table 9: Pass rates by Skill documentation length. Buckets use total SKILL.md text size with 25th, 50th, and 95th percentile cutpoints. Focused documentation outperforms comprehensive prose."

| Complexity | N tasks | No Skills | With Skills | ∆abs |
|---|---|---|---|---|
| Compact | 22 | 37.6% | 56.6% | +19.0 |
| Standard | 22 | 19.8% | 41.2% | +21.5 |
| Detailed | 38 | 39.3% | 53.8% | +14.5 |
| Comprehensive | 5 | 39.3% | 40.0% | +0.7 |

### F.3 Failure Modes when Skills Hurt
Verbatim intro:

> "We audited paired (with-Skills, no-Skills) trajectories on tasks with negative deltas. The latest aggregate changes the task ordering, but the same three repeatable patterns remain:"

- Pattern A: heavyweight pipeline crowds out simpler execution. Tasks: `adaptive-cruise-control (−5.6 pp)`, `r2r-mpc-control (−5.6 pp)`, `dynamic-object-aware-egomotion (−1.9 pp)`. Mechanism: "The Skill points agents toward more principled but heavier optimization workflows, which can crowd out a simpler path to a valid answer." Implication: "authors should mark optional steps and supply a fast path."
- Pattern B: Skill activation displaces a stronger native strategy. Tasks: `exam-block-sequencing (−7.4 pp)`, `econ-detrending-correlation (−5.6 pp)`, `python-scala-translation (−1.9 pp)`. Mechanism: "A generic recipe can suppress a stronger direct coding or debugging strategy." Implication: "Skills should include applicability boundaries, not just preferred procedures."
- Pattern C: Skill points the agent at a solver it can't debug. Tasks: `suricata-custom-exfil (−7.4 pp)`, `mars-clouds-clustering (−5.6 pp)`, `fix-erlang-ssh-cve (−3.7 pp)`. Mechanism: "When a Skill mandates a brittle framework or schema, agents inherit a steeper debug surface and can fail before the model reaches a correct artifact." Implication: "Skills should provide debugging fallbacks and validation checks."

### F.4 Skill-Author Patterns Audit
Verbatim with line-break artifacts preserved in meaning:

> "We audited paired trajectories (with-Skills vs. no-Skills) on the 10 highest-∆ tasks (Top-10 in §5, mean +67.0 pp) to extract concrete authoring patterns. The five patterns summarized in §6's "Implications for Skill authoring" paragraph are: (1) ship an executable script with calibrated defaults rather than only describing the algorithm (llm-prefix-cache-replay, sec-financial-report); (2) name the canonical data source and parsing quirk (flood-risk-analysis, dapt-intrusion-detection); (3) encode the exact file-format constraint the verifier inspects (threejs-structure-parser); (4) surface the algorithmic invariant the verifier asserts (protein-expression-analysis, earthquake-plate-calculation, manufacturing-fjsp-optimization); (5) make the Skill's description: frontmatter so task-specific that the agent matches it on the first scan. Each pattern is grounded in paired trajectory excerpts, available alongside the released trajectories."

## G Confidence Interval Calculation
Verbatim method:

> "For the main result bars in Figure 1 and the Skill Invocation Rate plot in Figure 5, we compute 95% binomial (Wald) confidence intervals as 1.96 p(1 − p)/n, where p is the corresponding rate and n is the selected public result-file count for that model–harness cell. Resolution-rate intervals are plotted as slightly offset circles within each stacked bar; invocation intervals are plotted as black diamonds with vertical ranges. Normalized gain is reported as a point estimate."

Note: the chunk writes the formula as `1.96 p(1 − p)/n` without a square root on n; reproduced exactly as extracted.

## H Complete Task List / I Comprehensive Results Summary
Verbatim stubs only, no table body in this chunk:

> "The complete 87-task inventory and updated domain distribution are reported in Table 19. The table is generated from scripts/taxonomy.csv and grouped by the updated 8-domain taxonomy."

> "I Comprehensive Results Summary"

**Covers:** Figure 13 (Skills uplift per task) + Appendix F.1–F.4 (Skill Design Factors) + Appendix G (Confidence Interval Calculation) + Appendix H/I stubs; planned cyber/industrial catalog entries are absent from the extracted chunk body beyond garbled Figure 13 axis labels.
