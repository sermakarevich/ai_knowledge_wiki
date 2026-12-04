[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Controlled Variant Construction: Baseline vs Progressive Disclosure Bundles
**In one sentence:** SkillJuror builds semantically controlled Baseline and Progressive Disclosure skill variants through a two-step task-local reorganization plus three-tier validation, then compares them under matched runtime and four-dimensional evaluation to attribute differences to organization rather than content drift.
## Key points
- Figure 3 illustrates the controlled transformation on `dapt-intrusion-detection`: 2 skill roots / 3 files / 7.5k tokens → 1 skill root / 1 file / 7.5k tokens (Baseline) → 1 skill root / 4 files / 7.9k tokens (Progressive Disclosure), with token counts as approximate tokenizer counts shown only for relative size.
- Construction is the two-step task-local transformation `BTsrc --fbase--> BT,Base --fpd--> BT,PD`, where `fpd` is a constrained reorganization of the Baseline artifact preserving task scope, helper contracts, constraints, and output requirements.
- Building PD from the Baseline artifact is deliberate so wording, coverage, or helper-recovery differences do not confound organization effects; PD may move detail into references/support files while preserving functional domains, commands, helper implementations, scope, and task-critical constraints.
- Validation uses three progressive tiers — Deterministic Gating, Rubric-Based Semantic Auditing, and Human-in-the-Loop Override Policy — followed by a pre-runtime eligibility filter that drops semantic or scale outliers.
- Runtime evidence collection rebuilds the same non-skill substrate (instruction, workspace, environment, verifier) in a sandboxed task and swaps only the skill artifact across conditions, with each task–condition pair run for multiple trials from the same materialized state as observations `RT,c = {rT,c,j}`.
- Evaluation maps each `RT,c` into task-level summaries `Ad(T, c)` along outcome utility, efficiency trade-off, paradigm realization, and resource-routing quality, with ERU counting resource/helper signals only when consumed into implementation, validation, correction, or credible blocker diagnosis.
- The main run uses `Tmain` of 82 SkillsBench tasks after eligibility filters, condition set `{∅, Base, PD}`, and `n = 5` trials per task–condition pair yielding 410 trials per condition for RQ2/RQ3 estimates.
---
## Figure 3: controlled bundle transformation example
The chunk presents Figure 3 as an illustration using a SkillsBench source bundle with multiple skill roots, converted into the Baseline artifact and then reorganized into a Progressive Disclosure bundle with a concise entry point and on-demand support files:

> "Figure 3: Example controlled Skill-bundle transformation. For illustration, we select a SkillsBench source bundle with multiple Skill roots and show how it is converted into the Baseline artifact, then reorganized into a Progressive Disclosure bundle with a concise entry point and on-demand support files. The example is drawn from dapt-intrusion-detection; token counts are approximate tokenizer counts over file contents and are shown only to indicate relative size."

Reported sizes in the figure:
- Source: 2 skill roots, 3 files, 7.5k tokens
- Baseline: 1 skill root, 1 file, 7.5k tokens
- Progressive Disclosure: 1 skill root, 4 files, 7.9k tokens
- Named components: `SKILL.md root 3.9k`, `pcap_utils.py support 2.3k`, `network-analysis.md 3.5k`, `threat-detection.md 1.3k`, `pcap-analysis/pcap_utils.py 2.3k`, with PD described as "Detailed instructions" and "Inline code" / "source guidance folded into single SKILL.md" versus "Retrieving resources is guided by SKILL.md."

## Baseline and PD transforms
> "Skill artifact under the target organization profile. These transformations are executed as Harbor-backed construction runs, so the Baseline and PD artifacts are produced inside the same sandboxed task materialization and verifier boundary used by the later runtime study. This keeps construction scalable while avoiding manual rewriting and host-specific file-system assumptions."

- Baseline transform: "flattens the source Skill bundle into a controlled comparison anchor while preserving commands, helper contracts, script contents, schemas, warnings, thresholds, output formats, and workflow obligations."
- PD transform: "starts from the Baseline artifact and reorganizes the same content into a short root SKILL.md and supporting files."
- Notation: `BTsrc --fbase--> BT,Base --fpd--> BT,PD`, where "The second step is interpreted as a constrained reorganization of the Baseline artifact, preserving the same task scope, helper contracts, constraints, and output requirements."
- Rationale: "Constructing PD from the Baseline artifact is deliberate. If Baseline and PD were generated independently from the original source, differences in wording, coverage, or helper recovery could make it difficult to attribute observed differences specifically to organization."
- Constraint: "The PD transform may move detailed material into references or support files while preserving functional domains, concrete commands, helper implementations, task scope, and task-critical constraints."

## 3.2.2 Construction Validation Mechanism
> "To increase confidence that the constructed variants provide rigorous semantic control, SkillJuror implements a multi-layered verification framework rather than relying on a single, unconstrained judge model."

> "This integrated pipeline sequentially enforces structural, semantic, and programmatic invariance through three progressive validation tiers:"

- Deterministic Gating: "Fast, programmatic filters validate low-level artifact integrity, checking mechanical properties such as directory layout, file-path hygiene, resource reachability, and behavior-unit diffs."
- Rubric-Based Semantic Auditing: "An automated semantic assessment scans the remaining candidates against localized rubrics to ensure the invariant preservation of task scopes, execution constraints, and input/output contracts."
- Human-in-the-Loop Override Policy: "Initial validation anomalies or flags are routed to an evidence-backed review protocol. These are systematically classified and resolved as either source-inherited idiosyncrasies, packaging artifacts, or handled via controlled source-to-target repairs."
- Eligibility filter: "A final pre-runtime eligibility filter drops semantic or scale outliers to insulate the downstream benchmarking from execution confounding."

## 3.3 Runtime Evidence Collection
> "For each task, SkillJuror rebuilds the same non-Skill execution substrate – instruction, workspace, environment, and verifier – in a sandboxed execution task, then swaps only the exposed Skill artifact across conditions."

> "Each task–condition pair is executed with the same agent harness, model family, reasoning configuration, verifier, and timeout budget."

- Conditions compared: whether the agent "receives no task Skill, Baseline, or the Progressive Disclosure variant."
- Repeated trials: "We use multiple independent trials because agent execution is stochastic even when the task and Skill are fixed, and each trial starts from the same materialized task state and becomes one observation in RT,c = {rT,c,j}."
- Trial bookkeeping: "Main-run task counts, condition counts, and trial counts are specified in the experimental setup."
- Records: "Every trial preserves the trajectory and verifier-side execution record needed for replay, audit, and aggregation."

## 3.4 Multi-Dimensional Skill Evaluation
> "The evaluation layer maps each repeated trial set RT,c into task-level summaries Ad(T, c) along four dimensions: outcome utility, efficiency trade-off, paradigm realization, and resource-routing quality."

> "The aggregation rule is tied to the evidence type: verifier outcomes summarize task completion, resource measures can be viewed per attempt or per strict pass, and trajectory evidence summarizes process behavior."

- Outcome Utility: "measures whether the agent completes the task. We keep runtime completion separate from verifier success so that execution failures are not conflated with incorrect solutions."
- Efficiency Trade-off: "measures the resource burden of attempting or completing a task. The per-trial view captures deployment cost across all attempts, while the per-pass view captures the yield-normalized cost of obtaining strict passes."
- Paradigm Realization: "asks whether the intended Skill organization is visible in runtime behavior. It uses trajectory attribution to test how much, when, and in what pattern the agent engages with Skill material."
- Resource Routing Quality: "asks whether Skill-resource access becomes useful local work. The main metric is Effective Resource Uptake (ERU), which counts a resource or helper signal only when it is consumed into observable implementation, validation, correction, or credible blocker diagnosis."
- ERU method: "ERU labels are assigned by an LLM-as-judge audit over extracted trajectory events and interpreted as bounded process evidence. Appendix D reports the event categories, boundary rules, and aggregate count summaries used to interpret this metric."
- Pass definition note: "Throughout the main text, 'pass' denotes a strict verifier pass, counted only when the verifier reward equals 1. Partial rewards are retained only as diagnostics in Appendix C; broad-acceptance diagnostics are reported in Appendix E, Table 16."

## 3.5 Task Attribute Schema
> "To support task-dependent analysis, SkillJuror attaches a compact attribute schema to each task. The schema combines source-provided contextual labels, when available, with mechanism-facing labels introduced by the analysis."

- "Contextual labels preserve broad task provenance, while workflow type and validation type describe what the agent must operationally do and how success is accepted."
- Purpose: "They are used to examine when additional resource uptake is paired with outcome or efficiency gains, and when it remains local process behavior that does not close the verifier contract."
- Heterogeneity premise: "the same resource exposure can help one task, remain locally useful but outcome-irrelevant in another, or add work in a long artifact pipeline."

## 4 Experiments and 4.1 Experimental Setup
Questions:

> "RQ1(Construction Reliability): Can we reliably construct and audit semantically controlled Skill variants that instantiate different writing paradigms?"
> "RQ2(Outcome Effects): How do different Skill paradigms affect task success and efficiency?"
> "RQ3(Process Effects): How do different Skill paradigms affect agents' execution processes and resource-use behavior?"
> "RQ4(Task-Dependent Effects): How do task properties influence the outcome and process effects of different Skill paradigms?"

Setup numbers:

- "The primary run reported in the paper instantiates the notation above with a main task set Tmain of 82 SkillsBench tasks after applying pre-runtime eligibility filters for external dependencies, size-tail artifacts, and environment comparability."
- "The main condition set is {∅, Base, PD}, corresponding to no Skill, Baseline, and Progressive Disclosure."
- "We run n = 5 trials for every task–condition pair, yielding |Tmain|n = 410 trials per condition for the main RQ2/RQ3 estimates."
- Accounting: "Full task accounting, exclusion rationale, and the layout-sensitivity supplement are reported in Appendices A and E."
- Cost/token reporting: "Tokens/pass reports non-cached input, cache-creation input, and output tokens, excluding cached-read tokens from the display total."
- "Cost/pass uses the same yield-normalized denominator as minutes/pass, after separating non-cached input, cache-creation input, cached-read input, and output tokens under the GPT-5.4 standard-rate assumption."
- "Appendix C gives the pass criterion and computation protocol."
- The chunk ends at the title "Table 1: Runtime setup for the main comparison." without the table body.

**Covers:** chunk 03-references-2-md-files-skill-root; Figure 3 through Sections 3.2.2–4.1 up to Table 1 title
