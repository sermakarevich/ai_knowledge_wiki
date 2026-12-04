---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: SkillJuror: Measuring How Agent Skill Organization Changes Runtime Behavior

### Q1. What controlled contrast defines SkillJuror and what headline numbers does it report?

> [!tip]- Answer
> SkillJuror holds task knowledge fixed and compares a normalized flat Baseline against Progressive Disclosure, a concise root SKILL.md pointing agents to supporting resources on demand. Over 410 matched trials per condition, distinct resources touched rise from 1.18 to 3.85 per trajectory and effective uptake events rise from 1.33 to 3.92 per trajectory. Verifier-passing trials rise by 17 (+4.1%) over Baseline, with gains that are explicitly task-dependent. See [[wiki/01-skilljuror-overview|SkillJuror Overview]].

### Q2. Why does SkillJuror treat skill organization as a runtime variable rather than mere presentation?

> [!tip]- Answer
> A skill is framed as a self-contained navigable runtime artifact: the agent reads the root SKILL.md and autonomously chooses which references to open and which helper scripts to invoke. Because organization therefore governs search trajectories instead of only formatting documentation, natural skill comparisons confound knowledge coverage, author style, and layout. SkillJuror isolates layout with task-knowledge-matched variants so runtime differences read as effects of organization. See [[wiki/01-skilljuror-overview|SkillJuror Overview]].

### Q3. How does SkillJuror's evaluation grain differ from Skills-Bench and related adoption benchmarks?

> [!tip]- Answer
> Skills-Bench compares no-skill versus curated-skill versus self-generated-skill conditions and finds curated skills can help heterogeneously while self-generated skills can be ineffective or harmful, with SWE-Skills-Bench extending this to repository tasks. SkillLearnBench, SkillGenBench, and SkillGen instead study learning, distillation, or synthesis quality. SkillJuror shifts the grain to variants of the same task skill holding scope, helpers, workflow obligations, and output contracts fixed. See [[wiki/02-related-work-skill-adoption-benchmarks|Related Work: Skill Adoption Benchmarks]].

### Q4. What formal setup lets SkillJuror attribute runtime differences to organization?

> [!tip]- Answer
> Each task T has an instruction, initial environment, and verifier, with bundle B_T,c containing metadata, root SKILL.md, executable helpers, and non-executable support material. Repeated trials r_T,c,j form R_T,c, mapped per dimension d to task-level summaries A_d(T,c) with within-task contrast Δ_d(T) = A_d(T,PD) − A_d(T,Base). The three-stage pipeline is controlled variant construction, Harbor-based runtime evidence collection, then multi-dimensional evaluation over outcome, efficiency, paradigm realization, and routing quality. See [[wiki/02-related-work-skill-adoption-benchmarks|Related Work: Skill Adoption Benchmarks]].

### Q5. How are the Baseline and Progressive Disclosure bundles constructed, and why is PD built from Baseline?

> [!tip]- Answer
> Construction is the task-local chain B_T^src → B_T,Base → B_T,PD, where the Baseline flattens the source into one self-contained file preserving commands, helpers, schemas, thresholds, and obligations, and PD reorganizes that same Baseline content into a short root plus support files. Building PD from Baseline is deliberate so independent wording, coverage, or helper-recovery differences cannot confound organization effects. The dapt-intrusion-detection illustration moves from 2 roots / 3 files / 7.5k tokens to 1 root / 1 file / 7.5k tokens (Baseline) to 1 root / 4 files / 7.9k tokens (PD). See [[wiki/03-controlled-variant-construction|Controlled Variant Construction]].

### Q6. What validation and evaluation machinery guards the construction claim?

> [!tip]- Answer
> Validation applies deterministic gating for layout and reachability, rubric-based semantic auditing for scope and contracts, human-in-the-loop override for flagged anomalies, and a pre-runtime eligibility filter dropping semantic or scale outliers. Runtime rebuilds the same non-skill substrate and swaps only the skill artifact across no-skill, Baseline, and PD conditions with repeated trials from the same materialized state. Evaluation maps trial sets R_T,c into A_d(T,c) over outcome utility, efficiency trade-off, paradigm realization, and resource-routing quality, where ERU counts a resource signal only when consumed into implementation, validation, correction, or credible blocker diagnosis. See [[wiki/03-controlled-variant-construction|Controlled Variant Construction]].

### Q7. What do the RQ1 construction audit and RQ2 pass-rate results show?

> [!tip]- Answer
> RQ1 completes both Baseline and PD artifacts for all 88 construction-eligible tasks with deterministic gates passed and 965/968 rubric items passing automated review; the 3 flagged items are accepted after human-in-the-loop review with no unresolved validity issue. RQ2 on the 82-task × 3-condition × 5-trial grid (1,230 trials, GPT-5.4 fixed) gives PD 189/410 (46.1%) versus Baseline 172/410 (42.0%) versus No Skill 119/410 (29.0%), a +17 (+4.1%) controlled gap with paired task-level 95% CI half-width ±6.0%. Per-task deltas are 23 PD-better, 44 ties, and 15 Baseline-better. See [[wiki/04-experimental-setup-and-runtime|Experimental Setup and Runtime]].

### Q8. How should the efficiency trade-off between Baseline and Progressive Disclosure be read?

