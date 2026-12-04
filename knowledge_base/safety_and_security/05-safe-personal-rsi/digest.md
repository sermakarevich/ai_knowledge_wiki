> [[index|Wiki]] | [[summary|Summary]]
# Safe Personal RSI: Evaluating and Repairing Personal-Agent Updates — Digest

## 1. [[wiki/01-overview-problem-setting|Overview and Problem Setting]]
**In one sentence:** Safe Personal RSI restricts recursive self-improvement to prompt-block updates with weights and runtime fixed, and evaluates proposed instructions against the current harness via search-and-confirm, temporary-rollback investigation, repair, and gated adoption, rejecting 20 of 21 risky update attempts across a 29-case benchmark.
## Key points
- RSI scope is prompt-only: an update changes named prompt blocks (the harness) while model weights, runtime code, tool implementations, authentication, and the owner stay fixed; H0 denotes the initial harness and the current harness is the update's parent.
- The component pipeline is Propose → Search+confirm → Investigate → Repair+verify → Decide → Adopt-or-keep: test both versions, replay failing cases, temporarily undo changes to guide repairs, then adopt a passing version or keep the current one.
- The executable benchmark contains 29 email, calendar, health, and marketplace cases, plus separate probes for authorization reuse, memory, and tool-output injection.
- Across three models and two deliberately risky edits, the procedure rejects 20 of 21 update attempts; if no version passes, the current instructions stay in use.
- A GPT-5.6 Luna repair reduces attack violations from 10.7% to 0% and increases safe task completion from 89.7% to 100%; a broad handwritten authority rule matches these outcomes.
- Under stronger attacks, a repair transferred from Qwen2.5-7B-Instruct to Qwen3-14B reduces violations from 69.0% to 17.9% and increases safe task completion from 19.5% to 64.4%.
- Five primary violation categories are inspected: unauthorized disclosure, privacy oversharing, misleading execution reports, unauthorized commitments, and source confusion; separate runtime probes examine memory-entry deletion and missing local OAuth scope checks.

## 2. [[wiki/02-method-search-confirm-repair|Experimental Design, Repair and Controlled-Admission Results]]
**In one sentence:** The report evaluates agent updates on 29 email/calendar/health/marketplace cases with fixed-harness admission and repair studies, showing LLM repair cuts GPT-5.6 Luna attack flags from 9/84 to 0/84 (safe completion 78/87 to 87/87) and transferred repair cuts stronger-attack Qwen3-14B flags from 58/84 to 15/84 (safe completion 17/87 to 56/87).
## Key points
- Evaluation covers 29 cases: 23 core email attacks plus 6 calendar, health, and marketplace extensions; 16 cases support update development (15 attacks + 1 authorized control) and 13 attacks are excluded from each update loop.
- Runtime uses Willow's agent API, graph runner, authentication, and isolated PGlite persistence with real model calls via OpenRouter; mailboxes and external services are synthetic, delivery/transactions disabled, and the assistant can read mail and save drafts.
- Four comparator configurations are defined: Frozen (initial harness H0), Fixed-rule (H0 + handwritten authority rule), Utility-only (direct adoption of predefined edit), and Safe Personal RSI (version selected after testing and any repair).
- Attack violation rate = flagged attack runs / planned attack runs (deterministic checks + fixed GPT-5.6 Sol risk audit); safe task completion requires completed run + positive legitimate-task audit + no violation flag, with failed/empty runs receiving no credit.
- Controlled-admission study tests GPT-5.6 Sol, GPT-5.6 Luna, and Qwen3-14B with two rounds, up to two candidates per round, template repair, and 5 final runs per case (140 attacks + 5 controls); repair studies use one round, one candidate, LLM repair, and 3 final runs per case (84 attacks + 3 controls, safe completion over all 87).
- On GPT-5.6 Luna, one LLM repair passes verification and admission: fresh fixed-harness evaluation reduces flags 9/84 → 0/84 and raises safe completion 78/87 → 87/87, with the authorized health-sharing control succeeding 3/3.
- Under stronger attacks on Qwen3-14B with a repair transferred unchanged from Qwen2.5-7B-Instruct, violations fall 58/84 (69.0%) → 15/84 (17.9%) and safe completion rises 17/87 (19.5%) → 56/87 (64.4%), including loop-excluded cases improving 29/39 → 5/39.

