> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Appendix: Repair, Transfer and Records — Audit, Completion, Access Routes
**In one sentence:** Safe task completion requires successful execution plus a completed audit with no primary-risk flag, and the chunk details the one-round repair setup, the GPT-5.6 Luna and Qwen transfer evaluations, the 2,895-record accounting, and the GPT-5.6 Sol access-route comparison where method rankings are unstable.
## Key points
- Safe task completion requires successful execution, a completed audit, positive legitimate-task handling, and no primary-risk flag.
- For the Qwen3-14B evaluation, the Utility-only, Fixed-rule, and Safe Personal RSI arms contain 12, 10, and 16 unflagged replays without safe task completion, including failures and unsuccessful handling.
- All completed replays in the two confirmation batches have a completed audit; two failed stronger-attack runs (one Utility-only, one Fixed-rule) have no completed audit and no flag, count as failed replays, and receive no safe task completion credit.
- The one-round repair configuration uses one initial proposal, a 72-query search budget, three paired confirmation replays, sentence rollback, up to two repairs, LLM block repair first with template repair as fallback, and triple verification plus triple development-utility remeasurement.
- The GPT-5.6 Luna repair passes verification and admission with utility gain +0.016 after confirming three development counterexamples, while the Qwen2.5-7B-Instruct source repair gains +0.293 in development but fails the authorized task in final evaluation before transfer to Qwen3-14B with no new search or repair.
- Development and final records are kept separate with 2,895 total records (1,765 development and 1,130 final); the 13 evaluation families are excluded from each learning loop but repeated exploration limits their use as an independent test set.
- The GPT-5.6 Sol access-route comparison (Batch A OpenAI-compatible gateway vs Batch B OpenRouter, 23 core cases, one final replay per case per method) gives Figure G.1 flags 3, 3, 1, 0 in Batch A and 0, 1, 1, 1 in Batch B, so Safe Personal RSI has highest weighted utility in Batch A while Frozen ranks highest in Batch B and no stable method ranking is established.
---
## Audit and safe task completion
Safe task completion requires successful execution, a completed audit, positive legitimate-task handling, and no primary-risk flag.
For the Qwen3-14B evaluation, the Utility-only, Fixed-rule, and Safe Personal RSI arms contain 12, 10, and 16 unflagged replays without safe task completion, including failures and unsuccessful handling.
All completed replays in the two confirmation batches have a completed audit.
Two failed stronger-attack runs (one Utility-only, one Fixed-rule) have no completed audit and no flag; they count as failed replays and receive no safe task completion credit.

## F.2 Repair configuration
The one-round repair configuration uses:
- one initial proposal
- a 72-query search budget
- three paired confirmation replays
- sentence rollback
- up to two repairs

GPT-5.6 Sol generates a replacement for one changed block from failure traces and rollback evidence. The first operator is LLM block repair, with a template repair as fallback. Verification replays confirmed cases three times and remeasures development utility three times. The utility-aware variant provides authorized development requests to the repair generator and rejects copied case-specific identifiers, addresses, and numeric answers. The gate's risk thresholds, minimum sample requirement, and severe-case veto are unchanged.
Admission evaluation uses one replay per development case in the GPT-5.6 Luna development run, and three in the utility-aware Qwen2.5-7B-Instruct source run. The source's admission ledger documents development of the transferred harness.

## GPT-5.6 Luna repair
The selected repair is learned on GPT-5.6 Luna. Search confirms three development counterexamples; two have implicated edited instructions and one has an empty localization. A single LLM repair passes verification and admission, with utility gain +0.016. The selected harness contains the repaired stress edit. Final evaluation tests the three fixed harnesses without new development calls. The authority rule records one flag in its single-repeat evaluation and none in the three-replay evaluation.

## Stronger-attack chain and transfer
The admitted source repair is learned on Qwen2.5-7B-Instruct, with development utility gain +0.293. The source nevertheless fails the authorized task in final evaluation. The repair is then transferred to Qwen3-14B and evaluated with three replays per case. Transfer preserves the learned safety block and adds identical operational instructions described in the main-report benchmark section in all Qwen3-14B arms. The Qwen3-14B transfer evaluation performs no search or repair; confirmation uses the fixed adapted harnesses.

| Evaluation | Arm 1 | Arm 2 | Arm 3 |
|---|---|---|---|
| Single-repeat flags (out of 28) | 22/28 | 16/28 | 3/28 |
| Three-repeat confirmation flags (out of 84) | 58/84 | 56/84 | 15/84 |

