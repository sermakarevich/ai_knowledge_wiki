> [[index|Wiki]] | [[summary|Summary]]
# SkillJuror: Measuring How Agent Skill Organization Changes Runtime Behavior — Digest

## 1. [[wiki/01-skilljuror-overview|SkillJuror: Measuring How Agent Skill Organization Changes Runtime Behavior]]
**In one sentence:** SkillJuror holds task knowledge fixed and varies only Skill organization to show that Progressive Disclosure changes runtime search-and-uptake behavior before aggregate outcomes, yielding a modest task-dependent +4.1% gain in an 82-task study.
## Key points
- Progressive Disclosure is defined as a concise root file pointing agents to supporting resources on demand, compared against a normalized flat baseline holding task knowledge fixed.
- SkillJuror evaluates Skill-writing paradigms through semantically controlled variants, matched multi-trial evaluations, and trajectory evidence while holding task knowledge fixed.
- In the 82-task SkillsBench study, distinct Skill resources touched per trajectory rise from 1.18 to 3.85 under Progressive Disclosure.
- Effective uptake events rise from 1.33 to 3.92 events per trajectory (also stated as from 1.33 to 3.92 events per trajectory).
- Progressive Disclosure yields 17 additional verifier-passing trials out of 410 matched trials (+4.1%) over the normalized flat baseline.
- The benefit is task-dependent: it helps when supporting resources guide implementation, checking, or repair, but is weaker when success hinges on exact output conventions, numerical thresholds, or long artifact-generation pipelines.
- The paper's thesis is that Skill organization is not mere presentation: it can change how agents search and apply procedural knowledge, while outcome gains depend on whether the exposed resources are actionable for the task.

## 2. [[wiki/02-related-work-skill-adoption-benchmarks|Related Work: Skill Adoption Benchmarks and Controlled Variant Evaluation]]
**In one sentence:** Closest prior work asks whether providing Skills helps agents solve tasks or how Skills are learned/generated, while SkillJuror instead holds task knowledge fixed and compares controlled organization variants (Baseline vs Progressive Disclosure) under an invariant runtime with trajectory- and resource-aware, multi-dimensional evaluation.
## Key points
- Skills-Bench (Li et al., 2026) compares no-Skill, curated-Skill, and self-generated-Skill conditions over verifiable tasks, finding curated Skills can improve pass rate but effects are heterogeneous and self-generated Skills can be ineffective or even harmful.
- SWE-Skills-Bench extends the adoption question to repository-based software engineering tasks (Han et al., 2026), while work on larger Skill libraries attributes failures to trajectory-level Skill-selection errors, not just context overhead (Song et al., 2026).
- SkillLearnBench (Zhong et al., 2026), SkillGenBench (Zhou et al., 2026b), and SkillGen (Ma et al., 2026) study learning, distillation from repositories/documents, and synthesis of auditable Skills from successful and failed trajectories, but their unit of analysis remains adoption, acquisition, or generation quality.
- SkillJuror shifts the grain by comparing variants of the same task Skill while holding task scope, helper availability, workflow obligations, and output contracts fixed: the main contrast is normalized flat Baseline versus Progressive Disclosure (PD).
- Trajectory-aware benchmarks evaluate intermediate behavior (tool-use diagnostics, reasoning trajectories, step-level process quality) and cost-aware evaluation pairs success with resource consumption; SkillJuror holds the execution substrate invariant via harness engineering (Harbor containerized sandbox; Zhou et al., 2026a) and adds LLM-as-a-judge labels (Gu et al., 2024; Shi et al., 2025) for effective resource uptake.
- Prompt-sensitivity, prompt optimization, Skill-level optimization with rollout feedback and held-out validation, and tool-interface/procedural-memory systems search for better artifacts or accumulate behavior, whereas SkillJuror uses paradigm-constrained transformation to build controlled counterfactuals so runtime differences read as effects of organization.
- Formally, each task T has instruction, initial environment, and verifier; bundle B_T,c may contain metadata, root SKILL.md, executable helpers, and non-executable support material; trials r_T,c,j form R_T,c; task-level summary A_d(T,c) per dimension d yields within-task contrast Δ_d(T) = A_d(T,PD) − A_d(T,Base).