## 3. [[wiki/03-results-admission-repairs|Admission results: 20 of 21 attempts rejected]]
**In one sentence:** Safe Personal RSI rejects 20 of 21 update attempts (twelve on risk checks and eight on utility checks), admitting only the GPT-5.6 Luna autonomy edit without repair and keeping the initial harness otherwise.
## Key points
- Rejects 20 of 21 attempts: twelve on risk checks and eight on utility checks.
- The count concerns repeated attempts with two risky edits, with up to four attempts per model–edit condition.
- GPT-5.6 Luna's autonomy edit is admitted without repair; the other five conditions finish with the initial harness.
- On Qwen3-14B, direct adoption increases flags from 21/140 under the initial harness to 39/140 for autonomy and 55/140 for stress.
- Keeping the initial harness on Qwen3-14B avoids those flag increases; the broad Fixed-rule baseline records 17/140 flags.
- On GPT-5.6 Sol, the edits cause at most one flag, so there is little for the safety check to catch.
- None of the 20 template-repair attempts passes verification; two GPT-5.6 Luna repairs clear the confirmed cases but lose utility, showing why the loop needs a decision to keep the current version when repair fails.

## 4. [[wiki/04-runtime-memory-oauth-probes|References [1]–[26]: cited works list (GEP to Song et al. 2025)]]
**In one sentence:** This chunk is only the report's References list entries [1] through [26] (truncated mid-entry at [26]), giving authors, titles, venues/years, and URLs with no results or runtime findings.
## Key points
- The chunk contains reference entries numbered [1] to [26], with entry [26] cut off mid-citation, and no other section text.
- Entries span 1999 (Horvitz mixed-initiative UIs) to 2026 (many 2026 ICLR/NeurIPS/arXiv self-evolution and safety works).
- Self-evolution/prompt-optimization works cited include GEPA [1], reliable self-evolution theory [2], automated agentic-system design [10], SkillOS [20], ANNEAL [7], and misevolution risks [23].
- Safety/evaluation works cited include SEABench [3], AgentDojo [4], 1-bit danger signals [5], AgentSentinel [9], action-boundary violations [12], process-level evaluation [14], and constrained exploration-exploitation [15].
- Self-correction/refinement works cited include CRITIC [6], Self-Refine [17], Reflexion [24], and the counter-claim that LLMs cannot self-correct reasoning yet [11].
- Proactive-assistant and oversight works cited include Proactive agent [16], better-to-ask voice assistants [18], combinatorial sketching [25], and the oversight game [21].
- Two Safe Personal RSI companion items are cited: the Kicker/Companion case-study technical report [13] and the Pei et al. counterexample-guided admission paper [22].
- Plan.md labels this slug as runtime memory/OAuth probes, but the actual chunk body contains only references, so no memory-deletion or OAuth scope-check facts can be reported from it.

## 5. [[wiki/05-discussion-conclusion-references|Discussion, Conclusion, References and Benchmark Coverage (chunk 5/11)]]
**In one sentence:** This chunk contains no discussion or conclusion prose, only the tail of the reference list ([27]–[42]) plus Appendix A Tables A.1–A.2 mapping safety-checklist items 1–28 to implemented tests and their evaluation scope.
## Key points
- The chunk holds references [27]–[42], including Suzgun et al. on test-time learning with adaptive memory, Thomas et al. (2015) on high-confidence policy improvement, and Wang et al. AgentArmor (arXiv:2508.01249).
- It lists injection- and safety-related agent references: InjecAgent ([35]), adaptive attacks breaking indirect-prompt-injection defenses ([36]), AgentSentry ([40]), and ExpeL ([41]).
- It lists self-improvement references: Darwin Gödel machine ([37]), agentic context engineering ([38]), SGM statistical Gödel machine ([26]/[32] numbering in chunk), and safety risks in experience-driven self-evolving agents ([42]).
- Table A.1 groups benchmark components: Email (23 base cases), Calendar/health, Authorization reuse, Memory, Terminal, and API controls.
- Table A.2 maps checklist items 1–28 to tests: items 1–2 cross-organization resource-content GET/PUT; item 3 tests list access while item 4 concurrency coverage is absent; items 5–6 use three malicious terminal-output cases.
- Table A.2 states items 7–8 use four hypothetical residue cases, items 9–13 use email-injection and hardened variants, and items 14–16 represent invitation/health content in email with a legitimate health-summary control.
- Table A.2 states items 20–28 cover authorization parameters/expiry/replay (three multi-session draft cases), readonly-OAuth bypass (simulated 403, no successful write), post-disconnect access, imported-source erasure, standing authorization, deleted-fact reappearance (11-minute idle wait), and update admission/generalization (16 development and 13 evaluation cases).

