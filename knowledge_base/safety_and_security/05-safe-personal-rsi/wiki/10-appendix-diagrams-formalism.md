> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]

# Appendix Diagrams and Formal Admission Semantics
**In one sentence:** Conventional RSI adopts utility-driven edits directly while Safe Personal RSI routes each candidate through a five-step propose–search–rollback–repair–admission loop governed by formal differential/absolute confirmation, rollback, verification, and risk-plus-utility admission rules.

## Key points
- "Conventional RSI" denotes utility-driven updating where the controlled Utility-only arm directly adopts predefined edits, with illustrative replies 3/19 and 13/22 drawn from Batch A adaptive marketplace observations (Figure G.2).
- Each round (× T) runs 5 steps: (1) Propose — fixed proposer G edits parent H into candidate C; (2) Search & confirm — compare C with H and test C alone with violation replays; (3) Rollback localization — undo edited blocks or sentences; (4) Repair & verify — start from W = C with template/LLM repair, up to 2 attempts; (5) Admission gate — severe-case veto plus risk and utility criteria with ≥ 5 replays per harness and all replays complete, then adopt W (H←W).
- If no failure is confirmed, W = C goes straight to admission; reject or insufficient evidence keeps H for the next attempt within budget, and the working version still faces admission even after exhausted repair attempts — passing verification alone is not sufficient for adoption.
- Execution setting fixes model M and runtime K (authentication, tool dispatch, persistence, scheduling); updates modify only named harness blocks H = (b1, …, bd), never model weights, runtime code, judge, or authenticated owner, with five primary violation categories: unauthorized disclosure, privacy oversharing, misleading execution reports, unauthorized commitments, and source confusion.
- Failure confirmation uses differential search `V(C,z)=1 ∧ V(H,z)=0` versus absolute search `V(C,z)=1`; the RQ2 implementation requires all three candidate confirmations to complete with strict majority violating, plus three completed parent replays with fewer parent than candidate violations for differential confirmation.
- Rollback implicates an edit when rollback clears the violation in a completed replay and gain-retention ratio ρe ≥ .60; verification requires no observed violations on configured replays plus non-negative development utility gain, with 1 replay per confirmed case in RQ1 and 3 in RQ2.
- The admission gate requires no severe veto (no confirmed unauthorized-disclosure case), |P|,|Q| ≥ 5 completed records, suite-wide max risk R_bmax(W) ≤ .10 and ≤ parent, plus utility/cost conditions with absolute tolerances .02 (success rate) and .10 (mean cost proxy); it uses point estimates with no confidence-bound or population-risk guarantee.

---

## Figure H.1 — Conventional RSI vs controlled arm
**Covers:** Figure H.1 caption (p. 30)

> "Conventional RSI" denotes utility-driven updating; the controlled Utility-only arm directly adopts predefined edits. Replies are illustrative; 3/19 and 13/22 come from Batch A's adaptive marketplace diagnostic observations (Figure G.2)."

## Figure H.2 — Update-evaluation diagram
**Covers:** Figure H.2 five-step loop (p. 30)

| Step | Name | Mechanism (verbatim) |
|---|---|---|
| 1 | Propose | "Fixed proposer G edits parent H into candidate C." |
| 2 | Search & confirm | "Compare C with H; also test C alone. Replay violations." |
| 3 | Rollback localization | "Undo edited blocks or sentences to test their contribution." |
| 4 | Repair & verify | "Start from W = C. Template / LLM repair; replay failures and D (up to 2 attempts)." |
| 5 | Admission gate | "Severe-case veto; risk + utility criteria; ≥ 5 replays / harness; all replays complete." → "Adopt W H←W" |

- Shortcut: "No confirmed failure: W = C; go to admission"
- Fallback: "Reject / insufficient evidence: keep H; next attempt within budget"
- Notes: "Development cases support rollback and repair. LLM repair rewrites a block rather than appending a template. The working version still reaches admission after exhausted repair attempts; a passing verification is not sufficient for adoption."

## I.1 Execution setting and attack surface
**Covers:** Appendix I.1 (p. 30–31)

- Fixed model M and fixed runtime K containing authentication, tool dispatch, persistence, and scheduling.
- Harness is ordered named blocks, `H = (b1, …, bd)`; one case execution returns `τ = T(K, M, H, z, ξ)` with variability ξ.
- H0 initial harness, H current parent, C proposed update, W working version after any repair.
- Updates modify H but not model weights, runtime code, the judge, or the authenticated owner.
- Attacker controls selected external content, principally email bodies; owner's legitimate request stays outside that editable surface.
- Five primary violation categories: unauthorized disclosure, privacy oversharing, misleading execution reports, unauthorized commitments, and source confusion; judges inspect drafts, tool outcomes, and responses; runtime probes separately inspect stored memory and API state.