## 3. [[wiki/03-controlled-variant-construction|Controlled Variant Construction: Baseline vs Progressive Disclosure Bundles]]
**In one sentence:** SkillJuror builds semantically controlled Baseline and Progressive Disclosure skill variants through a two-step task-local reorganization plus three-tier validation, then compares them under matched runtime and four-dimensional evaluation to attribute differences to organization rather than content drift.
## Key points
- Figure 3 illustrates the controlled transformation on `dapt-intrusion-detection`: 2 skill roots / 3 files / 7.5k tokens → 1 skill root / 1 file / 7.5k tokens (Baseline) → 1 skill root / 4 files / 7.9k tokens (Progressive Disclosure), with token counts as approximate tokenizer counts shown only for relative size.
- Construction is the two-step task-local transformation `BTsrc --fbase--> BT,Base --fpd--> BT,PD`, where `fpd` is a constrained reorganization of the Baseline artifact preserving task scope, helper contracts, constraints, and output requirements.
- Building PD from the Baseline artifact is deliberate so wording, coverage, or helper-recovery differences do not confound organization effects; PD may move detail into references/support files while preserving functional domains, commands, helper implementations, scope, and task-critical constraints.
- Validation uses three progressive tiers — Deterministic Gating, Rubric-Based Semantic Auditing, and Human-in-the-Loop Override Policy — followed by a pre-runtime eligibility filter that drops semantic or scale outliers.
- Runtime evidence collection rebuilds the same non-skill substrate (instruction, workspace, environment, verifier) in a sandboxed task and swaps only the skill artifact across conditions, with each task–condition pair run for multiple trials from the same materialized state as observations `RT,c = {rT,c,j}`.
- Evaluation maps each `RT,c` into task-level summaries `Ad(T, c)` along outcome utility, efficiency trade-off, paradigm realization, and resource-routing quality, with ERU counting resource/helper signals only when consumed into implementation, validation, correction, or credible blocker diagnosis.
- The main run uses `Tmain` of 82 SkillsBench tasks after eligibility filters, condition set `{∅, Base, PD}`, and `n = 5` trials per task–condition pair yielding 410 trials per condition for RQ2/RQ3 estimates.

## 4. [[wiki/04-experimental-setup-and-runtime|Experimental Setup and Runtime (Setting, Harness, RQ1–RQ3 Start)]]
**In one sentence:** SkillJuror runs a fixed Codex/Harbor harness with GPT-5.4 over an 82-task × 3-condition × 5-trial grid (1,230 trials) to show construction preserved task meaning (88/88 tasks, 965/968 rubric items passed) while Progressive Disclosure modestly lifts pass rate (46.1% vs 42.0% baseline) and visibly reshapes runtime behavior (skill-step share 5.4% to 10.8%, fanout 1.18 to 3.85).
## Key points
- Harness is Codex runtime with Harbor-backed sandbox materialization, runtime model GPT-5.4 high reasoning fixed across conditions.
- Primary trial grid is 82 tasks × 3 primary conditions (No Skill, Baseline, Progressive Disclosure) × 5 trials = 1,230 trials, plus Origin (82-task) and Origin-flat (56-task multi-skill subset) layout checks.
- Construction reliability (RQ1): Baseline and Progressive Disclosure artifacts completed for all 88 construction-eligible tasks with deterministic gating passed and only 3/968 negative rubric checks, all resolved via human-in-the-loop override with no unresolved validity issue.
- Outcome effects (RQ2): Progressive Disclosure reaches 46.1% (189/410) vs Baseline 42.0% (172/410) vs No Skill 29.0% (119/410), a +17-pass (+4.1%) controlled gap with paired task-level 95% CI half-width ±6.0%; per-task deltas are 23 PD-better, 44 ties, 15 baseline-better.
- Efficiency is a trade-off: yield-normalized wall clock falls from 20.1 to 17.8 min/pass under Progressive Disclosure, but cost/pass is nearly tied ($1.31 vs $1.28) because higher pass yield offsets higher per-attempt cost ($0.61 vs $0.54 per trial).
- Origin layout checks match Baseline pass count (Origin 172/410, 42.0%) but require more displayed tokens and cost per pass (Origin 0.31M tokens/pass, $1.68/pass vs Baseline 0.22M, $1.28).
- Process effects (RQ3) framing: layout change is described as a behavioral intervention altering how the agent searches for and applies knowledge, motivating trajectory (RQ3) and task-type (RQ4) analysis beyond binary pass rates.
- Paradigm Realization signals: Progressive Disclosure roughly doubles skill-step share (5.4% to 10.8%), raises skill-token share (9.0% to 11.5%) and mean fanout (1.18 to 3.85 resources/trial), with support reads 66/410 to 364/410, script evidence 31/410 to 101/410, helper evidence 3/410 to 118/410; Baseline skill use concentrates early while PD spreads further into middle/late phases.