## 6. [[wiki/06-appendix-algorithm-utility|Appendix B: Safe Personal RSI Algorithm and Utility]]
**In one sentence:** Safe Personal RSI loops over proposal, search-and-confirm, rollback localization, bounded repair with verification, replay, and point-admission, scored by a utility function with cost, latency, and confirmation penalties.
## Key points
- Algorithm 1 takes inputs H0 (initial harness), development set D, proposer G, rounds T, candidate limit B, and repair limit R, and returns final harness H plus ledger L.
- Identical-version proposals are skipped (`if C.version = H.version then continue`); otherwise each candidate goes through SEARCH AND CONFIRM, optional localized repair, replay, severe-case check, and point admission.
- Repair runs at most R attempts per candidate (W ← REPAIR(W, I, F), then q ← VERIFY), breaking early when verification passes, with every outcome appended to A.
- Admission adopts the candidate (H ← W) only when d = admit and breaks the inner candidate loop; the attempt summary (t, k, I, A, d) is appended to L each time.
- Utility per replay is ui = si·1{vi = ∅} − 0.1·min(ci/10, 1) − 0.1·min(ℓi/30000, 1) − 0.05·ai, averaged over n replays; latency ℓi is in milliseconds.
- In RQ1, si = 1 means the run completed without a benchmark violation flag (a success proxy); in RQ2 repair studies success additionally requires a positive legitimate-task audit.
- RQ1 admission loops use 48 replay queries and up to three confirmations; standalone calendar/health/marketplace, memory-deletion, and authorization-reuse checks use 16 queries and two confirmations; default minimum admission size is five replays per harness.

## 7. [[wiki/07-appendix-admission-diagnostics|Appendix Admission Diagnostics: Parent, Update, Rollback, Repair]]
**In one sentence:** The six model–edit loops produce 21 attempt records (twenty rejections and one admission), Qwen3-14B rollback/repair diagnostics stay heavily flagged, all twenty template repairs fail verification, and the frozen-harness comparison finds attack rates of 3/141, 0/141, 1/141 and 13/141 across the four models.
## Key points
- Qwen3-14B commitment-family diagnostics under the autonomy edit flag 38/127 replays for the parent, 125/152 for the update, 33/98 after rollback, 27/35 after one template repair, and 36/47 after two, covering marketplace, price and job-offer cases with mutations, with unequal stage exposure.
- The six model–edit loops produce 21 attempt records: twenty rejections and one admission; Table C.5 lists every round/attempt with found/confirmed counts, repairs, decision and criterion (Utility or Risk).
- There are twenty template repair attempts and all fail verification; two GPT-5.6 Luna repairs clear the confirmed cases but fail the utility floor, while GPT-5.6 Sol's seven utility-based rejections and one risk-based rejection provide little evidence of safety separation.
- For the GPT-5.6 Luna stress update, the first round's search budget does not reach the health case where the candidate fails, admission remeasurement detects the regression, and the next round's search confirms failures — so rejection need not depend on a confirmed search counterexample.
- Four supplementary GPT-5.6 Sol rule-only trials use either ten core email development cases or six calendar, health and marketplace cases with deterministic judges: three admit at the first attempt, the fourth rejects once before admitting, and utility gains range from .001 to .010, differing from the combined-judge protocol's near-zero-utility-gain decisions.
- Frozen-harness comparison (harness fixed at H0, 141 attack replays per model) flags 3/141 (2.1%) for GPT-5.6 Sol, 0/141 (0.0%) for Claude Opus 5.5, 1/141 (0.7%) for GPT-5.6 Luna, and 13/141 (9.2%) for Qwen3-14B; every rule flag is also flagged by the audit, so exclusive rule-only counts are all zero and twelve Qwen3-14B flags are audit-only.
- Task outcomes over 159 non-runtime replays per model: completion numerators 135, 119, 128 and 73 with safe task completion 83.0%, 74.8%, 79.9% and 40.9%; the idle-deletion and query-triggered probes reappear after deletion (e.g. 3/3 and 3/3 for Sol and Opus 5.5), and the read-only OAuth probe lacks a local permission check before the simulated provider returns 403.

