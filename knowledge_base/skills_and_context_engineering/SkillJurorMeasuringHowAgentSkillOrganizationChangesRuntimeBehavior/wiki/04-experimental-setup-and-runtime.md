[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Experimental Setup and Runtime (Setting, Harness, RQ1–RQ3 Start)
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
---
## Setting: harness, model, trial grid
**Covers:** chunk header table (Setting / Main-text value)

| Setting | Main-text value |
|---|---|
| Harness / backend | Codex runtime with Harbor-backed sandbox materialization. |
| Runtime model | GPT-5.4, high reasoning, fixed across conditions. |
| Primary trial grid | 82 tasks × 3 primary conditions × 5 trials = 1,230 trials. |
| Primary conditions | No Skill, Baseline, Progressive Disclosure. |
| Secondary layout checks | Origin on the 82-task set; Origin-flat on the 56-task multi-Skill subset. |

## Construction Reliability (RQ1)
**Covers:** Section 4.2

RQ1 asks "whether SkillJuror can build two Skill versions that keep the same task meaning while differing in organization," establishing that "RQ2–RQ4 compare organizational differences rather than drift in task scope, helper availability, command semantics or output contracts."

Pipeline results:

| Gate | Result |
|---|---|
| Deterministic Gating | 88 tasks validated; semantic content preserved |
| Rubric-Based Semantic Auditing | 176 variants evaluated; 965/968 items passed automated review |
| Human-in-the-Loop Adjudication | 3 items required manual review; all accepted under documented policy |

Details from chunk:
- "The construction pipeline completed both Baseline and Progressive Disclosure artifacts for all 88 construction-eligible tasks."
- Rubric auditing ran "across all 968 rubric items under a policy-aware Harbor GPT-5.4 audit, yielding 3/968 negative rubric checks."
- "Finally, the human-in-the-loop override policy adjudicated those three cases, leaving no unresolved construction-validity issue."
- "Appendix B reports the rubric criteria and gate outcomes."

> RQ answer. "The controlled artifacts have passed the construction-reliability protocol. Both variants were generated for all 88 eligible tasks, all deterministic gates were passed, and semantic-audit findings were resolved through evidence-based review."

Implication stated in chunk: "The artifacts can therefore be used as controlled inputs for runtime evaluation: the accepted variants preserve task requirements while differing in organization."

## Outcome Effects (RQ2)
**Covers:** Section 4.3, Tables 3–4, Figure 4

RQ2 "asks whether controlled Skill paradigms change task success and efficiency" using "verifier pass rate as the primary outcome measure," where "Aggregate pass rate is the fraction of trials in a condition that receive a strict verifier pass, and the headline controlled effect is the Progressive Disclosure pass rate minus the Baseline pass rate."

Efficiency denominators: "The headline columns in Table 3 use a yield-normalized denominator: total time, display tokens, or estimated cost across all attempts divided by the number of strict passes," which "includes failed trials in the numerator" and is "thus distinct from both the mean resource use per attempted trial and the mean resource use among successful trials only; Table 4 reports all three views for time and estimated dollar cost."

Table 3 (pass outcomes and yield-normalized per-pass efficiency; bold condition names = primary 82-task conditions; ∆ relative to comparable Baseline; token/cost details in Appendices C and E):

| Condition | Estimate set | Pass | Rate | ∆ | Min/pass | Tokens/pass | Cost/pass |
|---|---|---|---|---|---|---|---|
| No Skill | 82 tasks | 119/410 | 29.0% | -53 | 29.8 | 0.34M | $2.05 |
| Baseline | 82 tasks | 172/410 | 42.0% | – | 20.1 | 0.22M | $1.28 |
| Progressive Disclosure | 82 tasks | 189/410 | 46.1% | +17 | 17.8 | 0.21M | $1.31 |
| Secondary Origin and Origin-flat layout checks ||||||| |
| Origin | 82 tasks | 172/410 | 42.0% | 0 | 17.8 | 0.31M | $1.68 |
| Origin-flat | 56 tasks | 112/280 | 40.0% | – | 20.1 | 0.37M | $1.92 |

Table 4 (three efficiency views; "Attempt" averages over all trials; "success path" averages only strict-passing trials; "yield" divides total use by strict passes):

| Condition | Attempt min/trial | Success path min | Yield min/pass | Attempt cost/trial | Success path cost | Yield cost/pass |
|---|---|---|---|---|---|---|
| No Skill | 8.64 | 6.80 | 29.76 | $0.60 | $0.53 | $2.05 |
| Baseline | 8.42 | 7.40 | 20.07 | $0.54 | $0.50 | $1.28 |
| Progressive Disclosure | 8.19 | 6.30 | 17.76 | $0.61 | $0.50 | $1.31 |

Three patterns stated in chunk:
- "both Skill conditions improve strict pass rate relative to No Skill: Baseline reaches 42.0%, and Progressive Disclosure reaches 46.1%, compared with 29.0% for No Skill."
- "The controlled PD–Baseline gap is 17 additional strict passes out of 410 matched trials (+4.1%), with a paired task-level 95% CI half-width of ±6.0%, so the aggregate gain is positive but modest."
- "Progressive Disclosure lowers yield-normalized wall-clock burden from 20.1 to 17.8 minutes per strict pass, but cost/pass remains nearly tied with Baseline ($1.31 vs. $1.28) partially because higher pass yield offsets higher per-attempt cost."
- "the secondary Origin and Origin-flat rows contextualize the source-layout explanation: they match the comparable Baseline pass count while requiring more displayed tokens and estimated cost per pass."

Heterogeneity (Figure 4, per-task PD-minus-baseline strict passes of 5 trials, 82 tasks): "Progressive Disclosure improves over Baseline on 23 tasks, ties on 44 tasks, and underperforms on 15 tasks"; "Most nonzero differences are one or two trials, but both positive and negative tails are present."

Interpretive claim: "looking only at final pass rates gives an incomplete picture. Because the aggregate outcome gain is modest and highly task-dependent, binary success metrics fail to capture how organization actually shapes agent reasoning"; "This layout change operates primarily as a behavioral intervention, altering how an agent searches for and applies knowledge throughout its execution trace, before it ever hits a verifier."

> RQ answer. "Progressive Disclosure yields a modest aggregate pass-rate gain and faster successful completions with only a marginal cost increase, though the task-level effect remains heterogeneous."

## Process Effects start — Paradigm Realization (RQ3 §4.4–4.4.1, partial)
**Covers:** Section 4.4 intro through Section 4.4.1 Table 5 (chunk ends mid-sentence on trajectory-thirds split)

RQ3 "examines whether altering a Skill's structure modifies an agent's navigation and consumption of procedural knowledge," via "macro trajectory properties (Paradigm Realization) and granular resource routing (Resource Routing Quality)."

Table 5 (RQ3 Paradigm Realization signals from deterministic trajectory attribution; "Fanout" = mean distinct Skill resources touched per trial):

| Condition | Skill step share | Skill token share | Support read | Script | Helper | Fanout |
|---|---|---|---|---|---|---|
| Baseline | 5.4% | 9.0% | 66/410 | 31/410 | 3/410 | 1.18 |
| Progressive Disclosure | 10.8% | 11.5% | 364/410 | 101/410 | 118/410 | 3.85 |

Chunk statements:
- "Progressive Disclosure roughly doubles Skill-step share (5.4% to 10.8%) and increases mean resource fanout from 1.18 to 3.85 resources per trial, while support-file and helper evidence rise sharply."
- "These measures capture routing and access behavior. The ERU analysis below examines how often the additional resource interactions are taken up in concrete local work." (ERU content is beyond this chunk's cutoff.)
- Temporal pattern: "Baseline is concentrated near the beginning of the trajectory, consistent with early Skill intake followed by general work"; Progressive Disclosure "remains early-heavy, but it spreads Skill use farther into the middle and late phases."
- The chunk cuts off at: "The split across trajectory thirds makes this shift explicit:" — thirds numbers are not in this chunk.