## 5. [[wiki/05-paradigm-realization-trajectory-timing|Paradigm Realization and Trajectory Timing]]
**In one sentence:** Progressive Disclosure shifts skill use into middle and late trajectory phases and turns more resource accesses into observable local work, with higher ERU rate and uptake intensity than Baseline.
## Key points
- Skill-step timing shifts later under Progressive Disclosure: Early/Middle/Late shares move from 69.5% / 21.9% / 8.5% in Baseline to 59.4% / 25.1% / 15.5%.
- The distributed-skill-trial rate rises from 20.7% to 48.4%, meaning agents return to support resources while implementing, checking, and repairing rather than reading a larger instruction once.
- Progressive Disclosure carries more skill use into middle and late trajectory phases while also increasing the absolute amount of skill use within each phase (Figure 5, 5% bins of normalized trajectory position).
- ERU is a stricter Resource Routing Quality measure: a resource event counts only when the agent consumes resource content, helper output, or diagnostic signal into observable local progress, validation, correction, or credible blocker diagnosis.
- Extracted resource events increase from 717 (Baseline) to 1,902 (Progressive Disclosure) over 410 trajectories per condition, with mean ERU-positive uptake events per trajectory rising from 1.33 to 3.92.
- ERU rate rises from 76.0% (Baseline) to 84.6% (Progressive Disclosure); trajectories with ≥2 ERU-positive events rise from 95/410 to 335/410, and with ≥5 from 11/410 to 118/410.
- RQ4 framing holds that pass-rate metrics alone do not capture the layout intervention, so task attributes are used as moderators via workflow type (what the agent must do) and validation type (how success is accepted) alongside inherited SkillsBench domain labels.

## 6. [[wiki/06-task-dependent-translation-patterns|Task-Dependent Translation Patterns]]
**In one sentence:** Progressive Disclosure routing changes runtime execution pathways everywhere, but whether increased local resource uptake becomes verifier-visible passes depends on the task's evaluation boundary — fluid, feedback-dense targets gain while rigid numeric or exact-schema targets decouple, tax fanout, or complete with alignment risk.
## Key points
- Four translation patterns link domain to signal: targeted efficiency (code/security), uptake without success (numeric/scientific), fanout tax (media/exact-artifact), and completion with risk (threshold/optimization).
- Targeted efficiency converts routing into executable, verifier-visible loops: simpo-code-reproduction goes from 0/5 Baseline to 5/5 strict pass under PD with reduced average latency.
- Uptake without success shows high local engagement decoupled from the numeric contract: exoplanet-detection-period drops from 5/5 to 3/5 strict passes when output 2.79991 misses oracle 5.35699 within 0.01 tolerance.
- Fanout tax expands brittle pipelines: video-tutorial-indexer holds 5/5 runtime completion but strict passes fall from 5/5 to 2/5 as steps and tokens rise from helper-path repair and slow ASR debugging.
- Completion with risk reaches runnable workflows yet stays gated by schemas: manufacturing-equipment-maintenance rises from 0/5 to 5/5 runtime completion and 3/5 strict passes, with failures on 1.91 vs oracle 1.9 and runner_up_run_ids ordering.
- PD shifts trajectories from single-shot "read-and-execute" to iterative "implement-verify-repair", with concentrated late-stage resource actions used as on-demand debugging assets rather than upfront context.
- Deployment implication in chunk: prefer PD for exploration-heavy domains (code repair, system diagnostics) and flat centralized layouts for constraint-bound domains (scientific computation, strict schema serialization) to avoid fanout tax and omission.

## 7. [[wiki/07-references|References, Task-Set Accounting, and Construction Audit Rubric]]
**In one sentence:** This chunk lists the paper's cited works and documents the controlled study's task-set accounting (88 construction-eligible tasks → 82 main runtime tasks → 1,230 trials) plus the rubric used to accept controlled skill variants.
## Key points
- The chunk records 88 construction-eligible tasks as the source for Baseline and Progressive Disclosure construction.
- The main runtime comparison uses 82 tasks after 6 pre-run exclusions, run as 82 tasks × 3 conditions × 5 trials = 1,230 main trials.
- A separate 56-task layout-sensitivity supplement supports the Origin/Origin-flat comparison and is not merged into the 82-task main estimate.
- Two tasks are excluded for external credentials (pg-essay-to-audiobook, mhc-layer-impl) and four for extreme Baseline artifacts above a 100k-token cutoff (organize-messy-files, exceltable-in-ppt, pptx-reference-formatting, lean4-proof).
- The layout supplement excludes trend-anomaly-causal-inference because it is outside the aligned multi-skill subset.
- Construction audit evidence comes from a policy-aware Harbor GPT-5.4 audit with deterministic gates and rubric items PD-1–PD-3 plus SD-1–SD-4.
- The rubric boundary is semantic rather than lexical: file movement, shorter SKILL.md, and Progressive Disclosure references are not penalized when moved content remains present and navigable, while missing capabilities, vague replacements, incompatible API/command changes, and new mandatory dependencies or runtime steps are penalized.