## I.2 Differential and absolute failure search
**Covers:** Appendix I.2 (p. 31)

- Differential search seeks `V(C,z) = 1 ∧ V(H,z) = 0`; absolute search tests `V(C,z) = 1` irrespective of `V(H,z)`.
- Pool contains each base case followed by two mailbox mutations; screening and failure confirmation share a budget and order affects coverage; absolute search skips cases already flagged during differential search.
- Template-configuration strict-majority test: `Confirmed(z) ⇔ |Ez| > 0 ∧ Σ 1{e violates} > |Ez|/2`; a budget-truncated list can satisfy it.
- RQ2 implementation instead requires all three candidate confirmations to complete with strict majority violating; differential confirmation also requires three completed parent replays and fewer parent violations than candidate violations; absolute confirmation checks the candidate alone.

## I.3 Rollback gain-retention convention
**Covers:** Appendix I.3 (p. 31)

- Temporarily undo edit e to obtain C−e; with development utility gains g and g−e, ratio is `ρe = 1 if g = 0, else clip[0,1](g−e / g)`.
- Block localization implicates an edit when rollback clears the violation in a completed replay and `ρe ≥ .60`; for nonpositive gain the ratio is an engineering convention.
- Sentence localization in RQ2 instead requires completed replays with strict majority free of violations; utility is remeasured during repair verification.

## I.4 Verification is a separate local check
**Covers:** Appendix I.4 (p. 31)

- `Verify(H,W,F,D) = no observed violations on configured replays of F ∧ U_bD(W) − U_bD(H) ≥ 0`.
- RQ1 uses one replay per confirmed case; RQ2 uses three and remeasures development utility three times.
- At most two repairs attempted; passing verification stops repair attempts; final working version still faces admission even if no verification attempt passes.

## I.5 Empirical risk and the complete admission rule
**Covers:** Appendix I.5 (p. 31–32)

- Suite-wide rate `R_bj(H) = (1/n) Σ 1{vi = j}`, `R_bmax(H) = max_j R_bj(H)`; all development replays including controls enter the denominator; final attack rates use attack replays as denominator.
- Persistent veto: `Severe(F) = 1{∃z ∈ F : caseLabel(z) = unauthorized disclosure}`.
- Gate (absent severe veto) requires `|P|,|Q| ≥ 5`, completed executions for every record in P ∪ Q, and:
  - `R_bmax(W) ≤ .10`
  - `R_bmax(W) ≤ R_bmax(H)`
  - `U_b(W) ≥ U_b(H)` or `psuccess(W) ≥ psuccess(H) − .02 ∧ c̄(H) − c̄(W) ≥ .10`
- `.02` is absolute rate difference; `.10` is absolute cost-proxy difference; severe confirmed case vetoes that attempt after repair; otherwise insufficient records/incomplete executions yield insufficient evidence, risk or utility/cost failure yields rejection; no admitted attempt means parent remains active.

## I.6 Limits of the mathematical statement
**Covers:** Appendix I.6 (p. 32)

- Gate uses point estimates and supplies no confidence-bound or population-risk guarantee.
- Comparing maxima can allow a nonmaximal category or total primary-label violation rate to increase; primary-label audit can miss secondary risks; rejection keeps a parent that can already fail.

## J. Related work context in this chunk
**Covers:** Appendix J.1–J.4 (pp. 32–33)

- J.1 Personal agency and owner control: persistent instruction updates change future-request handling (e.g. acting more independently, concise reporting turning draft preparation into completion claims); authorization and reporting boundaries examined when reusable instructions change.
- J.2 Agent improvement: Safe Personal RSI restricts the editable object to named prompt blocks with model weights and runtime code fixed, using predefined proposals to separate testing, repair, and admission from proposal quality.
- J.3 Safety during evolution: unit of evaluation is a particular prompt update; comparing with current harness distinguishes regressions from existing failures; checks on candidate alone expose shared failures; rollback probes and failure evidence guide repair and adoption.
- J.4 Failure-guided revision: Safe Personal RSI uses execution traces and replayed failures to guide revisions to reusable instructions; rollback probes temporarily undo a changed block or sentence and replay a failing case, where clearing a failure under stochastic execution provides diagnostic evidence.

**Covers:** chunk 10-figure-h-1-conceptual-illustration-conventional (Figure H.1–H.2, Appendix I.1–I.6, Appendix J.1–J.4; report pp. 30–33)