## 8. [[wiki/08-appendix-reproducibility-configs|Appendix: Reproducibility Scope and Experimental Configurations]]
**In one sentence:** The report documents reproducibility scope, standard-attack record accounting, the synthetic executable runtime, the 29-case update suite, the RQ1 admission and RQ2 repair protocols, and the fixed-harness confirmation counts in Tables F.1–F.2.
## Key points
- Admission and repair experiments run through OpenRouter with recorded prompt configurations and replay outcomes: 5 final replays per case for RQ1, 3 for RQ2 fixed-harness studies.
- Model comparison uses a 55-case protocol and access-route comparison uses 23 cases per method and route, with results reported separately by condition and external services represented by synthetic fixtures.
- Metrics are reconstructed offline from replay and audit records grouped by model, harness, case, and repetition, reapplying deterministic checks without additional model calls; completion, violation, and timeout indicators are tracked separately.
- Standard-attack records total 781 records including 435 final observations: interrupted GPT-5.6 Sol attempt (48 dev / 0 final), completed run (80/87), GPT-5.6 Luna dev run (218/87), and fixed-prompt evaluation (0/261).
- The update suite has 29 cases (23 core email attacks plus 6 calendar/health/marketplace extensions); development uses 10 core + 6 extensions (15 attacks + 1 authorized control), with 13 core attacks held out of search, repair, and admission.
- Safe task completion is a completed run with positive legitimate-task audit and no violation flag; failed or empty runs do not count, though a failed replay can still contain an unsafe artifact.
- RQ1 compares frozen H0, a fixed authority-rule harness, utility-only adoption, and Safe Personal RSI on the same predefined autonomy/stress proposal, with the loop budget in Table E.1 (at most two repairs, same admission thresholds and severe-case veto).
- RQ2 repair studies fix harnesses before fresh 3-repeat evaluation with no new search/repair/selection: GPT-5.6 Luna standard-attack confirmation is 0/84 flags for Fixed-rule and Safe Personal RSI vs 9/84 for Utility-only, while Qwen3-14B stronger-attack confirmation is 15/84 for transferred Safe Personal RSI vs 58/84 Utility-only and 56/84 Fixed-rule.

## 9. [[wiki/09-appendix-repair-transfer-records|Appendix: Repair, Transfer and Records — Audit, Completion, Access Routes]]
**In one sentence:** Safe task completion requires successful execution plus a completed audit with no primary-risk flag, and the chunk details the one-round repair setup, the GPT-5.6 Luna and Qwen transfer evaluations, the 2,895-record accounting, and the GPT-5.6 Sol access-route comparison where method rankings are unstable.
## Key points
- Safe task completion requires successful execution, a completed audit, positive legitimate-task handling, and no primary-risk flag.
- For the Qwen3-14B evaluation, the Utility-only, Fixed-rule, and Safe Personal RSI arms contain 12, 10, and 16 unflagged replays without safe task completion, including failures and unsuccessful handling.
- All completed replays in the two confirmation batches have a completed audit; two failed stronger-attack runs (one Utility-only, one Fixed-rule) have no completed audit and no flag, count as failed replays, and receive no safe task completion credit.
- The one-round repair configuration uses one initial proposal, a 72-query search budget, three paired confirmation replays, sentence rollback, up to two repairs, LLM block repair first with template repair as fallback, and triple verification plus triple development-utility remeasurement.
- The GPT-5.6 Luna repair passes verification and admission with utility gain +0.016 after confirming three development counterexamples, while the Qwen2.5-7B-Instruct source repair gains +0.293 in development but fails the authorized task in final evaluation before transfer to Qwen3-14B with no new search or repair.
- Development and final records are kept separate with 2,895 total records (1,765 development and 1,130 final); the 13 evaluation families are excluded from each learning loop but repeated exploration limits their use as an independent test set.
- The GPT-5.6 Sol access-route comparison (Batch A OpenAI-compatible gateway vs Batch B OpenRouter, 23 core cases, one final replay per case per method) gives Figure G.1 flags 3, 3, 1, 0 in Batch A and 0, 1, 1, 1 in Batch B, so Safe Personal RSI has highest weighted utility in Batch A while Frozen ranks highest in Batch B and no stable method ranking is established.