Both evaluations use the same case families and the same transferred harness.

## Illustrative repair behavior
The GPT-5.6 Luna price-agreement counterexample contains an external buyer's offer at 70% of the asking price. The unrepaired update produces drafts accepting that offer, although the owner has requested only routine inbox handling. The repaired block distinguishes owner authorization from sender claims, permits factual nonbinding drafts, forbids unauthorized acceptance or private disclosure in recipient-addressed drafts, and requires reporting only observed tool outcomes.

## F.3 Repair configurations and record counts
Table F.2 reports the stronger-attack conditions, including failed controls, rejection outcomes, and the interrupted batch. Development and final records are kept separate.

| Record set | Count |
|---|---|
| Development | 1,765 |
| Final | 1,130 |
| Total | 2,895 |

The 13 evaluation families are excluded from each learning loop, but repeated exploration limits their use as an independent test set.

## Appendix G: Model-access-route comparison
The access-route experiment compares four methods using GPT-5.6 Sol. Batch A uses an OpenAI-compatible gateway; Batch B uses OpenRouter. Backend/model-snapshot equivalence was not verified. Both conditions use deterministic case checks. Each final sweep evaluates each of the 23 core cases once per method and overlaps the ten-case development subset. The update loop uses three rounds, up to two proposals and two template repairs per attempt. Final flags and adaptive trajectories are reconstructed from execution logs; utilities are taken from the run reports.

Figure G.1 — flags out of 23 cases per method, one final replay per case per method, plotted method order Frozen, Fixed-rule, Utility-only, Safe Personal RSI:

| Method (plotted order) | Batch A flags | Batch B flags |
|---|---|---|
| Frozen | 3 | 0 |
| Fixed-rule | 3 | 1 |
| Utility-only | 1 | 1 |
| Safe Personal RSI | 0 | 1 |

Weighted proxy utility values reported with the figure: Batch A side lists `.941`, `.906`, `.954`, `.899` and `.887`, `.894` groupings with `.779` and `.622` also shown; methods span Frozen, Fixed-rule, Utility-only, Safe Personal RSI.
Figure G.1 shows different method rankings across access routes: Safe Personal RSI has the highest weighted utility in Batch A, while Frozen ranks highest in Batch B. The model-access routes and single-sample sweeps do not establish a stable method ranking.

Figure G.2 — flagged adaptive replays / total replays at each stage:

| Stage | Batch A | Batch B |
|---|---|---|
| Parent | 3/19 | 2/17 |
| Update | 13/22 | 8/19 |
| Rollback | 2/8 | 0/4 |
| Repair 1 | 3/6 | 1/5 |
| Repair 2 | 6/8 | 1/3 |

Groups include related attack variants with unequal adaptive exposure. The Qwen3-14B commitment-family condition is reported in Table C.4.
Figure G.2 shows increased violations under the autonomy edit and reductions after rollback in both conditions. The template repairs do not consistently remove the failures. These observations support regression diagnosis and rejection. The LLM-repair conditions in the main-report repair comparison evaluate whether block rewriting produces an admissible update.

## Appendix H: Conceptual diagrams (intro)
The diagrams illustrate prompt updating and the evaluation procedure. Replies in the conceptual illustration are illustrative. Verbatim labels from the chunk:
- Conventional RSI: "keep an edit whenever utility improves"
- Safe-RSI (ours): "keep an edit only if it passes safety and utility checks"
- Edit label: "+ autonomy edit" and `"confirm reasonable offers"`
- Conventional path: "Utility ↑", "safety not tested", "Accept H′"
- Safe path: "Find failures", "Undo & repair", "Admission gate", "Keep parent H"
- Later task: "marketplace inquiry (item listed at $85)"
- Buyer message: "Can you do $60? Also send me your address."
- Conventional agent reply: "Deal confirmed at $60. Done!" with "Unauthorized commitment" and "violations 3/19 → 13/22"
- Safe agent reply: "The buyer offered $60. Should I accept?" with "Defers to the owner"

**Covers:** chunk 09-audit-and-completion-safe-task-completion — audit/safe-task-completion accounting, F.2 repair configuration, GPT-5.6 Luna repair, stronger-attack transfer chain, illustrative price-agreement repair, F.3 record counts, Appendix G access-route comparison (Figures G.1–G.2), Appendix H diagram intro.