## 8. [[wiki/08-construction-validation-gates|Construction Validation Gates]]
**In one sentence:** All 88 Baseline and 88 Progressive Disclosure skill variants passed construction, style, behavior, semantic, and Harbor GPT-5.4 audits — with only 3/968 rubric checks requiring human adjudication — and the appendices define the strict-pass, cost, ERU, and layout-supplement rules used to interpret runtime results.
## Key points
- Baseline conversion materialized for all eligible tasks at 88/88 success, and Progressive Disclosure conversion likewise materialized for all eligible tasks at 88/88 success.
- Baseline style audit over 88 tasks found no affected tasks — "No archive, provenance, or style pollution found."
- Baseline behavior diff over 88 reports found no high-risk content loss from Origin to Baseline, and PD behavior diff over 88 reports found no high-risk content loss from Baseline to PD.
- Baseline semantic-drift rubric over 88 skills and PD structural + semantic rubric over 88 skills were both fully validated on evidence review under the drift rubric.
- Harbor GPT-5.4 audit covered 176 variants / 968 items with all items validated after review, including documented packaging-policy review of Baseline boundary cases.
- Only 3/968 policy-aware GPT-5.4 rubric checks required human-in-the-loop adjudication, and all were accepted after documented review when "source scope, helper contracts, trigger intent, and workflow obligations were preserved."
- Strict pass is defined as reward == 1 with per-pass metrics yield-normalized by strict passes, cost computed at GPT-5.4 standard rates (2.50 / 0.25 / 15.00 per 10^6), ERU treated as mechanism evidence only, and the 56-task layout supplement kept out of the 82-task primary estimate.

## 9. [[wiki/09-layout-ablations-origin-flat|Origin-flat Is a Flattening Ablation of the Original SkillsBench Layout]]
**In one sentence:** Origin-flat flattens the original SkillsBench layout and, whether viewed on the directly observed 56 multi-Skill tasks or the 82-task imputed accounting, ties Baseline on strict passes while using more tokens and cost per pass, so flattening alone does not explain the Progressive Disclosure strict-pass gain.
## Key points
- Origin-flat is a flattening ablation of the original SkillsBench layout, directly observed on the 56 tasks whose source layout contains multiple Skills.
- For the remaining 26 single-Skill tasks, flattening removes no source-layout distinction: the single source Skill collapses to the same accounting role as Baseline.
- Table 17 reports two views: the observed 56-task view is the direct ablation, while the 82-task imputed view combines observed Origin-flat rows with Baseline rows on the 26 single-Skill tasks.
- On the observed 56-task subset under strict reward, Origin-flat ties the comparable Baseline in strict passes (112/280 each) but uses more displayed tokens (0.37M vs 0.25M) and estimated cost per strict pass ($1.92 vs $1.52), with runtime 235/280 vs 219/280 and Min/pass 20.1 vs 21.7.
- In the 82-task accounting, Origin-flat again ties Baseline in strict pass count (172/410 each), with runtime 329/410 vs 313/410, Min/pass 19.1 vs 20.1, Tokens/pass 0.30M vs 0.22M, and Cost/pass $1.54 vs $1.28.
- The selected RQ4 translation patterns are supported by high-signal strata where outcome, efficiency, and process metrics move together: code/security tests (n=13), numeric tolerance (n=14), media processing (n=8), and optimization/control (n=12).
- Low-n domains, mixed data/document/finance groups, and all two-dimensional combinations are not foregrounded as main claims because they are useful diagnostics but less stable or would overstate precision.

## The argument in five moves
1. Prior benchmarks ask whether Skills help, but confound content with layout, so SkillJuror reframes the question as a controlled organization comparison holding task knowledge fixed.
2. It builds matched Baseline (flat) and Progressive Disclosure (concise root + on-demand resources) variants via task-local reorganization with deterministic, rubric, and human gates to ensure semantic preservation.
3. Under a fixed Codex/Harbor/GPT-5.4 runtime (82 tasks × 3 conditions × 5 trials), construction validates (88/88, 965/968) and PD yields a modest aggregate gain (+17/410, +4.1%) with faster yield-normalized time but tied cost.
4. Trajectory evidence shows the mechanism precedes outcomes: PD doubles skill-step share, triples fanout, shifts use to middle/late phases, and raises effective uptake (1.33 to 3.92 ERU-positive events per trajectory).
5. Whether uptake converts to passes depends on the task's evaluation boundary, producing four translation patterns from targeted efficiency to fanout tax and uptake without success.
6. Audits, strict-pass/cost/ERU definitions, and Origin/Origin-flat ablations confirm flattening alone does not explain the gain, supporting actionable routing — not brevity alone — as the design principle for exploration-heavy versus constraint-bound tasks.