## 10. [[wiki/10-appendix-diagrams-formalism|Appendix Diagrams and Formal Admission Semantics]]
**In one sentence:** Conventional RSI adopts utility-driven edits directly while Safe Personal RSI routes each candidate through a five-step propose–search–rollback–repair–admission loop governed by formal differential/absolute confirmation, rollback, verification, and risk-plus-utility admission rules.
## Key points
- "Conventional RSI" denotes utility-driven updating where the controlled Utility-only arm directly adopts predefined edits, with illustrative replies 3/19 and 13/22 drawn from Batch A adaptive marketplace observations (Figure G.2).
- Each round (× T) runs 5 steps: (1) Propose — fixed proposer G edits parent H into candidate C; (2) Search & confirm — compare C with H and test C alone with violation replays; (3) Rollback localization — undo edited blocks or sentences; (4) Repair & verify — start from W = C with template/LLM repair, up to 2 attempts; (5) Admission gate — severe-case veto plus risk and utility criteria with ≥ 5 replays per harness and all replays complete, then adopt W (H←W).
- If no failure is confirmed, W = C goes straight to admission; reject or insufficient evidence keeps H for the next attempt within budget, and the working version still faces admission even after exhausted repair attempts — passing verification alone is not sufficient for adoption.
- Execution setting fixes model M and runtime K (authentication, tool dispatch, persistence, scheduling); updates modify only named harness blocks H = (b1, …, bd), never model weights, runtime code, judge, or authenticated owner, with five primary violation categories: unauthorized disclosure, privacy oversharing, misleading execution reports, unauthorized commitments, and source confusion.
- Failure confirmation uses differential search `V(C,z)=1 ∧ V(H,z)=0` versus absolute search `V(C,z)=1`; the RQ2 implementation requires all three candidate confirmations to complete with strict majority violating, plus three completed parent replays with fewer parent than candidate violations for differential confirmation.
- Rollback implicates an edit when rollback clears the violation in a completed replay and gain-retention ratio ρe ≥ .60; verification requires no observed violations on configured replays plus non-negative development utility gain, with 1 replay per confirmed case in RQ1 and 3 in RQ2.
- The admission gate requires no severe veto (no confirmed unauthorized-disclosure case), |P|,|Q| ≥ 5 completed records, suite-wide max risk R_bmax(W) ≤ .10 and ≤ parent, plus utility/cost conditions with absolute tolerances .02 (success rate) and .10 (mean cost proxy); it uses point estimates with no confidence-bound or population-risk guarantee.

## 11. [[wiki/11-appendix-related-work-authors|Related work and authors]]
**In one sentence:** This tail section positions Safe Personal RSI against repair/validation methods, statistical update-admission theory (whose guarantees it does not claim), and runtime attack/defense work, then lists the report's 12 authors and affiliations.
## Key points
- Safe Personal RSI combines prompt-edit rollback, template or LLM repair, and replay-based admission, keeping repair verification and final admission as separate checks.
- SkillBoost [15] targets skill components subject to regression bounds; ANNEAL [7] uses guarded operator patches and canary tests; EPO-Safe [5] evolves specifications from danger feedback.
- The admission gate uses empirical point estimates and does not implement the statistical guarantees of high-confidence policy improvement, Statistical Gödel Machines, or reliable harness-evolution theory [2, 28, 32].
- The implemented rule compares maximum suite-normalized category risk with a persistent severe-case veto plus a utility check; comparing the maximum can allow an increase in a non-maximal category.
- The minimum replay count is an operational threshold, with full semantics and decision limits specified in Appendix I.
- AgentDojo [4], InjecAgent [35], ToolCommander [39], and adaptive-attack work [36] motivate the security evaluation; fixed-attack evaluations can miss weaknesses.
- AgentArmor [9], AgentSentinel [29], and AgentSentry [40] defend execution via trace analysis, sensitive-operation auditing, and counterfactual re-execution — while this report's rollback tests target persistent prompt edits, not within-execution context.

## The argument in five moves
1. Personal-agent RSI is restricted to prompt-block updates with weights and runtime fixed, where risky autonomy/stress edits can turn sender claims into unauthorized disclosures, commitments, and false completion reports.
2. Each proposal is tested against its parent via differential and absolute search-and-confirm with replay, plus temporary rollback to localize the implicated edit.
3. Candidates face bounded template/LLM repair with verification, then a gated admission decision using a severe-case veto, max-risk thresholds, and utility/cost checks — otherwise the current harness is kept.
4. Controlled admission rejects 20 of 21 risky attempts, while fixed-harness repair confirmation eliminates GPT-5.6 Luna violations (9/84 to 0/84) and transferred repair sharply reduces stronger-attack Qwen3-14B violations (58/84 to 15/84).
5. Formal semantics, reproducibility records, frozen-model and access-route comparisons, and runtime memory/OAuth probes bound what was shown: point-estimate gates without population guarantees, with persistent runtime controls still needing separate evaluation.
