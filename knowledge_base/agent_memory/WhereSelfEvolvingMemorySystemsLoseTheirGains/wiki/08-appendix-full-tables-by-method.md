[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Appendix: Full Tables by Method, Notation and Setup (F, A–B)
**In one sentence:** This chunk lists the Appendix F table roadmap (F.1–F.4 plus G–H) and provides the Appendix A extended related work and Appendix B notation (Table 5) and four-method loop configurations (Table 6) that the full per-method tables build on.
## Key points
- Appendix F is organized as F.1 stage agreement and edit alignment (p. 45), F.2 repair, regression, and retention (p. 46), F.3 held-out gains and turnover (p. 48), and F.4 intervention arms (p. 48), followed by G Case Studies: Four Failed Edits (p. 52) and H Limitations (p. 52).
- Related-work framing: benchmarks LoCoMo, LongMemEval, and Mem-Gallery score final answers, while this work labels failures by intervention on every version of a changing system and tracks how an edit to a shared component affects untargeted questions.
- Related-work framing: accepting every score increase on a noisy development set commits false edits (a known selection effect), and AgentDevel gates each version on cases it repairs and breaks, while this work further checks whether repairs hold on re-evaluation and survive later rounds.
- Notation (Table 5) defines R/R′, Rseen/Rapplied, root/lineage, incumbent/parent/revision/proposal, outcomes yq(R), stages S1/S2/S3, bottleneck s∗(R), repair/break sets F/B, 2σ band, p/ϕ/r/h, fragile/stable classes, f/b/z, closed/open, r0/inc, E/L, E0/E1/E2, and pp/pts.
- The four loops studied are EvolveMem, ARC (eight configurations), MemPro, and GEPA, all run on LoCoMo and caption-only Mem-Gallery (Table 6).
- ARC has closed vs open action spaces (configuration-only vs also extraction and answer prompts) and r0 vs inc diagnoser reads (root vs incumbent); unless noted, open/r0 and open/inc denote the guarded rebuild versions.
- EvolveMem's released loop is elitist so its diagnoser reads the last-evaluated revision while the proposal is applied to the incumbent; MemPro and GEPA hold out the remaining 90% of questions.
---
## F Full Tables by Method — roadmap
**Covers:** Appendix F contents list, p. 44

> "F Full Tables by Method                                                                                        44"
> "F.1   Stage agreement and edit alignment . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      45"
> "F.2   Repair, regression, and retention . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .   46"
> "F.3   Held-out gains and turnover . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     48"
> "F.4   Intervention arms . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     48"
> "G Case Studies: Four Failed Edits                                                                              52"
> "H Limitations                                                                                                  52"

## A Extended Related Work
**Covers:** Appendix A, memory systems / self-improving agents / failure attribution

Memory systems for LLM agents:
> "Memory systems keep agent state outside the context window through tiered context (Packer et al., 2023), extraction and update pipelines (Zhong et al., 2024; Chhikara et al., 2025; Kang et al., 2025), linked notes (Xu et al., 2025), or knowledge graphs (Rasmussen et al., 2025)."
> "Benchmarks such as LoCoMo (Maharana et al., 2024), LongMemEval (Wu et al., 2025), and Mem-Gallery (Bei et al., 2026) score final answers, and recent analyses decompose these scores by module (Zhou et al., 2026; Yuan et al., 2026; Guo et al., 2026)."
> "These analyses locate the bottleneck of a fixed system, whereas we label failures by intervention on every version of a changing system and track how an edit to a shared component affects the questions it did not target (Sections 2 and 4)."

Self-improving agents:
> "Self-improving agents turn feedback from their own runs into lasting changes (Gao et al., 2026), from reflections and skills (Shinn et al., 2023; Wang et al., 2024) to prompts (Agrawal et al., 2026), workflows (Zhang et al., 2025c), harness code (Lee et al., 2026), and their own source (Zhang et al., 2025b), and memory systems now evolve their skills (Zhang et al., 2026b), architecture (Zhang et al., 2025a), retrieval configuration (Liu et al., 2026d), or whole program (Pan et al., 2026; Liu et al., 2026e), with one multimodal memory system discovered end to end by such a loop (Liu et al., 2026b)."
> "Studies of the loop itself find that evolver capability barely changes harness gains (Lin et al., 2026), that evolved harnesses do not consistently beat test-time scaling at matched budgets (Wang et al., 2026), and that accepting every score increase on a noisy development set commits false edits (Shawn, 2026), a known selection effect (Cawley & Talbot, 2010; Xu et al., 2026)."
> "These studies compare aggregate scores. AgentDevel gates each new version on the cases it repairs and breaks (Zhang, 2026), and we further check whether these repairs hold on re-evaluation and survive later rounds (Sections 5 and 6)."

Failure attribution:
> "Language models localize errors poorly from traces (Tyen et al., 2024), and the best method on Who&When finds the decisive step of a multi-agent failure in 14.2% of cases (Zhang et al., 2025d)."
> "Recent work therefore grounds attribution in interventions such as counterfactual replay, fault injection, and edit-and-rerun (Zhang et al., 2026a; Liu et al., 2026a; Ma et al., 2025), and memory-specific tools trace operation graphs (Deng et al., 2026) or gate interventions on stage-level traces (Liu et al., 2026f;g)."
> "In prompt optimization, reflecting on pseudo errors or wrong reference answers usually yields comparable prompts (Ma et al., 2024; Melcer et al., 2025)."
> "These works score attribution on fixed traces, whereas we use replay and gold-evidence labels as the reference inside a running loop and score the diagnosis, proposal, and executed edit against the version each read or modified (Section 4)."

## B Notation and Experimental Setup
**Covers:** Appendix B–B.2, Tables 5–6

> "This section collects the notation of Section 2, the four methods and their configurations, the model in each role, the datasets and splits, and the measurement conventions that the tables of the paper follow."

### B.1 Notation (Table 5)

| Symbol | Meaning |
|---|---|
| R, R′ | A version of the memory system, and the revision that an edit produces from it |
| Rseen, Rapplied | The version whose evaluation the diagnoser reads, and the parent that the edit actually modifies |
| root, lineage | The initial version, and the chain of versions that a run accepts from the root to its final version |
| incumbent, parent, revision, proposal | The version the loop currently keeps, the version an edit modifies, the version an edit produces, and the change the diagnosis proposes |
| Q, q | The development questions of a run, and one question |
| yq(k)(R) ∈ {0, 1} | Outcome of q on R in evaluation k, namely nonzero F1 or the judge's verdict |
| E(R), D, A | The evaluation output of R, the diagnoser, and the executor (Eq. 1) |
| claim, proposal, action | The stage the diagnosis names, the change it proposes, and the executed diff |
| replay-correct, gold-unresolved | A failure that turns correct on replay, and a failure that stays wrong when answered from its gold evidence |
| stage(q) ∈ {S1, S2, S3} | The probe-attributed stage of a failure, namely memory extraction, memory retrieval, or answer generation (Section 2) |
| s∗(R) | The bottleneck stage of R, which holds the most attributable failures (Eq. 2) |
| F, B | The questions an edit repairs and breaks, respectively (Eq. 3) |
| 2σ band | Twice the standard deviation of the score over re-evaluations of an unchanged version |
| p, ϕ, r, h | Parent accuracy, share of failures at the bottleneck stage, repair rate there, and regression rate among correct questions (Eq. 4) |
| fragile, stable-correct, stable-wrong | Classes of a question under two evaluations and a temperature-0 replay of one version (Algorithm 1) |
| f, b, z | Stable repairs, stable regressions, and (f − b)/(f + b) in paired acceptance (Algorithm 1) |
| closed, open | ARC action spaces, editing the configuration only or also the extraction and answer prompts |
| r0, inc | The version that ARC's diagnoser reads, the root or the incumbent |
| E, L | The first and the second half of a run's evaluated revisions in production order |
| E0, E1, E2 | Intervention arms, namely unmodified MemPro, the loop with the ledger, and the loop with the ledger and failure stages |
| pp, pts | Percentage points, and points of the mixed F1 score of EvolveMem and ARC |

### B.2 Loops and configurations (Table 6)
**Covers:** Table 6 caption and rows; ARC eight-configuration note

> "Table 6: The loops we study. What each loop edits, which version its diagnoser reads, how it selects the next incumbent, and what it evolves on. All loops run on LoCoMo and on caption-only Mem-Gallery."

| System | Edited object | Diagnoser reads | Selection | Evolves on | Rounds |
|---|---|---|---|---|---|
| EvolveMem | Retrieval configuration of a fixed pipeline | Last evaluated revision | Mixed F1 score | All questions of a conversation | ≤7 |
| ARC closed/r0 | Configuration only | Root | Mixed F1 score | All questions of a conversation | ≤10 |
| ARC closed/inc | Configuration only | Incumbent | Mixed F1 score | All questions of a conversation | ≤10 |
| ARC open/r0 | Configuration, extraction and answer prompts | Root | Mixed F1 score | All questions of a conversation | ≤10 |
| ARC open/inc | Configuration, extraction and answer prompts | Incumbent | Mixed F1 score | All questions of a conversation | ≤10 |
| MemPro | Its own memory program, code and prompts | Parent it edits | Judge accuracy | Random 10% of the questions | 10–15 |
| GEPA | Five prompts of MemPro's initial pipeline | Incumbent's traces | Judge accuracy | The same 10% | 15 passes |

Notes (verbatim):
> "Note. Open ARC configurations rebuild the memory bank whenever the extraction template changes and run with the execution guard on."
> "EvolveMem's released loop is elitist, so its diagnoser reads the revision evaluated last, accepted or not, while the proposal is applied to the incumbent. MemPro and GEPA hold out the remaining 90% of the questions."
> "Its action space is closed when the agent may edit only the configuration, and open when it may also edit the extraction and answer prompts. Its diagnoser reads the root under r0, as in the released ARC loop, and the incumbent under inc."
> "The open configurations come in three versions, one that appends re-extracted memories to the existing bank and two that rebuild the bank whenever the extraction template changes, with the execution guard on or off. Together with closed/r0 and closed/inc, these make eight configurations. Unless noted otherwise, open/r0 and open/inc denote the guarded rebuild versions."
> "We therefore run ARC's released loop on EvolveMem's weak initial pipeline, whose every version we control and record."