> [!tip]- Answer
> Yield-normalized wall clock falls from 20.1 to 17.8 minutes per strict pass under PD, but cost per pass is nearly tied at $1.31 versus $1.28 because higher pass yield offsets higher per-attempt cost ($0.61 versus $0.54 per trial). Yield metrics divide total resource use across all attempts by strict passes (reward == 1), so they differ from per-attempt and success-path-only averages. Origin matches Baseline passes (172/410) but costs more per pass (0.31M tokens, $1.68 versus 0.22M, $1.28), framing source layout as the less efficient anchor. See [[wiki/04-experimental-setup-and-runtime|Experimental Setup and Runtime]].

### Q9. How does Progressive Disclosure change when and how often agents use skill material?

> [!tip]- Answer
> PD roughly doubles skill-step share (5.4% to 10.8%), raises skill-token share (9.0% to 11.5%), and raises mean fanout from 1.18 to 3.85 resources per trial, with support reads rising 66/410 to 364/410 and helper evidence 3/410 to 118/410. Timing shifts later: early/middle/late shares move from 69.5% / 21.9% / 8.5% to 59.4% / 25.1% / 15.5%, and distributed-skill-trial rate rises from 20.7% to 48.4%. Agents thus return to support resources during implementation, checking, and repair rather than reading one flat instruction once. See [[wiki/05-paradigm-realization-trajectory-timing|Paradigm Realization and Trajectory Timing]].

### Q10. What does Effective Resource Uptake add beyond raw resource-access counts?

> [!tip]- Answer
> ERU is stricter than access: an event counts only when the agent consumes resource content, helper output, or a diagnostic signal into observable progress, validation, correction, or credible blocker diagnosis, excluding directory scans, wrong-path probes, and unused helper calls. Extracted events rise from 717 to 1,902 over 410 trajectories per condition, with mean ERU-positive events per trajectory rising 1.33 to 3.92 and ERU rate rising 76.0% to 84.6%. Trajectories with at least two ERU-positive events rise 95/410 to 335/410 and with at least five from 11/410 to 118/410. See [[wiki/05-paradigm-realization-trajectory-timing|Paradigm Realization and Trajectory Timing]].

### Q11. What four translation patterns explain when extra uptake becomes verifier-visible passes?

> [!tip]- Answer
> Targeted efficiency converts routing into executable loops, as in simpo-code-reproduction moving 0/5 Baseline to 5/5 strict passes under PD with lower latency. Uptake without success decouples local work from numeric contracts, as in exoplanet-detection-period falling 5/5 to 3/5 when output 2.79991 misses oracle 5.35699 within 0.01 tolerance. Fanout tax expands brittle pipelines, as in video-tutorial-indexer holding 5/5 runtime completion but falling 5/5 to 2/5 strict passes with higher steps and tokens. Completion with risk reaches runnable workflows yet stays schema-gated, as in manufacturing-equipment-maintenance rising 0/5 to 5/5 completion but only 3/5 strict passes over rounding and ordering mismatches. See [[wiki/06-task-dependent-translation-patterns|Task-Dependent Translation Patterns]].

### Q12. How is the task set accounted from 88 construction-eligible tasks to 82 main tasks?

> [!tip]- Answer
> Construction succeeds on 88 tasks, while the main RQ2/RQ3 comparison uses 82 tasks after six pre-run exclusions, run as 82 × 3 conditions × 5 trials = 1,230 main trials. Two tasks are excluded for external credentials (pg-essay-to-audiobook, mhc-layer-impl) and four for Baseline artifacts above the 100k-token cutoff (organize-messy-files, exceltable-in-ppt, pptx-reference-formatting, lean4-proof). A separate 56-task multi-skill supplement supports Origin/Origin-flat layout checks without merging into the 82-task main estimate. See [[wiki/07-references|References, Task-Set Accounting, and Construction Audit Rubric]].

### Q13. What gates and metric rules back the claim that variants preserve meaning?

> [!tip]- Answer
> Table 12 reports 88/88 Baseline and 88/88 PD conversions, clean style and behavior-diff audits, compliant path hygiene, and a 176-variant / 968-item Harbor GPT-5.4 audit with only 3 items requiring human adjudication, all accepted when scope, helper contracts, trigger intent, and obligations were preserved. Strict pass means reward == 1, per-pass metrics divide total use by strict passes, display tokens exclude cached reads, and cost uses GPT-5.4 rates of 2.50 / 0.25 / 15.00 per million for noncached-plus-cache-creation input, cache-read input, and output. ERU is treated as mechanism evidence only, with unknown-context events reserved and human-grounded reliability left to future audits. See [[wiki/08-construction-validation-gates|Construction Validation Gates]].

### Q14. Given the Origin-flat ablation and task-dependent patterns, where should a team deploy Progressive Disclosure versus a flat layout?

> [!tip]- Answer
> The team should prefer Progressive Disclosure for exploration-heavy work such as code repair and system diagnostics, where its on-demand routing supports implement-verify-repair loops and late-stage debugging, and prefer flat centralized layouts for constraint-bound work such as scientific computation and strict schema serialization. The reason is that Origin-flat ties Baseline on strict passes (112/280 on the observed 56-task subset and 172/410 in imputed 82-task accounting) while using more tokens and cost per pass, so flattening alone does not explain PD's gain. Deploying PD where numeric tolerances or exact artifact contracts dominate risks fanout tax, omission, and uptake without verifier success. See [[wiki/09-layout-ablations-origin-flat|Origin-flat Flattening Ablation]].
